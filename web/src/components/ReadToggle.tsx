"use client";

import { togglePage, useProgress } from "@/lib/progress";

export default function ReadToggle({
  courseId,
  slug,
  pageId,
}: {
  courseId: string;
  slug: string;
  pageId: string;
}) {
  const progress = useProgress();
  const done = Boolean(progress.pages[`${courseId}/${slug}/${pageId}`]);
  return (
    <div className="read-toggle-row">
      <button
        type="button"
        className={`read-toggle${done ? " is-done" : ""}`}
        aria-pressed={done}
        onClick={() => togglePage(courseId, slug, pageId)}
      >
        <span className="check" aria-hidden="true">{done ? "✓" : ""}</span>
        {done ? "ဖတ်ပြီးကြောင်း မှတ်ထားသည် — ပြန်ဖျက်မည်လား" : "ဤအပိုင်းကို ဖတ်ပြီးကြောင်း မှတ်ပါ"}
      </button>
    </div>
  );
}