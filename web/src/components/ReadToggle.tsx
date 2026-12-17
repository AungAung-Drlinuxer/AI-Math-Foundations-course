"use client";

import { togglePage, useProgress } from "@/lib/progress";

export default function ReadToggle({ slug, pageId }: { slug: string; pageId: string }) {
  const progress = useProgress();
  const done = Boolean(progress.pages[`${slug}/${pageId}`]);
  return (
    <div className="read-toggle-row">
      <button
        type="button"
        className={`read-toggle${done ? " is-done" : ""}`}
        aria-pressed={done}
        onClick={() => togglePage(slug, pageId)}
      >
        <span className="check" aria-hidden="true">{done ? "✓" : ""}</span>
        {done ? "ဖတ်ပြီးကြောင်း မှတ်ထားသည် — ပြန်ဖျက်မည်လား" : "ဤအပိုင်းကို ဖတ်ပြီးကြောင်း မှတ်ပါ"}
      </button>
    </div>
  );
}
