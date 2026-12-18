"""Module 06 lab — reading, writing and path handling with the standard library.

Run: python3 modules/06_file_handling/lab.py
"""

from __future__ import annotations

import csv
import json
import tempfile
from pathlib import Path


def _write_text(path: Path, text: str) -> Path:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")
    return path


def exercise_1() -> None:
    """EX_1 — write a whole text file and read it back."""
    with tempfile.TemporaryDirectory() as tmp:
        path = Path(tmp) / "notes.txt"
        with open(path, "w", encoding="utf-8") as handle:
            written = handle.write("line one\nline two\n")
        with open(path, "r", encoding="utf-8") as handle:
            content = handle.read()
        print(f"[EX_1] wrote {written} characters, read back {len(content)} characters, "
              f"size {path.stat().st_size} bytes")
        print(f"[EX_1] content={content!r}")
        assert written == 18
        assert content == "line one\nline two\n"
        assert path.stat().st_size == 18
    print("[PASS] EX_1")


def exercise_2() -> None:
    """EX_2 — read line by line, then with readlines and readline."""
    with tempfile.TemporaryDirectory() as tmp:
        path = _write_text(
            Path(tmp) / "report.txt",
            "alpha 10\nbeta 20\ngamma 30\ndelta 40\n",
        )
        streamed = []
        with open(path, "r", encoding="utf-8") as handle:
            for line in handle:
                streamed.append(line.strip())
        with open(path, "r", encoding="utf-8") as handle:
            first = handle.readline().strip()
            rest = [row.strip() for row in handle.readlines()]
        with open(path, "r", encoding="utf-8") as handle:
            total = sum(int(row.split()[1]) for row in handle)
        print(f"[EX_2] streamed={len(streamed)} first={first!r} rest={len(rest)} total={total}")
        assert streamed == ["alpha 10", "beta 20", "gamma 30", "delta 40"]
        assert first == "alpha 10"
        assert rest == ["beta 20", "gamma 30", "delta 40"]
        assert total == 100
    print("[PASS] EX_2")


def exercise_3() -> None:
    """EX_3 — append mode, w+ with seek, and binary round trip."""
    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp)
        path = root / "journal.txt"
        with open(path, "w", encoding="utf-8") as handle:
            handle.write("first\n")
        with open(path, "a", encoding="utf-8") as handle:
            handle.write("second\n")
        with open(path, "r", encoding="utf-8") as handle:
            appended = handle.read()
        with open(path, "w+", encoding="utf-8") as handle:
            handle.write("alpha\nbeta\n")
            handle.seek(0)
            rewritten = handle.read()
            position = handle.tell()
        binary = root / "sample.bin"
        with open(binary, "wb") as handle:
            handle.write(b"\x00\x01\x02\x03\x04")
        with open(binary, "rb") as handle:
            raw = handle.read()
        print(f"[EX_3] appended={appended!r} rewritten={rewritten!r} "
              f"end position={position} binary={list(raw)}")
        assert appended == "first\nsecond\n"
        assert rewritten == "alpha\nbeta\n"
        assert position == 11
        assert raw == b"\x00\x01\x02\x03\x04"
        assert len(raw) == 5
    print("[PASS] EX_3")


def _count_text(path: Path) -> tuple[int, int, int]:
    """Return (lines, words, characters) of a text file."""
    with open(path, "r", encoding="utf-8") as handle:
        rows = handle.readlines()
    return len(rows), sum(len(row.split()) for row in rows), sum(len(row) for row in rows)


def exercise_4() -> None:
    """EX_4 — copy a text file and count lines, words and characters."""
    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp)
        source = _write_text(
            root / "source.txt",
            "Hello How are you?\nI am good\nKrish is my name\nWelcome to the course\n",
        )
        target = root / "destination.txt"
        with open(source, "r", encoding="utf-8") as reader:
            payload = reader.read()
        with open(target, "w", encoding="utf-8") as writer:
            writer.write(payload)
        lines, words, characters = _count_text(target)
        print(f"[EX_4] copied={target.name} lines={lines} words={words} characters={characters}")
        assert target.read_text(encoding="utf-8") == payload
        assert (lines, words, characters) == (4, 15, 68)
    print("[PASS] EX_4")


def exercise_5() -> None:
    """EX_5 — build and inspect paths with pathlib."""
    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp)
        target = root / "reports" / "2026" / "summary.txt"
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text("ok\n", encoding="utf-8")
        (root / "reports" / "archive").mkdir()
        nested = sorted(child.name for child in (root / "reports").iterdir())
        print(f"[EX_5] name={target.name} stem={target.stem} suffix={target.suffix} "
              f"exists={target.exists()} is_file={target.is_file()} nested={nested}")
        assert target.name == "summary.txt"
        assert target.stem == "summary"
        assert target.suffix == ".txt"
        assert target.exists() and target.is_file()
        assert target.parent.name == "2026"
        assert nested == ["2026", "archive"]
        assert (root / "reports" / "2026" / "missing.txt").exists() is False
    print("[PASS] EX_5")


LOG_LINES = """\
2026-12-01 09:00:00 INFO service started
2026-12-01 09:01:10 WARNING disk 81 percent full
2026-12-01 09:02:35 ERROR upload failed for report.csv
2026-12-01 09:03:00 INFO health check ok
2026-12-01 09:04:42 ERROR retry limit reached
2026-12-01 09:05:15 WARNING slow query 2.4s
"""


def exercise_6() -> None:
    """EX_6 — parse a log file, export CSV and JSON, then read them back."""
    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp)
        log = _write_text(root / "app.log", LOG_LINES)
        levels: dict[str, int] = {}
        errors: list[str] = []
        with open(log, "r", encoding="utf-8") as handle:
            for row in handle:
                parts = row.rstrip("\n").split(" ", 3)
                level, message = parts[2], parts[3]
                levels[level] = levels.get(level, 0) + 1
                if level == "ERROR":
                    errors.append(message)
        summary = {
            "lines": sum(levels.values()),
            "levels": dict(sorted(levels.items())),
            "errors": errors,
        }
        csv_path = root / "levels.csv"
        with open(csv_path, "w", encoding="utf-8", newline="") as handle:
            writer = csv.writer(handle)
            writer.writerow(["level", "count"])
            for level, count in sorted(levels.items()):
                writer.writerow([level, count])
        with open(csv_path, "r", encoding="utf-8", newline="") as handle:
            rows = list(csv.reader(handle))
        json_path = root / "summary.json"
        json_path.write_text(json.dumps(summary, indent=2, sort_keys=True), encoding="utf-8")
        restored = json.loads(json_path.read_text(encoding="utf-8"))
        print(f"[EX_6] levels={summary['levels']} errors={len(errors)} csv_rows={len(rows)}")
        print(f"[EX_6] restored json lines={restored['lines']} first_error={restored['errors'][0]}")
        assert summary["lines"] == 6
        assert levels == {"INFO": 2, "WARNING": 2, "ERROR": 2}
        assert rows[0] == ["level", "count"]
        assert len(rows) == 4
        assert restored == summary
        assert csv_path.name == "levels.csv" and json_path.name == "summary.json"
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
