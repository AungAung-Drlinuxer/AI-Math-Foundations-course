"use client";

import { useCallback, useEffect, useState } from "react";

export interface LevelQuiz {
  stem: string;
  choices: string[];
  answer: number;
  why: string;
  mod: string;
  modShort: string;
  courseId: string;
}

export interface LevelVocab {
  term: string;
  def: string;
  where: string;
  mod: string;
  modShort: string;
  courseId: string;
}

export interface LevelModule {
  slug: string;
  short: string;
  burmese: string;
  id: string;
  pyodide: boolean;
}

export interface Level {
  n: number;
  courseId: string;
  courseShort: string;
  tier: "Beginner" | "Core" | "Advanced" | "Expert";
  tierMy: string;
  review: boolean;
  title: string;
  modules: LevelModule[];
  quiz: LevelQuiz[];
  vocab: LevelVocab[];
  hint: string;
  lab: {
    courseId: string;
    slug: string;
    title: string;
    pyodide: boolean;
    code: string;
    exerciseCount: number;
    labFile: string;
  };
  quizTotal: number;
  vocabTotal: number;
}

export interface LevelResult {
  stars: number;
  best: number;
  attempts: number;
  done: boolean;
}

export interface PracticeState {
  levels: Record<string, LevelResult>;
  xp: number;
  streak: number;
  lastDay: string;
  badges: string[];
}

export const PRACTICE_KEY = "allcourses-practice-v1";

const EMPTY: PracticeState = { levels: {}, xp: 0, streak: 0, lastDay: "", badges: [] };

function today(): string {
  const d = new Date();
  return `${d.getFullYear()}-${String(d.getMonth() + 1).padStart(2, "0")}-${String(d.getDate()).padStart(2, "0")}`;
}

export function readPractice(): PracticeState {
  if (typeof window === "undefined") return EMPTY;
  try {
    const raw = window.localStorage.getItem(PRACTICE_KEY);
    if (!raw) return EMPTY;
    const parsed = JSON.parse(raw) as Partial<PracticeState>;
    return {
      levels: parsed.levels ?? {},
      xp: parsed.xp ?? 0,
      streak: parsed.streak ?? 0,
      lastDay: parsed.lastDay ?? "",
      badges: parsed.badges ?? [],
    };
  } catch {
    return EMPTY;
  }
}

function writePractice(next: PracticeState) {
  if (typeof window === "undefined") return;
  window.localStorage.setItem(PRACTICE_KEY, JSON.stringify(next));
  window.dispatchEvent(new Event("allcourses-practice"));
}

/** Live practice state shared by the game and the home dashboard. */
export function usePractice(): PracticeState {
  const [state, setState] = useState<PracticeState>(EMPTY);
  useEffect(() => {
    const sync = () => setState(readPractice());
    sync();
    window.addEventListener("allcourses-practice", sync);
    window.addEventListener("storage", sync);
    return () => {
      window.removeEventListener("allcourses-practice", sync);
      window.removeEventListener("storage", sync);
    };
  }, []);
  return state;
}

export function recordLevel(
  n: number,
  scorePct: number,
  options: { hints: number; courseId: string; levelsInCourse: number; firstTry: boolean },
): { stars: number; xpGained: number; state: PracticeState; badge: string | null } {
  const state = readPractice();
  const stars = scorePct >= 90 ? 3 : scorePct >= 70 ? 2 : scorePct >= 50 ? 1 : 0;
  const prev = state.levels[String(n)];
  let xpGained = 0;
  if (stars > 0) {
    xpGained = 80 + stars * 40 + (options.hints === 0 ? 40 : options.hints === 1 ? 20 : 0) + (options.firstTry ? 20 : 0);
    if (prev && prev.best >= scorePct) xpGained = Math.round(xpGained / 3); // replay reward
  }
  const day = today();
  let streak = state.streak;
  if (state.lastDay !== day) {
    const y = new Date();
    y.setDate(y.getDate() - 1);
    const yesterday = `${y.getFullYear()}-${String(y.getMonth() + 1).padStart(2, "0")}-${String(y.getDate()).padStart(2, "0")}`;
    streak = state.lastDay === yesterday ? state.streak + 1 : 1;
  }
  const levels = { ...state.levels };
  if (stars > 0 || !prev) {
    levels[String(n)] = {
      stars: Math.max(stars, prev?.stars ?? 0),
      best: Math.max(scorePct, prev?.best ?? 0),
      attempts: (prev?.attempts ?? 0) + 1,
      done: (prev?.done ?? false) || stars > 0,
    };
  }
  const badges = [...state.badges];
  let badge: string | null = null;
  if (options.levelsInCourse > 0) {
    const doneInCourse = Object.keys(levels).filter((k) => {
      const lv = Number(k);
      return lv >= courseFirstLevel(options.courseId) && lv < courseFirstLevel(options.courseId) + options.levelsInCourse
        && levels[k].stars > 0;
    }).length;
    if (doneInCourse >= options.levelsInCourse) {
      badge = `${options.courseId}:complete`;
      if (!badges.includes(badge)) badges.push(badge);
    }
  }
  const next: PracticeState = {
    levels,
    xp: state.xp + xpGained,
    streak,
    lastDay: day,
    badges,
  };
  writePractice(next);
  return { stars, xpGained, state: next, badge };
}

export function resetPractice() {
  writePractice(EMPTY);
}

// Course → level-number ranges (10 levels per course, in roadmap order).
const COURSE_ORDER = ["python", "math", "ml", "js", "mcp"];
export function courseFirstLevel(courseId: string): number {
  return COURSE_ORDER.indexOf(courseId) * 10 + 1;
}

export const RANKS: { min: number; label: string }[] = [
  { min: 0, label: "အစပြု သင်ယူသူ" },
  { min: 600, label: "အခြေခံ ကျောင်းသား" },
  { min: 1600, label: "Core ရရှိသူ" },
  { min: 3000, label: "Advanced လေ့လာသူ" },
  { min: 4800, label: "Expert လမ်းစ" },
  { min: 6800, label: "အင်ဂျင်နီယာ" },
  { min: 9000, label: "ပါရဂူ" },
];

export function rankFor(xp: number) {
  let current = RANKS[0];
  for (const r of RANKS) if (xp >= r.min) current = r;
  const idx = RANKS.indexOf(current);
  const next = RANKS[idx + 1];
  const span = next ? next.min - current.min : 1;
  const into = next ? xp - current.min : 1;
  return { label: current.label, next: next?.label ?? "အမြင့်ဆုံး", pct: next ? Math.min(100, Math.round((into / span) * 100)) : 100 };
}

export function useCourseLevels(): (courseId: string) => number {
  return useCallback((courseId: string) => (COURSE_ORDER.includes(courseId) ? 10 : 0), []);
}
