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
      codeFiles: [], part: "",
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
  });
}

const course = {
  courses,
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