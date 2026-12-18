"use client";

import Link from "next/link";
import { useMemo, useState } from "react";
import { renderMarkdown } from "@/lib/markdown";
import LabRunner from "@/components/LabRunner";
import { LETTERS } from "@/lib/quiz";
import {
  courseFirstLevel,
  rankFor,
  recordLevel,
  resetPractice,
  usePractice,
  type Level,
  type LevelQuiz,
} from "@/lib/practice";

const TIER_CLASS: Record<string, string> = {
  Beginner: "tier-beginner",
  Core: "tier-core",
  Advanced: "tier-advanced",
  Expert: "tier-expert",
};

function stars(n: number): string {
  return "★".repeat(n) + "☆".repeat(Math.max(0, 3 - n));
}

type Step = "cards" | "quiz" | "lab" | "result";

export default function PracticeGame({ levels }: { levels: Level[] }) {
  const practice = usePractice();
  const [openLevel, setOpenLevel] = useState<number | null>(null);
  const [step, setStep] = useState<Step>("cards");
  const [freePlay, setFreePlay] = useState<LevelQuiz[] | null>(null);

  const unlocked = (n: number) => n === 1 || Boolean(practice.levels[String(n - 1)]?.done);
  const doneCount = Object.values(practice.levels).filter((l) => l.done).length;
  const rank = rankFor(practice.xp);
  const byCourse = useMemo(() => {
    const map = new Map<string, Level[]>();
    for (const lv of levels) {
      const arr = map.get(lv.courseId) ?? [];
      arr.push(lv);
      map.set(lv.courseId, arr);
    }
    return [...map.entries()];
  }, [levels]);

  const startLevel = (n: number) => {
    setOpenLevel(n);
    setStep("cards");
    setFreePlay(null);
  };

  const startFreePlay = () => {
    const pool = levels.flatMap((l) => l.quiz);
    const picked: LevelQuiz[] = [];
    const seen = new Set<string>();
    while (picked.length < 10 && seen.size < pool.length) {
      const i = Math.floor(Math.random() * pool.length);
      if (seen.has(String(i))) continue;
      seen.add(String(i));
      picked.push(pool[i]);
    }
    setFreePlay(picked);
    setOpenLevel(0);
    setStep("quiz");
  };

  const active = openLevel ? levels.find((l) => l.n === openLevel) ?? null : null;

  return (
    <div className="practice">
      <section className="practice-head">
        <div>
          <div className="hero-kicker">Interactive · Game Mode</div>
          <h1 className="practice-title">
            လေ့ကျင့်ခန်း အထပ် ၅၀
          </h1>
          <p className="practice-lead">
            Course ငါးခုလုံးကို အခြေခံမှ ကျွမ်းကျင်အထိ အထပ် ၅၀ ဖြင့် လေ့ကျင့်ပါ — vocabulary ကတ်၊
            multiple choice၊ hint၊ lab နှင့် အမှတ်/အဆင့် (XP) အားလုံး ဤစာမျက်နှာတစ်ခုတည်းတွင်။
            ဘာမှ install လုပ်စရာ မလိုပါ — lab များသည်ပင် browser ထဲတွင် run သည်။
          </p>
        </div>
        <div className="practice-stats">
          <div>
            <strong>{practice.xp}</strong>
            <span>XP</span>
          </div>
          <div>
            <strong>{doneCount}/{levels.length}</strong>
            <span>အထပ် အောင်ပြီး</span>
          </div>
          <div>
            <strong>{practice.streak}</strong>
            <span>ရက်ဆက် လေ့ကျင့်</span>
          </div>
          <div>
            <strong>{practice.badges.length}</strong>
            <span>Badge</span>
          </div>
        </div>
      </section>

      <div className="practice-rank">
        <div className="practice-rank-head">
          <span>
            အဆင့် — <b>{rank.label}</b>
          </span>
          <span>
            နောက်အဆင့် {rank.next} · {rank.pct}%
          </span>
        </div>
        <div className="bar" role="progressbar" aria-valuenow={rank.pct} aria-valuemin={0} aria-valuemax={100}>
          <span style={{ width: `${rank.pct}%` }} />
        </div>
        <div className="practice-rank-actions">
          <button type="button" className="btn" onClick={startFreePlay}>
            အလွတ်လေ့ကျင့် — မေးခွန်း ၁၀ ခု
          </button>
          <button
            type="button"
            className="btn"
            onClick={() => {
              if (window.confirm("အထပ် တိုးတက်မှု၊ XP နှင့် badge အားလုံးကို ပြန်လည်သတ်မှတ်မည်လား?")) resetPractice();
            }}
          >
            ပြန်လည်သတ်မှတ်
          </button>
        </div>
      </div>

      {openLevel ? (
        <LevelView
          key={openLevel}
          level={active}
          freePlay={freePlay}
          step={step}
          setStep={setStep}
          onJump={(n) => {
            setFreePlay(null);
            setOpenLevel(n);
            setStep("cards");
          }}
          onClose={() => {
            setOpenLevel(null);
            setFreePlay(null);
          }}
          levels={levels}
        />
      ) : (
        <div className="level-map">
          {byCourse.map(([courseId, list]) => {
            const first = courseFirstLevel(courseId);
            const doneInCourse = list.filter((l) => practice.levels[String(l.n)]?.done).length;
            const badge = practice.badges.includes(`${courseId}:complete`);
            return (
              <section key={courseId} className="level-course">
                <div className="level-course-head">
                  <h2>{list[0].courseShort}</h2>
                  <span className="level-course-meta">
                    အထပ် {first}–{first + list.length - 1} · {doneInCourse}/{list.length} အောင်ပြီး
                    {badge ? " · 🏅 Badge ရပြီ" : ""}
                  </span>
                </div>
                <div className="level-grid">
                  {list.map((lv) => {
                    const res = practice.levels[String(lv.n)];
                    const open = unlocked(lv.n);
                    return (
                      <button
                        key={lv.n}
                        type="button"
                        className={`level-tile ${TIER_CLASS[lv.tier]}${open ? "" : " is-locked"}${res?.done ? " is-done" : ""}`}
                        onClick={() => (open ? startLevel(lv.n) : undefined)}
                        aria-disabled={!open}
                      >
                        <div className="level-tile-top">
                          <span className="level-num">{lv.n}</span>
                          <span className="level-tier">{lv.tierMy}</span>
                        </div>
                        <div className="level-tile-title">{lv.title}</div>
                        <div className="level-tile-mods">
                          {lv.modules.length} module · မေးခွန်း {lv.quiz.length} · ဝေါဟာရ {lv.vocab.length}
                        </div>
                        <div className="level-tile-foot">
                          <span className="level-stars">{open ? stars(res?.stars ?? 0) : "🔒 ပိတ်ထားသည်"}</span>
                          {res ? <span className="level-best">{res.best}%</span> : null}
                        </div>
                      </button>
                    );
                  })}
                </div>
              </section>
            );
          })}
        </div>
      )}
    </div>
  );
}

