"use client";

import Link from "next/link";
import DrillList from "@/components/DrillList";
import { courses, deckChecks, moduleHref } from "@/lib/content";

/** /labs/ — every combined lab (ပိုင်း ၃ ပိုင်း) of the maths course, one Run per lab. */
export default function LabDeck() {
  const math = courses.find((c) => c.id === "math");
  const moduleGroups = (math?.modules ?? [])
    .map((m) => ({ key: m.slug, id: m.id, short: m.short, slug: m.slug, labs: m.labs ?? [] }))
    .filter((g) => g.labs.length > 0);
  const reviewGroups = (math?.extraLabs ?? []).map((g) => ({
    key: g.dir,
    id: g.dir.startsWith("99") ? "99" : g.dir,
    short: g.dir.includes("review") ? "Mixed review — course တစ်ခုလုံး" : g.dir,
    slug: null as string | null,
    labs: g.items,
  }));
  const groups = [...moduleGroups, ...reviewGroups];
  const total = groups.reduce((a, g) => a + g.labs.length, 0);
  const checks = deckChecks(total);

  if (!groups.length) {
    return (
      <div className="practice">
        <h1 className="practice-title">လေ့ကျင့်ခန်း lab များ</h1>
        <p className="practice-lead">Lab များ ပြင်ဆင်နေသည် — မကြာမီ ဤစာမျက်နှာတွင် ပေါ်လာမည်။</p>
      </div>
    );
  }

  return (
    <div className="practice">
      <section className="practice-head">
        <div>
          <div className="hero-kicker">AI Math · Lab {total} ခု</div>
          <h1 className="practice-title">လေ့ကျင့်ခန်း → အဖြေ → quiz — lab {total} ခု</h1>
          <p className="practice-lead">
            Lab တစ်ခုစီတွင် ပိုင်း ၃ ပိုင်း ပါသည် — <b>လေ့ကျင့်ခန်း ၃ ခု</b> (ကိုယ်တိုင် တွက်ရန်)၊{" "}
            <b>အဖြေ ၃ ခု</b> (အဆင့်လိုက် ရှင်းလင်းချက်၊ ကိန်းဂဏန်း အစစ်နှင့်) နှင့် <b>quiz ၃ မေး</b>{" "}
            (module ၏ quiz မှ — ရွေးချယ်မှုနှင့်တကွ၊ အဖြေ အလိုအလျောက် စစ်ဆေးသည်)။ <b>Run</b> နှိပ်လျှင် ထို lab
            တစ်ခုတည်း သင်၏ browser ထဲတွင် run မည် — Python မလိုပါ၊ internet မလိုပါ။
          </p>
        </div>
        <div className="practice-stats">
          <div>
            <strong>{total}</strong>
            <span>Lab</span>
          </div>
          <div>
            <strong>{checks}</strong>
            <span>စစ်ဆေးချက်</span>
          </div>
        </div>
      </section>

      <nav className="demo-nav" aria-label="Lab စာရင်း">
        {groups.map((g) => (
          <a key={g.key} href={`#${g.key}`} className="demo-nav-link">
            {g.id} · {g.short} ({g.labs.length})
          </a>
        ))}
      </nav>

      {groups.map((g) => (
        <section key={g.key} id={g.key} className="lab-deck-group">
          <div className="lab-deck-head">
            <h2>
              {g.id} — {g.short}
            </h2>
            {g.slug ? (
              <Link className="btn btn-small" href={moduleHref("math", g.slug, "lab")}>
                module lab page →
              </Link>
            ) : null}
          </div>
          <DrillList
            drills={g.labs}
            moduleTitle={g.short}
            title={`lab ${g.labs.length} ခု`}
            hint="ပိုင်း ၃ ပိုင်း (လေ့ကျင့်ခန်း · အဖြေ · quiz) — တစ်ခုချင်း Run နိုင်သည်။"
          />
        </section>
      ))}
    </div>
  );
}
