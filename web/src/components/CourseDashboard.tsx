"use client";

import Link from "next/link";
import { JS_PART_LABELS, moduleHref, type CourseContent } from "@/lib/content";
import { moduleDone, overallStats, useProgress } from "@/lib/progress";

export default function CourseDashboard({ course }: { course: CourseContent }) {
  const progress = useProgress();
  const stats = overallStats(progress, course.id, course.modules);
  const pct = stats.total ? Math.round((stats.done / stats.total) * 100) : 0;
  const exerciseCount = course.modules.reduce((a, m) => a + m.exerciseCount, 0);
  let lastPart = "";
  return (
    <div>
      <header className="page-head">
        <div className="page-kicker">Course</div>
        <h1>{course.title}</h1>
        <p className="page-sub">{course.my}{course.tagline ? ` — ${course.tagline}` : ""}</p>
      </header>

      <section className="dash-progress" aria-label="တိုးတက်မှု">
        <div className="dash-progress-head">
          <span className="dash-label">ဤ course အတွင်း တိုးတက်မှု</span>
          <strong>{pct}%</strong>
        </div>
        <div className="bar bar-lg" role="progressbar" aria-valuenow={pct} aria-valuemin={0} aria-valuemax={100}>
          <span style={{ width: `${pct}%` }} />
        </div>
        <div className="dash-progress-foot">
          <span>
            Module {course.modules.length} ခု · exercise {exerciseCount} ခု · အပိုင်း {stats.done}/{stats.total} ပြီးသည်
          </span>
        </div>
      </section>

      <section className="module-grid" aria-label="Modules">
        {course.modules.map((m) => {
          const done = moduleDone(progress, course.id, m.slug, m.exerciseCount);
          const per = 6 + m.exerciseCount;
          const mpct = Math.round((done.total / per) * 100);
          const partHeader =
            m.part && m.part !== lastPart ? ((lastPart = m.part), JS_PART_LABELS[m.part] ?? m.part) : "";
          return (
            <div key={m.slug} className="module-grid-cell">
              {partHeader ? <div className="grid-part">{partHeader}</div> : null}
              <Link href={moduleHref(course.id, m.slug)} className="module-card">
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
      </section>
    </div>
  );
}