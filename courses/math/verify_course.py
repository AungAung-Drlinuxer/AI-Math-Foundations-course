#!/usr/bin/env python3
"""Verify the course structure, writing rules, figures, and labs.

    python3 verify_course.py          # full check
    python3 verify_course.py -v       # list every check
"""
from __future__ import annotations

import ast
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
MODULES = [
    "00_start_here",
    "01_space_and_matrices",
    "02_change_and_learning",
    "03_uncertainty_and_evidence",
    "04_information_and_loss",
    "05_structure_pca_svd",
    "06_numbers_in_the_machine",
    "07_measuring_and_judging",
    "08_waves_graphs_random",
]
FILES = ["README.md", "explanation.md", "exercise.md", "solution.md", "lab.py", "vocabulary.md", "quiz.md"]
SECTIONS = [
    "## ဇာတ်လမ်းအစ",
    "## သမိုင်းနောက်ခံ",
    "## အခြေခံသဘောတရား",
    "## လက်တွေ့ဥပမာ",
    "## သတိထားရမည့်အချက်များ",
    "## မိမိကိုယ်ကို စစ်ဆေးခြင်း",
    "## Technical review notes",
]
BANNED = ["ပါတယ်", "ပါဘူး", "ရမယ်", "ဖြစ်တယ်", "တဲ့", "နဲ့", "ဖို့", "ရဲ့", "နော်", "ပေါ့", "လို့", "ဆိုတာ", "ဒီ"]
REQUIRED_README = "ဤ course ၏ သမိုင်းအချက်များနှင့် သင်္ချာဖော်ပြချက်များကို စစ်ဆေးထားသည်။ သို့သော် library version နှင့် API များသည် ပြောင်းလဲနိုင်သဖြင့် run မီ မိမိ version ၏ official documentation ကို စစ်ပါ။"
EMOJI = re.compile("[\U0001F000-\U0001FAFF\u2600-\u27BF\ufe0f\u200d]")
OTHER_SCRIPT = re.compile("[\u4e00-\u9fff\u3040-\u30ff\uac00-\ud7af\u0e00-\u0e7f\u0900-\u097f\u0600-\u06ff\u10a0-\u10ff]")
STDLIB_OK = {"math", "cmath", "random", "collections", "itertools", "functools", "statistics", "sys", "time", "argparse", "pathlib", "typing", "fractions", "decimal", "json", "re"}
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


