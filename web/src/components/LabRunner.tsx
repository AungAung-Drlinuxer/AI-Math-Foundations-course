"use client";

import { useCallback, useEffect, useRef, useState } from "react";
import { basicSetup } from "codemirror";
import { keymap } from "@codemirror/view";
import { EditorView } from "@codemirror/view";
import { EditorState } from "@codemirror/state";
import { python } from "@codemirror/lang-python";
import { oneDark } from "@codemirror/theme-one-dark";
import { indentUnit } from "@codemirror/language";
import { exerciseIds } from "@/lib/content";
import { markLabs, useProgress } from "@/lib/progress";

/* eslint-disable @typescript-eslint/no-explicit-any */
type Pyodide = any;

let pyPromise: Promise<Pyodide> | null = null;

function loadRuntime(): Promise<Pyodide> {
  if (pyPromise) return pyPromise;
  pyPromise = new Promise<Pyodide>((resolve, reject) => {
    const w = window as unknown as { loadPyodide?: (opts: { indexURL: string }) => Promise<Pyodide> };
    const boot = async () => {
      try {
        if (!w.loadPyodide) throw new Error("loadPyodide မရနိုင်ပါ");
        const py = await w.loadPyodide({ indexURL: "/pyodide/" });
        resolve(py);
      } catch (e) {
        reject(e);
      }
    };
    if (w.loadPyodide) {
      void boot();
      return;
    }
    const existing = document.querySelector<HTMLScriptElement>("script[data-pyodide]");
    if (existing) {
      existing.addEventListener("load", () => void boot());
      existing.addEventListener("error", () => reject(new Error("Pyodide script load failed")));
      return;
    }
    const s = document.createElement("script");
    s.src = "/pyodide/pyodide.js";
    s.async = true;
    s.dataset.pyodide = "1";
    s.addEventListener("load", () => void boot());
    s.addEventListener("error", () => reject(new Error("Pyodide script load failed")));
    document.head.appendChild(s);
  });
  return pyPromise;
}

