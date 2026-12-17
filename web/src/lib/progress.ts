"use client";

import { useSyncExternalStore } from "react";

export interface Progress {
  /** keys: `${courseId}/${slug}/${pageId}` for read pages */
  pages: Record<string, true>;
  /** keys: `${courseId}/${slug}`, value: passed exercise numbers */
  labs: Record<string, number[]>;
}

// Legacy single-course key (AI Math only, bare slug keys) — migrated on first read.
const LEGACY_KEY = "amf-progress-v1";
const STORAGE_KEY = "allcourses-progress-v2";
const EMPTY: Progress = { pages: {}, labs: {} };

let cache: Progress | null = null;
const listeners = new Set<() => void>();

function migrateLegacy(): Progress | null {
  try {
    const raw = window.localStorage.getItem(LEGACY_KEY);
    if (!raw) return null;
    const parsed = JSON.parse(raw) as Partial<Progress>;
    const pages: Record<string, true> = {};
    const labs: Record<string, number[]> = {};
    for (const [k, v] of Object.entries(parsed?.pages ?? {})) {
      pages[`math/${k}`] = v as true;
    }
    for (const [k, v] of Object.entries(parsed?.labs ?? {})) {
      labs[`math/${k}`] = v as number[];
    }
    if (Object.keys(pages).length === 0 && Object.keys(labs).length === 0) return null;
    return { pages, labs };
  } catch {
    return null;
  }
}

function read(): Progress {
  if (cache) return cache;
  if (typeof window === "undefined") return EMPTY;
  try {
    const raw = window.localStorage.getItem(STORAGE_KEY);
    const parsed = raw ? (JSON.parse(raw) as Partial<Progress>) : null;
    if (parsed) {
      cache = {
        pages: parsed.pages && typeof parsed.pages === "object" ? parsed.pages : {},
        labs: parsed.labs && typeof parsed.labs === "object" ? parsed.labs : {},
      };
    } else {
      const migrated = migrateLegacy();
      cache = migrated ?? { pages: {}, labs: {} };
      if (migrated) {
        try {
          window.localStorage.setItem(STORAGE_KEY, JSON.stringify(migrated));
        } catch {
          /* best effort */
        }
      }
    }
  } catch {
    cache = { pages: {}, labs: {} };
  }
  return cache;
}

function write(next: Progress): void {
  cache = next;
  try {
    window.localStorage.setItem(STORAGE_KEY, JSON.stringify(next));
  } catch {
    /* storage may be unavailable (private mode) — progress stays in memory */
  }
  listeners.forEach((l) => l());
}

function subscribe(listener: () => void): () => void {
  listeners.add(listener);
  const onStorage = (e: StorageEvent) => {
    if (e.key === STORAGE_KEY || e.key === LEGACY_KEY) {
      cache = null;
      listener();
    }
  };
  window.addEventListener("storage", onStorage);
  return () => {
    listeners.delete(listener);
    window.removeEventListener("storage", onStorage);
  };
}

export function useProgress(): Progress {
  return useSyncExternalStore(subscribe, read, () => EMPTY);
}

export function pageKey(courseId: string, slug: string, pageId: string): string {
  return `${courseId}/${slug}/${pageId}`;
}

export function labKey(courseId: string, slug: string): string {
  return `${courseId}/${slug}`;
}

export function togglePage(courseId: string, slug: string, pageId: string): void {
  const p = read();
  const key = pageKey(courseId, slug, pageId);
  const pages = { ...p.pages };
  if (pages[key]) delete pages[key];
  else pages[key] = true;
  write({ ...p, pages });
}

export function markLabs(courseId: string, slug: string, ids: number[], max: number): void {
  const p = read();
  const key = labKey(courseId, slug);
  const prev = p.labs[key] ?? [];
  const merged = Array.from(new Set([...prev, ...ids.filter((n) => n >= 1 && n <= max)])).sort();
  write({ ...p, labs: { ...p.labs, [key]: merged } });
}

export function resetProgress(): void {
  write({ pages: {}, labs: {} });
}

export const PAGES_PER_MODULE = ["readme", "explanation", "exercise", "solution", "vocabulary", "quiz"] as const;

export function moduleDone(
  progress: Progress,
  courseId: string,
  slug: string,
  exerciseCount: number,
): { pages: number; labs: number; total: number } {
  const pages = PAGES_PER_MODULE.filter((pg) => progress.pages[pageKey(courseId, slug, pg)]).length;
  const labs = (progress.labs[labKey(courseId, slug)] ?? []).filter((n) => n >= 1 && n <= exerciseCount).length;
  return { pages, labs, total: pages + labs };
}

export function overallStats(
  progress: Progress,
  courseId: string,
  modules: { slug: string; exerciseCount: number }[],
) {
  const total = modules.reduce((a, m) => a + PAGES_PER_MODULE.length + m.exerciseCount, 0);
  let done = 0;
  for (const m of modules) done += moduleDone(progress, courseId, m.slug, m.exerciseCount).total;
  return { done, total };
}