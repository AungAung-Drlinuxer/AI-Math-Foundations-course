"use client";

import { useMemo, useState } from "react";
import { renderMarkdown } from "@/lib/markdown";

interface Term {
  course: string;
  module: string;
  title: string;
  termHtml: string;
  defHtml: string;
  whereHtml: string;
  search: string;
}

const COURSE_LABELS: Record<string, string> = {
  python: "Python",
  math: "AI Math",
  ml: "ML Fundamentals",
  js: "JS + TS",
  mcp: "MCP",
};

// Combined glossary: course sections carry `# Glossary — <courseId> (<title>)`
// headers emitted by the sync script, so the course tag is exact; title
// heuristics stay as a fallback for a hand-joined glossary. Module sections are
// `## [NN — ]Module NN — title`.
const KNOWN_COURSES = ["python", "math", "ml", "js", "mcp"];

function courseFromHeading(title: string): string {
  const idMatch = title.match(/^(python|math|ml|js|mcp)\b/);
  if (idMatch && KNOWN_COURSES.includes(idMatch[1])) return idMatch[1];
  if (title.includes("Python")) return "python";
  if (title.includes("ML Fundamentals")) return "ml";
  if (title.includes("JavaScript") || title.includes("TypeScript")) return "js";
  if (title.includes("MCP")) return "mcp";
  return "math";
}

function parseGlossary(md: string): Term[] {
  const out: Term[] = [];
  let course = "";
  let mod = "";
  let title = "";
  for (const line of md.split("\n")) {
    const h1 = line.match(/^#\s+Glossary\s+—\s+(.+)$/);
    if (h1) {
      course = courseFromHeading(h1[1]);
      continue;
    }
    const h2 = line.match(/^##\s+(?:(\d{2})\s+—\s+)?Module\s+(\d+)\s+—\s+(.+)$/);
    if (h2) {
      mod = h2[2];
      title = h2[3];
      continue;
    }
    if (!line.startsWith("| **")) continue;
    const cells = line.split("|").slice(1, -1).map((c) => c.trim());
    if (cells.length < 3) continue;
    const term = cells[0].replace(/\*\*/g, "");
    out.push({
      course,
      module: mod,
      title,
      termHtml: renderMarkdown(cells[0]),
      defHtml: renderMarkdown(cells[1]),
      whereHtml: renderMarkdown(cells[2]),
      search: `${term} ${cells[1]} ${mod} ${course}`.toLowerCase(),
    });
  }
  return out;
}

export default function GlossaryView({ md }: { md: string }) {
  const terms = useMemo(() => parseGlossary(md), [md]);
  const [q, setQ] = useState("");
  const [course, setCourse] = useState("");
  const [mod, setMod] = useState("");
  const courseIds = useMemo(() => [...new Set(terms.map((t) => t.course))], [terms]);
  const mods = useMemo(
    () => [...new Set(terms.filter((t) => !course || t.course === course).map((t) => t.module))].sort(),
    [terms, course],
  );
  const needle = q.trim().toLowerCase();
  const filtered = terms.filter(
    (t) => (!course || t.course === course) && (!mod || t.module === mod) && (!needle || t.search.includes(needle)),
  );
  return (
    <div className="glossary">
      <div className="glossary-controls">
        <input
          type="search"
          className="glossary-search"
          placeholder="Term ရှာရန် — ဥပမာ gradient, closure, tool calling, drift"
          value={q}
          onChange={(e) => setQ(e.target.value)}
          aria-label="ဝေါဟာရ ရှာဖွေရန်"
        />
        <select
          className="glossary-filter"
          value={course}
          onChange={(e) => { setCourse(e.target.value); setMod(""); }}
          aria-label="Course ဖြင့် စစ်ရန်"
        >
          <option value="">Course အားလုံး</option>
          {courseIds.map((c) => (
            <option key={c} value={c}>{COURSE_LABELS[c] ?? c}</option>
          ))}
        </select>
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
                <span className="glossary-mod">{COURSE_LABELS[t.course] ?? t.course} · Module {t.module}</span>
                <span dangerouslySetInnerHTML={{ __html: t.whereHtml }} />
              </div>
            </div>
          ))}
        </div>
      )}
    </div>
  );
}