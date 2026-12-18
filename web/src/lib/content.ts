import courseData from "../../content/course.json";

export type PageId = "readme" | "explanation" | "exercise" | "solution" | "vocabulary" | "quiz";
export type TabId = PageId | "lab";
export type LabType = "python" | "typescript";
export type LabKind = "pyodide" | "readonly" | "mixed";

export interface CodeFile {
  name: string;
  code: string;
}

export interface ModuleContent {
  id: string;
  dir: string;
  slug: string;
  title: string;
  short: string;
  burmese: string;
  pages: Record<PageId, string>;
  lab: string;
  labType: LabType;
  labFile: string;
  labRun: string;
  exerciseCount: number;
  codeFiles: CodeFile[];
  part: string;
  forceReadonly: boolean;
  tldr?: string;
  drills?: { name: string; code: string }[];
  labs?: { name: string; code: string }[];
}

export interface CourseContent {
  id: string;
  title: string;
  my: string;
  tagline: string;
  short: string;
  labKind: LabKind;
  modules: ModuleContent[];
  glossary: string;
  symbols?: string;
  extraLabs?: { id: string; dir: string; items: { name: string; code: string }[] }[];
}

export interface PracticeLevel {
  n: number;
  courseId: string;
  courseShort: string;
  tier: "Beginner" | "Core" | "Advanced" | "Expert";
  tierMy: string;
  review: boolean;
  title: string;
  modules: { slug: string; short: string; burmese: string; id: string; pyodide: boolean }[];
  quiz: { stem: string; choices: string[]; answer: number; why: string; mod: string; modShort: string; courseId: string }[];
  vocab: { term: string; def: string; where: string; mod: string; modShort: string; courseId: string }[];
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

export interface CourseBundle {
  courses: CourseContent[];
  glossary: string;
  levels: PracticeLevel[];
}

export const course = courseData as unknown as CourseBundle;
export const courses = course.courses;
export const levels = course.levels ?? [];

export const PAGE_LABELS: Record<TabId, string> = {
  readme: "အနှစ်ချုပ်",
  explanation: "ရှင်းလင်းချက်",
  exercise: "လေ့ကျင့်ခန်း",
  solution: "အဖြေ",
  vocabulary: "ဝေါဟာရ",
  quiz: "Quiz",
  lab: "Lab",
};

export const TAB_ORDER: TabId[] = ["readme", "explanation", "exercise", "solution", "vocabulary", "quiz", "lab"];

export function getCourse(id: string): CourseContent | undefined {
  return courses.find((c) => c.id === id);
}

export function getModule(courseId: string, slug: string): ModuleContent | undefined {
  const c = getCourse(courseId);
  return c?.modules.find((m) => m.slug === slug || m.id === slug);
}

export function moduleHref(courseId: string, slug: string, tab?: TabId): string {
  return tab && tab !== "readme" ? `/${courseId}/${slug}/${tab}/` : `/${courseId}/${slug}/`;
}

export interface NavModule {
  id: string;
  slug: string;
  short: string;
  burmese: string;
  title: string;
  exerciseCount: number;
  part: string;
}

export interface NavCourse {
  id: string;
  title: string;
  my: string;
  tagline: string;
  short: string;
  labKind: LabKind;
  modules: NavModule[];
}

export const navCourses: NavCourse[] = courses.map((c) => ({
  id: c.id,
  title: c.title,
  my: c.my,
  tagline: c.tagline,
  short: c.short,
  labKind: c.labKind,
  modules: c.modules.map((m) => ({
    id: m.id,
    slug: m.slug,
    short: m.short,
    burmese: m.burmese,
    title: m.title,
    exerciseCount: m.exerciseCount,
    part: m.part,
  })),
}));

export const JS_PART_LABELS: Record<string, string> = {
  part1: "Part 1 — JavaScript",
  part2: "Part 2 — TypeScript",
};

/** လေ့ကျင့်ခန်း deck (/labs/) — lab တစ်ခုစီတွင် လေ့ကျင့်ခန်း ၃ + အဖြေ ၃ + quiz ၃ = စစ်ဆေးချက် ၉ ခု */
export const DECK_CHECKS_PER_LAB = 9;

export function deckChecks(labs: number): number {
  return labs * DECK_CHECKS_PER_LAB;
}

export function exerciseIds(count: number): number[] {
  return Array.from({ length: count }, (_, i) => i + 1);
}