import { notFound } from "next/navigation";
import ModuleTabs from "@/components/ModuleTabs";
import { PAGE_LABELS, TAB_ORDER, getModule } from "@/lib/content";

export default async function ModuleLayout({
  children,
  params,
}: {
  children: React.ReactNode;
  params: Promise<{ module: string }>;
}) {
  const { module } = await params;
  const mod = getModule(module);
  if (!mod) notFound();
  const tabs = TAB_ORDER.map((id) => ({
    id,
    label: PAGE_LABELS[id],
    href: id === "readme" ? `/${mod.slug}/` : `/${mod.slug}/${id}/`,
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
      <ModuleTabs slug={mod.slug} tabs={tabs} />
      {children}
    </div>
  );
}
