import type { Metadata } from "next";
import MarkdownView from "@/components/MarkdownView";
import { course } from "@/lib/content";

export const metadata: Metadata = { title: "ဤ course အကြောင်း — AI Math Foundations" };

export default function AboutPage() {
  return (
    <div>
      <header className="page-head">
        <div className="page-kicker">About</div>
        <h1>ဤ course အကြောင်း</h1>
      </header>
      <MarkdownView md={course.about} />
    </div>
  );
}
