"use client";

/* eslint-disable @typescript-eslint/no-explicit-any */
export type Pyodide = any;

let pyPromise: Promise<Pyodide> | null = null;

/** Load (once) the browser Python runtime used by labs and drills. */
export function loadPyodideRuntime(): Promise<Pyodide> {
  if (pyPromise) return pyPromise;
  pyPromise = new Promise<Pyodide>((resolve, reject) => {
    const w = window as unknown as { loadPyodide?: (opts: { indexURL: string }) => Promise<Pyodide> };
    const boot = async () => {
      try {
        if (!w.loadPyodide) throw new Error("loadPyodide မရနိုင်ပါ");
        resolve(await w.loadPyodide({ indexURL: "/pyodide/" }));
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
