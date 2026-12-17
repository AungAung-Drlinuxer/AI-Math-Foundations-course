#!/usr/bin/env node
// Reads ../modules/*/README.md, explanation.md, exercise.md, solution.md, lab.py
// and ../images, and emits content/course.json + public/images + public/pyodide.
import fs from "node:fs";
import path from "node:path";
import { fileURLToPath } from "node:url";

const here = path.dirname(fileURLToPath(import.meta.url));
const webRoot = path.resolve(here, "..");
const repoRoot = path.resolve(webRoot, "..");
const modulesDir = path.join(repoRoot, "modules");
const imagesSrc = path.join(repoRoot, "images");

const COPY_PYodide = [
  "pyodide.js", "pyodide.mjs", "pyodide.asm.mjs", "pyodide.asm.wasm",
  "python_stdlib.zip", "pyodide-lock.json",
];

function ensureDir(dir) { fs.mkdirSync(dir, { recursive: true }); }
function copyFile(src, dst) { ensureDir(path.dirname(dst)); fs.copyFileSync(src, dst); }

function read(p) { return fs.readFileSync(p, "utf8"); }

const modules = fs
  .readdirSync(modulesDir, { withFileTypes: true })
  .filter((d) => d.isDirectory() && /^\d{2}_/.test(d.name))
  .map((d) => d.name)
  .sort()
  .map((dir) => {
    const full = path.join(modulesDir, dir);
    const id = dir.slice(0, 2);
    const readme = read(path.join(full, "README.md"));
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
    }
    return {
      id, dir, slug: dir, title, short, burmese,
      pages: {
        readme,
        explanation: read(path.join(full, "explanation.md")),
        exercise: read(path.join(full, "exercise.md")),
        solution: read(path.join(full, "solution.md")),
        vocabulary: read(path.join(full, "vocabulary.md")),
        solution: read(path.join(full, "solution.md")),
        vocabulary: read(path.join(full, "vocabulary.md")),
        quiz: read(path.join(full, "quiz.md")),
      },
      lab: read(path.join(full, "lab.py")),
    };
  });

const course = {
  title: "AI Math Foundations — ကိန်းများမှ ဉာဏ်ရည်တုသို့",
  about: read(path.join(repoRoot, "README.md")),
  outline: read(path.join(repoRoot, "COURSE_OUTLINE.md")),
  glossary: read(path.join(repoRoot, "GLOSSARY.md")),
  modules,
};

ensureDir(path.join(webRoot, "content"));
fs.writeFileSync(path.join(webRoot, "content", "course.json"), JSON.stringify(course, null, 1));

// images
const imagesDst = path.join(webRoot, "public", "images");
fs.rmSync(imagesDst, { recursive: true, force: true });
ensureDir(imagesDst);
for (const f of fs.readdirSync(imagesSrc)) {
  if (f === "CREDITS.md") continue;
  copyFile(path.join(imagesSrc, f), path.join(imagesDst, f));
}

// pyodide runtime (self-hosted, no CDN needed at runtime)
const pyoSrc = path.join(webRoot, "node_modules", "pyodide");
const pyoDst = path.join(webRoot, "public", "pyodide");
fs.rmSync(pyoDst, { recursive: true, force: true });
ensureDir(pyoDst);
for (const f of COPY_PYodide) {
  const src = path.join(pyoSrc, f);
  if (fs.existsSync(src)) copyFile(src, path.join(pyoDst, f));
  else console.warn("[sync] missing pyodide file:", f);
}

console.log(`[sync] ${modules.length} modules, ${fs.readdirSync(imagesDst).length} images, pyodide ${fs.readdirSync(pyoDst).length} files`);
