#!/usr/bin/env python3
"""Verify the maths interactivity layer: TLDR.md, drills/, SYMBOLS.md."""
from __future__ import annotations

import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
MATH = ROOT / "courses" / "math"
BANNED = ["ပါတယ်", "ပါဘူး", "ရမယ်", "ဖြစ်တယ်", "တဲ့", "နဲ့", "ဖို့", "ရဲ့", "နော်", "ပေါ့", "လို့", "ဆိုတာ", "ဒီ"]
# Burmese "coinages" the user rejected — maths terms must stay English.
BAD_COINAGE = [
    "ကိုယ်ပိုင်ဗက်တာ", "လျှောစီး", "အဆုံးအဖြတ်ကိန်း", "ကွဲလွင့်မှု", "သင်္ချာကိန်းစု",
    "တွက်ချက်ကိန်း", "ဆွဲငင်အား", "မျဉ်းဖြောင့်ခြင်း", "လျှောက်လမ်း",
]
BAD_SCRIPTS = re.compile(r"[\u4e00-\u9fff\u0e00-\u0e7f\u0400-\u04ff\u0900-\u097f]")

problems: list[str] = []
ok_notes: list[str] = []


def check_common(path: Path, text: str) -> None:
    for b in BANNED:
        if b in text:
            problems.append(f"{path.relative_to(ROOT)}: banned substring '{b}'")
    for c in BAD_COINAGE:
        if c in text:
            problems.append(f"{path.relative_to(ROOT)}: coined Burmese maths term '{c}'")
    m = BAD_SCRIPTS.search(text)
    if m:
        problems.append(f"{path.relative_to(ROOT)}: foreign script char {m.group()!r}")
    # Unicode maths inside $...$ (should be LaTeX instead)
    for m2 in re.finditer(r"\$[^$\n]{1,80}\$", text):
        seg = m2.group()
        bad = [ch for ch in seg if ch in "∑∫∂√≤≥≈≠±∞→⇒∈∉⊂⊆∪∩∏∇·×ᵀ⁻¹ᵢⱼᵏαβγδεθλμστφωΩ"]
        if bad:
            problems.append(f"{path.relative_to(ROOT)}: unicode maths inside $...$: {seg[:40]}")


# ── 1. TLDR.md ────────────────────────────────────────────────────────────────
tldr_files = sorted(MATH.glob("modules/*/TLDR.md"))
if len(tldr_files) != 9:
    problems.append(f"TLDR.md count = {len(tldr_files)} (expected 9)")
for f in tldr_files:
    t = f.read_text(encoding="utf-8")
    check_common(f, t)
    words = len(t.split())
    if not (450 <= words <= 1100):
        problems.append(f"{f.relative_to(ROOT)}: {words} words (expected 600-900 ±slack)")
    for need in ["အနှစ်ချုပ်", "formula", "မေးခွန်း"]:
        if need not in t:
            problems.append(f"{f.relative_to(ROOT)}: missing section marker '{need}'")
    if "$" not in t:
        problems.append(f"{f.relative_to(ROOT)}: no LaTeX formula")
    ok_notes.append(f"TLDR {f.parent.name}: {words} words, {t.count('$') // 2} formulas")
    if sum(1 for line in t.splitlines() if line.startswith("## ")) > 25:
        problems.append(f"{f.relative_to(ROOT)}: too many level-2 headings")

# ── 2. drills ─────────────────────────────────────────────────────────────────
drill_files = sorted(MATH.glob("drills/*/*.py"))
if len(drill_files) != 27:
    problems.append(f"drill count = {len(drill_files)} (expected 27)")
# Only real calls matter: `input` / `random` appear legitimately in Burmese comments
# and in seeded `random.Random(42)` instances.
banned_py = re.compile(
    r"(\binput\s*\(|\bopen\s*\(|\brequests\b|\burllib\b|\bsocket\b|\bsubprocess\b"
    r"|\bos\.system\s*\(|(?<![\w.])random\.(random|randint|choice|choices|shuffle|sample|uniform|gauss|normalvariate)\s*\()"
)
for f in drill_files:
    code = f.read_text(encoding="utf-8")
    check_common(f, code)
    if banned_py.search(code):
        problems.append(f"{f.relative_to(ROOT)}: forbidden call ({banned_py.search(code).group()})")
    if "[OK] " not in code:
        problems.append(f"{f.relative_to(ROOT)}: no [OK] harness output")
    r = subprocess.run([sys.executable, str(f)], capture_output=True, text=True, timeout=60, cwd=f.parent)
    tail = (r.stdout + r.stderr).strip().splitlines()
    last = tail[-1] if tail else "(no output)"
    if r.returncode != 0 or "exercises passed" not in last or "/" not in last:
        problems.append(f"{f.relative_to(ROOT)}: exit {r.returncode} / {last}")
    else:
        passed, total = last.split()[1].split("/")
        if passed != total:
            problems.append(f"{f.relative_to(ROOT)}: only {passed}/{total} passed")

# ── 3. SYMBOLS.md ─────────────────────────────────────────────────────────────
sym = MATH / "SYMBOLS.md"
if not sym.exists():
    problems.append("SYMBOLS.md missing")
else:
    t = sym.read_text(encoding="utf-8")
    check_common(sym, t)
    rows = []
    for line in t.splitlines():
        if not line.startswith("|"):
            continue
        cells = [c.strip() for c in line.strip("|").split("|")]
        if len(cells) < 7 or set(cells[0]) <= set("-: ") or cells[0] == "သင်္ကေတ":
            continue
        rows.append(cells)
    if len(rows) < 90:
        problems.append(f"SYMBOLS.md: only {len(rows)} symbol rows (expected >= 90)")
    groups = [l for l in t.splitlines() if l.startswith("## ")]
    for i, r in enumerate(rows, 1):
        if not r[3] or re.search(r"[ა-龥]|\\|\$", r[3]):
            problems.append(f"SYMBOLS.md row {i}: unreadable English reading {r[3][:40]!r}")
        if not r[4]:
            problems.append(f"SYMBOLS.md row {i}: empty Burmese reading")
    ok_notes.append(f"SYMBOLS.md: {len(rows)} rows, {len(groups)} groups")

# ── report ────────────────────────────────────────────────────────────────────
print("\n".join(ok_notes))
if problems:
    print(f"\nPROBLEMS ({len(problems)}):")
    for p in problems[:60]:
        print("  -", p)
    sys.exit(1)
print("\nOK — maths interactivity layer verified")
