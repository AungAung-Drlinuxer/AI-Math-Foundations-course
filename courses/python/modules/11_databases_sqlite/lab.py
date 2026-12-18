#!/usr/bin/env python3
"""Module 11 lab — SQLite CRUD, parameterized query, transaction.

Every exercise builds its own in-memory database, so nothing touches the disk
and two runs print byte-identical output.
"""
from __future__ import annotations

import sqlite3

BOOKS_SCHEMA = """
CREATE TABLE books (
    id     INTEGER PRIMARY KEY,
    title  TEXT NOT NULL,
    author TEXT,
    year   INTEGER
)
"""


def _books_conn() -> sqlite3.Connection:
    conn = sqlite3.connect(":memory:")
    conn.execute(BOOKS_SCHEMA)
    conn.executemany(
        "INSERT INTO books (title, author, year) VALUES (?, ?, ?)",
        [("Dune", "Frank Herbert", 1965),
         ("Neuromancer", "William Gibson", 1984),
         ("Foundation", "Isaac Asimov", 1951)],
    )
    conn.commit()
    return conn


def exercise_1() -> None:
    """Create a table and insert records with executemany()."""
    conn = sqlite3.connect(":memory:")
    cur = conn.cursor()
    cur.execute(BOOKS_SCHEMA)
    cur.executemany(
        "INSERT INTO books (title, author, year) VALUES (?, ?, ?)",
        [("Dune", "Frank Herbert", 1965),
         ("Neuromancer", "William Gibson", 1984),
         ("Foundation", "Isaac Asimov", 1951)],
    )
    conn.commit()

    cur.execute("SELECT COUNT(*) FROM books")
    count = cur.fetchone()[0]
    assert count == 3, f"expected 3 rows, got {count}"
    cur.execute("SELECT COUNT(*) FROM sqlite_master WHERE type = 'table' AND name = 'books'")
    assert cur.fetchone()[0] == 1
    conn.close()
    print("[PASS] EX_1 created books table with 3 rows")


def exercise_2() -> None:
    """Read with a parameterized WHERE clause and an explicit ORDER BY."""
    conn = _books_conn()
    cur = conn.cursor()

    cur.execute("SELECT title, year FROM books WHERE year > ? ORDER BY year", (1960,))
    rows = cur.fetchall()
    assert rows == [("Dune", 1965), ("Neuromancer", 1984)], rows

    cur.execute("SELECT title FROM books WHERE title = ?", ("Dune",))
    assert cur.fetchone() == ("Dune",)
    cur.execute("SELECT title FROM books WHERE title = ?", ("Missing",))
    assert cur.fetchone() is None
    conn.close()
    print("[PASS] EX_2 parameterized WHERE returned 2 of 3 rows in order")


def exercise_3() -> None:
    """Update one row and confirm the change through rowcount."""
    conn = _books_conn()
    cur = conn.cursor()

    cur.execute("UPDATE books SET year = ? WHERE title = ?", (1966, "Dune"))
    assert cur.rowcount == 1, cur.rowcount
    conn.commit()

    cur.execute("UPDATE books SET year = ? WHERE title = ?", (2000, "Unknown"))
    assert cur.rowcount == 0, cur.rowcount

    cur.execute("SELECT year FROM books WHERE title = ?", ("Dune",))
    assert cur.fetchone()[0] == 1966
    conn.close()
    print("[PASS] EX_3 update touched 1 row, unknown title touched 0")


def exercise_4() -> None:
    """Delete one row and check the table afterwards."""
    conn = _books_conn()
    cur = conn.cursor()

    cur.execute("SELECT COUNT(*) FROM books")
    before = cur.fetchone()[0]

    cur.execute("DELETE FROM books WHERE title = ?", ("Foundation",))
    assert cur.rowcount == 1, cur.rowcount
    conn.commit()

    cur.execute("SELECT COUNT(*) FROM books")
    after = cur.fetchone()[0]
    assert after == before - 1, (before, after)

    cur.execute("SELECT title FROM books WHERE title = ?", ("Foundation",))
    assert cur.fetchone() is None
    conn.close()
    print("[PASS] EX_4 delete removed 1 row, 2 remain")


def exercise_5() -> None:
    """Aggregate sales per region with GROUP BY and SUM."""
    conn = sqlite3.connect(":memory:")
    cur = conn.cursor()
    cur.execute("CREATE TABLE sales (id INTEGER PRIMARY KEY, region TEXT, amount INTEGER)")
    cur.executemany(
        "INSERT INTO sales (region, amount) VALUES (?, ?)",
        [("North", 100), ("South", 200), ("North", 150), ("East", 250), ("South", 50)],
    )
    conn.commit()

    cur.execute("SELECT region, SUM(amount) FROM sales GROUP BY region ORDER BY region")
    totals = dict(cur.fetchall())
    assert totals == {"East": 250, "North": 250, "South": 250}, totals

    cur.execute("SELECT SUM(amount) FROM sales")
    grand = cur.fetchone()[0]
    assert grand == 750 and sum(totals.values()) == 750
    conn.close()
    print("[PASS] EX_5 grouped 5 sales rows into 3 regions, sum 750")


def exercise_6() -> None:
    """Prove that ? blocks injection and that rollback undoes a write."""
    conn = sqlite3.connect(":memory:")
    cur = conn.cursor()
    cur.execute("CREATE TABLE users (id INTEGER PRIMARY KEY, name TEXT)")
    cur.executemany("INSERT INTO users (name) VALUES (?)", [("ann",), ("bob",), ("cid",)])
    conn.commit()

    attack = "x' OR '1'='1"
    cur.execute(f"SELECT COUNT(*) FROM users WHERE name = '{attack}'")
    unsafe = cur.fetchone()[0]
    assert unsafe == 3, unsafe

    cur.execute("SELECT COUNT(*) FROM users WHERE name = ?", (attack,))
    safe = cur.fetchone()[0]
    assert safe == 0, safe

    with conn:
        cur.execute("INSERT INTO users (name) VALUES (?)", ("eve",))
        conn.rollback()

    cur.execute("SELECT COUNT(*) FROM users")
    after_rollback = cur.fetchone()[0]
    assert after_rollback == 3, after_rollback
    conn.close()
    print(f"[PASS] EX_6 injection returns {unsafe} rows as text, {safe} as parameter, rollback kept 3")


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
