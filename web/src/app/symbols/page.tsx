import type { Metadata } from "next";
import SymbolReader from "@/components/SymbolReader";
import { getCourse } from "@/lib/content";

export const metadata: Metadata = {
  title: "သင်္ကေတ ဖတ်နည်း — Math symbols အသံထွက်",
  description:
    "သင်္ချာ သင်္ကေတတိုင်းကို English လို ဘယ်လိုဖတ်မည်၊ မြန်မာ အသံထွက် နှင့် ဥပမာ — အသံ နားထောင်နိုင်၊ drill ဖြင့် လေ့ကျင့်နိုင်။",
};

export default function SymbolsPage() {
  const math = getCourse("math");
  const md = math?.symbols ?? "";
  if (!md) {
    return (
      <div className="practice">
        <h1 className="practice-title">သင်္ကေတ ဖတ်နည်း</h1>
        <p className="practice-lead">
          SYMBOLS.md မရှိသေးပါ — ပြင်ဆင်နေသည်။ Math course ၏ module တစ်ခုချင်း TLDR တွင် သင်္ကေတ ဖတ်ပုံ ထည့်ထားသည်။
        </p>
      </div>
    );
  }
  return <SymbolReader md={md} />;
}
