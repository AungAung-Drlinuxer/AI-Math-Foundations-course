"use client";

import { useMemo, useState } from "react";
import { renderMarkdown } from "@/lib/markdown";

interface Term {
  module: string;
  title: string;
  termHtml: string;
  defHtml: string;
  whereHtml: string;
  search: string;
}

function parseGlossary(md: string): Term[] {
  const out: Term[] = [];
  let mod = "";
  let title = "";
  for (const line of md.split("\n")) {
    const h = line.match(/^## Module (\d+) — (.+)$/);
    if (h) {
      mod = h[1];
      title = h[2];
      continue;
    }
    if (!line.startsWith("| **")) continue;
    const cells = line.split("|").slice(1, -1).map((c) => c.trim());
    if (cells.length < 3) continue;
    const term = cells[0].replace(/\*\*/g, "");
    out.push({
      module: mod,
      title,
      termHtml: renderMarkdown(cells[0]),
      defHtml: renderMarkdown(cells[1]),
      whereHtml: renderMarkdown(cells[2]),
      search: `${term} ${cells[1]} ${mod}`.toLowerCase(),
    });
  }
  return out;
}

export default function GlossaryView({ md }: { md: string }) {
  const terms = useMemo(() => parseGlossary(md), [md]);
  const [q, setQ] = useState("");
  const [mod, setMod] = useState("");
  const mods = useMemo(() => [...new Set(terms.map((t) => t.module))], [terms]);
  const needle = q.trim().toLowerCase();
  const filtered = terms.filter(
    (t) => (!mod || t.module === mod) && (!needle || t.search.includes(needle)),
  );
  return (
    <div className="glossary">
      <div className="glossary-controls">
        <input
          type="search"
          className="glossary-search"
          placeholder="Term ရှာရန် — ဥပမာ gradient, determinant, softmax"
          value={q}
          onChange={(e) => setQ(e.target.value)}
          aria-label="ဝေါဟာရ ရှာဖွေရန်"
        />
        <select className="glossary-filter" value={mod} onChange={(e) => setMod(e.target.value)} aria-label="Module ဖြင့် စစ်ရန်">
          <option value="">Module အားလုံး</option>
          {mods.map((m) => (
            <option key={m} value={m}>Module {m}</option>
          ))}
        </select>
        <span className="glossary-count">{filtered.length}/{terms.length} term</span>
      </div>
      {filtered.length === 0 ? (
        <p className="glossary-empty">ကိုက်ညီသည့် term မတွေ့ပါ။</p>
      ) : (
        <div className="glossary-list">
          {filtered.map((t, i) => (
            <div key={i} className="glossary-item">
              <div className="glossary-term" dangerouslySetInnerHTML={{ __html: t.termHtml }} />
              <div className="glossary-def" dangerouslySetInnerHTML={{ __html: t.defHtml }} />
              <div className="glossary-where">
                <span className="glossary-mod">Module {t.module}</span>
                <span dangerouslySetInnerHTML={{ __html: t.whereHtml }} />
              </div>
            </div>
          ))}
        </div>
      )}
    </div>
  );
}
