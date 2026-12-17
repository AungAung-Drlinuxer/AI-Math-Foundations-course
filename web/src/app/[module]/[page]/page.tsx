import { notFound } from "next/navigation";
import MarkdownView from "@/components/MarkdownView";
import QuizWidget from "@/components/QuizWidget";
import ReadToggle from "@/components/ReadToggle";
import { course, getModule, type PageId } from "@/lib/content";

const PAGES: PageId[] = ["explanation", "exercise", "solution", "vocabulary", "quiz"];

export const dynamicParams = false;

export function generateStaticParams() {
  return course.modules.flatMap((m) => PAGES.map((page) => ({ module: m.slug, page })));
}

export default async function ModulePage({
  params,
}: {
  params: Promise<{ module: string; page: string }>;
}) {
  const { module, page } = await params;
  const mod = getModule(module);
  if (!mod || !(PAGES as string[]).includes(page)) notFound();
  const pageId = page as PageId;
  return (
    <>
      {pageId === "quiz" ? (
        <QuizWidget md={mod.pages.quiz} slug={mod.slug} />
      ) : (
        <MarkdownView md={mod.pages[pageId]} />
      )}
      <ReadToggle slug={mod.slug} pageId={pageId} />
    </>
  );
}
