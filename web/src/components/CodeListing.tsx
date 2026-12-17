"use client";

import { useCallback, useState } from "react";
import type { CodeFile } from "@/lib/content";

function FileBlock({ name, code }: { name: string; code: string }) {
  const [copied, setCopied] = useState(false);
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
    <div className="code-file">
      <div className="code-file-bar">
        <span className="ex-chip">{name}</span>
        <button type="button" className="btn" onClick={() => void copy()}>
          {copied ? "ကူးယူပြီးပါပြီ" : "Code ကူးယူမည်"}
        </button>
      </div>
      <pre className="lab-code">
        <code>{code}</code>
      </pre>
    </div>
  );
}

export default function CodeListing({ files, courseId }: { files: CodeFile[]; courseId: string }) {
  if (files.length === 0) return null;
  const note =
    courseId === "mcp"
      ? "MCP server/client TypeScript code — shared/ ၏ pinned dependencies ဖြင့် run သည်။ အသေးစိတ်ကို module ၏ ရှင်းလင်းချက်တွင် ကြည့်ပါ။"
      : "Plain ES module JavaScript — dependency မလိုပါ။ Terminal တွင် node ဖြင့် run နိုင်သည်။";
  return (
    <div className="code-listing">
      <p className="lab-note">{note}</p>
      {files.map((f) => (
        <FileBlock key={f.name} name={f.name} code={f.code} />
      ))}
    </div>
  );
}