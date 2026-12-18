"use client";

import Link from "next/link";
import { usePathname } from "next/navigation";
import { useEffect, useState } from "react";
import { JS_PART_LABELS, PAGE_LABELS, TAB_ORDER, moduleHref, type NavCourse } from "@/lib/content";
import { moduleDone, overallStats, resetProgress, useProgress } from "@/lib/progress";

export default function Sidebar({ courses }: { courses: NavCourse[] }) {
  const pathname = (usePathname() || "/").replace(/\/+$/, "") || "/";
  const progress = useProgress();
  const [open, setOpen] = useState(false);
  // Every course's lesson list is visible by default — only the ones the reader
  // collapses are remembered here.
  const [closed, setClosed] = useState<string[]>([]);

  useEffect(() => {
    setOpen(false);
    const seg = pathname.split("/")[1] ?? "";
    if (courses.some((c) => c.id === seg)) setClosed((prev) => prev.filter((id) => id !== seg));
  }, [pathname, courses]);

  const allModules = courses.flatMap((c) => c.modules.map((m) => ({ ...m, courseId: c.id })));
  const totalAll = allModules.reduce((a, m) => a + 6 + m.exerciseCount, 0);
  const doneAll = allModules.reduce(
    (a, m) => a + moduleDone(progress, m.courseId, m.slug, m.exerciseCount).total,
    0,
  );
  const pctAll = totalAll ? Math.round((doneAll / totalAll) * 100) : 0;

  const activeCourseId = courses.find((c) => pathname === `/${c.id}` || pathname.startsWith(`/${c.id}/`))?.id ?? "";

  return (
    <>
      <button
        type="button"
        className="menu-toggle"
        aria-expanded={open}
        onClick={() => setOpen((v) => !v)}
      >
        <span className="menu-toggle-icon" aria-hidden="true">☰</span>
        <span>သင်ခန်းစာ စာရင်း</span>
        <span className="menu-toggle-pct">{pctAll}%</span>
      </button>

      <aside className={`sidebar${open ? " sidebar-open" : ""}`}>
        <div className="sidebar-head">
          <Link href="/" className="brand">
            <span className="brand-mark" aria-hidden="true">∑</span>
            <span className="brand-text">
              <strong>AI Engineering Courses</strong>
              <small>Python · Math · ML · JS/TS · MCP — တစ်နေရာတည်း</small>
            </span>
          </Link>
          <div className="overall">
            <div className="overall-row">
              <span>တိုးတက်မှု (အားလုံး)</span>
              <span>
                {doneAll}/{totalAll} · {pctAll}%
              </span>
            </div>
            <div className="bar" role="progressbar" aria-valuenow={pctAll} aria-valuemin={0} aria-valuemax={100}>
              <span style={{ width: `${pctAll}%` }} />
            </div>
          </div>
        </div>

        <nav className="module-nav" aria-label="Courses">
          {courses.map((c) => {
            const expanded = !closed.includes(c.id);
            const stats = overallStats(progress, c.id, c.modules);
            const cpct = stats.total ? Math.round((stats.done / stats.total) * 100) : 0;
            const activeSlug = expanded
              ? (c.modules.find((m) => pathname === moduleHref(c.id, m.slug) || pathname.startsWith(moduleHref(c.id, m.slug)))?.slug ?? "")
              : "";
            const activeRest = activeSlug ? pathname.slice(moduleHref(c.id, activeSlug).length).replace(/^\/|\/$/g, "") : "";
            let lastPart = "";
            return (
              <div key={c.id} className={`nav-course${expanded ? " is-open" : ""}${activeCourseId === c.id ? " is-active-course" : ""}`}>
                <div className="nav-course-head">
                  <Link href={`/${c.id}/`} className="nav-course-link">
                    <span className="nav-course-titles">
                      <span className="nav-short">{c.short}</span>
                      <span className="nav-my">{c.my}</span>
                    </span>
                    <span className="nav-count">{cpct}%</span>
                  </Link>
                  <button
                    type="button"
                    className="nav-course-toggle"
                    aria-expanded={expanded}
                    aria-label={`${c.short} modules`}
                    onClick={() =>
                      setClosed((prev) =>
                        prev.includes(c.id) ? prev.filter((id) => id !== c.id) : [...prev, c.id],
                      )
                    }
                  >
                    {expanded ? "▾" : "▸"}
                  </button>
                </div>
                {expanded ? (
                  <div className="nav-course-modules">
                    {c.modules.map((m) => {
                      const active = m.slug === activeSlug;
                      const done = moduleDone(progress, c.id, m.slug, m.exerciseCount);
                      const per = 6 + m.exerciseCount;
                      const partHeader =
                        m.part && m.part !== lastPart ? ((lastPart = m.part), JS_PART_LABELS[m.part] ?? m.part) : "";
                      return (
                        <div key={m.slug}>
                          {partHeader ? <div className="nav-part">{partHeader}</div> : null}
                          <div className={`nav-module${active ? " is-active" : ""}`}>
                            <Link href={moduleHref(c.id, m.slug)} className="nav-module-link">
                              <span className="nav-num">{m.id}</span>
                              <span className="nav-titles">
                                <span className="nav-short">{m.short}</span>
                                {m.burmese ? <span className="nav-my">{m.burmese}</span> : null}
                              </span>
                              <span className="nav-count">{done.total}/{per}</span>
                            </Link>
                            {active ? (
                              <div className="nav-tabs">
                                {TAB_ORDER.map((tab) => {
                                  const href = moduleHref(c.id, m.slug, tab);
                                  const tabActive = tab === "readme" ? activeRest === "" : activeRest === tab;
                                  const isDone = tab !== "lab" && Boolean(progress.pages[`${c.id}/${m.slug}/${tab}`]);
                                  return (
                                    <Link
                                      key={tab}
                                      href={href}
                                      className={`nav-tab${tabActive ? " is-active" : ""}${isDone ? " is-done" : ""}`}
                                    >
                                      <span className="nav-tab-dot" aria-hidden="true" />
                                      {PAGE_LABELS[tab]}
                                    </Link>
                                  );
                                })}
                              </div>
                            ) : null}
                          </div>
                        </div>
                      );
                    })}
                  </div>
                ) : null}
              </div>
            );
          })}
        </nav>

        <div className="sidebar-foot">
          <Link href="/practice/" className="foot-link foot-practice">လေ့ကျင့်ခန်း အထပ် ၅၀ · Practice</Link>
          <Link href="/labs/" className="foot-link foot-practice">လေ့ကျင့်ခန်း lab ၂၀ · Labs</Link>
          <Link href="/interactive/" className="foot-link">Interactive သင်္ချာ · Demos</Link>
          <Link href="/symbols/" className="foot-link">သင်္ကေတ ဖတ်နည်း · Symbols</Link>
          <Link href="/glossary/" className="foot-link">ဝေါဟာရပေါင်းချုပ် · Glossary</Link>
          <Link href="/about/" className="foot-link">ကျမ်းတမ်း · About</Link>
          <button
            type="button"
            className="foot-link foot-reset"
            onClick={() => {
              if (window.confirm("တိုးတက်မှု အားလုံးကို ပြန်လည်သတ်မှတ်မည်လား?")) resetProgress();
            }}
          >
            တိုးတက်မှု ပြန်သတ်မှတ်
          </button>
        </div>
      </aside>
      {open ? <button type="button" className="sidebar-backdrop" aria-label="ပိတ်" onClick={() => setOpen(false)} /> : null}
    </>
  );
}