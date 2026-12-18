"use client";

import { useMemo, useState } from "react";
import katex from "katex";

interface SymbolRow {
  symbol: string;
  latex: string;
  name: string;
  reading: string;
  burmese: string;
  example: string;
  exampleReading: string;
  group: string;
}

/** Parse SYMBOLS.md: `## group` headings followed by 7-column tables. */
function parseSymbols(md: string): SymbolRow[] {
  const rows: SymbolRow[] = [];
  let group = "";
  for (const line of md.split("\n")) {
    const h = line.match(/^##\s+(.+)$/);
    if (h) {
      group = h[1].trim();
      continue;
    }
    if (!line.startsWith("|")) continue;
    const cells = line.split("|").slice(1, -1).map((c) => c.trim());
    if (cells.length < 7) continue;
    if (/^-{2,}$/.test(cells[0]) || cells[0] === "သင်္ကေတ") continue;
    rows.push({
      symbol: cells[0],
      latex: cells[1].replace(/^`|`$/g, ""),
      name: cells[2],
      reading: cells[3],
      burmese: cells[4],
      example: cells[5].replace(/^`|`$/g, ""),
      exampleReading: cells[6],
      group,
    });
  }
  return rows;
}

function tex(expr: string): string {
  const clean = expr.replace(/^\$\$?|\$\$?$/g, "").replace(/^\\\(|\\\)$/g, "").trim();
  try {
    return katex.renderToString(clean, { throwOnError: false, strict: false, output: "htmlAndMathml" });
  } catch {
    return `<code>${clean}</code>`;
  }
}

function speak(text: string) {
  if (typeof window === "undefined" || !("speechSynthesis" in window)) return;
  const clean = text.replace(/[“”"`]/g, "").replace(/\(.*?\)/g, "").trim();
  if (!clean) return;
  const u = new SpeechSynthesisUtterance(clean);
  u.lang = "en-US";
  u.rate = 0.82;
  window.speechSynthesis.cancel();
  window.speechSynthesis.speak(u);
}

interface Round {
  row: SymbolRow;
  options: string[];
  answer: string;
  mode: "read" | "listen";
}

function shuffle<T>(arr: T[]): T[] {
  return [...arr].sort(() => Math.random() - 0.5);
}

function buildDrill(rows: SymbolRow[], count = 10): Round[] {
  const pool = rows.filter((r) => r.reading && r.latex);
  const out: Round[] = [];
  const used = new Set<number>();
  const target = Math.min(count, pool.length);
  while (out.length < target) {
    const i = Math.floor(Math.random() * pool.length);
    if (used.has(i)) continue;
    used.add(i);
    const row = pool[i];
    const mode: "read" | "listen" = out.length % 2 === 0 ? "read" : "listen";
    if (mode === "read") {
      // Show the symbol, choose how it is read.
      const wrong = shuffle(pool.filter((r) => r.reading !== row.reading)).slice(0, 3).map((r) => r.reading);
      out.push({ row, options: shuffle([...wrong, row.reading]), answer: row.reading, mode });
    } else {
      // Hear the reading, choose the symbol.
      const wrong = shuffle(pool.filter((r) => r.latex !== row.latex)).slice(0, 3).map((r) => r.latex);
      out.push({ row, options: shuffle([...wrong, row.latex]), answer: row.latex, mode });
    }
  }
  return out;
}

export default function SymbolReader({ md }: { md: string }) {
  const rows = useMemo(() => parseSymbols(md), [md]);
  const groups = useMemo(() => [...new Set(rows.map((r) => r.group))].filter(Boolean), [rows]);
  const [q, setQ] = useState("");
  const [group, setGroup] = useState("");
  const [autoSpeak, setAutoSpeak] = useState(true);
  const [drill, setDrill] = useState<Round[] | null>(null);
  const [round, setRound] = useState(0);
  const [picked, setPicked] = useState<string | null>(null);
  const [score, setScore] = useState(0);

  const filtered = rows.filter((r) => {
    if (group && r.group !== group) return false;
    if (!q) return true;
    const hay = `${r.symbol} ${r.name} ${r.reading} ${r.burmese} ${r.latex}`.toLowerCase();
    return hay.includes(q.toLowerCase());
  });

  const startDrill = () => {
    setDrill(buildDrill(filtered.length >= 6 ? filtered : rows));
    setRound(0);
    setPicked(null);
    setScore(0);
  };

  const current = drill?.[round];

  return (
    <div className="symbols">
      <section className="practice-head">
        <div>
          <div className="hero-kicker">Math · Reading aloud</div>
          <h1 className="practice-title">သင်္ကေတ ဖတ်နည်း — Math symbols အသံထွက်</h1>
          <p className="practice-lead">
            သင်္ချာသင်္ကေတတိုင်းကို English လို ဘယ်လိုဖတ်မည်၊ မြန်မာလို ဘယ်လို အသံထွက်မည်၊ ဥပမာ formula တစ်ခုကို
            ဘယ်လို ဖတ်မည် ကို ဤစာမျက်နှာတွင် စုစည်းထားသည်။ 🔊 ကို နှိပ်လျှင် အသံထွက် နားထောင်နိုင်သည်
            (browser ၏ အသံ — ဘာမှ install မလို)။ အောက်တွင် drill ဖြင့် ပြန်လည်လေ့ကျင့်နိုင်သည်။
          </p>
        </div>
        <div className="practice-stats">
          <div>
            <strong>{rows.length}</strong>
            <span>သင်္ကေတ</span>
          </div>
          <div>
            <strong>{groups.length}</strong>
            <span>အပိုင်း</span>
          </div>
        </div>
      </section>

      <div className="symbol-toolbar">
        <input
          className="symbol-search"
          placeholder="သင်္ကေတ၊ အမည် သို့မဟုတ် ဖတ်ပုံ ရှာပါ — ∑, gradient, sum of"
          value={q}
          onChange={(e) => setQ(e.target.value)}
        />
        <select className="symbol-search" value={group} onChange={(e) => setGroup(e.target.value)}>
          <option value="">အပိုင်း အားလုံး</option>
          {groups.map((g) => (
            <option key={g} value={g}>
              {g}
            </option>
          ))}
        </select>
        <label className="symbol-toggle">
          <input type="checkbox" checked={autoSpeak} onChange={(e) => setAutoSpeak(e.target.checked)} /> 🔊 အသံ ဖွင့်
        </label>
        <button type="button" className="btn btn-primary" onClick={startDrill}>
          Drill စမ်းပါ — မေးခွန်း ၁၀
        </button>
      </div>

      {drill && current ? (
        <section className="symbol-drill">
          <div className="symbol-drill-head">
            <span>
              မေးခွန်း {round + 1}/{drill.length} · အမှတ် {score}
            </span>
            <button
              type="button"
              className="btn btn-small"
              onClick={() => {
                setDrill(null);
                setPicked(null);
              }}
            >
              Drill ပိတ်
            </button>
          </div>
          <div className="symbol-drill-body">
            {current.mode === "read" ? (
              <>
                <div className="symbol-drill-prompt">ဤသင်္ကေတကို ဘယ်လိုဖတ်မည်နည်း။</div>
                <div className="symbol-drill-tex" dangerouslySetInnerHTML={{ __html: tex(current.row.latex) }} />
              </>
            ) : (
              <>
                <div className="symbol-drill-prompt">အသံကို နားထောင်ပြီး သင်္ကေတ ရွေးပါ (သဲလွန်စ — {current.row.burmese})။</div>
                <button type="button" className="btn btn-primary" onClick={() => speak(current.row.reading)}>
                  🔊 အသံ ပြန်ဖွင့်
                </button>
              </>
            )}
            <div className="symbol-drill-options">
              {current.options.map((opt) => {
                const cls = picked
                  ? opt === current.answer
                    ? " btn-correct"
                    : picked === opt
                      ? " btn-wrong"
                      : ""
                  : "";
                return (
                  <button
                    key={opt}
                    type="button"
                    className={`btn symbol-option${cls}`}
                    disabled={Boolean(picked)}
                    onClick={() => {
                      setPicked(opt);
                      if (opt === current.answer) setScore((s) => s + 1);
                    }}
                    {...(current.mode === "listen"
                      ? { dangerouslySetInnerHTML: { __html: tex(opt) } }
                      : { children: opt })}
                  />
                );
              })}
            </div>
            {picked ? (
              <div className="symbol-drill-feedback">
                {picked === current.answer ? "မှန်ကန်သည်။" : `အဖြေမှန် — ${current.mode === "read" ? current.row.reading : current.row.name}`}
                <span className="symbol-drill-example" dangerouslySetInnerHTML={{ __html: tex(current.row.example) }} />
                <span>{current.row.exampleReading}</span>
                <button type="button" className="btn btn-small" onClick={() => speak(current.row.reading)}>
                  🔊
                </button>
                <button
                  type="button"
                  className="btn btn-small btn-primary"
                  onClick={() => {
                    setPicked(null);
                    if (round + 1 < drill.length) setRound(round + 1);
                    else {
                      setDrill(null);
                      window.alert(`Drill ပြီးပါပြီ — အမှတ် ${score}/${drill.length}`);
                    }
                  }}
                >
                  ရှေ့ဆက် →
                </button>
              </div>
            ) : null}
          </div>
        </section>
      ) : null}

      <div className="table-wrap">
        <table className="symbol-table">
          <thead>
            <tr>
              <th>သင်္ကေတ</th>
              <th>ဖတ်ပုံ (English)</th>
              <th>မြန်မာ အသံထွက်</th>
              <th>ဥပမာ</th>
              <th>ဥပမာ ဖတ်ပုံ</th>
            </tr>
          </thead>
          <tbody>
            {filtered.map((r, i) => (
              <tr
                key={`${r.latex}-${i}`}
                onClick={() => autoSpeak && speak(r.reading)}
                className="symbol-row"
              >
                <td className="symbol-cell" dangerouslySetInnerHTML={{ __html: tex(r.latex) }} />
                <td>
                  <button
                    type="button"
                    className="btn btn-small symbol-say"
                    onClick={(e) => {
                      e.stopPropagation();
                      speak(r.reading);
                    }}
                  >
                    🔊
                  </button>{" "}
                  {r.reading}
                  <div className="symbol-name">{r.name}</div>
                </td>
                <td>{r.burmese}</td>
                <td className="symbol-cell" dangerouslySetInnerHTML={{ __html: tex(r.example) }} />
                <td className="symbol-example-read">{r.exampleReading}</td>
              </tr>
            ))}
          </tbody>
        </table>
      </div>
      <p className="symbols-note">
        အသံသည် browser ၏ speech synthesis ကို သုံးသဖြင့် English အသံဖြင့် ဖတ်ပြသည်။ အသံ မထွက်လျှင် စက်၏
        အသံ (volume) နှင့် browser ခွင့်ပြုချက်ကို စစ်ပါ။ အပိုင်း တစ်ခုချင်း၏ သင်္ကေတများကို module ၏
        TLDR ထဲတွင်လည်း ကြည့်နိုင်သည်။
      </p>
    </div>
  );
}
