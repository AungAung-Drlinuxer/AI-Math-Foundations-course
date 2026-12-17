import type { Metadata } from "next";
import { notFound } from "next/navigation";
import CourseDashboard from "@/components/CourseDashboard";
import { courses, getCourse } from "@/lib/content";

export const dynamicParams = false;

export function generateStaticParams() {
  return courses.map((c) => ({ course: c.id }));
}

export async function generateMetadata({
  params,
}: {
  params: Promise<{ course: string }>;
}): Promise<Metadata> {
  const { course } = await params;
  const c = getCourse(course);
  return { title: c ? `${c.title} — ${c.my}` : "Course" };
}

export default async function CoursePage({ params }: { params: Promise<{ course: string }> }) {
  const { course } = await params;
  const c = getCourse(course);
  if (!c) notFound();
  return <CourseDashboard course={c} />;
}