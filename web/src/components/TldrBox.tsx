"use client";

import { useState } from "react";
import { renderMarkdown } from "@/lib/markdown";

/** Collapsible "detailed but TLDR" summary shown above every module tab. */
export default function TldrBox({
  md,
  courseId,
  slug,
}: {
  md: string;
  courseId: string;
  slug: string;
}) {
  const [open, setOpen] = useState(false);
  const html = renderMarkdown(md, { courseId, slug });
  return (
    <section className={`tldr${open ? " is-open" : ""}`}>
      <button type="button" className="tldr-head" onClick={() => setOpen((v) => !v)} aria-expanded={open}>
        <span className="tldr-badge">TLDR</span>
        <span className="tldr-title">ဤ module ကို မိနစ်ဝက်အတွင်း — အနှစ်ချုပ်၊ formula နှင့် သင်္ကေတ ဖတ်ပုံ</span>
        <span className="tldr-chev">{open ? "▾" : "▸"}</span>
      </button>
      {open ? (
        <div className="tldr-body md" dangerouslySetInnerHTML={{ __html: html }} />
      ) : (
        <div className="tldr-peek">မဖွင့်ရသေးပါ — နှိပ်၍ အနှစ်ချုပ် ဖတ်ပါ။ အသေးစိတ်ကို ရှင်းလင်းချက် tab တွင် ဆက်ဖတ်နိုင်ပါသည်။</div>
      )}
    </section>
  );
}
