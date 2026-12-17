#!/usr/bin/env python3
"""Verify the ML course structure, writing rules, figures, provenance, and labs.

    python3 verify_course.py          # full check
"""
from __future__ import annotations

import ast
import hashlib
import json
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
LM = json.loads((ROOT / "LESSON_MAP.json").read_text(encoding="utf-8"))
MODULES = [e["folder"] for e in LM]
FILES = ["README.md", "explanation.md", "exercise.md", "solution.md", "lab.py",
         "vocabulary.md", "quiz.md", "SOURCE.md"]
SECTIONS = [
    "## ဇာတ်လမ်းအစ",
    "## သမိုင်းနောက်ခံ",
    "## အခြေခံသဘောတရား",
    "## လက်တွေ့ဥပမာ",
    "## သတိထားရမည့်အချက်များ",
    "## မိမိကိုယ်ကို စစ်ဆေးခြင်း",
    "## Technical review notes",
]
BANNED = ["ပါတယ်", "ပါဘူး", "ရမယ်", "ဖြစ်တယ်", "တဲ့", "နဲ့", "ဖို့", "ရဲ့", "နော်",
          "ပေါ့", "လို့", "ဆိုတာ", "ဒီ", "ဘယ်လို"]
DI_OK = ("အေဒီ", "ဒီဇိုင်း", "ဒီဂရီ", "မီဒီယာ", "ဒီဖောလ်", "ဒီမို", "ဒိုင်", "ဒီနမို", "ဒီဇယ်", "ကတ်ဒီနယ်", "ဒီဘဂ်")
REQUIRED_README = "ဤ course ၏ သမိုင်းအချက်များနှင့် သင်္ချာဖော်မြူလာများကို စစ်ဆေးထားသည်။ သို့သော် library version နှင့် API များသည် ပြောင်းလဲနိုင်သဖြင့် run မီ မိမိ version ၏ official documentation ကို စစ်ပါ။"
EMOJI = re.compile("[\U0001F000-\U0001FAFF\u2600-\u27BF\ufe0f\u200d]")
OTHER_SCRIPT = re.compile("[\u4e00-\u9fff\u3040-\u30ff\uac00-\ud7af\u0e00-\u0e7f\u0900-\u097f\u0600-\u06ff\u10a0-\u10ff\u3000-\u303f\uff00-\uffef]")
STDLIB_OK = {"__future__", "math", "cmath", "random", "collections", "itertools", "functools",
             "statistics", "sys", "time", "argparse", "pathlib", "typing", "fractions",
             "decimal", "json", "re", "hashlib", "copy", "dataclasses", "enum", "string",
             "datetime", "heapq", "bisect", "operator", "abc"}
errors: list[str] = []
checks = 0


def check(cond: bool, msg: str) -> None:
    global checks
    checks += 1
    if not cond:
        errors.append(msg)


def prose_of(md: str) -> str:
    s = re.sub(r"```.*?```", "\n", md, flags=re.S)
    s = re.sub(r"`[^`\n]*`", "", s)
    return s


def check_prose(name: str, label: str, text: str) -> None:
    prose = prose_of(text)
    for w in BANNED:
        hits = []
        for i, line in enumerate(prose.splitlines(), 1):
            if line.lstrip().startswith(("|", "    ", "\t")):
                continue
            if w in line:
                if w == "ဒီ" and any(k in line for k in DI_OK):
                    continue
                hits.append(i)
        check(not hits, f"{name}/{label}: banned '{w}' at lines {hits[:5]}")
    scan = prose
    for ok in DI_OK:
        scan = scan.replace(ok, "")
    check(not OTHER_SCRIPT.search(scan), f"{name}/{label}: other-language script present")
    check(not EMOJI.search(prose), f"{name}/{label}: emoji present")
    check(prose.count("```") % 2 == 0 or text.count("```") % 2 == 0,
          f"{name}/{label}: code fences unbalanced")


