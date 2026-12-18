#!/usr/bin/env python3
"""Verify the 20 combined Maths labs (exercise -> answer -> quiz).

Each lab is one standalone script with nine checks — exercise_1..3, answer_1..3,
quiz_1..3 — and must end with "[OK] 9/9 checks passed." when run with no arguments.
"""
from __future__ import annotations

import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
LABS = ROOT / "courses" / "math" / "labs"

BANNED = ["ပါတယ်", "ပါဘူး", "ရမယ်", "ဖြစ်တယ်", "တဲ့", "နဲ့", "ဖို့", "ရဲ့", "နော်", "ပေါ့", "လို့", "ဆိုတာ", "ဒီ"]
COINED = [
    "ကိုယ်ပိုင်ဗက်တာ", "လျှောစီး", "အဆုံးအဖြတ်ကိန်း", "ကွဲလွင့်မှု", "သွေဖည်",
    "ဖြန့်ဖြူးမှု၏", "ပျမ်းမျှတန်ဖိုး", "တွက်ချက်ကိန်း",
]
FOREIGN = re.compile(r"[\u4e00-\u9fff\u0e00-\u0e7f\u0400-\u04ff\u0900-\u097f\uff00-\uffef]")
EMOJI = re.compile("[\U0001f300-\U0001faff\u2600-\u27bf]")
FORBIDDEN = re.compile(
    r"(\binput\s*\(|\bopen\s*\(|\brequests\b|\burllib\b|\bsocket\b|\bsubprocess\b"
    r"|\bos\.system\s*\(|(?<![\w.])random\.(random|randint|choice|choices|shuffle|sample|uniform|gauss)\s*\()"
)
PARTS = ["ပိုင်း ၁", "ပိုင်း ၂", "ပိုင်း ၃"]
EXPECTED = 20

problems: list[str] = []
ok_notes: list[str] = []

files = sorted(LABS.rglob("*.py"))
if len(files) != EXPECTED:
    problems.append(f"lab count = {len(files)} (expected {EXPECTED})")

# quiz questions must not repeat inside one module
per_module: dict[str, list[tuple[str, list[str]]]] = {}

for f in files:
    code = f.read_text(encoding="utf-8")
    rel = f.relative_to(ROOT)
    for b in BANNED:
        if b in code:
            problems.append(f"{rel}: banned substring '{b}'")
    for c in COINED:
        if c in code:
            problems.append(f"{rel}: coined Burmese term '{c}'")
    m = FOREIGN.search(code)
    if m:
        problems.append(f"{rel}: foreign script char {m.group()!r}")
    m = EMOJI.search(code)
    if m:
        problems.append(f"{rel}: emoji {m.group()!r}")
    m = FORBIDDEN.search(code)
    if m:
        problems.append(f"{rel}: forbidden call {m.group()!r}")
    for p in PARTS:
        if p not in code:
            problems.append(f"{rel}: missing section banner '{p}'")
    for name in ("exercise_1", "exercise_2", "exercise_3", "answer_1", "answer_2", "answer_3",
                 "quiz_1", "quiz_2", "quiz_3"):
        if not re.search(rf"^def {name}\(", code, re.M):
            problems.append(f"{rel}: missing function {name}")
    if "if __name__ == \"__main__\":" not in code:
        problems.append(f"{rel}: missing main harness")

    r = subprocess.run([sys.executable, str(f)], capture_output=True, text=True, timeout=120, cwd=f.parent)
    out = (r.stdout + r.stderr).strip()
    last = out.splitlines()[-1] if out else "(no output)"
    if r.returncode != 0 or last != "[OK] 9/9 checks passed.":
        problems.append(f"{rel}: exit {r.returncode} / last line {last!r}")
    else:
        ok_notes.append(f"{rel}: 9/9")

    questions = re.findall(r'print\(\s*f?["\']((?:မေး|Q)\d?[^"\']{0,90})', code)
    per_module.setdefault(f.parent.name, []).append((str(rel), questions))

# duplicate quiz text inside a module
for module, entries in per_module.items():
    seen: dict[str, str] = {}
    for rel, qs in entries:
        for q in qs:
            key = re.sub(r"\s+", " ", q)[:60]
            if key in seen:
                problems.append(f"{module}: quiz question repeated in {rel} and {seen[key]}: {key!r}")
            seen[key] = rel

print(f"labs found: {len(files)} in {len(per_module)} module dirs")
print(f"labs passing 9/9: {len(ok_notes)}")
if problems:
    print(f"\nPROBLEMS ({len(problems)}):")
    for p in problems[:60]:
        print("  -", p)
    sys.exit(1)
print("\nOK — all 20 combined labs verified (3 parts, 9 checks each)")
