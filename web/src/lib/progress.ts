"use client";

import { useSyncExternalStore } from "react";

export interface Progress {
  /** keys: `${slug}/${pageId}` for read pages */
  pages: Record<string, true>;
  /** keys: slug, value: passed exercise numbers among [1,2,3,4] */
  labs: Record<string, number[]>;
}

const STORAGE_KEY = "amf-progress-v1";
const EMPTY: Progress = { pages: {}, labs: {} };

let cache: Progress | null = null;
const listeners = new Set<() => void>();

function read(): Progress {
  if (cache) return cache;
  if (typeof window === "undefined") return EMPTY;
  try {
    const raw = window.localStorage.getItem(STORAGE_KEY);
    const parsed = raw ? (JSON.parse(raw) as Partial<Progress>) : null;
    cache = {
      pages: parsed?.pages && typeof parsed.pages === "object" ? parsed.pages : {},
      labs: parsed?.labs && typeof parsed.labs === "object" ? parsed.labs : {},
    };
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
    if (e.key === STORAGE_KEY) {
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

export function pageKey(slug: string, pageId: string): string {
  return `${slug}/${pageId}`;
}

export function togglePage(slug: string, pageId: string): void {
  const p = read();
  const key = pageKey(slug, pageId);
  const pages = { ...p.pages };
  if (pages[key]) delete pages[key];
  else pages[key] = true;
  write({ ...p, pages });
}

export function markLabs(slug: string, ids: number[]): void {
  const p = read();
  const prev = p.labs[slug] ?? [];
  const merged = Array.from(new Set([...prev, ...ids.filter((n) => n >= 1 && n <= 4)])).sort();
  write({ ...p, labs: { ...p.labs, [slug]: merged } });
}

export function resetProgress(): void {
  write({ pages: {}, labs: {} });
}

export const PAGES_PER_MODULE = ["readme", "explanation", "exercise", "solution", "vocabulary", "quiz"] as const;
export const EXERCISES_PER_MODULE = 4;

export function moduleDone(progress: Progress, slug: string): { pages: number; labs: number; total: number } {
  const pages = PAGES_PER_MODULE.filter((pg) => progress.pages[pageKey(slug, pg)]).length;
  const labs = (progress.labs[slug] ?? []).filter((n) => n >= 1 && n <= EXERCISES_PER_MODULE).length;
  return { pages, labs, total: pages + labs };
}

export function overallStats(progress: Progress, modules: { slug: string }[]) {
  const per = PAGES_PER_MODULE.length + EXERCISES_PER_MODULE;
  const total = modules.length * per;
  let done = 0;
  for (const m of modules) done += moduleDone(progress, m.slug).total;
  return { done, total, per };
}
