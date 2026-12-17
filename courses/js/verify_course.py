#!/usr/bin/env python3
"""Verify the JavaScript Foundations course against WRITING_RULES.md.

Usage:
    python3 verify_course.py            # errors only + summary
    python3 verify_course.py -v         # every check
Exit code 0 = all checks pass.
"""
import argparse
import ast
import re
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

ROOT = Path(__file__).resolve().parent
MODULES = [
    "00_getting_started",
    "01_runtime_and_syntax",
    "02_control_flow_and_functions",
    "03_data_and_objects",
    "04_async_javascript",
    "05_modern_patterns",
]
FILES = ["README.md", "explanation.md", "exercise.md", "solution.md", "lab.py", "vocabulary.md", "quiz.md"]
SECTIONS = ["ဇာတ်လမ်းအစ", "သမိုင်းနောက်ခံ", "အခြေခံသဘောတရား", "AI နှင့် ဆက်စပ်မှု",
            "လက်တွေ့ဥပမာ", "သတိထားရမည့်အချက်များ", "မိမိကိုယ်ကို စစ်ဆေးခြင်း", "Technical review notes"]
WRAPPERS = ["Intuitive Explanation", "Visual Explanation", "Conceptual Foundation", "Step-by-Step Examples"]
BANNED = ["ပါတယ်", "ပါဘူး", "ရမယ်", "ဖြစ်တယ်", "တဲ့", "နဲ့", "ဖို့", "ရဲ့", "နော်", "ပေါ့", "လို့", "ဆိုတာ", "ဘယ်လို"]
OTHER_SCRIPTS = re.compile(r"[\u4e00-\u9fff\u3040-\u30ff\uac00-\ud7af\u0e00-\u0e7f\u0600-\u06ff\u0900-\u097f\u10a0-\u10ff\u3000-\u303f\uff00-\uffef]")
EMOJI = re.compile("[\U0001F000-\U0001FAFF\u2600-\u27BF]")
STDLIB_OK = {"math", "json", "sys", "pathlib", "collections", "itertools", "functools",
             "dataclasses", "typing", "random", "statistics", "copy", "heapq", "bisect",
             "operator", "string", "decimal", "fractions", "os", "re", "textwrap", "time",
             "datetime", "hashlib", "base64", "struct", "io", "contextlib", "abc", "enum",
             "__future__", "urllib", "http", "socket", "asyncio", "concurrent", "subprocess",
             "unittest", "argparse", "csv", "sqlite3", "traceback", "warnings", "inspect"}

FAILS = []
COUNT = 0


def check(cond, label):
    global COUNT
    COUNT += 1
    if not cond:
        FAILS.append(label)
        print("FAIL:", label)
    elif ARGS.verbose:
        print("ok:", label)


def fences_balanced(text):
    return len(re.findall(r"^```", text, re.M)) % 2 == 0


def check_prose(path, text):
    for w in BANNED:
        hits = []
        for i, line in enumerate(text.splitlines(), 1):
            if line.lstrip().startswith(("|", "    ", "\t", "```")):
                continue
            if w in line:
                if w == "ဒီ" and any(k in line for k in ("အေဒီ", "ဒီဇိုင်း", "ဒီဂရီ", "မီဒီယာ", "ဒီဖောလ်", "ဒီမို", "ဒိုင်")):
                    continue
                hits.append(i)
        check(not hits, f"{path.name}: banned '{w}' at lines {hits[:5]}")
    check(not OTHER_SCRIPTS.search(text), f"{path.name}: other-language script present")
    check(not EMOJI.search(text), f"{path.name}: emoji present")
    check(fences_balanced(text), f"{path.name}: code fences unbalanced")


