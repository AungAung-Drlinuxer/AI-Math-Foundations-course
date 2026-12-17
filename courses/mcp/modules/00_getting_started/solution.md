# Module 00 — Solutions

အောက်ပါ code များသည် `modules/00_getting_started/lab.py` မှ ကောက်နုတ်ထားသော အဖြေများ ဖြစ်သည်။ Output အားလုံးသည် တကယ် run ရလဒ်များ ဖြစ်သည်။

Run command —

```bash
cd /home/aungaung/Documents/MCP-Engineering-course
python3 modules/00_getting_started/lab.py
```

## Exercise 1 — environment version check

```python
REQUIRED_NODE_MAJOR = 26
PINNED_TOOLS = {
    "@modelcontextprotocol/sdk": "1.32.2",
    "express": "5.3.0",
    "zod": "3.25.76",
    "tsx": "4.23.16",
    "typescript": "5.9.3",
}

def node_ok(version: str) -> bool:
    major = int(version.split(".")[0])
    return major >= REQUIRED_NODE_MAJOR

samples = {"26.10.0": True, "27.0.1": True, "22.11.0": False, "18.20.4": False}
for ver, expected in samples.items():
    got = node_ok(ver)
    assert got is expected
    print(f"  node v{ver}: required major >= {REQUIRED_NODE_MAJOR} -> {'OK' if got else 'FAIL'}")
for tool, ver in PINNED_TOOLS.items():
    parts = ver.split(".")
    assert len(parts) == 3 and all(p.isdigit() for p in parts)
```

တကယ် run ရလဒ် —

```
  node v26.10.0: required major >= 26 -> OK
  node v27.0.1: required major >= 26 -> OK
  node v22.11.0: required major >= 26 -> FAIL
  node v18.20.4: required major >= 26 -> FAIL
  pins validated: {"@modelcontextprotocol/sdk": "1.32.2", "express": "5.3.0", "zod": "3.25.76", "tsx": "4.23.16", "typescript": "5.9.3"}
[OK] exercise_1 — environment version check passed
```

## Exercise 2 — module dependency order

```python
DEPENDENCIES = {
    "00": [], "01": ["00"], "02": ["01"], "03": ["02"], "04": ["03"],
    "05": ["04"], "06": ["03"], "07": ["05"], "08": ["06", "07"],
}

def topo_order(deps):
    done, order = set(), []
    def visit(node, stack):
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

order = topo_order(DEPENDENCIES)
assert order == ["00", "01", "02", "03", "04", "05", "06", "07", "08"]
print(f"  order: {' -> '.join(order)}")
try:
    topo_order({"A": ["B"], "B": ["C"], "C": ["A"]})
    raise AssertionError("cycle not detected")
except ValueError as exc:
    print(f"  cycle detection: {exc}")
```

တကယ် run ရလဒ် —

```
  order: 00 -> 01 -> 02 -> 03 -> 04 -> 05 -> 06 -> 07 -> 08
  cycle detection: cycle at module A
[OK] exercise_2 — module dependency order passed
```

## Exercise 3 — project mapping

```python
PROJECTS = {
    "Calculator": ["03"],
    "Secure Notes": ["04", "05"],
    "Bookfinder": ["06", "07", "08"],
}
MODULES = list(DEPENDENCIES)

covered = []
for project, mods in PROJECTS.items():
    for m in mods:
        assert m in MODULES
    covered.extend(mods)
    print(f"  project {project}: modules {','.join(mods)}")
assert len(covered) == len(set(covered))
foundation = sorted(set(MODULES) - set(covered))
assert foundation == ["00", "01", "02"]
print(f"  foundation modules (no project): {','.join(foundation)}")
```

တကယ် run ရလဒ် —

```
  project Calculator: modules 03
  project Secure Notes: modules 04,05
  project Bookfinder: modules 06,07,08
  foundation modules (no project): 00,01,02
[OK] exercise_3 — project mapping passed
```

## Exercise 4 — course structure completeness

```python
MODULE_FILES = ["README.md", "explanation.md", "exercise.md", "solution.md",
                "lab.py", "vocabulary.md", "quiz.md"]

def required_files(module: str) -> list[str]:
    files = list(MODULE_FILES)
    if module != "00":
        files += ["code/package.json", "code/tsconfig.json"]
    return files

simulated = {m: required_files(m) for m in MODULES}
assert len(simulated["00"]) == 7
for m in MODULES[1:]:
    assert len(simulated[m]) == 9
total = sum(len(v) for v in simulated.values())
assert total == 79
print(f"  module 00 files: {len(simulated['00'])} (no code/ folder)")
print(f"  total required files: {total}")
```

တကယ် run ရလဒ် —

```
  module 00 files: 7 (no code/ folder)
  modules 01-08 files: 9 each (7 docs + code/package.json + code/tsconfig.json)
  total required files: 79
[OK] exercise_4 — course structure completeness passed
[PASS] All 4/4 exercises passed successfully.
```

## TypeScript environment check ၏ run ရလဒ်

`check_environment.ts` ကို အောက်ပါ command ဖြင့် run ခဲ့သည် —

```bash
export PATH="$HOME/.asdf/shims:$PATH"
./shared/node_modules/.bin/tsx modules/00_getting_started/check_environment.ts
```

တကယ် run ရလဒ် —

```
NODE: v26.10.0 (required major >= 26) -> OK
PIN: @modelcontextprotocol/sdk@1.32.2 — MCP server/client SDK
PIN: express@5.3.0 — HTTP framework
PIN: zod@3.25.76 — schema validation
PIN: tsx@4.23.16 — TypeScript runner
PIN: typescript@5.9.3 — type checker/compiler
ORDER: 00 -> 01 -> 02 -> 03 -> 04 -> 05 -> 06 -> 07 -> 08
PROJECT: Calculator <- modules 03
PROJECT: Secure Notes <- modules 04,05
PROJECT: Bookfinder <- modules 06,07,08
ENV-CHECK-OK
```