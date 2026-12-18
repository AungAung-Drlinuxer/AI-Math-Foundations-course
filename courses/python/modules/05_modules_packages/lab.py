"""Module 05 lab — modules, packages and the standard library.

Run: python3 modules/05_modules_packages/lab.py
"""

from __future__ import annotations

import importlib
import importlib.util
import json
import math
import random
import subprocess
import sys
import tempfile
import textwrap
from collections import Counter
from datetime import date, timedelta
from itertools import accumulate, islice
from pathlib import Path


def _write(path: Path, text: str) -> Path:
    """Write text to path, creating parent directories first."""
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")
    return path


def exercise_1() -> None:
    """EX_1 — call functions of a built-in module through plain import."""
    values = {
        "sqrt": math.sqrt(16),
        "gcd": math.gcd(48, 18),
        "ceil": math.ceil(2.1),
        "isclose": math.isclose(0.1 + 0.2, 0.3),
    }
    print(f"[EX_1] math.sqrt(16)={values['sqrt']} gcd={values['gcd']} "
          f"ceil={values['ceil']} isclose={values['isclose']}")
    assert values == {"sqrt": 4.0, "gcd": 6, "ceil": 3, "isclose": True}
    assert math.__name__ == "math"
    print("[PASS] EX_1")


def exercise_2() -> None:
    """EX_2 — from-import, alias and the module cache."""
    from math import hypot as _hypot

    import math as m

    direct = _hypot(3, 4)
    aliased = m.hypot(3, 4)
    cached = importlib.import_module("math") is math
    print(f"[EX_2] hypot via from-import={direct} via alias={aliased} "
          f"same module object={cached}")
    assert direct == aliased == 5.0
    assert cached is True
    assert "hypot" not in dir(__builtins__)
    print("[PASS] EX_2")


def exercise_3() -> None:
    """EX_3 — create a module file and load it by path."""
    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp)
        source = _write(
            root / "geometry.py",
            textwrap.dedent(
                '''\
                """Small geometry helper module."""

                PI = 3.14159


                def area_circle(radius):
                    return round(PI * radius ** 2, 2)
                '''
            ),
        )
        spec = importlib.util.spec_from_file_location("geometry", source)
        assert spec is not None and spec.loader is not None
        module = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(module)
        print(f"[EX_3] geometry.area_circle(2)={module.area_circle(2)} "
              f"geometry.PI={module.PI}")
        assert module.area_circle(2) == 12.57
        assert module.area_circle(1) == 3.14
        assert module.PI == 3.14159
    print("[PASS] EX_3")


def exercise_4() -> None:
    """EX_4 — build a package with __init__.py and import it."""
    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp)
        package = root / "toolbox"
        _write(
            package / "__init__.py",
            'from .maths import addition\n'
            'from .text import shout\n'
            '\n'
            '__all__ = ["addition", "shout"]\n',
        )
        _write(package / "maths.py", "def addition(a, b):\n    return a + b\n")
        _write(package / "text.py", "def shout(text):\n    return text.upper() + '!'\n")

        sys.path.insert(0, tmp)
        try:
            toolbox = importlib.import_module("toolbox")
            maths = importlib.import_module("toolbox.maths")

            print(f"[EX_4] addition(2,3)={toolbox.addition(2, 3)} "
                  f"shout('hi')={toolbox.shout('hi')} exported={toolbox.__all__}")
            assert toolbox.addition(2, 3) == 5
            assert maths.addition(7, 8) == 15
            assert toolbox.shout("hi") == "HI!"
            assert toolbox.__all__ == ["addition", "shout"]
            assert toolbox.__name__ == "toolbox"
            assert toolbox.__file__ is not None and toolbox.__file__.endswith("__init__.py")
        finally:
            if tmp in sys.path:
                sys.path.remove(tmp)
            for name in [n for n in sys.modules if n == "toolbox" or n.startswith("toolbox.")]:
                del sys.modules[name]
    print("[PASS] EX_4")


def exercise_5() -> None:
    """EX_5 — the __main__ guard keeps import side effects away."""
    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp)
        script = _write(
            root / "greeter.py",
            textwrap.dedent(
                '''\
                def greet(name):
                    return f"Hello, {name}!"


                if __name__ == "__main__":
                    print(greet("learner"))
                '''
            ),
        )
        spec = importlib.util.spec_from_file_location("greeter", script)
        assert spec is not None and spec.loader is not None
        module = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(module)
        result = subprocess.run(
            [sys.executable, script.name],
            cwd=tmp,
            capture_output=True,
            text=True,
            check=True,
        )
        print(f"[EX_5] imported quietly, run as script stdout={result.stdout.strip()!r}")
        assert module.greet("learner") == "Hello, learner!"
        assert module.__name__ == "greeter"
        assert result.stdout == "Hello, learner!\n"
    print("[PASS] EX_5")


def exercise_6() -> None:
    """EX_6 — json, collections, datetime, itertools and seeded random."""
    payload = {"course": "Python Bootcamp", "module": 5, "topics": ["modules", "packages"]}
    encoded = json.dumps(payload, sort_keys=True)
    restored = json.loads(encoded)
    counts = Counter("mississippi").most_common(2)
    start = date(2026, 12, 6)
    deadline = start + timedelta(days=10)
    random.seed(42)
    picks = [random.randint(1, 6) for _ in range(3)]
    totals = list(accumulate([1, 2, 3, 4]))
    head = list(islice(iter(range(10)), 3))
    print(f"[EX_6] json={encoded}")
    print(f"[EX_6] counter={counts} deadline={deadline} seeded={picks} "
          f"accumulate={totals} islice={head}")
    assert restored == payload
    assert counts == [("i", 4), ("s", 4)]
    assert deadline == date(2026, 12, 16)
    assert picks == [6, 1, 1]
    assert totals == [1, 3, 6, 10]
    assert head == [0, 1, 2]
    print("[PASS] EX_6")


def main() -> int:
    failures = 0
    for job in (exercise_1, exercise_2, exercise_3, exercise_4, exercise_5, exercise_6):
        try:
            job()
        except AssertionError as error:
            failures += 1
            print(f"[FAIL] {job.__name__}: {error}")
    if failures:
        print(f"[FAIL] {failures} exercise(s) did not pass.")
        return 1
    print(f"[PASS] All 6/6 exercises passed successfully.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
