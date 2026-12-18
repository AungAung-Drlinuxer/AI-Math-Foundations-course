import { notFound } from "next/navigation";
import ModuleTabs from "@/components/ModuleTabs";
import TldrBox from "@/components/TldrBox";
import { PAGE_LABELS, TAB_ORDER, courses, getModule, moduleHref } from "@/lib/content";

export const dynamicParams = false;

export function generateStaticParams() {
  return courses.flatMap((c) => c.modules.map((m) => ({ course: c.id, module: m.slug })));
}

export default async function ModuleLayout({
  children,
  params,
}: {
  children: React.ReactNode;
  params: Promise<{ course: string; module: string }>;
}) {
  const { course, module } = await params;
  const mod = getModule(course, module);
  if (!mod) notFound();
  const base = `/${course}/${mod.slug}`;
  const tabs = TAB_ORDER.map((id) => ({
    id,
    label: PAGE_LABELS[id],
    href: moduleHref(course, mod.slug, id),
  }));
  return (
    <div>
      <header className="page-head">
        <div className="page-kicker">Module {mod.id}</div>
        <h1>
          {mod.short}
          {mod.burmese ? <span className="page-my"> — {mod.burmese}</span> : null}
        </h1>
      </header>
      <ModuleTabs base={base} tabs={tabs} />
      {mod.tldr ? <TldrBox md={mod.tldr} courseId={course} slug={mod.slug} /> : null}
      {children}
    </div>
  );
}
