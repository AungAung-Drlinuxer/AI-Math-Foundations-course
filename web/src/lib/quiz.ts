// Shared quiz parsing for the module Quiz tab and the practice game mode.
export interface QuizQuestion {
  stem: string;
  choices: string[];
  answer: number;
  why: string;
}

const LETTERS = "ABCD";
const MY_DIGITS = "၀၁၂၃၄၅၆၇၈၉";

export function toArabicDigits(s: string): string {
  return s.replace(/[၀-၉]/g, (d) => String(MY_DIGITS.indexOf(d)));
}

/** Parse a `quiz.md` file into structured questions (markdown kept as-is). */
export function parseQuiz(md: string): QuizQuestion[] {
  const blocks = md
    .split(/(?=\*\*မေးခွန်း [\d၀-၉]+။\*\*)/)
    .filter((b) => b.startsWith("**မေးခွန်း"));
  return blocks.map((b) => {
    const stem = b
      .slice(0, b.indexOf("\n"))
      .replace(/^\*\*မေးခွန်း [\d၀-၉]+။\*\*\s*/, "")
      .trim();
    const choices = [...b.matchAll(/^- ([A-D])\. (.+)$/gm)].map((m) => m[2].trim());
    const ansM = b.match(/\*\*အဖြေ — ([A-D])။\*\*\s*([\s\S]*)$/);
    const answer = ansM ? LETTERS.indexOf(ansM[1]) : -1;
    const why = ansM ? ansM[2].trim() : "";
    return { stem, choices, answer, why };
  });
}

export { LETTERS };
