"use client";

import Link from "next/link";
import { usePathname } from "next/navigation";

export default function ModuleTabs({
  base,
  tabs,
}: {
  base: string; // e.g. /math/01_space_and_matrices
  tabs: { id: string; label: string; href: string }[];
}) {
  const pathname = (usePathname() || "/").replace(/\/+$/, "") || "/";
  const rest = pathname === base ? "" : pathname.slice(base.length + 1).replace(/^\//, "");
  return (
    <div className="tabs" role="tablist">
      {tabs.map((t) => {
        const active = (t.id === "readme" && rest === "") || rest === t.id;
        return (
          <Link key={t.id} href={t.href} role="tab" aria-selected={active} className={`tab${active ? " is-active" : ""}`}>
            {t.label}
          </Link>
        );
      })}
    </div>
  );
}