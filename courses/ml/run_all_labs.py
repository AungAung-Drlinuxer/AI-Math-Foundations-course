#!/usr/bin/env python3
"""Run every lab in the course; report pass/fail per module.

    python3 run_all_labs.py
"""
from __future__ import annotations

import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent


def main() -> int:
    mods = sorted(p for p in (ROOT / "modules").iterdir() if p.is_dir())
    failed = []
    for mod in mods:
        lab = mod / "lab.py"
        if not lab.is_file():
            failed.append(mod.name)
            print(f"[SKIP] {mod.name}: lab.py missing")
            continue
        r = subprocess.run([sys.executable, str(lab)], capture_output=True, text=True, timeout=300)
        ok = r.returncode == 0 and "[PASS] All 4/4 exercises passed successfully." in r.stdout
        print(f"[{'PASS' if ok else 'FAIL'}] {mod.name}")
        if not ok:
            failed.append(mod.name)
            print(r.stdout[-800:])
            print(r.stderr[-800:])
    print(f"\n{len(mods) - len(failed)}/{len(mods)} module(s) passed")
    if failed:
        print("[FAIL] modules:", ", ".join(failed))
        return 1
    print("[SUCCESS] all labs passed")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
