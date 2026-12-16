#!/usr/bin/env python3
"""Run every module's lab.py (offline, deterministic) and summarise the result.

    python3 run_all_labs.py                 # all 9 modules
    python3 run_all_labs.py --module 01 -v  # one module, show its output
"""
from __future__ import annotations

import argparse
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent


def module_dirs():
    return sorted(d for d in (ROOT / "modules").iterdir() if d.is_dir() and d.name[:2].isdigit())


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--module", help="module number or prefix, e.g. 03")
    ap.add_argument("--verbose", "-v", action="store_true")
    args = ap.parse_args()
    dirs = module_dirs()
    if args.module:
        dirs = [d for d in dirs if d.name.startswith(args.module) or d.name.startswith(args.module.zfill(2))]
        if not dirs:
            print(f"no module matches {args.module!r}")
            return 2
    total = passed = 0
    for d in dirs:
        lab = d / "lab.py"
        total += 1
        if not lab.is_file():
            print(f"[FAIL] {d.name} — lab.py is missing")
            continue
        r = subprocess.run([sys.executable, str(lab)], capture_output=True, text=True, timeout=120)
        ok = r.returncode == 0 and "[PASS] All 4/4 exercises passed successfully." in r.stdout
        if ok:
            passed += 1
            print(f"[PASS] {d.name}")
        else:
            print(f"[FAIL] {d.name} — exit {r.returncode}")
            print((r.stdout + r.stderr)[-800:])
        if args.verbose and r.stdout.strip():
            print("  " + r.stdout.strip().replace("\n", "\n  "))
    print(f"\n{passed}/{total} module(s) passed")
    if passed == total:
        print("[SUCCESS] all labs passed")
        return 0
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
