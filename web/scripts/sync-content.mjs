#!/usr/bin/env node
// Multi-course content sync.
// Reads courses/{math,js,mcp,ml}/modules/<NN_*>/{README,explanation,exercise,solution,vocabulary,quiz}.md,
// lab.py / lab.ts, code/ files, plus each course's images and GLOSSARY.md (optional),
// and emits content/course.json + public/images/<course>/.
// Missing module files become placeholders so the build succeeds while modules are being written.
import fs from "node:fs";
import path from "node:path";
import { fileURLToPath } from "node:url";

const here = path.dirname(fileURLToPath(import.meta.url));
const webRoot = path.resolve(here, "..");
const repoRoot = path.resolve(webRoot, "..");
const coursesRoot = path.join(repoRoot, "courses");

// Course registry — order here is the roadmap order.
const COURSES = [
  {
    id: "python", dir: "python", short: "Python Bootcamp", labKind: "pyodide", codeNote: "",
    // These labs spawn subprocesses / need multiprocessing, which the in-browser
    // runtime does not provide — serve them as read-only listings instead.
    readonlyLabs: ["05_modules_packages", "15_memory_management", "16_concurrency"],
  },
  { id: "math", dir: "math", short: "AI Math Foundations", labKind: "pyodide", codeNote: "" },
  { id: "ml", dir: "ml", short: "ML Fundamentals", labKind: "pyodide", codeNote: "" },
  { id: "js", dir: "js", short: "JavaScript + TypeScript", labKind: "mixed", codeNote: "js" },
  { id: "mcp", dir: "mcp", short: "MCP Full Course", labKind: "readonly", codeNote: "mcp" },
];

// JS Part 1 modules run JS concepts through Python labs; Part 2 is native TypeScript.
const JS_PART1 = new Set([
  "00_getting_started", "01_runtime_and_syntax", "02_control_flow_and_functions",
  "03_data_and_objects", "04_async_javascript", "05_modern_patterns",
]);
const PART_LABELS = [
  { id: "part1", label: "Part 1 — JavaScript", until: 5 },
  { id: "part2", label: "Part 2 — TypeScript", until: 20 },
];

const PAGE_FILES = {
  readme: "README.md",
  explanation: "explanation.md",
  exercise: "exercise.md",
  solution: "solution.md",
  vocabulary: "vocabulary.md",
  quiz: "quiz.md",
};

const PLACEHOLDER_PAGE =
  "_ဤအပိုင်းကို ရေးသားဆဲ ဖြစ်သည်။ module စာသားများ ပြည့်စုံလာသောအခါ ဤနေရာတွင် အလိုအလျောက် ပေါ်လာမည်။_\n";
const PLACEHOLDER_LAB =
  "# lab ကို ရေးသားဆဲ ဖြစ်သည်။ ပြည့်စုံလာသောအခါ ဤနေရာတွင် အလိုအလျောက် ပေါ်လာမည်။\n";

// ---------------------------------------------------------------------------
// Practice game — 50 levels (10 per course), Beginner → Expert.
// Every level is assembled from content that already exists in the course
// (quiz.md answers, vocabulary.md terms, README summary, lab) so the game needs
// no extra authoring and runs fully in the browser.
// ---------------------------------------------------------------------------
const LEVELS_PER_COURSE = 10;
const TIERS = ["Beginner", "Beginner", "Beginner", "Core", "Core", "Core", "Advanced", "Advanced", "Advanced", "Expert"];
const TIER_MY = { Beginner: "အခြေခံ", Core: "အဓိက", Advanced: "အဆင့်မြင့်", Expert: "ကျွမ်းကျင်" };

