"use client";

import Link from "next/link";
import type { NavModule } from "@/lib/content";
import { moduleDone, overallStats, useProgress } from "@/lib/progress";

export default function HomeDashboard({ modules }: { modules: NavModule[] }) {
  const progress = useProgress();
  const stats = overallStats(progress, modules);
  const pct = stats.total ? Math.round((stats.done / stats.total) * 100) : 0;

  return (
    <div>
      <section className="hero">
        <div className="hero-kicker">လိုက်မမီဖြစ်နေတဲ့ ML သင်တန်းအတွက် အထောက်အကူ</div>
        <h1>
          သင်္ချာကို <span>သုည</span>မှ ပြန်စမည်။<br />
          ဒါပေမယ့် ဇာတ်လမ်းနဲ့အတူ။
        </h1>
        <p className="hero-lead">
          Module ၉ ခု၊ exercise ၃၆ ခု၊ lab ၉ ခု၊ vocabulary ၉ ခု၊ quiz ၄၇ မေး။ module တိုင်းသည် လူတစ်ဦး သို့မဟုတ် မေးခွန်းတစ်ခုမှ စပြီး
          vector၊ gradient၊ entropy၊ eigenvalue နှင့် Fourier transform အထိ ဆက်တိုက်တည်ဆောက်ထားသည်။
          lab များကို ဒီစာမျက်နှာပေါ်တွင်ပင် ရိုက်ထည့်၍ run နိုင်သည် (Python 3.14 in WebAssembly)။
        </p>
        <div className="hero-stats">
          <div><strong>9</strong><span>Module</span></div>
          <div><strong>36</strong><span>Exercise</span></div>
          <div><strong>9</strong><span>Lab</span></div>
          <div><strong>18</strong><span>Mermaid figure</span></div>
          <div><strong>11</strong><span>SVG plate</span></div>
          <div><strong>47</strong><span>Quiz မေးခွန်း</span></div>
        </div>
      </section>

      <section className="dash-progress" aria-label="တိုးတက်မှု">
        <div className="dash-progress-head">
          <span className="dash-label">သင်၏ တိုးတက်မှု</span>
          <strong>{pct}%</strong>
        </div>
        <div className="bar bar-lg" role="progressbar" aria-valuenow={pct} aria-valuemin={0} aria-valuemax={100}>
          <span style={{ width: `${pct}%` }} />
        </div>
        <div className="dash-progress-foot">
          <span>စာမျက်နှာ {stats.done}/{stats.total} ပိုင်း ပြီးသည် — ဖတ်ပြီးကြောင်း မှတ်ခြင်းနှင့် lab အောင်မြင်ခြင်း</span>
        </div>
      </section>

      <section className="module-grid" aria-label="Modules">
        {modules.map((m) => {
          const done = moduleDone(progress, m.slug);
          const mpct = Math.round((done.total / stats.per) * 100);
          return (
            <Link key={m.slug} href={`/${m.slug}/`} className="module-card">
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
                <span>စာမျက်နှာ {done.pages}/{stats.per - 4}</span>
                <span>Lab {done.labs}/4</span>
              </div>
            </Link>
          );
        })}
      </section>
    </div>
  );
}
