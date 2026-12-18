import type { Metadata } from "next";
import Link from "next/link";
import { courses } from "@/lib/content";

export const metadata: Metadata = { title: "ဤ course များအကြောင်း — AI Engineering Courses" };

export default function AboutPage() {
  return (
    <div>
      <header className="page-head">
        <div className="page-kicker">About</div>
        <h1>ဤ course များအကြောင်း</h1>
      </header>
      <div className="md-wrap">
        <article className="md">
          <p>
            ဤ web app သည် AI Engineer ဖြစ်လိုသူများအတွက် မြန်မာဘာသာဖြင့် ရေးသားထားသော course လေးခုကို
            တစ်နေရာတည်းတွင် ပေါင်းစည်းထားသည်။ သင်ယူမည့် အစီအစဉ် (roadmap) —
          </p>
          <ol>
            <li><strong>Python Bootcamp</strong> — Python အခြေခံ (syntax, data structures, functions, classes, exceptions) မှ data analysis, SQLite, logging, Flask, Streamlit, memory management နှင့် concurrency အထိ</li>
            <li><strong>AI Math Foundations</strong> — AI/ML အတွက် သင်္ချာအခြေခံ (linear algebra, calculus, probability, information theory, optimization, Fourier)</li>
            <li><strong>ML Fundamentals</strong> — classical ML algorithms များကို သုညမှ ရေးသား၍ evaluation နှင့် production discipline အထိ</li>
            <li><strong>JavaScript + TypeScript Foundations</strong> — Part 1 JavaScript, Part 2 TypeScript — MCP development အတွက် အခြေခံ</li>
            <li><strong>MCP Full Course</strong> — Model Context Protocol server/client များ TypeScript ဖြင့် တည်ဆောက်၍ agent များနှင့် ချိတ်ဆက်ခြင်း</li>
          </ol>
          <h2>Course များ</h2>
          <ul>
            {courses.map((c) => (
              <li key={c.id}>
                <Link href={`/${c.id}/`}><strong>{c.title}</strong></Link> — {c.my}
                {c.tagline ? ` (${c.tagline})` : ""} · module {c.modules.length} ခု
              </li>
            ))}
          </ul>
          <h2>Lab များ</h2>
          <p>
            Python Bootcamp, Math နှင့် ML lab များသည် Python standard library သာ သုံးထားပြီး browser ထဲတွင်
            Pyodide (Python in WebAssembly) ဖြင့် တိုက်ရိုက် run နိုင်သည် (Python Bootcamp modules 05၊ 15၊ 16
            lab များသည် subprocess/multiprocessing လိုအပ်သဖြင့် ဖတ်ရှုကူးယူနိုင်ရုံသာ)။ JS Part 1 lab များသည်
            JS သဘောတရားများကို Python ဖြင့် simulate လုပ်ထားသည်။ JS Part 2 (TypeScript) နှင့် MCP lab များကို
            ဖတ်ရှုကူးယူ၍ terminal တွင် run နိုင်သည် (Node v26 native type stripping)။
          </p>
          <h2>ရင်းမြစ်များ</h2>
          <ul>
            <li>AI Math နှင့် ML — <a href="https://github.com/rohitg00/ai-engineering-from-scratch" target="_blank" rel="noopener noreferrer">rohitg00/ai-engineering-from-scratch</a> (MIT) နှင့် <a href="https://aiengineeringfromscratch.com" target="_blank" rel="noopener noreferrer">aiengineeringfromscratch.com</a></li>
            <li>JavaScript — <a href="https://acedevhub.com/learn/javascript" target="_blank" rel="noopener noreferrer">acedevhub.com/learn/javascript</a></li>
            <li>TypeScript — မူရင်း TypeScript course (ကိုယ်ပိုင်)</li>
            <li>MCP — <a href="https://modelcontextprotocol.io" target="_blank" rel="noopener noreferrer">modelcontextprotocol.io</a> spec နှင့် SDK</li>
          </ul>
          <p>
            မြန်မာဘာသာဖြင့် ပြန်လည်ရေးသားထားသော စာသားများသည် မူရင်း သင်္ချာသဘောတရား၊ formula၊ code များကို
            မပျက်စေဘဲ သဘာဝကျကျ နားလည်လွယ်အောင် ရေးသားထားသည်။ Technical term များကို English အတိုင်း ထားရှိသည်။
          </p>
        </article>
      </div>
    </div>
  );
}