#!/usr/bin/env python3
"""Module 00 lab — JavaScript Foundations course setup, simulated offline.

Standard library only, no network, deterministic. Run:
    python3 modules/00_getting_started/lab.py
"""
from __future__ import annotations

import json
from pathlib import Path


def exercise_1() -> None:
    """Course inventory: 6 modules, 30 lessons, 24 exercises, 6 labs."""
    plan = {
        "00_getting_started": 5,
        "01_runtime_and_syntax": 5,
        "02_control_flow_and_functions": 5,
        "03_data_and_objects": 5,
        "04_async_javascript": 5,
        "05_modern_patterns": 5,
    }
    modules = len(plan)
    lessons = sum(plan.values())
    exercises = modules * 4
    labs = modules
    assert modules == 6
    assert lessons == 30
    assert exercises == 24
    assert labs == 6
    print(f"  modules: {modules}, lessons: {lessons} (25 source + 5 intro)")
    print(f"  exercises: {exercises}, labs: {labs}")
    print("[OK] exercise_1 — course inventory passed")


def exercise_2() -> None:
    """Learning path: every module depends on the previous one; MCP follows 05."""
    modules = [
        "00_getting_started",
        "01_runtime_and_syntax",
        "02_control_flow_and_functions",
        "03_data_and_objects",
        "04_async_javascript",
        "05_modern_patterns",
    ]
    # prerequisites[i] = modules that must be completed before modules[i]
    prerequisites = {modules[i]: modules[:i] for i in range(len(modules))}
    completed: list[str] = []
    order: list[str] = []
    remaining = list(modules)
    while remaining:
        ready = [m for m in remaining if all(p in completed for p in prerequisites[m])]
        assert ready, "dependency cycle detected"
        nxt = ready[0]
        order.append(nxt)
        completed.append(nxt)
        remaining.remove(nxt)
    assert order == modules
    assert prerequisites["05_modern_patterns"] == modules[:5]
    next_course = "MCP Full Course: Build AI Apps with TypeScript (module 01_prerequisites)"
    print(f"  order: {' -> '.join(m.split('_')[0] for m in order)}")
    print(f"  after 05: {next_course}")
    print("[OK] exercise_2 — learning path passed")


def exercise_3() -> None:
    """Environment requirements: minimum Node version and built-in APIs."""
    minimum_major = 18  # fetch and structuredClone are built in from Node 18
    samples = ["v16.20.2", "v18.20.4", "v20.11.1", "v26.10.0"]
    for version in samples:
        major = int(version.lstrip("v").split(".")[0])
        ok = major >= minimum_major
        expected = version != "v16.20.2"
        assert ok is expected
        print(f"  {version}: {'OK' if ok else 'TOO OLD'} (major {major})")
    builtins = {"fetch", "structuredClone", "setTimeout"}
    assert builtins == {"fetch", "structuredClone", "setTimeout"}
    print(f"  built-in APIs needed: {', '.join(sorted(builtins))}")
    print("[OK] exercise_3 — environment requirements passed")


def exercise_4() -> None:
    """Source code setup: package.json with type=module and zero dependencies."""
    pkg_text = """{
  "name": "js-foundations-01",
  "private": true,
  "version": "1.0.0",
  "type": "module"
}"""
    pkg = json.loads(pkg_text)
    assert pkg["type"] == "module"
    assert pkg.get("dependencies", {}) == {}
    assert pkg["private"] is True
    module_dir = Path(__file__).resolve().parent
    code_dir = module_dir.parent / "01_runtime_and_syntax" / "code"
    pkg_file = code_dir / "package.json"
    assert pkg_file.is_file(), "module 01 code/package.json must exist"
    real = json.loads(pkg_file.read_text())
    assert real["type"] == "module"
    src_files = sorted(p.name for p in (code_dir / "src").glob("*.js"))
    assert len(src_files) >= 2, "module 01 needs at least 2 src/*.js files"
    assert "hello.js" in src_files and "calculator.js" in src_files
    print(f"  package.json: name={pkg['name']}, type={pkg['type']}, dependencies=0")
    print(f"  module 01 code/src files: {len(src_files)} ({', '.join(src_files)})")
    print("[OK] exercise_4 — source code setup passed")


def main() -> None:
    exercise_1()
    exercise_2()
    exercise_3()
    exercise_4()
    print("[PASS] All 4/4 exercises passed successfully.")


if __name__ == "__main__":
    main()
