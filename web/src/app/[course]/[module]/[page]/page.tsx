import { notFound } from "next/navigation";
import MarkdownView from "@/components/MarkdownView";
import QuizWidget from "@/components/QuizWidget";
import ReadToggle from "@/components/ReadToggle";
import { getModule, courses, type PageId } from "@/lib/content";

const PAGES: PageId[] = ["explanation", "exercise", "solution", "vocabulary", "quiz"];

export function generateStaticParams() {
  return courses.flatMap((c) =>
    c.modules.flatMap((m) => PAGES.map((page) => ({ course: c.id, module: m.slug, page }))),
  );
}

export default async function ModulePage({
  params,
}: {
  params: Promise<{ course: string; module: string; page: string }>;
}) {
  const { course, module, page } = await params;
  const mod = getModule(course, module);
  if (!mod || !(PAGES as string[]).includes(page)) notFound();
  const pageId = page as PageId;
  return (
    <>
      {pageId === "quiz" ? (
        <QuizWidget md={mod.pages.quiz} />
      ) : (
        <MarkdownView md={mod.pages[pageId]} ctx={{ courseId: course, slug: mod.slug }} />
      )}
      <ReadToggle courseId={course} slug={mod.slug} pageId={pageId} />
    </>
  );
}
