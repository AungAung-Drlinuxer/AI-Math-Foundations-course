#!/usr/bin/env python3
"""Assemble every module into one ordered book: explanation → figures → lab →
exercises → solutions. The module files stay the single source; this is a
reading copy, regenerated on demand.

Usage: python3 scripts/build_book.py
Output: COURSE_BOOK.md at the repo root.
"""
from __future__ import annotations

import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
MODULES = ROOT / "modules"
OUT = ROOT / "COURSE_BOOK.md"

TITLE_LINE = re.compile(r"^# Module (\d{2}) — (.+)$", re.M)


def module_title(explanation: str, fallback: str) -> str:
    m = TITLE_LINE.search(explanation)
    return f"{m.group(1)} — {m.group(2).strip()}" if m else fallback


def strip_h1(text: str) -> str:
    return re.sub(r"^# .*(\n|$)", "", text, count=1).lstrip()


def main() -> int:
    dirs = sorted(d for d in MODULES.iterdir() if d.is_dir())
    if not dirs:
        print("no modules found")
        return 1

    toc, body = [], []
    for d in dirs:
        exp = (d / "explanation.md").read_text(encoding="utf-8")
        lab = (d / "lab.py").read_text(encoding="utf-8")
        ex = (d / "exercise.md").read_text(encoding="utf-8")
        sol = (d / "solution.md").read_text(encoding="utf-8")
        vocab = (d / "vocabulary.md").read_text(encoding="utf-8")
        quiz = (d / "quiz.md").read_text(encoding="utf-8")
        title = module_title(exp, d.name)
        anchor = d.name.replace("_", "-")
        figures = len(re.findall(r"```mermaid", exp))
        exercises = len(re.findall(r"^## Exercise\s+\d+", ex, re.M))
        terms = len(re.findall(r"^\|\s*\*\*(.+?)\*\*", vocab, re.M))
        questions = len(re.findall(r"^\*\*မေးခွန်း", quiz, re.M))
        toc.append(f"- [{title}](#{anchor}) — diagram {figures}၊ လေ့ကျင့်ခန်း {exercises}၊ "
                   f"ဝေါဟာရ {terms}၊ quiz {questions}၊ lab ပါ")

        body.append(f'<a id="{anchor}"></a>\n\n# Module {title}\n')
        body.append(strip_h1(exp).rstrip())
        body.append("\n## လက်တွေ့ Lab\n\nမူရင်း — `modules/%s/lab.py`။ run ရန်:\n\n"
                    "```bash\npython3 modules/%s/lab.py\n```\n\n"
                    "```python\n%s\n```\n" % (d.name, d.name, lab.rstrip()))
        body.append("\n" + strip_h1(ex).rstrip())
        body.append("\n" + strip_h1(sol).rstrip())
        body.append("\n" + strip_h1(vocab).rstrip())
        body.append("\n" + strip_h1(quiz).rstrip())
        body.append("\n---\n")

    out = [
        "# Python Bootcamp — မြန်မာဘာသာ Course (စာအုပ်ပုံစံ)",
        "",
        "Module ၁၆ ခုကို အစဉ်လိုက် ဖတ်နိုင်ရန် explanation၊ diagram၊ lab၊ "
        "လေ့ကျင့်ခန်း၊ အဖြေ၊ ဝေါဟာရနှင့် quiz အားလုံးကို တစ်နေရာတည်းတွင် စုစည်းထားသည်။ "
        "Mermaid diagram များကို GitHub၊ VS Code သို့မဟုတ် Obsidian တွင် "
        "ပုံအဖြစ် မြင်ရသည်။ ဝေါဟာရအားလုံး၏ ပေါင်းချုပ်ကို `GLOSSARY.md` တွင် ကြည့်ပါ။",
        "",
        "## အစား",
        "",
        *toc,
        "",
        "---",
        "",
        "\n".join(body),
    ]
    OUT.write_text("\n".join(out), encoding="utf-8")
    print(f"wrote {OUT} ({OUT.stat().st_size} bytes, {len(dirs)} modules)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
