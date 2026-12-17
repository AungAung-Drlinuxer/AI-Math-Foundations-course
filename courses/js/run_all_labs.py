#!/usr/bin/env python3
"""Run every module's lab (offline, deterministic) and summarise the result.

Part 1 (00–05): lab.py — python3, expects '[PASS] All 4/4 exercises passed successfully.'
Part 2 (06–20): lab.ts — node (v26 native type stripping), expects '[PASS] All 6/6 ...'

    python3 run_all_labs.py                 # all 21 modules
    python3 run_all_labs.py --module 03 -v  # one module, show its output
"""
from __future__ import annotations

import argparse
import re
import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
PASS_RE = re.compile(r"\[PASS\] All (\d+)/\1 exercises passed successfully\.")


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
    node = shutil.which("node")
    total = passed = 0
    for d in dirs:
        py, ts = d / "lab.py", d / "lab.ts"
        total += 1
        if py.is_file():
            cmd = [sys.executable, str(py)]
        elif ts.is_file():
            if not node:
                print(f"[FAIL] {d.name} — lab.ts needs node on PATH (asdf shims)")
                continue
            cmd = [node, str(ts)]
        else:
            print(f"[FAIL] {d.name} — lab.py/lab.ts is missing")
            continue
        r = subprocess.run(cmd, capture_output=True, text=True, timeout=180)
        ok = r.returncode == 0 and bool(PASS_RE.search(r.stdout))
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