def main() -> int:
    for f in ["README.md", "COURSE_OUTLINE.md", "MODULE_SPEC.md", "WRITING_RULES.md",
              "COURSE_TITLE.md", "LESSON_MAP.json", "run_all_labs.py", "verify_course.py",
              "images/CREDITS.md", "GLOSSARY.md", "scripts/make_figures.py"]:
        check((ROOT / f).is_file(), f"missing root file {f}")
    check(len(MODULES) == 21, f"LESSON_MAP: expected 21 modules, found {len(MODULES)}")
    mod_dirs = sorted(d.name for d in (ROOT / "modules").iterdir() if d.is_dir())
    check(mod_dirs == sorted(MODULES), f"module dirs mismatch: {mod_dirs}")
    total_ex = 0
    total_vocab = 0
    total_quiz = 0
    _flat = lambda x: re.sub(r"\s+", " ", x)
    for entry in LM:
        name = entry["folder"]
        d = ROOT / "modules" / name
        for f in FILES:
            check((d / f).is_file(), f"{name}: missing {f}")
        if not all((d / f).is_file() for f in FILES):
            continue
        readme = (d / "README.md").read_text(encoding="utf-8")
        expl = (d / "explanation.md").read_text(encoding="utf-8")
        exer = (d / "exercise.md").read_text(encoding="utf-8")
        sol = (d / "solution.md").read_text(encoding="utf-8")
        lab = (d / "lab.py").read_text(encoding="utf-8")
        # provenance: SOURCE.md must be byte-identical to the recorded hash
        data = (d / "SOURCE.md").read_bytes()
        check(hashlib.sha256(data).hexdigest() == entry["sha256"],
              f"{name}: SOURCE.md sha256 mismatch — provenance broken (do not edit SOURCE.md)")
        check(len(data.decode("utf-8")) == entry["chars"], f"{name}: SOURCE.md char count mismatch")
        # README
        check(readme.startswith(f"# Module {entry['num']} — "),
              f"{name}: README H1 must start '# Module {entry['num']} — '")
        check(entry["my"] in readme, f"{name}: README missing Burmese title from LESSON_MAP")
        check(_flat(REQUIRED_README) in _flat(readme), f"{name}: README missing required sentence")
        check("## Lab ကို run ခြင်း" in readme and f"modules/{name}/lab.py" in readme,
              f"{name}: README missing lab instructions")
        check(entry["url"] in readme, f"{name}: README missing source URL")
        # explanation sections in order
        pos = [expl.find(s) for s in SECTIONS]
        check(all(p >= 0 for p in pos),
              f"{name}: missing explanation sections {[s for s, p in zip(SECTIONS, pos) if p < 0]}")
        check(pos == sorted(pos), f"{name}: explanation sections out of order")
        check("AI Connection" in expl, f"{name}: explanation missing AI Connection")
        check("|---" in expl, f"{name}: explanation has no comparison table")
        check(len(expl) >= 6000, f"{name}: explanation only {len(expl)} chars (need >= 6000)")
        # figures: >= 2 mermaid, caption ABOVE diagram, ပုံရှင်းလင်းချက် after
        caps = re.findall(r"\*\*Figure (\d+) — ", expl)
        check([int(c) for c in caps] == list(range(1, len(caps) + 1)) and len(caps) >= 2,
              f"{name}: Figure captions {caps}")
        check(expl.count("```mermaid") == len(caps),
              f"{name}: mermaid count {expl.count('```mermaid')} != captions {len(caps)}")
        for n in range(1, len(caps) + 1):
            c = expl.find(f"**Figure {n} — ")
            fence = expl.find("```mermaid", c)
            e = expl.find(f"**ပုံရှင်းလင်းချက် (Figure {n}):**")
            check(c < fence < e, f"{name}: Figure {n} needs caption above diagram and ပုံရှင်းလင်းချက် after")
        for img in re.findall(r"!\[[^\]]*\]\(([^)]+)\)", expl):
            if img.startswith(("http://", "https://")):
                continue
            check((d / img).resolve().is_file(), f"{name}: broken image {img}")
        nn = name[:2]
        check(f"images/ch{nn}_" in expl, f"{name}: no plate ch{nn}_*.svg referenced")
        # self-check questions (Arabic, Myanmar digits, or bold မေးခွန်း labels)
        tail = expl.split("## မိမိကိုယ်ကို စစ်ဆေးခြင်း")[-1].split("## Technical review notes")[0]
        qs = re.findall(r"^(?:\d+\. |[၁-၉]။ |\*\*မေးခွန်း)", tail, flags=re.M)
        check(len(qs) >= 4, f"{name}: self-check needs >= 4 questions (found {len(qs)})")
        # exercises
        ex = re.findall(r"^## Exercise (\d) — ", exer, flags=re.M)
        total_ex += len(ex)
        check(ex == ["1", "2", "3", "4"], f"{name}: exercise.md headings {ex}")
        check("အောင်မြင်မှုကို စစ်သည့် နည်းလမ်း" in exer or "အောင်မြင်မှုစစ်နည်း" in exer
              or "အောင်မြင်မှု စစ်နည်း" in exer,
              f"{name}: exercise success check missing")
        sol_heads = re.findall(r"^## Exercise (\d) — ", sol, flags=re.M)
        check(sol_heads == ex, f"{name}: solution.md headings {sol_heads} != exercise {ex}")
        nblocks = len(re.findall(r"^```(?:python|bash|text)", sol, flags=re.M))
        check(nblocks >= 4, f"{name}: solution.md needs >= 4 code blocks, has {nblocks}")
        check("[OK]" in sol or "[PASS]" in sol, f"{name}: solution.md missing run-output evidence")
        # lab: stdlib only, deterministic, 4 exercises, PASS line
        try:
            tree = ast.parse(lab)
        except SyntaxError as exc:
            check(False, f"{name}: lab.py syntax error {exc}")
            continue
        imported = set()
        for node in ast.walk(tree):
            if isinstance(node, ast.Import):
                imported.update(a.name.split(".")[0] for a in node.names)
            elif isinstance(node, ast.ImportFrom) and node.module:
                imported.add(node.module.split(".")[0])
        bad = imported - STDLIB_OK
        check(not bad, f"{name}: non-stdlib imports {bad}")
        check(not re.search(r"random\.(random|choice|uniform|randint|shuffle|sample|gauss)\(", lab),
              f"{name}: unseeded module-level random use (use random.Random(seed))")
        check(not re.search(r"\b(urlopen|httpx|socket|urllib)\b|\brequests\.(get|post|put|Session)\b", lab),
              f"{name}: network usage in lab")
        fns = re.findall(r"^def exercise_(\d)\(", lab, flags=re.M)
        check(fns == ["1", "2", "3", "4"], f"{name}: lab functions {fns}")
        check(any(isinstance(n, ast.Assert) for n in ast.walk(tree)), f"{name}: lab has no assert")
        r = subprocess.run([sys.executable, str(d / "lab.py")],
                           capture_output=True, text=True, timeout=300)
        check(r.returncode == 0, f"{name}: lab exit {r.returncode}\n{(r.stdout + r.stderr)[-500:]}")
        check("[PASS] All 4/4 exercises passed successfully." in r.stdout,
              f"{name}: lab missing PASS line")
        ok_lines = re.findall(r"^\[OK\] exercise_(\d) — ", r.stdout, flags=re.M)
        check(sorted(ok_lines) == ["1", "2", "3", "4"], f"{name}: lab [OK] lines {ok_lines}")
        # vocabulary
        voc = (d / "vocabulary.md").read_text(encoding="utf-8")
        terms = re.findall(r"^\|\s*\*\*(.+?)\*\*\s*\|", voc, flags=re.M)
        total_vocab += len(terms)
        check(len(terms) >= 12, f"{name}: vocabulary.md only {len(terms)} terms (need >= 12)")
        # quiz: >= 6 questions, A-D choices, answers with explanation
        quiz = (d / "quiz.md").read_text(encoding="utf-8")
        qnums = re.findall(r"\*\*မေးခွန်း ([\d\u1040-\u1049]+)။\*\*", quiz)
        total_quiz += len(qnums)
        check(len(qnums) >= 6, f"{name}: quiz.md only {len(qnums)} questions (need >= 6)")
        answers = re.findall(r"\*\*အဖြေ — ([A-D])။\*\*", quiz)
        check(len(answers) == len(qnums), f"{name}: quiz {len(answers)} answers for {len(qnums)} questions")
        choices = re.findall(r"^- [A-D]\. ", quiz, flags=re.M)
        check(len(choices) >= len(qnums) * 4, f"{name}: quiz only {len(choices)} choices")
        # language rules on all prose files
        for label, txt in [("README.md", readme), ("explanation.md", expl),
                           ("exercise.md", exer), ("solution.md", sol),
                           ("vocabulary.md", voc), ("quiz.md", quiz)]:
            check_prose(name, label, txt)
    check(total_ex == 84, f"total exercises = {total_ex}, expected 84")
    check(total_quiz >= 126, f"total quiz questions = {total_quiz}, expected >= 126")
    # GLOSSARY assembled from every module vocabulary
    gloss = (ROOT / "GLOSSARY.md").read_text(encoding="utf-8")
    check("စုစည်းဆဲ" not in gloss, "GLOSSARY.md still a placeholder — assemble from vocabularies")
    grows = re.findall(r"^\|\s*\*\*(.+?)\*\*\s*\|", gloss, flags=re.M)
    check(len(grows) >= 100, f"GLOSSARY.md only {len(grows)} terms (need >= 100)")
    for name in MODULES:
        voc = (ROOT / "modules" / name / "vocabulary.md").read_text(encoding="utf-8")
        terms = re.findall(r"^\|\s*\*\*(.+?)\*\*\s*\|", voc, flags=re.M)
        missing = [t for t in terms if t not in gloss]
        check(not missing, f"GLOSSARY.md missing terms from {name}: {missing[:3]}")
    # images: cover + 21 plates
    check((ROOT / "images" / "cover.svg").is_file(), "images/cover.svg missing")
    plates = sorted((ROOT / "images").glob("ch*.svg"))
    check(len(plates) == 21, f"images: expected 21 chapter plates, found {len(plates)}")
    print(f"{checks} checks, {len(errors)} error(s)")
    for e in errors:
        print("  [FAIL]", e)
    if not errors:
        print(f"[SUCCESS] ML course verified: 21 modules, {total_ex} exercises, "
              f"{total_vocab} vocabulary terms, {total_quiz} quiz questions, figures, "
              f"language rules, provenance, labs")
        return 0
    return 1


if __name__ == "__main__":
    raise SystemExit(main())