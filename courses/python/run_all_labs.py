#!/usr/bin/env python3
"""Run every module lab and print one row per module.

`lab.py` prints its own PASS lines and ends with
`[PASS] All 6/6 exercises passed successfully.` — this runner only aggregates
exit codes, so a failing lab is visible without scrolling through its output.
"""
from __future__ import annotations

import subprocess
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parent


def main() -> int:
    labs = sorted((ROOT / "modules").glob("*/lab.py"))
    if not labs:
        print("no labs found under modules/*/lab.py")
        return 1

    print(f"{'Module':34} {'Status':10} {'Time':>7}")
    print("-" * 54)
    failed = []
    for lab in labs:
        start = time.perf_counter()
        proc = subprocess.run([sys.executable, str(lab)], cwd=str(ROOT),
                              capture_output=True, text=True)
        elapsed = time.perf_counter() - start
        status = "PASS" if proc.returncode == 0 else "FAIL"
        print(f"{lab.parent.name:34} {status:10} {elapsed:6.2f}s")
        if proc.returncode != 0:
            failed.append((lab, proc.stdout, proc.stderr))

    print("-" * 54)
    if failed:
        for lab, out, err in failed:
            print(f"\n=== {lab.parent.name} ===")
            print(out[-1500:])
            print(err[-1500:])
        print(f"\n[FAIL] {len(failed)} of {len(labs)} labs failed")
        return 1

    total = 0
    for lab in labs:
        text = lab.read_text(encoding="utf-8")
        total += text.count("print(\"PASS")
    print(f"[PASS] all {len(labs)} labs passed")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
