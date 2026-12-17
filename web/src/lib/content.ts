import courseData from "../../content/course.json";

export type PageId = "readme" | "explanation" | "exercise" | "solution" | "vocabulary" | "quiz";
export type TabId = PageId | "lab";

export interface ModuleContent {
  id: string;
  dir: string;
  slug: string;
  title: string;
  short: string;
  burmese: string;
  pages: Record<PageId, string>;
  lab: string;
}

export interface Course {
  title: string;
  about: string;
  outline: string;
  glossary: string;
  modules: ModuleContent[];
}

export const course = courseData as unknown as Course;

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

export function getModule(slug: string): ModuleContent | undefined {
  return course.modules.find((m) => m.slug === slug || m.id === slug);
}

export interface NavModule {
  id: string;
  slug: string;
  short: string;
  burmese: string;
  title: string;
}

export const navModules: NavModule[] = course.modules.map((m) => ({
  id: m.id,
  slug: m.slug,
  short: m.short,
  burmese: m.burmese,
  title: m.title,
}));

export const EXERCISE_IDS = [1, 2, 3, 4];
