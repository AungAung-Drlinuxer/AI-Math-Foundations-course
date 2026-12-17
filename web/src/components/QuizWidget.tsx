"use client";

import { useMemo, useState } from "react";
import { renderMarkdown } from "@/lib/markdown";

interface Q {
  stemHtml: string;
  choicesHtml: string[];
  answer: number;
  whyHtml: string;
}

const LETTERS = "ABCD";
const MY_DIGITS = "၀၁၂၃၄၅၆၇၈၉";

function toArabic(s: string): string {
  return s.replace(/[၀-၉]/g, (d) => String(MY_DIGITS.indexOf(d)));
}

function parseQuiz(md: string): Q[] {
  const blocks = md.split(/(?=\*\*မေးခွန်း [\d၀-၉]+။\*\*)/).filter((b) => b.startsWith("**မေးခွန်း"));
  return blocks.map((b) => {
    const stem = b.slice(0, b.indexOf("\n")).replace(/^\*\*မေးခွန်း [\d၀-၉]+။\*\*\s*/, "");
    const choices = [...b.matchAll(/^- ([A-D])\. (.+)$/gm)].map((m) => m[2]);
    const ansM = b.match(/\*\*အဖြေ — ([A-D])။\*\*\s*([\s\S]*)$/);
    const answer = ansM ? LETTERS.indexOf(ansM[1]) : -1;
    const why = ansM ? ansM[2].trim() : "";
    return {
      stemHtml: renderMarkdown(stem),
      choicesHtml: choices.map((c) => renderMarkdown(c)),
      answer,
      whyHtml: renderMarkdown(why),
    };
  });
}

export default function QuizWidget({ md }: { md: string }) {
  const questions = useMemo(() => parseQuiz(md), [md]);
  const [picked, setPicked] = useState<Record<number, number>>({});
  const answered = Object.keys(picked).length;
  const correct = questions.filter((q, i) => picked[i] === q.answer).length;
  return (
    <div className="quiz">
      {questions.map((q, i) => {
        const sel = picked[i];
        const done = sel !== undefined;
        return (
          <div key={i} className={`quiz-card${done ? " quiz-answered" : ""}`}>
            <div className="quiz-stem">
              <span className="quiz-num">မေးခွန်း {i + 1}</span>
              <div className="quiz-stem-html" dangerouslySetInnerHTML={{ __html: q.stemHtml }} />
            </div>
            <div className="quiz-choices">
              {q.choicesHtml.map((c, j) => {
                const isSel = sel === j;
                const isAns = j === q.answer;
                const cls = !done
                  ? "quiz-choice"
                  : isAns
                    ? "quiz-choice quiz-correct"
                    : isSel
                      ? "quiz-choice quiz-wrong"
                      : "quiz-choice";
                return (
                  <button
                    key={j}
                    type="button"
                    className={cls}
                    disabled={done}
                    onClick={() => setPicked((p) => ({ ...p, [i]: j }))}
                  >
                    <span className="quiz-letter">{LETTERS[j]}</span>
                    <span dangerouslySetInnerHTML={{ __html: c }} />
                  </button>
                );
              })}
            </div>
            {done ? (
              <div className={`quiz-explain${sel === q.answer ? " quiz-ok" : " quiz-no"}`}>
                <strong>{sel === q.answer ? "မှန်ကန်သည်။" : `အဖြေမှန် — ${LETTERS[q.answer]}။`}</strong>
                <span dangerouslySetInnerHTML={{ __html: q.whyHtml }} />
              </div>
            ) : null}
          </div>
        );
      })}
      <div className="quiz-score">
        {answered}/{questions.length} ဖြေပြီး — မှန်ကန်မှု {correct}/{questions.length}
        {answered < questions.length ? (
          <span className="quiz-hint">ရွေးချယ်စရာတစ်ခုကို နှိပ်၍ ဖြေပါ။</span>
        ) : correct === questions.length ? (
          <span className="quiz-hint quiz-hint-ok">အားလုံးမှန်ကန်သည်။ ဤ module ၏ အခြေခံများကို ကျွမ်းကျင်ပြီ။</span>
        ) : (
          <button type="button" className="quiz-retry" onClick={() => setPicked({})}>
            ပြန်ဖြေမည်
          </button>
        )}
      </div>
    </div>
  );
}