#!/usr/bin/env python3
"""Module 00 — Getting Started lab (standard library only, offline, deterministic).

Exercise 1: environment version check logic (Node major version + pinned tools)
Exercise 2: module dependency order (topological sort + cycle detection)
Exercise 3: project mapping (Calculator / Secure Notes / Bookfinder -> modules)
Exercise 4: course structure completeness check (file inventory per module)

Run: python3 modules/00_getting_started/lab.py
"""

import json

REQUIRED_NODE_MAJOR = 26
PINNED_TOOLS = {
    "@modelcontextprotocol/sdk": "1.32.2",
    "express": "5.3.0",
    "zod": "3.25.76",
    "tsx": "4.23.16",
    "typescript": "5.9.3",
}


def exercise_1() -> None:
    """Node version string parse + major check + pin table validation."""
    def node_ok(version: str) -> bool:
        major = int(version.split(".")[0])
        return major >= REQUIRED_NODE_MAJOR

    samples = {"26.10.0": True, "27.0.1": True, "22.11.0": False, "18.20.4": False}
    for ver, expected in samples.items():
        got = node_ok(ver)
        assert got is expected, f"node check wrong for {ver}"
        print(f"  node v{ver}: required major >= {REQUIRED_NODE_MAJOR} -> {'OK' if got else 'FAIL'}")
    # pin table သည် version string သုံးပိုင်း (major.minor.patch) ဖြစ်ရမည်
    for tool, ver in PINNED_TOOLS.items():
        parts = ver.split(".")
        assert len(parts) == 3 and all(p.isdigit() for p in parts), f"bad pin {tool}@{ver}"
    print(f"  pins validated: {json.dumps(PINNED_TOOLS)}")
    print("[OK] exercise_1 — environment version check passed")


DEPENDENCIES = {
    "00": [],
    "01": ["00"],
    "02": ["01"],
    "03": ["02"],
    "04": ["03"],
    "05": ["04"],
    "06": ["03"],
    "07": ["05"],
    "08": ["06", "07"],
}


def topo_order(deps: dict[str, list[str]]) -> list[str]:
    done: set[str] = set()
    order: list[str] = []

    def visit(node: str, stack: set[str]) -> None:
        if node in done:
            return
        if node in stack:
            raise ValueError(f"cycle at module {node}")
        stack.add(node)
        for pre in deps.get(node, []):
            visit(pre, stack)
        stack.discard(node)
        done.add(node)
        order.append(node)

    for node in sorted(deps):
        visit(node, set())
    return order


def exercise_2() -> None:
    order = topo_order(DEPENDENCIES)
    assert order == ["00", "01", "02", "03", "04", "05", "06", "07", "08"], order
    # prerequisite တိုင်းသည် dependent မတိုင်မီ ပြီးရမည်
    pos = {m: i for i, m in enumerate(order)}
    for mod, pres in DEPENDENCIES.items():
        for pre in pres:
            assert pos[pre] < pos[mod], f"{pre} must come before {mod}"
    print(f"  order: {' -> '.join(order)}")
    # cycle ပါသည့် graph ကို detect လုပ်ရမည်
    cyclic = {"A": ["B"], "B": ["C"], "C": ["A"]}
    try:
        topo_order(cyclic)
        raise AssertionError("cycle not detected")
    except ValueError as exc:
        print(f"  cycle detection: {exc}")
    print("[OK] exercise_2 — module dependency order passed")


PROJECTS = {
    "Calculator": ["03"],
    "Secure Notes": ["04", "05"],
    "Bookfinder": ["06", "07", "08"],
}
MODULES = list(DEPENDENCIES)


def exercise_3() -> None:
    # project တိုင်း၏ module များသည် course ထဲတွင် ရှိရမည်၊ ထပ်နေခြင်း မရှိရ
    covered: list[str] = []
    for project, mods in PROJECTS.items():
        for m in mods:
            assert m in MODULES, f"unknown module {m} in {project}"
        covered.extend(mods)
        print(f"  project {project}: modules {','.join(mods)}")
    assert len(covered) == len(set(covered)), "module assigned to two projects"
    # project မဟုတ်သည့် module များသည် အခြေခံ/protocol သင်ခန်းစာများ ဖြစ်ရမည်
    foundation = sorted(set(MODULES) - set(covered))
    assert foundation == ["00", "01", "02"], foundation
    print(f"  foundation modules (no project): {','.join(foundation)}")
    print("[OK] exercise_3 — project mapping passed")


MODULE_FILES = ["README.md", "explanation.md", "exercise.md", "solution.md", "lab.py", "vocabulary.md", "quiz.md"]


def exercise_4() -> None:
    # module တိုင်း၏ ဖိုင်စာရင်း simulate — 00 တွင် code/ မလို၊ 01-08 တွင် လိုသည်
    def required_files(module: str) -> list[str]:
        files = list(MODULE_FILES)
        if module != "00":
            files += ["code/package.json", "code/tsconfig.json"]
        return files

    simulated = {m: required_files(m) for m in MODULES}
    assert len(simulated["00"]) == 7
    for m in MODULES[1:]:
        assert len(simulated[m]) == 9, m
    total = sum(len(v) for v in simulated.values())
    assert total == 7 + 8 * 9 == 79, total
    print(f"  module 00 files: {len(simulated['00'])} (no code/ folder)")
    print(f"  modules 01-08 files: 9 each (7 docs + code/package.json + code/tsconfig.json)")
    print(f"  total required files: {total}")
    print("[OK] exercise_4 — course structure completeness passed")


def main() -> None:
    for fn in (exercise_1, exercise_2, exercise_3, exercise_4):
        fn()
    print("[PASS] All 4/4 exercises passed successfully.")


if __name__ == "__main__":
    main()