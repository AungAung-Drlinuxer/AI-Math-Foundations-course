import type { Metadata } from "next";
import "katex/dist/katex.min.css";
import "./globals.css";
import Sidebar from "@/components/Sidebar";
import { navCourses } from "@/lib/content";

export const metadata: Metadata = {
  title: "AI Engineering Courses — Python, Math, ML, JS/TS, MCP",
  description:
    "AI Engineer ဖြစ်လိုသူများအတွက် မြန်မာဘာသာ သင်တန်းငါးခု — Python Bootcamp, AI Math Foundations, ML Fundamentals, JavaScript + TypeScript, MCP Full Course။ ဇာတ်လမ်းနှင့် သမိုင်းနောက်ခံ၊ ပုံများ၊ browser ထဲတွင် run နိုင်သော Python lab များ။",
};

export default function RootLayout({ children }: { children: React.ReactNode }) {
  return (
    <html lang="my">
      <body>
        <div className="shell">
          <Sidebar courses={navCourses} />
          <div className="main-col">
            <main className="content">{children}</main>
            <footer className="site-foot">
              <span>AI Engineering Courses — sources: rohitg00/ai-engineering-from-scratch (MIT), acedevhub.com, aiengineeringfromscratch.com</span>
              <span className="foot-sep">·</span>
              <a
                href="https://github.com/AungAung-Drlinuxer/AI-Math-Foundations-course"
                target="_blank"
                rel="noopener noreferrer"
              >
                GitHub repo
              </a>
            </footer>
          </div>
        </div>
      </body>
    </html>
  );
}