/** Strip markdown noise so a README excerpt can serve as a level hint. */
function plainText(md, limit) {
  const clean = md
    .replace(/```[\s\S]*?```/g, " ")
    .replace(/^#{1,6}\s+/gm, "")
    .replace(/^\s*[-*]\s+/gm, "")
    .replace(/^\s*>\s?/gm, "")
    .replace(/!\[[^\]]*\]\([^)]*\)/g, "")
    .replace(/\[([^\]]*)\]\([^)]*\)/g, "$1")
    .replace(/[*_`|]/g, "")
    .replace(/\s+/g, " ")
    .trim();
  return clean.slice(0, limit);
}

function buildLevels(courseEntry, cfg) {
  const mods = courseEntry.modules.filter((m) => m.dir !== "00_placeholder");
  if (mods.length === 0) return [];
  const levels = [];
  for (let i = 0; i < LEVELS_PER_COURSE; i += 1) {
    const from = Math.floor((i * mods.length) / LEVELS_PER_COURSE);
    const to = Math.floor(((i + 1) * mods.length) / LEVELS_PER_COURSE);
    let bucket = mods.slice(from, Math.max(to, from + 1));
    const isReview = bucket.length === 0 || (to === from && i > 0);
    if (isReview) bucket = mods; // review levels mix the whole course
    const tier = TIERS[i];
    const [first] = bucket;

    const quiz = [];
    // Review levels reuse the course's later (harder) modules for content while
    // still listing every module of the course.
    const contentMods = isReview ? mods.slice(-3) : bucket;
    for (const m of contentMods) {
      for (const q of parseQuizMd(m.pages.quiz)) {
        quiz.push({ ...q, mod: m.dir, modShort: m.short, courseId: cfg.id });
      }
    }
    const vocab = [];
    for (const m of contentMods) {
      for (const v of parseVocabMd(m.pages.vocabulary)) {
        vocab.push({ ...v, mod: m.dir, modShort: m.short, courseId: cfg.id });
      }
    }

    levels.push({
      n: 0, // numbered across all courses after assembly
      courseId: cfg.id,
      courseShort: cfg.short,
      tier,
      tierMy: TIER_MY[tier],
      review: isReview,
      title: `${first.short}${isReview ? " — ပြန်လည်စစ်ဆေးမှု" : bucket.length > 1 ? ` + ${bucket.length - 1} module` : ""}`,
      modules: bucket.map((m) => ({
        slug: m.dir, short: m.short, burmese: m.burmese, id: m.id,
        pyodide: cfg.labKind === "pyodide" || (cfg.id === "js" && m.labRun.startsWith("python3"))
          ? !m.forceReadonly : false,
      })),
      quiz: quiz.slice(0, 8),
      vocab: vocab.slice(0, 6),
      hint: plainText(first.pages.readme, 300),
      lab: {
        courseId: cfg.id, slug: first.dir, title: first.short,
        pyodide: (cfg.labKind === "pyodide" || (cfg.id === "js" && first.labRun.startsWith("python3"))) && !first.forceReadonly,
        code: first.lab, exerciseCount: first.exerciseCount, labFile: first.labFile,
      },
      quizTotal: quiz.length,
      vocabTotal: vocab.length,
    });
  }
  return levels;
}

/** Local copy of the quiz parser (the web app has its own in src/lib/quiz.ts). */
function parseQuizMd(md) {
  const blocks = md
    .split(/(?=\*\*မေးခွန်း [\d၀-၉]+။\*\*)/)
    .filter((b) => b.startsWith("**မေးခွန်း"));
  return blocks
    .map((b) => {
      const stem = b
        .slice(0, b.indexOf("\n"))
        .replace(/^\*\*မေးခွန်း [\d၀-၉]+။\*\*\s*/, "")
        .trim();
      const choices = [...b.matchAll(/^- ([A-D])\. (.+)$/gm)].map((m) => m[2].trim());
      const ansM = b.match(/\*\*အဖြေ — ([A-D])။\*\*\s*([\s\S]*)$/);
      const answer = ansM ? "ABCD".indexOf(ansM[1]) : -1;
      const why = ansM ? ansM[2].trim() : "";
      if (stem && choices.length === 4 && answer >= 0) return { stem, choices, answer, why };
      return null;
    })
    .filter(Boolean);
}

const VOCAB_ROW = /^\|\s*\*\*(.+?)\*\*\s*\|\s*(.+?)\s*\|\s*(.+?)\s*\|\s*$/gm;
function parseVocabMd(md) {
  return [...md.matchAll(VOCAB_ROW)].map((m) => ({
    term: m[1].trim(), def: m[2].trim(), where: m[3].trim(),
  }));
}

function ensureDir(dir) { fs.mkdirSync(dir, { recursive: true }); }
function copyDir(src, dst) {
  ensureDir(dst);
  for (const ent of fs.readdirSync(src, { withFileTypes: true })) {
    const s = path.join(src, ent.name);
    const d = path.join(dst, ent.name);
    if (ent.isDirectory()) copyDir(s, d);
    else fs.copyFileSync(s, d);
  }
}
function readIf(p, fallback = "") { return fs.existsSync(p) ? fs.readFileSync(p, "utf8") : fallback; }

function listCodeFiles(codeDir) {
  const out = [];
  function walk(rel) {
    const full = path.join(codeDir, rel);
    if (!fs.existsSync(full)) return;
    for (const ent of fs.readdirSync(full, { withFileTypes: true }).sort((a, b) => a.name.localeCompare(b.name))) {
      const r = rel ? `${rel}/${ent.name}` : ent.name;
      if (ent.isDirectory()) { walk(r); continue; }
      if (/\.(js|ts|json|md|html|css|mjs|cjs|yaml|yml|sh|env|txt)$/.test(ent.name)) {
        out.push({ name: r, code: fs.readFileSync(path.join(full, ent.name), "utf8") });
      }
    }
  }
  walk("");
  return out;
}

function readCourseTitle(courseDir, fallback) {
  const p = path.join(courseDir, "COURSE_TITLE.md");
  if (!fs.existsSync(p)) return { title: fallback, my: "", tagline: "" };
  const t = fs.readFileSync(p, "utf8");
  const en = t.match(/\*\*Course title \(English\)\*\*\s*—\s*(.+)/);
  const my = t.match(/\*\*မြန်မာ ခေါင်းစဉ်\*\*\s*—\s*(.+)/);
  const tag = t.match(/\*\*Tagline\*\*\s*—\s*(.+)/);
  return {
    title: en ? en[1].trim() : fallback,
    my: my ? my[1].trim() : "",
    tagline: tag ? tag[1].trim() : "",
  };
}

const courses = [];
const imagesDstRoot = path.join(webRoot, "public", "images");
ensureDir(imagesDstRoot);

for (const cfg of COURSES) {
  const courseDir = path.join(coursesRoot, cfg.dir);
  const modulesDir = path.join(courseDir, "modules");
  const ct = readCourseTitle(courseDir, cfg.short);

  const dirs = fs.existsSync(modulesDir)
    ? fs.readdirSync(modulesDir, { withFileTypes: true })
        .filter((d) => d.isDirectory() && /^\d{2}_/.test(d.name))
        .map((d) => d.name)
        .sort()
    : [];

  const modules = dirs.map((dir) => {
    const full = path.join(modulesDir, dir);
    const id = dir.slice(0, 2);
    const readme = readIf(
      path.join(full, "README.md"),
      `# Module ${id} — ${dir}\n\n${PLACEHOLDER_PAGE}`,
    );
    const m = readme.match(/^#\s+Module\s+(\d+)\s+—\s+(.+)$/m);
    const title = m ? m[2].trim() : dir;
    let short = title;
    let burmese = "";
    if (title.includes(" (")) {
      short = title.slice(0, title.indexOf(" ("));
      burmese = title.slice(title.indexOf(" (") + 2, title.lastIndexOf(")"));
    } else if (title.includes(": ")) {
      short = title.slice(0, title.indexOf(": "));
      burmese = title.slice(title.indexOf(": ") + 2);
    } else if (title.includes(" — ")) {
      short = title.slice(0, title.indexOf(" — "));
      burmese = title.slice(title.indexOf(" — ") + 3);
    }
    const pages = {};
    for (const [pageId, file] of Object.entries(PAGE_FILES)) {
      pages[pageId] = pageId === "readme" ? readme : readIf(path.join(full, file), PLACEHOLDER_PAGE);
    }

    const mod = {
      id, dir, slug: dir, title, short, burmese, pages,
      lab: "", labType: "python", labFile: "lab.py",
      labRun: `python3 modules/${dir}/lab.py`,
      exerciseCount: 4, codeFiles: [], part: "", forceReadonly: false,
      tldr: "", drills: [], labs: [],
    };

    const labTs = path.join(full, "lab.ts");
    const labPy = path.join(full, "lab.py");
    if (fs.existsSync(labTs)) {
      mod.lab = fs.readFileSync(labTs, "utf8");
      mod.labType = "typescript";
      mod.labFile = "lab.ts";
      mod.labRun = `node modules/${dir}/lab.ts`;
      mod.exerciseCount = new Set(
        Array.from(mod.lab.matchAll(/(?:export\s+)?function\s+exercise_(\d+)/g)).map((x) => x[1]),
      ).size || 6;
    } else if (fs.existsSync(labPy)) {
      mod.lab = fs.readFileSync(labPy, "utf8");
      // Two lab output conventions: `[OK] exercise_N` (math/ml/js part1) and
      // `[PASS] EX_N -- name` (python bootcamp) — but those literals only appear in
      // the source when the lab prints them per-exercise; exercise.md's headings are
      // the reliable source of truth.
      const ids = new Set([
        ...Array.from(mod.lab.matchAll(/\[OK\] exercise_(\d+)/g)).map((x) => x[1]),
        ...Array.from(mod.lab.matchAll(/\[PASS\] EX_(\d+)/g)).map((x) => x[1]),
      ]);
      mod.exerciseCount = ids.size || 4;
      if (cfg.id === "js" && JS_PART1.has(dir)) mod.labRun = `python3 modules/${dir}/lab.py`;
    } else {
      mod.lab = PLACEHOLDER_LAB;
      mod.labType = "typescript";
      mod.labFile = "lab.ts";
      mod.labRun = `node modules/${dir}/lab.ts`;
      mod.exerciseCount = 6;
    }

    const codeDir = path.join(full, "code");
    if (fs.existsSync(codeDir)) mod.codeFiles = listCodeFiles(codeDir);

    // Interactivity layer (optional per course): a short TLDR summary and small
    // standalone drill scripts that each run on their own in the browser.
    // TLDR cross-references are written repo-relative for GitHub; in the app the
    // symbol table is the /symbols/ route, so point the reader there.
    mod.tldr = readIf(path.join(full, "TLDR.md"), "")
      .replace(/\]\(\.\.\/\.\.\/SYMBOLS\.md\)/g, "](/symbols/)")
      .replace(/`\.\.\/\.\.\/SYMBOLS\.md`/g, "[SYMBOLS.md](/symbols/)");
    // Combined labs: one script per topic that walks လေ့ကျင့်ခန်း → အဖြေ → quiz.
    const labDeckDir = path.join(courseDir, "labs", dir);
    if (fs.existsSync(labDeckDir)) {
      mod.labs = fs
        .readdirSync(labDeckDir)
        .filter((f) => f.endsWith(".py"))
        .sort()
        .map((f) => ({ name: f, code: fs.readFileSync(path.join(labDeckDir, f), "utf8") }));
    }
    const drillDir = path.join(courseDir, "drills", dir);
    if (fs.existsSync(drillDir)) {
      mod.drills = fs
        .readdirSync(drillDir)
        .filter((f) => f.endsWith(".py"))
        .sort()
        .map((f) => ({ name: f, code: fs.readFileSync(path.join(drillDir, f), "utf8") }));
    }

    // exercise.md headings are the authoritative exercise count for every course
    // (`## Exercise N — title`).
    const exHeadings = new Set(
      Array.from(pages.exercise.matchAll(/^##\s+Exercise\s+(\d+)/gm)).map((x) => Number(x[1])),
    );
    if (exHeadings.size > 0) mod.exerciseCount = exHeadings.size;

    if (cfg.id === "js") {
      mod.part = PART_LABELS.find((p) => Number(id) <= p.until)?.id ?? "part2";
    }
    if (cfg.readonlyLabs?.includes(dir)) {
      mod.labType = "python";
      mod.labRun = `python3 modules/${dir}/lab.py`;
      mod.forceReadonly = true;
    }
    return mod;
  });

  // Static export needs at least one module route per course — emit a placeholder.
  if (modules.length === 0) {
    const pages = {};
    for (const pageId of Object.keys(PAGE_FILES)) pages[pageId] = PLACEHOLDER_PAGE;
    modules.push({
      id: "00", dir: "00_placeholder", slug: "00_placeholder",
      title: "ရေးသားဆဲ", short: "ရေးသားဆဲ", burmese: "",
      pages, lab: PLACEHOLDER_LAB, labType: "python", labFile: "lab.py",
      labRun: "python3 modules/00_placeholder/lab.py", exerciseCount: 4,
      codeFiles: [], part: "", tldr: "", drills: [], labs: [],
    });
  }

  const imagesSrc = path.join(courseDir, "images");
  if (fs.existsSync(imagesSrc)) copyDir(imagesSrc, path.join(imagesDstRoot, cfg.id));

  courses.push({
    id: cfg.id,
    title: ct.title,
    my: ct.my,
    tagline: ct.tagline,
    short: cfg.short,
    labKind: cfg.labKind,
    modules,
    glossary: readIf(path.join(courseDir, "GLOSSARY.md"), ""),
    symbols: readIf(path.join(courseDir, "SYMBOLS.md"), ""),
    // Labs that belong to the course rather than one module (a review set, for
    // example): any directory under labs/ that matches no module folder.
    extraLabs: (() => {
      const labRoot = path.join(courseDir, "labs");
      if (!fs.existsSync(labRoot)) return [];
      const known = new Set(dirs);
      return fs
        .readdirSync(labRoot)
        .filter((d) => !known.has(d) && fs.statSync(path.join(labRoot, d)).isDirectory())
        .sort()
        .map((d) => ({
          id: d.replace(/^\d+_/, "").replace(/^99_/, ""),
          dir: d,
          items: fs
            .readdirSync(path.join(labRoot, d))
            .filter((f) => f.endsWith(".py"))
            .sort()
            .map((f) => ({ name: f, code: fs.readFileSync(path.join(labRoot, d, f), "utf8") })),
        }))
        .filter((g) => g.items.length > 0);
    })(),
  });
}

