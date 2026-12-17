import type { Metadata } from "next";
import "./globals.css";
import Sidebar from "@/components/Sidebar";
import { navModules } from "@/lib/content";

export const metadata: Metadata = {
  title: "AI Math Foundations — ကိန်းဂဏန်းများမှ ဉာဏ်ရည်သို့",
  description:
    "Machine learning သင်တန်းအတွက် သင်္ချာအခြေခံ course — ဇာတ်လမ်းနှင့် သမိုင်းနောက်ခံ၊ ပုံများ၊ browser ထဲတွင် run နိုင်သော Python lab များ။",
};

export default function RootLayout({ children }: { children: React.ReactNode }) {
  return (
    <html lang="my">
      <body>
        <div className="shell">
          <Sidebar modules={navModules} />
          <div className="main-col">
            <main className="content">{children}</main>
            <footer className="site-foot">
              <span>AI Math Foundations — source: rohitg00/ai-engineering-from-scratch (MIT) ကို အခြေခံထားသည်</span>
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
