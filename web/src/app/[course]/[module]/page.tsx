import { notFound } from "next/navigation";
import MarkdownView from "@/components/MarkdownView";
import ReadToggle from "@/components/ReadToggle";
import { getModule } from "@/lib/content";

export default async function ModuleReadmePage({
  params,
}: {
  params: Promise<{ course: string; module: string }>;
}) {
  const { course, module } = await params;
  const mod = getModule(course, module);
  if (!mod) notFound();
  return (
    <>
      <MarkdownView md={mod.pages.readme} ctx={{ courseId: course, slug: mod.slug }} />
      <ReadToggle courseId={course} slug={mod.slug} pageId="readme" />
    </>
  );
}
