import type { Metadata } from "next";
import PracticeGame from "@/components/PracticeGame";
import { levels } from "@/lib/content";

export const metadata: Metadata = {
  title: "လေ့ကျင့်ခန်း အထပ် ၅၀ — Interactive · Game Mode",
  description:
    "Course ငါးခုလုံးကို အထပ် ၅၀ ဖြင့် လေ့ကျင့်ပါ — ဝေါဟာရ ကတ်၊ multiple choice၊ hint၊ lab၊ XP နှင့် badge အားလုံး browser ထဲတွင်။",
};

export default function PracticePage() {
  return <PracticeGame levels={levels} />;
}