export default function LabRunner({
  courseId,
  slug,
  initialCode,
  moduleTitle,
  exerciseCount,
}: {
  courseId: string;
  slug: string;
  initialCode: string;
  moduleTitle: string;
  exerciseCount: number;
}) {
  const progress = useProgress();
  const done = progress.labs[`${courseId}/${slug}`] ?? [];
  const ids = exerciseIds(exerciseCount);
  const [output, setOutput] = useState("");
  const [running, setRunning] = useState(false);
  const [pyStatus, setPyStatus] = useState<"idle" | "loading" | "ready" | "error">("idle");

  const hostRef = useRef<HTMLDivElement | null>(null);
  const viewRef = useRef<EditorView | null>(null);
  const codeRef = useRef(initialCode);
  const outRef = useRef("");
  const runningRef = useRef(false);
  const runRef = useRef<() => Promise<void>>(async () => {});

  const run = useCallback(async () => {
    if (runningRef.current) return;
    runningRef.current = true;
    setRunning(true);
    outRef.current = "";
    setOutput("");
    if (pyStatus !== "ready") setPyStatus("loading");
    try {
      const py = await loadRuntime();
      setPyStatus("ready");
      py.setStdout({
        batched: (line: string) => {
          outRef.current += line + "\n";
          setOutput(outRef.current);
        },
      });
      py.setStderr({
        batched: (line: string) => {
          outRef.current += line + "\n";
          setOutput(outRef.current);
        },
      });
      // Some labs end with `raise SystemExit(main())`; in the browser runtime a
      // SystemExit aborts the run even when the exit code is 0, so run main()
      // directly instead (the labs' pass line is what marks the exercises).
      const src = codeRef.current
        .replace(/raise\s+SystemExit\(\s*main\(\)\s*\)/g, "main()")
        .replace(/\bsys\.exit\(\s*main\(\)\s*\)/g, "main()")
        .replace(/\bexit\(\s*main\(\)\s*\)/g, "main()");
      await py.runPythonAsync(src);
    } catch (err) {
      outRef.current += "\n[Error] " + (err instanceof Error ? err.message : String(err));
      setOutput(outRef.current);
      if (pyStatus !== "ready") setPyStatus("error");
    } finally {
      runningRef.current = false;
      setRunning(false);
      const found = [
        ...Array.from(outRef.current.matchAll(/\[OK\] exercise_(\d+)/g)),
        ...Array.from(outRef.current.matchAll(/\[PASS\] EX_(\d+)/g)),
      ].map((m) => Number(m[1]));
      if (found.length) markLabs(courseId, slug, found, exerciseCount);
    }
  }, [courseId, slug, pyStatus, exerciseCount]);

  runRef.current = run;

  useEffect(() => {
    if (!hostRef.current) return;
    const view = new EditorView({
      state: EditorState.create({
        doc: codeRef.current,
        extensions: [
          basicSetup,
          python(),
          oneDark,
          indentUnit.of("    "),
          EditorView.theme({
            "&": { height: "100%", fontSize: "14px" },
            ".cm-scroller": {
              fontFamily: "ui-monospace, SFMono-Regular, Menlo, Consolas, monospace",
              lineHeight: "1.55",
            },
            ".cm-gutters": { background: "#111827", border: "none" },
          }),
          keymap.of([
            {
              key: "Mod-Enter",
              run: () => {
                void runRef.current();
                return true;
              },
            },
          ]),
          EditorView.updateListener.of((u) => {
            if (u.docChanged) codeRef.current = u.state.doc.toString();
          }),
        ],
      }),
      parent: hostRef.current,
    });
    viewRef.current = view;
    return () => {
      view.destroy();
      viewRef.current = null;
    };
  }, []);

  const reset = useCallback(() => {
    codeRef.current = initialCode;
    const view = viewRef.current;
    if (view) {
      view.dispatch({ changes: { from: 0, to: view.state.doc.length, insert: initialCode } });
    }
    outRef.current = "";
    setOutput("");
  }, [initialCode]);

  const statusLabel =
    pyStatus === "loading"
      ? "Pyodide ကို load လုပ်နေသည် (ပထမအကြိမ် ~15MB)၊ ခဏစောင့်ပါ…"
      : pyStatus === "error"
        ? "Pyodide load မအောင်မြင်ပါ — network နှင့် /pyodide/ ဖိုင်များကို စစ်ပါ"
        : pyStatus === "ready"
          ? "Python 3.14 (Pyodide) အသင့်"
          : "Run နှိပ်လျှင် Pyodide ကို load လုပ်ပါမည်";

  return (
    <section className="lab" aria-label={`${moduleTitle} lab`}>
      <div className="lab-bar">
        <div className="lab-status">
          {ids.map((n) => (
            <span key={n} className={`ex-chip${done.includes(n) ? " is-done" : ""}`}>
              Exercise {n}
              <b>{done.includes(n) ? " ✓" : ""}</b>
            </span>
          ))}
        </div>
        <div className="lab-actions">
          <button type="button" className="btn" onClick={reset} disabled={running}>
            မူလ code ပြန်
          </button>
          <button type="button" className="btn btn-primary" onClick={() => void run()} disabled={running}>
            {running ? "Run လုပ်နေသည်…" : "Run  ▶"}
          </button>
        </div>
      </div>
      <div className="lab-note">{statusLabel} · Ctrl/Cmd + Enter ဖြင့်လည်း run နိုင်သည်</div>
      <div className="lab-editor" ref={hostRef} />
      <div className="lab-console">
        <div className="lab-console-head">
          <span>Output</span>
          <span className="lab-console-hint">[OK] exercise_N ပါလျှင် အလိုအလျောက် မှတ်ထားမည်</span>
        </div>
        <pre className="lab-out" aria-live="polite">
          {output || "# Run နှိပ်ပြီး lab ကို စမ်းပါ။ output ကို ဤနေရာတွင် ပြမည်။"}
        </pre>
      </div>
    </section>
  );
}