function LevelView({
  level,
  freePlay,
  step,
  setStep,
  onClose,
  onJump,
  levels,
}: {
  level: Level | null;
  freePlay: LevelQuiz[] | null;
  step: Step;
  setStep: (s: Step) => void;
  onClose: () => void;
  onJump: (n: number) => void;
  levels: Level[];
}) {
  const practice = usePractice();
  const questions = freePlay ?? level?.quiz ?? [];
  const [known, setKnown] = useState<Record<string, boolean>>({});
  const [picked, setPicked] = useState<Record<number, number>>({});
  const [hints, setHints] = useState<Record<string, boolean>>({});
  const [shownHint, setShownHint] = useState(false);
  const [result, setResult] = useState<{ stars: number; xp: number; badge: string | null } | null>(null);

  const hintsUsed = Object.keys(hints).length;
  const correct = questions.filter((q, i) => picked[i] === q.answer).length;

  const vocab = level?.vocab ?? [];
  const knownCount = vocab.filter((v) => known[`${v.mod}/${v.term}`]).length;

  const quizPct = questions.length ? Math.round((correct / questions.length) * 100) : 0;
  const cardPct = vocab.length ? Math.round((knownCount / vocab.length) * 100) : 100;
  const scorePct = freePlay ? quizPct : Math.round(quizPct * 0.8 + cardPct * 0.2);

  const finish = () => {
    if (!level || freePlay) {
      setStep("result");
      return;
    }
    const rec = recordLevel(level.n, scorePct, {
      hints: hintsUsed,
      courseId: level.courseId,
      levelsInCourse: levels.filter((l) => l.courseId === level.courseId).length,
      firstTry: (practice0(level.n) ?? 0) === 0,
    });
    setResult({ stars: rec.stars, xp: rec.xpGained, badge: rec.badge });
    setStep("result");
  };

  return (
    <section className="level-view">
      <div className="lessonbar">
        <button
          type="button"
          className="lessonbar-arrow"
          aria-label="အထပ် ရှေ့"
          disabled={!level || level.n === 1}
          onClick={() => level && level.n > 1 && onJump(level.n - 1)}
        >
          ◀
        </button>
        <div className="lessonbar-selects">
          <select
            className="lessonbar-select"
            aria-label="Course ရွေးပါ"
            value={level?.courseId ?? levels[0]?.courseId ?? ""}
            onChange={(e) => {
              const first = levels.find((l) => l.courseId === e.target.value);
              if (first) onJump(first.n);
            }}
          >
            {[...new Set(levels.map((l) => l.courseId))].map((cid) => (
              <option key={cid} value={cid}>
                {levels.find((l) => l.courseId === cid)?.courseShort ?? cid}
              </option>
            ))}
          </select>
          <select
            className="lessonbar-select"
            aria-label="အထပ် ရွေးပါ"
            value={level?.n ?? 0}
            onChange={(e) => onJump(Number(e.target.value))}
          >
            {levels
              .filter((l) => l.courseId === (level?.courseId ?? levels[0]?.courseId))
              .map((l) => {
                const res = practice.levels[String(l.n)];
                return (
                  <option key={l.n} value={l.n}>
                    အထပ် {l.n} — {l.title} {res?.done ? "✓" : ""}
                  </option>
                );
              })}
          </select>
        </div>
        <button
          type="button"
          className="lessonbar-arrow"
          aria-label="အထပ် နောက်"
          disabled={!level || level.n >= levels.length}
          onClick={() => level && level.n < levels.length && onJump(level.n + 1)}
        >
          ▶
        </button>
      </div>
      <div className="level-view-head">
        <div>
          <div className="level-view-tier">
            {level ? `အထပ် ${level.n} · ${level.courseShort} · ${level.tierMy} (${level.tier})` : "အလွတ်လေ့ကျင့်"}
          </div>
          <h2>{level ? level.title : "Course အားလုံးမှ မေးခွန်း ၁၀ ခု"}</h2>
        </div>
        <button type="button" className="btn" onClick={onClose}>
          ပိတ် ×
        </button>
      </div>

      <div className="level-steps">
        {level ? (
          <>
            <button type="button" className={`level-step${step === "cards" ? " is-active" : ""}`} onClick={() => setStep("cards")}>
              ၁။ ဝေါဟာရ ကတ် <b>{knownCount}/{vocab.length}</b>
            </button>
            <button type="button" className={`level-step${step === "quiz" ? " is-active" : ""}`} onClick={() => setStep("quiz")}>
              ၂။ Quiz <b>{correct}/{questions.length}</b>
            </button>
            <button type="button" className={`level-step${step === "lab" ? " is-active" : ""}`} onClick={() => setStep("lab")}>
              ၃။ Lab
            </button>
          </>
        ) : (
          <span className="level-step is-active">Quiz — မေးခွန်း {questions.length} ခု</span>
        )}
      </div>

      {step === "cards" ? (
        <div className="cards">
          <p className="cards-hint">
            ကတ်ကို နှိပ်၍ အဓိပ္ပာယ် ကြည့်ပါ။ မှတ်မိလျှင် “မှတ်မိသည်” ကို နှိပ်ပါ — အမှတ်ထဲ ပါဝင်သည်။
          </p>
          <div className="card-grid">
            {vocab.map((v) => {
              const key = `${v.mod}/${v.term}`;
              const flipped = known[key];
              return (
                <div key={key} className={`flash${flipped ? " is-known" : ""}`}>
                  <div className="flash-term">{v.term}</div>
                  <div className="flash-def">{v.def}</div>
                  <div className="flash-where">
                    {v.modShort} · {v.where}
                  </div>
                  <div className="flash-actions">
                  <button type="button" className="btn" onClick={() => setKnown((k) => ({ ...k, [key]: !k[key] }))}>
                    {flipped ? "✓ မှတ်မိသည်" : "မှတ်မိသည်"}
                  </button>
                  <Link className="btn" href={`/${v.courseId}/${v.mod}/explanation/`}>
                      ရှင်းလင်းချက်
                    </Link>
                  </div>
                </div>
              );
            })}
          </div>
        </div>
      ) : null}

      {step === "quiz" ? (
        <div className="quiz">
          {level?.hint && !freePlay ? (
            <div className="level-hint">
              <button type="button" className="btn" onClick={() => setShownHint((s) => !s)}>
                {shownHint ? "Hint ဖျောက်" : "💡 Hint ပြပါ"}
              </button>
              {shownHint ? <p>{level.hint}…</p> : null}
            </div>
          ) : null}
          {questions.map((q, i) => {
            const sel = picked[i];
            const answered = sel !== undefined;
            return (
              <div key={i} className={`quiz-card${answered ? " quiz-answered" : ""}`}>
                <div className="quiz-stem">
                  <span className="quiz-num">
                    မေးခွန်း {i + 1} · {q.modShort}
                  </span>
                  <div className="quiz-stem-html" dangerouslySetInnerHTML={{ __html: renderMarkdown(q.stem) }} />
                </div>
                <div className="quiz-choices">
                  {q.choices.map((c, j) => {
                    const cls = !answered
                      ? "quiz-choice"
                      : j === q.answer
                        ? "quiz-choice quiz-correct"
                        : sel === j
                          ? "quiz-choice quiz-wrong"
                          : "quiz-choice";
                    return (
                      <button key={j} type="button" className={cls} disabled={answered} onClick={() => setPicked((p) => ({ ...p, [i]: j }))}>
                        <span className="quiz-letter">{LETTERS[j]}</span>
                        <span dangerouslySetInnerHTML={{ __html: renderMarkdown(c) }} />
                      </button>
                    );
                  })}
                </div>
                <div className="level-q-actions">
                  <button
                    type="button"
                    className="btn btn-small"
                    disabled={answered}
                    onClick={() => setHints((h) => ({ ...h, [q.mod]: true }))}
                  >
                    💡 အကူအညီ
                  </button>
                  {hints[q.mod] && !answered ? (
                    <span className="level-q-hint">{level ? level.hint.slice(0, 160) : ""}…</span>
                  ) : null}
                  <Link className="btn btn-small" href={`/${q.courseId}/${q.mod}/explanation/`}>
                    ဤ module ဖတ်ပါ
                  </Link>
                </div>
                {answered ? (
                  <div className={`quiz-explain${sel === q.answer ? " quiz-ok" : " quiz-no"}`}>
                    <strong>{sel === q.answer ? "မှန်ကန်သည်။" : `အဖြေမှန် — ${LETTERS[q.answer]}။`}</strong>
                    <span dangerouslySetInnerHTML={{ __html: renderMarkdown(q.why) }} />
                  </div>
                ) : null}
              </div>
            );
          })}
          <div className="quiz-score">
            ဖြေပြီး {Object.keys(picked).length}/{questions.length} — မှန်ကန်မှု {correct}/{questions.length}
            {Object.keys(picked).length === questions.length ? (
              <button type="button" className="btn btn-primary" onClick={finish}>
                ရလဒ် ကြည့်ပါ
              </button>
            ) : (
              <span className="quiz-hint">မေးခွန်းအားလုံး ဖြေပြီးလျှင် ရလဒ် ပေါ်လာမည်။</span>
            )}
          </div>
        </div>
      ) : null}

      {step === "lab" && level ? (
        <div className="level-lab">
          <p className="cards-hint">
            ဤအထပ်၏ လက်တွေ့ lab — <b>{level.lab.title}</b> ({level.lab.labFile})။
            {level.lab.pyodide
              ? " Browser ထဲတွင် တိုက်ရိုက် run နိုင်သည် (Pyodide)။"
              : " ဤ lab သည် terminal လိုအပ်သည် — ဖတ်ရှုကူးယူ၍ ကိုယ့်စက်တွင် run ပါ။"}
          </p>
          {level.lab.pyodide ? (
            <LabRunner
              courseId={level.lab.courseId}
              slug={level.lab.slug}
              initialCode={level.lab.code}
              moduleTitle={level.lab.title}
              exerciseCount={level.lab.exerciseCount}
            />
          ) : (
            <>
              <pre className="code-block">{level.lab.code.slice(0, 4000)}</pre>
              <div className="practice-rank-actions">
                <Link className="btn" href={`/${level.lab.courseId}/${level.lab.slug}/lab/`}>
                  Lab စာမျက်နှာ ဖွင့်ပါ
                </Link>
              </div>
            </>
          )}
          <div className="practice-rank-actions">
            <button type="button" className="btn btn-primary" onClick={finish}>
              Lab ပြီး၍ ရလဒ် ကြည့်ပါ
            </button>
          </div>
        </div>
      ) : null}

      {step === "result" ? (
        <div className="level-result">
          <h3>{result ? (result.stars > 0 ? "အောင်မြင်သည်! 🎉" : "ထပ်ကြိုးစားပါ") : "အလွတ်လေ့ကျင့် ရလဒ်"}</h3>
          <div className="level-result-score">
            <strong>{scorePct}%</strong>
            <span>
              Quiz {correct}/{questions.length}
              {level ? ` · ဝေါဟာရ ${knownCount}/${vocab.length}` : ""}
            </span>
          </div>
          {result ? (
            <div className="level-result-lines">
              <div>
                ကြယ် — <b className="level-stars">{stars(result.stars)}</b>
              </div>
              <div>
                XP — <b>+{result.xp}</b>
              </div>
              {result.badge ? <div>🏅 Badge အသစ် — {level?.courseShort} အထပ်အားလုံး အောင်မြင်သည်</div> : null}
              {result.stars === 0 ? <div>၅၀% အထက် ရရန် လိုသည် — ပြန်ကြိုးစားပါ။</div> : null}
            </div>
          ) : null}
          <div className="practice-rank-actions">
            <button type="button" className="btn" onClick={onClose}>
              အထပ် စာရင်းသို့
            </button>
            {level ? (
              <button
                type="button"
                className="btn btn-primary"
                onClick={() => {
                  setPicked({});
                  setHints({});
                  setKnown({});
                  setShownHint(false);
                  setResult(null);
                  setStep("cards");
                }}
              >
                ဤအထပ် ပြန်လေ့ကျင့်
              </button>
            ) : null}
          </div>
        </div>
      ) : null}
    </section>
  );
}

/** Previous attempts for a level, read from storage (avoids a stale closure). */
function practice0(levelN: number): number | undefined {
  if (typeof window === "undefined") return undefined;
  try {
    const raw = window.localStorage.getItem("allcourses-practice-v1");
    if (!raw) return undefined;
    const parsed = JSON.parse(raw) as { levels?: Record<string, { attempts?: number }> };
    return parsed.levels?.[String(levelN)]?.attempts;
  } catch {
    return undefined;
  }
}
