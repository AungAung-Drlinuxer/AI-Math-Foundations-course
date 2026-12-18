"use client";

import Link from "next/link";
import { JS_PART_LABELS, levels as allLevels, moduleHref, type NavCourse } from "@/lib/content";
import { moduleDone, overallStats, useProgress } from "@/lib/progress";
import { usePractice } from "@/lib/practice";

export default function HomeDashboard({ courses }: { courses: NavCourse[] }) {
  const progress = useProgress();
  const practice = usePractice();
  const practiceXp = practice.xp;
  const practiceDone = Object.values(practice.levels).filter((l) => l.done).length;
  const levelCount = allLevels.length;
  const allModules = courses.flatMap((c) => c.modules.map((m) => ({ ...m, courseId: c.id })));
  const totalAll = allModules.reduce((a, m) => a + 6 + m.exerciseCount, 0);
  const doneAll = allModules.reduce(
    (a, m) => a + moduleDone(progress, m.courseId, m.slug, m.exerciseCount).total,
    0,
  );
  const pctAll = totalAll ? Math.round((doneAll / totalAll) * 100) : 0;
  const moduleCount = allModules.length;
  const exerciseCount = allModules.reduce((a, m) => a + m.exerciseCount, 0);

  return (
    <div>
      <section className="hero">
        <div className="hero-kicker">AI Engineer ဖြစ်လိုသူများအတွက် မြန်မာဘာသာ သင်တန်းစု</div>
        <h1>
          Python မှ <span>Agent</span> အထိ။<br />
          Course ငါးခု၊ လမ်းကြောင်းတစ်ခု။
        </h1>
        <p className="hero-lead">
          Python Bootcamp → AI Math Foundations → ML Fundamentals → JavaScript + TypeScript → MCP Full Course။
          Module {moduleCount} ခု၊ exercise {exerciseCount} ခု၊ lab {moduleCount} ခု။
          Python Bootcamp၊ Math နှင့် ML lab များကို ဤစာမျက်နှာပေါ်တွင်ပင် ရိုက်ထည့်၍ run နိုင်သည် (Python in WebAssembly)။
          Python Bootcamp ၏ modules 05/15/16 သည် subprocess/multiprocessing လိုအပ်သဖြင့် ဖတ်ရှုကူးယူနိုင်ရုံ။
          JS/TS နှင့် MCP lab များကို ဖတ်ရှုကူးယူ၍ terminal တွင် run နိုင်သည်။
        </p>
        <div className="hero-stats">
          <div><strong>{courses.length}</strong><span>Course</span></div>
          <div><strong>{moduleCount}</strong><span>Module</span></div>
          <div><strong>{exerciseCount}</strong><span>Exercise</span></div>
          <div><strong>{moduleCount}</strong><span>Lab</span></div>
        </div>
      </section>

      <section className="dash-progress" aria-label="တိုးတက်မှု">
        <div className="dash-progress-head">
          <span className="dash-label">သင်၏ တိုးတက်မှု (course အားလုံး)</span>
          <strong>{pctAll}%</strong>
        </div>
        <div className="bar bar-lg" role="progressbar" aria-valuenow={pctAll} aria-valuemin={0} aria-valuemax={100}>
          <span style={{ width: `${pctAll}%` }} />
        </div>
        <div className="dash-progress-foot">
          <span>အပိုင်း {doneAll}/{totalAll} ပိုင်း ပြီးသည် — ဖတ်ပြီးကြောင်း မှတ်ခြင်းနှင့် lab အောင်မြင်ခြင်း</span>
        </div>
      </section>

      <section className="practice-cta">
        <div className="practice-cta-text">
          <div className="hero-kicker">Interactive · Game Mode</div>
          <h2>လေ့ကျင့်ခန်း အထပ် ၅၀ — Beginner မှ Expert အထိ</h2>
          <p>
            ဝေါဟာရ ကတ်၊ multiple choice၊ hint နှင့် lab များကို အထပ် ၅၀ ဖြင့် လေ့ကျင့်ပါ။
            ဤစာမျက်နှာတစ်ခုတည်းတွင် XP၊ ကြယ်၊ badge နှင့် ရက်ဆက် လေ့ကျင့်မှု အားလုံး မှတ်ထားသည်။
          </p>
        </div>
        <div className="practice-cta-actions">
          <Link className="btn btn-primary" href="/practice/">
            လေ့ကျင့်ခန်း စတင်ပါ →
          </Link>
          <span className="practice-cta-stat">
            XP {practiceXp} · အောင်ပြီး {practiceDone}/{levelCount}
          </span>
        </div>
      </section>

      <section className="practice-cta math-cta">
        <div className="practice-cta-text">
          <div className="hero-kicker">Math · Interactive နှင့် သင်္ကေတ ဖတ်နည်း</div>
          <h2>သင်္ချာကို လက်ဖြင့် စမ်းပါ — သင်္ကေတတိုင်းကို အသံထွက်ဖြင့် ဖတ်ပါ</h2>
          <p>
            Slider ဖြင့် စမ်းနိုင်သည့် interactive demo ၉ ခု (vector, matrix transformation, derivative,
            gradient descent, Bayes, softmax, PCA, floating point, Fourier) နှင့် သင်္ကေတတိုင်း၏
            English/မြန်မာ အသံထွက်၊ ဖတ်ပုံ ဥပမာ — 🔊 နှိပ်လျှင် အသံ နားထောင်နိုင်သည်။
          </p>
        </div>
        <div className="practice-cta-actions">
          <Link className="btn btn-primary" href="/interactive/">
            Interactive demo ကြည့်ပါ →
          </Link>
          <Link className="btn" href="/symbols/">
            သင်္ကေတ ဖတ်နည်း 🔊
          </Link>
          <Link className="btn" href="/labs/">
            Lab ၂၀ — လေ့ကျင့်ခန်း + အဖြေ + quiz
          </Link>
        </div>
      </section>

      <h2 className="dash-section-title" id="lessons">
        သင်ခန်းစာ စာရင်း — course အားလုံး
        <span>course တစ်ခုချင်း၏ module များကို အောက်တွင် တိုက်ရိုက် ကြည့်ပါ</span>
      </h2>

      {courses.map((c) => {
        const stats = overallStats(progress, c.id, c.modules);
        const cpct = stats.total ? Math.round((stats.done / stats.total) * 100) : 0;
        let lastPart = "";
        return (
          <section key={c.id} className="course-section" aria-label={c.title}>
            <div className="course-section-head">
              <div>
                <h2 className="course-section-title">
                  <Link href={`/${c.id}/`}>{c.title}</Link>
                </h2>
                <div className="course-section-my">{c.my}</div>
                {c.tagline ? <div className="course-section-tag">{c.tagline}</div> : null}
              </div>
              <div className="course-section-pct">
                <strong>{cpct}%</strong>
                <span>{stats.done}/{stats.total}</span>
              </div>
            </div>
            <div className="bar bar-sm course-section-bar" aria-hidden="true">
              <span style={{ width: `${cpct}%` }} />
            </div>
            <div className="module-grid">
              {c.modules.map((m) => {
                const done = moduleDone(progress, c.id, m.slug, m.exerciseCount);
                const per = 6 + m.exerciseCount;
                const mpct = Math.round((done.total / per) * 100);
                const partHeader =
                  m.part && m.part !== lastPart ? ((lastPart = m.part), JS_PART_LABELS[m.part] ?? m.part) : "";
                return (
                  <div key={m.slug} className="module-grid-cell">
                    {partHeader ? <div className="grid-part">{partHeader}</div> : null}
                    <Link href={moduleHref(c.id, m.slug)} className="module-card">
                      <div className="module-card-top">
                        <span className="module-card-num">{m.id}</span>
                        <span className="module-card-pct">{mpct}%</span>
                      </div>
                      <div className="module-card-title">{m.short}</div>
                      {m.burmese ? <div className="module-card-my">{m.burmese}</div> : null}
                      <div className="bar bar-sm" aria-hidden="true">
                        <span style={{ width: `${mpct}%` }} />
                      </div>
                      <div className="module-card-foot">
                        <span>စာမျက်နှာ {done.pages}/6</span>
                        <span>Lab {done.labs}/{m.exerciseCount}</span>
                      </div>
                    </Link>
                  </div>
                );
              })}
            </div>
          </section>
        );
      })}
    </div>
  );
}