def check_lab(mod, path):
    text = path.read_text()
    try:
        tree = ast.parse(text)
    except SyntaxError as e:
        check(False, f"{mod}/lab.py: syntax error {e}")
        return
    funcs = [n.name for n in ast.walk(tree) if isinstance(n, ast.FunctionDef)]
    for i in range(1, 5):
        check(f"exercise_{i}" in funcs, f"{mod}/lab.py: exercise_{i} missing")
    has_assert = any(isinstance(n, ast.Assert) for n in ast.walk(tree))
    check(has_assert, f"{mod}/lab.py: no assert statements")
    for n in ast.walk(tree):
        if isinstance(n, (ast.Import, ast.ImportFrom)):
            names = ([a.name for a in n.names] if isinstance(n, ast.Import)
                     else [n.module or ""])
            for nm in names:
                top = nm.split(".")[0]
                check(top in STDLIB_OK or top == "", f"{mod}/lab.py: non-stdlib import {nm}")
    check("[PASS]" in text and "4/4" in text, f"{mod}/lab.py: final PASS line missing")
    check(not re.search(r"random\.(random|choice|uniform|randint)\(", text) or "seed(" in text,
          f"{mod}/lab.py: unseeded randomness")
    check(not re.search(r"\b(requests|urlopen|httpx|socket)\b", text),
          f"{mod}/lab.py: network usage")


def check_vocabulary(mod, path):
    text = path.read_text()
    rows = re.findall(r"^\|\s*\*\*(.+?)\*\*\s*\|", text, re.M)
    check(len(rows) >= 10, f"{mod}/vocabulary.md: only {len(rows)} terms (need >= 10)")
    check_prose(path, text)
    return set(rows)


def check_quiz(mod, path):
    text = path.read_text()
    qs = re.findall(r"\*\*မေးခွန်း (\d+)။\*\*", text)
    check(len(qs) >= 5, f"{mod}/quiz.md: only {len(qs)} questions (need >= 5)")
    answers = re.findall(r"\*\*အဖြေ — ([A-D])။\*\*", text)
    check(len(answers) == len(qs), f"{mod}/quiz.md: {len(answers)} answers for {len(qs)} questions")
    choices = re.findall(r"^- [A-D]\. ", text, re.M)
    check(len(choices) >= len(qs) * 4, f"{mod}/quiz.md: only {len(choices)} choices")
    check_prose(path, text)
    return len(qs)


