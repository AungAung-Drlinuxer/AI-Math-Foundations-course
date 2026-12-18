"use client";

import { useState } from "react";
import { runPython } from "@/lib/pyodide";

interface Drill {
  name: string;
  code: string;
}

/** Each drill is a standalone script: give it its own Run button and console. */
export default function DrillList({
  drills,
  moduleTitle,
  title,
  hint,
}: {
  drills: Drill[];
  moduleTitle: string;
  title?: string;
  hint?: string;
}) {
  const [open, setOpen] = useState<string | null>(null);
  const [output, setOutput] = useState<Record<string, string>>({});
  const [busy, setBusy] = useState<string | null>(null);

  const run = async (drill: Drill) => {
    setBusy(drill.name);
    setOutput((o) => ({ ...o, [drill.name]: "" }));
    let acc = "";
    try {
      await runPython(drill.code, (line) => {
        acc += line + "\n";
        setOutput((o) => ({ ...o, [drill.name]: acc }));
      });
      if (!acc.trim()) acc = "(output မရှိ — code ကို run ပြီးပါပြီ)";
      setOutput((o) => ({ ...o, [drill.name]: acc }));
    } catch (err) {
      acc += "\n[Error] " + (err instanceof Error ? err.message : String(err));
      setOutput((o) => ({ ...o, [drill.name]: acc }));
    } finally {
      setBusy(null);
    }
  };

  if (!drills.length) return null;

  return (
    <section className="drills" aria-label={`${moduleTitle} drills`}>
      <h3 className="drills-title">
        {title ?? `လေ့ကျင့်ခန်း အပိုင်းငယ်များ (drill ${drills.length} ခု — တစ်ခုချင်း run နိုင်)`}
      </h3>
      <p className="drills-hint">
        {hint ??
          "Drill တစ်ခုစီသည် သီးသန့် script ဖြစ်သည်။ Run နှိပ်လျှင် ထို drill တစ်ခုတည်း browser ထဲတွင် run မည် — Python မလိုပါ။"}
      </p>
      <div className="drill-grid">
        {drills.map((d) => (
          <div key={d.name} className="drill-card">
            <div className="drill-head">
              <code className="drill-name">{d.name}</code>
              <div className="drill-actions">
                <button
                  type="button"
                  className="btn btn-small"
                  onClick={() => setOpen(open === d.name ? null : d.name)}
                >
                  {open === d.name ? "Code ဖျောက်" : "Code ကြည့်"}
                </button>
                <button
                  type="button"
                  className="btn btn-small btn-primary"
                  disabled={busy !== null}
                  onClick={() => void run(d)}
                >
                  {busy === d.name ? "Run လုပ်နေသည်…" : "Run ▶"}
                </button>
              </div>
            </div>
            <div className="drill-first-line">{d.code.split("\n")[0].replace(/^"""|"""$/g, "")}</div>
            {open === d.name ? <pre className="code-block drill-code">{d.code}</pre> : null}
            {output[d.name] ? (
              <pre className="drill-out">{output[d.name]}</pre>
            ) : null}
          </div>
        ))}
      </div>
    </section>
  );
}
