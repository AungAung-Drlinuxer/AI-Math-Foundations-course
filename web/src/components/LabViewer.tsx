"use client";

import { useCallback, useState } from "react";
import { togglePage, useProgress } from "@/lib/progress";
import type { LabType } from "@/lib/content";

export default function LabViewer({
  courseId,
  slug,
  code,
  moduleTitle,
  labType,
  labFile,
  labRun,
  exerciseCount,
}: {
  courseId: string;
  slug: string;
  code: string;
  moduleTitle: string;
  labType: LabType;
  labFile: string;
  labRun: string;
  exerciseCount: number;
}) {
  const progress = useProgress();
  const done = Boolean(progress.pages[`${courseId}/${slug}/lab`]);
  const [copied, setCopied] = useState(false);
  const isTs = labType === "typescript";

  const copy = useCallback(async () => {
    try {
      await navigator.clipboard.writeText(code);
    } catch {
      const ta = document.createElement("textarea");
      ta.value = code;
      ta.style.position = "fixed";
      ta.style.opacity = "0";
      document.body.appendChild(ta);
      ta.select();
      document.execCommand("copy");
      document.body.removeChild(ta);
    }
    setCopied(true);
    window.setTimeout(() => setCopied(false), 2000);
  }, [code]);

  return (
    <section className="lab" aria-label={`${moduleTitle} lab`}>
      <div className="lab-bar">
        <div className="lab-status">
          <span className="ex-chip">{labFile}</span>
          <span className="ex-chip">
            {isTs ? "TypeScript lab — node ဖြင့် run" : "Python lab — standard library သာ"}
          </span>
          <span className="ex-chip">Exercise {exerciseCount} ခု</span>
          <span className="ex-chip">ဖတ်ရုံသာ — run ရန် terminal တွင် run ပါ</span>
        </div>
        <div className="lab-actions">
          <button type="button" className="btn" onClick={() => void copy()}>
            {copied ? "ကူးယူပြီးပါပြီ" : "Code ကူးယူမည်"}
          </button>
        </div>
      </div>
      <div className="lab-note">
        {isTs ? (
          <>
            Node v26 ၏ native type stripping ဖြင့် dependency install မလိုပါ။ Terminal တွင်{" "}
            <code>{labRun}</code> ဖြင့် run နိုင်သည်။
          </>
        ) : (
          <>
            Python standard library သာ သုံးထားသဖြင့် dependency install မလိုပါ။ Terminal တွင်{" "}
            <code>{labRun}</code> ဖြင့် run နိုင်သည်။
          </>
        )}
      </div>
      <pre className="lab-code">
        <code>{code}</code>
      </pre>
      <div className="lab-read-row">
        <button
          type="button"
          className={`read-toggle${done ? " is-done" : ""}`}
          aria-pressed={done}
          onClick={() => togglePage(courseId, slug, "lab")}
        >
          <span className="check" aria-hidden="true">{done ? "✓" : ""}</span>
          {done ? "ဖတ်ပြီးကြောင်း မှတ်ထားသည် — ပြန်ဖျက်မည်လား" : "ဤ lab ကို ဖတ်ပြီးကြောင်း မှတ်ပါ"}
        </button>
      </div>
    </section>
  );
}