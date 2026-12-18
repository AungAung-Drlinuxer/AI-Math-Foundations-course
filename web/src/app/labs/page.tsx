import type { Metadata } from "next";
import LabDeck from "@/components/LabDeck";

export const metadata: Metadata = {
  title: "Lab ၂၀ — လေ့ကျင့်ခန်း၊ အဖြေ နှင့် quiz",
  description:
    "AI Math course အတွက် lab ၂၀ — တစ်ခုစီတွင် လေ့ကျင့်ခန်း ၃ ခု၊ အဆင့်လိုက် အဖြေ ၃ ခု နှင့် quiz ၃ မေး; browser ထဲတွင် တစ်ခုချင်း run နိုင်။",
};

export default function LabsPage() {
  return <LabDeck />;
}