// Practice game ladder: 10 levels per course, numbered 1..50 in roadmap order.
const levels = [];
for (const entry of courses) {
  const cfg = COURSES.find((c) => c.id === entry.id);
  for (const lv of buildLevels(entry, cfg)) {
    lv.n = levels.length + 1;
    levels.push(lv);
  }
}

const course = {
  courses,
  levels,
  // Combined glossary for the single /glossary/ page. Each course's authored H1 is
  // replaced by a canonical `# Glossary — <courseId>` line so the client can tag
  // every term with its course without guessing from course titles.
  glossary: courses
    .map((c) => {
      if (!c.glossary) return "";
      const lines = c.glossary.split("\n");
      const first = lines.findIndex((l) => l.startsWith("# "));
      if (first === -1) return `# Glossary — ${c.id}\n${c.glossary}`;
      lines[first] = `# Glossary — ${c.id} (${c.title})`;
      return lines.join("\n");
    })
    .filter(Boolean)
    .join("\n\n"),
};

const outDir = path.join(webRoot, "content");
ensureDir(outDir);
fs.writeFileSync(path.join(outDir, "course.json"), JSON.stringify(course, null, 1));
const modCount = courses.reduce((a, c) => a + c.modules.length, 0);
const codeCount = courses.reduce((a, c) => a + c.modules.reduce((b, m) => b + m.codeFiles.length, 0), 0);
console.log(`synced ${courses.length} courses / ${modCount} modules -> content/course.json`);
console.log(`code files bundled: ${codeCount}`);
console.log(`images -> public/images/<course>/`);
for (const c of courses) console.log(`  ${c.id}: ${c.modules.length} modules, glossary ${c.glossary ? "yes" : "missing"}`);
const byCourse = {};
for (const lv of levels) byCourse[lv.courseId] = (byCourse[lv.courseId] ?? 0) + 1;
console.log(`practice levels: ${levels.length} -> ${Object.entries(byCourse).map(([k, v]) => `${k} ${v}`).join(", ")}`);
const emptyQuiz = levels.filter((l) => l.quiz.length === 0).map((l) => l.n);
const noVocab = levels.filter((l) => l.vocab.length === 0).map((l) => l.n);
console.log(`levels without quiz: ${emptyQuiz.length ? emptyQuiz.join(",") : "none"}`);
console.log(`levels without vocab: ${noVocab.length ? noVocab.join(",") : "none"}`);
console.log(`quiz items available in levels: ${levels.reduce((a, l) => a + l.quizTotal, 0)}, vocab terms: ${levels.reduce((a, l) => a + l.vocabTotal, 0)}`);
for (const c of courses) {
  const tldr = c.modules.filter((m) => m.tldr).length;
  const drills = c.modules.reduce((a, m) => a + (m.drills?.length ?? 0), 0);
  const deck =
    c.modules.reduce((a, m) => a + (m.labs?.length ?? 0), 0) +
    (c.extraLabs ?? []).reduce((a, g) => a + g.items.length, 0);
  if (tldr || drills || deck || c.symbols) {
    console.log(
      `  interactivity ${c.id}: tldr ${tldr}/${c.modules.length} modules, drills ${drills}, combined labs ${deck}, symbols ${c.symbols ? "yes" : "no"}`,
    );
  }
}