def main():
    global ARGS
    ap = argparse.ArgumentParser()
    ap.add_argument("-v", "--verbose", action="store_true")
    ARGS = ap.parse_args()

    check((ROOT / "WRITING_RULES.md").is_file(), "WRITING_RULES.md exists")
    check((ROOT / "COURSE_OUTLINE.md").is_file(), "COURSE_OUTLINE.md exists")
    check((ROOT / "COURSE_TITLE.md").is_file(), "COURSE_TITLE.md exists")
    check((ROOT / "README.md").is_file(), "root README.md exists")
    check((ROOT / "images/CREDITS.md").is_file(), "images/CREDITS.md exists")

    total_vocab = set()
    total_quiz = 0
    for mod in MODULES:
        d = ROOT / "modules" / mod
        check(d.is_dir(), f"{mod}: directory exists")
        if not d.is_dir():
            continue
        for f in FILES:
            check((d / f).is_file(), f"{mod}/{f} exists")
        readme = (d / "README.md").read_text() if (d / "README.md").is_file() else ""
        check(re.match(r"# Module \d\d — ", readme) is not None, f"{mod}/README.md: heading format '# Module NN — ...'")
        check("## Lab ကို run ခြင်း" in readme, f"{mod}/README.md: Lab run section")
        check(f"python3 modules/{mod}/lab.py" in readme, f"{mod}/README.md: lab command")
        check("official documentation" in readme, f"{mod}/README.md: accuracy disclaimer")
        check_prose(d / "README.md", readme)

        exp_path = d / "explanation.md"
        if exp_path.is_file():
            exp = exp_path.read_text()
            check(len(exp) >= 5000, f"{mod}/explanation.md: {len(exp)} chars (need >= 5000)")
            for s in SECTIONS:
                check(f"## {s}" in exp, f"{mod}/explanation.md: section '{s}' missing")
            for w in WRAPPERS:
                check(f"### {w}" in exp, f"{mod}/explanation.md: wrapper '{w}' missing")
            check("|---" in exp or "| ---" in exp, f"{mod}/explanation.md: no comparison table")
            mermaids = re.findall(r"```mermaid", exp)
            check(2 <= len(mermaids) <= 4, f"{mod}/explanation.md: {len(mermaids)} mermaid figures (need 2-4)")
            captions = re.findall(r"\*\*Figure (\d+) — ", exp)
            check(len(captions) >= len(mermaids), f"{mod}/explanation.md: captions {len(captions)} < mermaid {len(mermaids)}")
            nums = [int(c) for c in captions]
            check(nums == sorted(nums) and nums[:1] == [1] if nums else False,
                  f"{mod}/explanation.md: figure numbering {nums}")
            explains = re.findall(r"\*\*ပုံရှင်းလင်းချက် \(Figure \d+\):\*\*", exp)
            check(len(explains) >= len(mermaids), f"{mod}/explanation.md: figure explanations {len(explains)}")
            svg_refs = re.findall(r"\]\((\.\./\.\./images/[^)]+\.svg)\)", exp)
            check(len(svg_refs) >= 1, f"{mod}/explanation.md: no SVG plate reference")
            for ref in svg_refs:
                check((d / ref).resolve().is_file(), f"{mod}/explanation.md: missing plate {ref}")
            plate_caps = re.findall(r"\*Figure — [^*]+\*", exp)
            check(len(plate_caps) >= len(svg_refs), f"{mod}/explanation.md: plate captions missing")
            check_prose(exp_path, exp)

        ex_path = d / "exercise.md"
        if ex_path.is_file():
            ex = ex_path.read_text()
            exercises = re.findall(r"## Exercise (\d) — ", ex)
            check(exercises == ["1", "2", "3", "4"], f"{mod}/exercise.md: exercises {exercises}")
            check(ex.count("အောင်မြင်မှုကို စစ်သည့် နည်းလမ်း") >= 4, f"{mod}/exercise.md: success criteria missing")
            check_prose(ex_path, ex)

        sol_path = d / "solution.md"
        if sol_path.is_file():
            sol = sol_path.read_text()
            blocks = re.findall(r"```(?:javascript|bash|js)", sol)
            check(len(blocks) >= 4, f"{mod}/solution.md: only {len(blocks)} code blocks (need >= 4)")
            for i in range(1, 5):
                check(f"Exercise {i}" in sol, f"{mod}/solution.md: Exercise {i} missing")
            check_prose(sol_path, sol)

        lab_path = d / "lab.py"
        if lab_path.is_file():
            check_lab(mod, lab_path)

        vocab_path = d / "vocabulary.md"
        if vocab_path.is_file():
            total_vocab |= check_vocabulary(mod, vocab_path)

        quiz_path = d / "quiz.md"
        if quiz_path.is_file():
            total_quiz += check_quiz(mod, quiz_path)

        code_dir = d / "code"
        if mod != "00_getting_started":
            check(code_dir.is_dir(), f"{mod}/code/ exists")
            if code_dir.is_dir():
                pkg = code_dir / "package.json"
                check(pkg.is_file(), f"{mod}/code/package.json exists")
                if pkg.is_file():
                    import json
                    try:
                        pj = json.loads(pkg.read_text())
                        check(pj.get("type") == "module", f"{mod}/code/package.json: type != module")
                    except json.JSONDecodeError as e:
                        check(False, f"{mod}/code/package.json: invalid JSON {e}")
                js_files = list((code_dir / "src").glob("*.js")) if (code_dir / "src").is_dir() else []
                check(len(js_files) >= 2, f"{mod}/code/src: only {len(js_files)} .js files (need >= 2)")

    gloss_path = ROOT / "GLOSSARY.md"
    if gloss_path.is_file():
        gloss = gloss_path.read_text()
        terms = set(re.findall(r"^\|\s*\*\*(.+?)\*\*\s*\|", gloss, re.M))
        check(total_vocab <= terms, f"GLOSSARY.md missing terms: {sorted(total_vocab - terms)[:8]}")
        check(len(terms) >= 60, f"GLOSSARY.md: only {len(terms)} terms")
        check_prose(gloss_path, gloss)
    else:
        check(False, "GLOSSARY.md not yet assembled (root)")

    for svg in sorted((ROOT / "images").glob("*.svg")):
        try:
            ET.parse(svg)
            check(True, f"{svg.name}: valid XML")
        except ET.ParseError as e:
            check(False, f"{svg.name}: invalid XML {e}")

    print(f"\n{COUNT} checks, {len(FAILS)} errors. Vocabulary terms: {len(total_vocab)}. Quiz questions: {total_quiz}.")
    sys.exit(1 if FAILS else 0)


if __name__ == "__main__":
    main()