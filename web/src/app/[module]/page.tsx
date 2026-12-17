import { notFound } from "next/navigation";
import MarkdownView from "@/components/MarkdownView";
import ReadToggle from "@/components/ReadToggle";
import { course, getModule } from "@/lib/content";

export const dynamicParams = false;

export function generateStaticParams() {
  return course.modules.map((m) => ({ module: m.slug }));
}

export default async function ModuleReadmePage({ params }: { params: Promise<{ module: string }> }) {
  const { module } = await params;
  const mod = getModule(module);
  if (!mod) notFound();
  return (
    <>
      <MarkdownView md={mod.pages.readme} />
      <ReadToggle slug={mod.slug} pageId="readme" />
    </>
  );
}
