#!/usr/bin/env python3
"""Run every course verifier in order; exit non-zero if any fails."""
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
COURSES = ["python", "math", "ml", "js", "mcp"]


def main() -> int:
    failed = []
    for c in COURSES:
        course_dir = ROOT / "courses" / c
        print(f"\n===== {c} =====", flush=True)
        if c == "python":
            # This course has its own lab runner + generic build verifier.
            r = subprocess.run([sys.executable, "run_all_labs.py"], cwd=course_dir)
            if r.returncode != 0:
                failed.append(c)
                continue
            r = subprocess.run(
                [sys.executable, "scripts/verify_course_build.py", "--repo", "."], cwd=course_dir
            )
            if r.returncode != 0:
                failed.append(c)
            continue
        r = subprocess.run([sys.executable, "verify_course.py"], cwd=course_dir)
        if r.returncode != 0:
            failed.append(c)
    # Math has extra verifiers for the interactivity layer (TLDR / drills / SYMBOLS)
    # and for the 20 combined labs (exercise + answer + quiz).
    print("\n===== math interactivity =====", flush=True)
    r = subprocess.run([sys.executable, "scripts/verify_interactive_layer.py"], cwd=ROOT)
    if r.returncode != 0:
        failed.append("math-interactive")
    print("\n===== math labs (20) =====", flush=True)
    r = subprocess.run([sys.executable, "scripts/verify_labs.py"], cwd=ROOT)
    if r.returncode != 0:
        failed.append("math-labs")
    # JS Part 2 has an extra verifier.
    print("\n===== js part2 =====", flush=True)
    r = subprocess.run([sys.executable, "scripts/verify_part2.py"], cwd=ROOT / "courses" / "js")
    if r.returncode != 0:
        failed.append("js-part2")
    print()
    if failed:
        print(f"[FAIL] {', '.join(failed)}")
        return 1
    print("[SUCCESS] all course verifiers passed")
    return 0


if __name__ == "__main__":
    sys.exit(main())