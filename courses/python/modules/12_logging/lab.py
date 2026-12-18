#!/usr/bin/env python3
"""Module 12 lab — levels, formatters, handlers, propagation.

All log files live in a TemporaryDirectory that is removed at the end, and no
temporary path is printed, so stdout is identical on every run.
"""
from __future__ import annotations

import io
import logging
import os
import tempfile
import time
from logging.handlers import RotatingFileHandler


def _fresh_logger(name: str, level: int = logging.DEBUG) -> logging.Logger:
    """Return a logger with no handlers of its own and no ancestor output."""
    logger = logging.getLogger(name)
    logger.handlers.clear()
    logger.propagate = False
    logger.setLevel(level)
    return logger


def exercise_1() -> None:
    """Filter records by level before they reach the handler."""
    stream = io.StringIO()
    handler = logging.StreamHandler(stream)
    handler.setFormatter(logging.Formatter("%(levelname)s"))

    logger = _fresh_logger("lab.levels", logging.WARNING)
    logger.addHandler(handler)

    logger.debug("debug message")
    logger.info("info message")
    logger.warning("warning message")
    logger.error("error message")
    logger.critical("critical message")

    levels = stream.getvalue().splitlines()
    assert levels == ["WARNING", "ERROR", "CRITICAL"], levels
    print("[PASS] EX_1 WARNING level let 3 of 5 records through")


def exercise_2() -> None:
    """Build a formatted line from a LogRecord with a fixed timestamp."""
    formatter = logging.Formatter(
        "%(asctime)s|%(name)s|%(levelname)s|%(message)s",
        datefmt="%Y-%m-%d %H:%M:%S",
    )
    formatter.converter = time.gmtime

    record = logging.LogRecord(
        "app.db", logging.INFO, "db.py", 42,
        "row inserted: %s", ("id=7",), None,
    )
    record.created = 1700000000.0

    line = formatter.format(record)
    assert line == "2023-11-14 22:13:20|app.db|INFO|row inserted: id=7", line
    print("[PASS] EX_2 formatter produced name, level and message fields")


def exercise_3() -> None:
    """Write only WARNING and above to a file handler."""
    with tempfile.TemporaryDirectory() as tmp:
        path = os.path.join(tmp, "run.log")
        handler = logging.FileHandler(path, encoding="utf-8")
        handler.setLevel(logging.WARNING)
        handler.setFormatter(logging.Formatter("%(levelname)s|%(message)s"))

        logger = _fresh_logger("lab.file")
        logger.addHandler(handler)

        logger.info("starting")
        logger.warning("disk 91% full")
        logger.error("write failed")
        handler.close()

        with open(path, encoding="utf-8") as fp:
            lines = fp.read().splitlines()

        assert lines == ["WARNING|disk 91% full", "ERROR|write failed"], lines
        assert handler.level == logging.WARNING
        logger.removeHandler(handler)
    print("[PASS] EX_3 file handler kept 2 of 3 records at level 30")


def exercise_4() -> None:
    """Rotate a log file once it passes maxBytes."""
    with tempfile.TemporaryDirectory() as tmp:
        path = os.path.join(tmp, "rotate.log")
        handler = RotatingFileHandler(path, maxBytes=250, backupCount=2,
                                      encoding="utf-8")
        handler.setFormatter(logging.Formatter("%(message)s"))

        logger = _fresh_logger("lab.rotate", logging.INFO)
        logger.addHandler(handler)
        for i in range(1, 9):
            logger.info("record %02d " % i + "x" * 40)
        handler.close()
        logger.removeHandler(handler)

        files = [n for n in os.listdir(tmp) if n.startswith("rotate.log")]
        assert len(files) == 2, len(files)
    print("[PASS] EX_4 rotating handler produced 2 files and kept backups")


def exercise_5() -> None:
    """Show that propagate controls whether a parent handler sees the record."""
    stream = io.StringIO()
    handler = logging.StreamHandler(stream)
    handler.setFormatter(logging.Formatter("%(name)s|%(message)s"))

    parent = _fresh_logger("lab.shop")
    parent.addHandler(handler)

    child = logging.getLogger("lab.shop.cart")
    child.handlers.clear()
    child.setLevel(logging.DEBUG)
    child.propagate = True

    child.info("item added")
    after_propagate = len(stream.getvalue().splitlines())

    child.propagate = False
    child.addHandler(logging.NullHandler())
    child.warning("coupon rejected")
    after_block = len(stream.getvalue().splitlines())

    assert after_propagate == 1, after_propagate
    assert after_block == 1, after_block
    parent.removeHandler(handler)
    print("[PASS] EX_5 child record reached parent once, then stopped")


def exercise_6() -> None:
    """Send two named loggers into one file and parse the lines back."""
    with tempfile.TemporaryDirectory() as tmp:
        path = os.path.join(tmp, "multi.log")
        handler = logging.FileHandler(path, encoding="utf-8")
        handler.setFormatter(logging.Formatter("%(name)s|%(levelname)s|%(message)s"))

        api = _fresh_logger("api")
        worker = _fresh_logger("worker")
        api.addHandler(handler)
        worker.addHandler(handler)

        api.info("request ok")
        worker.error("job failed")
        handler.close()
        api.removeHandler(handler)
        worker.removeHandler(handler)

        with open(path, encoding="utf-8") as fp:
            lines = fp.read().splitlines()

        assert len(lines) == 2, lines
        parsed = [tuple(line.split("|")) for line in lines]
        assert parsed == [("api", "INFO", "request ok"),
                          ("worker", "ERROR", "job failed")], parsed
    print("[PASS] EX_6 two loggers wrote 2 records into one file")


def main() -> int:
    exercise_1()
    exercise_2()
    exercise_3()
    exercise_4()
    exercise_5()
    exercise_6()
    print(f"[PASS] All 6/6 exercises passed successfully.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