def main() -> int:
    for f in ["README.md", "COURSE_OUTLINE.md", "MODULE_SPEC.md", "WRITING_RULES.md", "run_all_labs.py", "verify_course.py", "images/CREDITS.md", "GLOSSARY.md"]:
        check((ROOT / f).is_file(), f"missing root file {f}")
    mod_dirs = sorted(d.name for d in (ROOT / "modules").iterdir() if d.is_dir())
    check(mod_dirs == MODULES, f"module dirs mismatch: {mod_dirs}")
    total_ex = 0
    for name in MODULES:
        d = ROOT / "modules" / name
        for f in FILES:
            check((d / f).is_file(), f"{name}: missing {f}")
        if not all((d / f).is_file() for f in FILES):
            continue
        readme = (d / "README.md").read_text()
        expl = (d / "explanation.md").read_text()
        exer = (d / "exercise.md").read_text()
        sol = (d / "solution.md").read_text()
        lab = (d / "lab.py").read_text()
        _flat = lambda x: re.sub(r"\s+", " ", x)
        check(_flat(REQUIRED_README) in _flat(readme), f"{name}: README missing required sentence")
        check("## Lab ကို run ခြင်း" in readme and f"modules/{name}/lab.py" in readme, f"{name}: README missing lab instructions")
        # exercises
        ex = re.findall(r"^## Exercise (\d) — ", exer, flags=re.M)
        total_ex += len(ex)
        check(ex == ["1", "2", "3", "4"], f"{name}: exercise.md headings {ex}")
        check("အောင်မြင်မှုကို စစ်သည့် နည်းလမ်း" in exer or "အောင်မြင်မှု စစ်နည်း" in exer, f"{name}: exercise success check missing")
        # solution code blocks
        check(sol.count("```python") >= 4, f"{name}: solution.md needs 4 code blocks")
        # sections order
        pos = [expl.find(s) for s in SECTIONS]
        check(all(p >= 0 for p in pos), f"{name}: missing explanation sections {[s for s,p in zip(SECTIONS,pos) if p<0]}")
        check(pos == sorted(pos), f"{name}: explanation sections out of order")
        check("|---" in expl, f"{name}: explanation has no comparison table")
        check(len(expl) >= 5000, f"{name}: explanation only {len(expl)} chars")
        # figures
        caps = re.findall(r"\*\*Figure (\d+) — ", expl)
        check([int(c) for c in caps] == list(range(1, len(caps) + 1)) and len(caps) >= 2, f"{name}: Figure captions {caps}")
        check(expl.count("```mermaid") == len(caps), f"{name}: mermaid count {expl.count('```mermaid')} != captions {len(caps)}")
        for n in range(1, len(caps) + 1):
            c = expl.find(f"**Figure {n} — ")
            e = expl.find(f"**ပုံရှင်းလင်းချက် (Figure {n}):**")
            check(e > c, f"{name}: Figure {n} missing ပုံရှင်းလင်းချက် after caption")
        # images exist
        for img in re.findall(r"!\[[^\]]*\]\(([^)]+)\)", expl):
            p = (d / img).resolve()
            check(p.is_file(), f"{name}: broken image {img}")
        # plate reference for modules 01-08 (00 has no numbered plate requirement per spec: ch00 only)
        nn = name[:2]
        check(f"images/ch{nn}_" in expl, f"{name}: no plate ch{nn}_*.svg referenced")
        # figures directory images check
        # language rules — prose only
        for label, txt in [("README", readme), ("explanation", expl), ("exercise", exer), ("solution", sol)]:
            prose = prose_of(txt)
            _scan = prose
            for _ok in ("အေဒီ", "ဒီဇိုင်း", "ဒီဂရီ", "ဒီနမို", "ဒီဇယ်", "ကတ်ဒီနယ်"):
                _scan = _scan.replace(_ok, "")
            for w in BANNED:
                check(w not in _scan, f"{name}/{label}: banned word {w!r}")
            check(not EMOJI.search(prose), f"{name}/{label}: emoji found")
            m = OTHER_SCRIPT.search(prose)
            check(m is None, f"{name}/{label}: other script {m.group(0) if m else ''!r}")
        # vocabulary + quiz
        voc = (d / "vocabulary.md").read_text()
        quiz = (d / "quiz.md").read_text()
        terms = re.findall(r"^\| \*\*(.+?)\*\* \|", voc, flags=re.M)
        check(len(terms) >= 10, f"{name}: vocabulary only {len(terms)} terms, expected >= 10")
        check(voc.count("|---") >= 1, f"{name}: vocabulary has no table")
        qs = re.findall(r"^\*\*မေးခွန်း (\d+)။\*\*", quiz, flags=re.M)
        check(qs == [str(i) for i in range(1, len(qs) + 1)] and len(qs) >= 5, f"{name}: quiz numbering {qs}")
        answers = re.findall(r"^\*\*အဖြေ — ([A-D])။\*\*", quiz, flags=re.M)
        check(len(answers) == len(qs), f"{name}: quiz answers {len(answers)} != questions {len(qs)}")
        for i, block in enumerate(re.split(r"(?=\*\*မေးခွန်း \d+။\*\*)", quiz)[1:], 1):
            opts = re.findall(r"^- ([A-D])\. ", block, flags=re.M)
            check(opts == ["A", "B", "C", "D"], f"{name}: quiz Q{i} options {opts}")
        for label, txt in [("vocabulary", voc), ("quiz", quiz)]:
            prose = prose_of(txt)
            _scan = prose
            for _ok in ("အေဒီ", "ဒီဇိုင်း", "ဒီဂရီ", "ဒီနမို", "ဒီဇယ်", "ကတ်ဒီနယ်"):
                _scan = _scan.replace(_ok, "")
            for w in BANNED:
                check(w not in _scan, f"{name}/{label}: banned word {w!r}")
            check(not EMOJI.search(prose), f"{name}/{label}: emoji found")
        # lab
        try:
            tree = ast.parse(lab)
        except SyntaxError as exc:
            errors.append(f"{name}: lab.py syntax error {exc}")
            continue
        imported = set()
        for node in ast.walk(tree):
            if isinstance(node, ast.Import):
                imported.update(a.name.split(".")[0] for a in node.names)
            elif isinstance(node, ast.ImportFrom) and node.module:
                imported.add(node.module.split(".")[0])
        bad = imported - STDLIB_OK
        check(not bad, f"{name}: non-stdlib imports {bad}")
        check("random.random()" not in lab and "random.choice(" not in lab, f"{name}: unseeded module-level random use")
        fns = re.findall(r"^def exercise_(\d)\(", lab, flags=re.M)
        check(fns == ["1", "2", "3", "4"], f"{name}: lab functions {fns}")
        r = subprocess.run([sys.executable, str(d / "lab.py")], capture_output=True, text=True, timeout=120)
        check(r.returncode == 0, f"{name}: lab exit {r.returncode}\n{r.stderr[-400:]}")
        check("[PASS] All 4/4 exercises passed successfully." in r.stdout, f"{name}: lab missing PASS line")
        ok_lines = re.findall(r"^\[OK\] exercise_(\d) — ", r.stdout, flags=re.M)
        check(sorted(ok_lines) == ["1", "2", "3", "4"], f"{name}: lab [OK] lines {ok_lines}")
    check(total_ex == 36, f"total exercises = {total_ex}, expected 36")
    gloss = (ROOT / "GLOSSARY.md").read_text()
    for name in MODULES:
        voc = (ROOT / "modules" / name / "vocabulary.md").read_text()
        terms = re.findall(r"^\| \*\*(.+?)\*\* \|", voc, flags=re.M)
        missing = [t for t in terms if t not in gloss]
        check(not missing, f"GLOSSARY.md missing terms from {name}: {missing[:3]}")
    print(f"{checks} checks, {len(errors)} error(s)")
    for e in errors:
        print("  [FAIL]", e)
    if not errors:
        print("[SUCCESS] course verified: 9 modules, 36 exercises, figures, language rules, labs")
        return 0
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
