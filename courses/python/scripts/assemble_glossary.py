#!/usr/bin/env python3
"""Assemble GLOSSARY.md for the Python Bootcamp course from each module's vocabulary.md.

Run from the course root:  python3 scripts/assemble_glossary.py
Rows are deduplicated (first occurrence wins); later duplicates get a cross-reference.
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
ROW = re.compile(r"^\|\s*\*\*(.+?)\*\*\s*\|\s*(.+?)\s*\|\s*(.+?)\s*\|\s*$", re.M)
H1 = re.compile(r"^#\s+(.+)$", re.M)

HEADER = [
    "# Glossary — Python Bootcamp ဝေါဟာရပေါင်းချုပ်",
    "",
    "ဤ course တစ်ခုလုံးတွင် သုံးထားသည့် technical term များကို module အလိုက် စုစည်းထားသည်။",
    "Term များကို English အတိုင်းထားပြီး မြန်မာလို အတိုချုပ် ရှင်းပြထားသည်။ အသေးစိတ်ကို",
    "သက်ဆိုင်ရာ module ၏ `vocabulary.md` နှင့် `explanation.md` တွင် ဖတ်နိုင်သည်။",
    "",
]


def main() -> int:
    modules = sorted(p for p in (ROOT / "modules").iterdir() if p.is_dir())
    parts = list(HEADER)
    seen: dict[str, str] = {}
    total = duplicates = 0
    for mod in modules:
        vocab = mod / "vocabulary.md"
        readme = mod / "README.md"
        if not vocab.exists():
            print(f"missing vocabulary.md: {mod.name}", file=sys.stderr)
            continue
        title = mod.name
        if readme.exists():
            m = H1.search(readme.read_text(encoding="utf-8"))
            if m:
                title = m.group(1).strip()
        rows = ROW.findall(vocab.read_text(encoding="utf-8"))
        total += len(rows)
        parts += [f"## {title}", "", "| Term | မြန်မာ ရှင်းလင်းချက် | တွေ့ရသည့်နေရာ |", "|---|---|---|"]
        for term, definition, where in rows:
            if term in seen:
                duplicates += 1
                parts.append(f"| **{term}** | {definition} | {where} ({seen[term]} တွင်လည်း ကြည့်) |")
            else:
                seen[term] = mod.name
                parts.append(f"| **{term}** | {definition} | {where} |")
        parts.append("")
    out = ROOT / "GLOSSARY.md"
    out.write_text("\n".join(parts), encoding="utf-8")
    print(f"modules={len(modules)} rows={total} unique={len(seen)} duplicate={duplicates} "
          f"chars={len(out.read_text(encoding='utf-8'))}")
    return 0


if __name__ == "__main__":
    sys.exit(main())