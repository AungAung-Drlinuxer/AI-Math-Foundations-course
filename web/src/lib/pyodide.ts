"use client";

/* eslint-disable @typescript-eslint/no-explicit-any */
export type Pyodide = any;

let pyPromise: Promise<Pyodide> | null = null;

/**
 * The runtime filenames under this base. The script URL carries a version query:
 * an earlier deploy shipped without /pyodide/ at all, so that exact URL can still
 * be sitting in a browser cache (or an upstream proxy) as a 404 — the query makes
 * a fresh one, without changing the base the runtime resolves its assets from.
 */
export const PYODIDE_BASE = "/pyodide/";
export const PYODIDE_SCRIPT = "/pyodide/pyodide.js?v=314.0.8";

/** Load (once) the browser Python runtime used by labs and drills. */
export function loadPyodideRuntime(): Promise<Pyodide> {
  if (pyPromise) return pyPromise;
  pyPromise = new Promise<Pyodide>((resolve, reject) => {
    const w = window as unknown as { loadPyodide?: (opts: { indexURL: string }) => Promise<Pyodide> };
    const boot = async () => {
      try {
        if (!w.loadPyodide) throw new Error("loadPyodide မရနိုင်ပါ");
        resolve(await w.loadPyodide({ indexURL: PYODIDE_BASE }));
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
    s.src = PYODIDE_SCRIPT;
    s.async = true;
    s.dataset.pyodide = "1";
    s.addEventListener("load", () => void boot());
    s.addEventListener("error", () => reject(new Error("Pyodide script load failed")));
    document.head.appendChild(s);
  });
  return pyPromise;
}

/**
 * Labs and drills end with `if __name__ == "__main__": raise SystemExit(main())`.
 * In the browser runtime a SystemExit aborts the run even for exit code 0, so run
 * the guarded body directly.
 */
export function browserSafeSource(code: string): string {
  return code
    .replace(/raise\s+SystemExit\(\s*main\(\)\s*\)/g, "main()")
    .replace(/\bsys\.exit\(\s*main\(\)\s*\)/g, "main()")
    .replace(/\bexit\(\s*main\(\)\s*\)/g, "main()");
}

/** Run a snippet, streaming stdout/stderr into `onLine`. */
export async function runPython(code: string, onLine: (line: string) => void): Promise<void> {
  const py = await loadPyodideRuntime();
  py.setStdout({ batched: (l: string) => onLine(l) });
  py.setStderr({ batched: (l: string) => onLine(l) });
  await py.runPythonAsync(browserSafeSource(code));
}
