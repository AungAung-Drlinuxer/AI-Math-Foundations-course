"use client";

import Link from "next/link";
import { usePathname } from "next/navigation";
import { useEffect, useState } from "react";
import type { NavModule } from "@/lib/content";
import { PAGE_LABELS, TAB_ORDER } from "@/lib/content";
import { moduleDone, overallStats, resetProgress, useProgress } from "@/lib/progress";

export default function Sidebar({ modules }: { modules: NavModule[] }) {
  const pathname = (usePathname() || "/").replace(/\/+$/, "") || "/";
  const progress = useProgress();
  const [open, setOpen] = useState(false);

  useEffect(() => {
    setOpen(false);
  }, [pathname]);

  const stats = overallStats(progress, modules);
  const pct = stats.total ? Math.round((stats.done / stats.total) * 100) : 0;

  let activeSlug = "";
  for (const m of modules) {
    if (pathname === `/${m.slug}` || pathname.startsWith(`/${m.slug}/`)) {
      activeSlug = m.slug;
      break;
    }
  }
  const activeRest = activeSlug ? pathname.slice(activeSlug.length + 1).replace(/^\//, "") : "";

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
        <span className="menu-toggle-pct">{pct}%</span>
      </button>

      <aside className={`sidebar${open ? " sidebar-open" : ""}`}>
        <div className="sidebar-head">
          <Link href="/" className="brand">
            <span className="brand-mark" aria-hidden="true">∑</span>
            <span className="brand-text">
              <strong>AI Math Foundations</strong>
              <small>ကိန်းများမှ ဉာဏ်ရည်တုသို့</small>
            </span>
          </Link>
          <div className="overall">
            <div className="overall-row">
              <span>တိုးတက်မှု</span>
              <span>
                {stats.done}/{stats.total} · {pct}%
              </span>
            </div>
            <div className="bar" role="progressbar" aria-valuenow={pct} aria-valuemin={0} aria-valuemax={100}>
              <span style={{ width: `${pct}%` }} />
            </div>
          </div>
        </div>

        <nav className="module-nav" aria-label="Modules">
          {modules.map((m) => {
            const active = m.slug === activeSlug;
            const done = moduleDone(progress, m.slug);
            return (
              <div key={m.slug} className={`nav-module${active ? " is-active" : ""}`}>
                <Link href={`/${m.slug}/`} className="nav-module-link">
                  <span className="nav-num">{m.id}</span>
                  <span className="nav-titles">
                    <span className="nav-short">{m.short}</span>
                    {m.burmese ? <span className="nav-my">{m.burmese}</span> : null}
                  </span>
                  <span className="nav-count">{done.total}/{stats.per}</span>
                </Link>
                {active ? (
                  <div className="nav-tabs">
                    {TAB_ORDER.map((tab) => {
                      const href = tab === "readme" ? `/${m.slug}/` : `/${m.slug}/${tab}/`;
                      const tabActive = tab === "readme" ? activeRest === "" : activeRest === tab;
                      const isDone = tab !== "lab" && Boolean(progress.pages[`${m.slug}/${tab}`]);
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
            );
          })}
        </nav>

        <div className="sidebar-foot">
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
