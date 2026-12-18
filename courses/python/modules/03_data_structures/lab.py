#!/usr/bin/env python3
"""Module 03 lab — data structures (list, tuple, set, dict).

Run with ``python3 modules/03_data_structures/lab.py``. Standard library only,
deterministic, exits 0 only when all six exercises produce the expected values.
"""

from __future__ import annotations


def exercise_1(prices):
    """Return a new list: items priced 100 or more get a 10% discount."""
    return [round(price * 0.9, 2) if price >= 100 else price for price in prices]


def exercise_2(rows):
    """Sum a list of (name, quantity, unit_price) tuples into two totals."""
    total_units = 0
    total_value = 0
    for _name, quantity, unit_price in rows:
        total_units += quantity
        total_value += quantity * unit_price
    return total_units, round(total_value, 2)


def exercise_3(first, second):
    """Compare two tag lists with set operations and sorted output."""
    left, right = set(first), set(second)
    return {
        "union": sorted(left | right),
        "common": sorted(left & right),
        "only_first": sorted(left - right),
    }


def exercise_4(records):
    """Merge (name, score) records, keeping the highest score per name."""
    best = {}
    for name, score in records:
        best[name] = max(best.get(name, score), score)
    return best


def exercise_5(text):
    """Count lowercased words, keeping only those seen at least twice."""
    counts = {}
    for word in text.lower().split():
        counts[word] = counts.get(word, 0) + 1
    return {word: count for word, count in sorted(counts.items()) if count >= 2}


def exercise_6(inventory, threshold):
    """Split an inventory dict into out-of-stock, low-stock and total units."""
    return {
        "out": sorted(item for item, qty in inventory.items() if qty == 0),
        "low": sorted(item for item, qty in inventory.items() if 0 < qty < threshold),
        "total": sum(inventory.values()),
    }


def _check(label, got, want):
    if got != want:
        raise AssertionError(f"{label}: expected {want!r}, got {got!r}")
    print(f"[PASS] {label}")


def main():
    prices = [50, 120, 99.5, 200]
    original = list(prices)
    _check("EX_1 discount above 100", exercise_1(prices),
           [50, 108.0, 99.5, 180.0])
    _check("EX_1 input untouched", prices, original)
    _check("EX_1 empty list", exercise_1([]), [])

    _check("EX_2 unpack totals",
           exercise_2([("pen", 2, 1.5), ("book", 1, 12.0)]), (3, 15.0))
    _check("EX_2 empty rows", exercise_2([]), (0, 0))
    _check("EX_2 single row", exercise_2([("cup", 4, 2.25)]), (4, 9.0))

    _check("EX_3 tag comparison",
           exercise_3(["python", "data", "python"], ["data", "web"]),
           {"union": ["data", "python", "web"],
            "common": ["data"],
            "only_first": ["python"]})
    _check("EX_3 disjoint sets",
           exercise_3(["a"], ["b"]),
           {"union": ["a", "b"], "common": [], "only_first": ["a"]})
    _check("EX_3 identical sets",
           exercise_3(["x", "y"], ["y", "x"]),
           {"union": ["x", "y"], "common": ["x", "y"], "only_first": []})

    _check("EX_4 highest score wins",
           exercise_4([("a", 10), ("b", 7), ("a", 12)]), {"a": 12, "b": 7})
    _check("EX_4 equal scores",
           exercise_4([("a", 5), ("a", 5)]), {"a": 5})
    _check("EX_4 empty records", exercise_4([]), {})

    _check("EX_5 frequency filter",
           exercise_5("The cat and the dog and the bird"),
           {"and": 2, "the": 3})
    _check("EX_5 no repeats", exercise_5("solo"), {})
    _check("EX_5 case folding",
           exercise_5("Data data DATA other"), {"data": 3})

    stock = {"pen": 0, "book": 3, "bag": 1, "cup": 8}
    _check("EX_6 inventory report",
           exercise_6(stock, 2),
           {"out": ["pen"], "low": ["bag"], "total": 12})
    _check("EX_6 nothing low",
           exercise_6({"a": 5}, 2),
           {"out": [], "low": [], "total": 5})
    _check("EX_6 empty inventory",
           exercise_6({}, 2), {"out": [], "low": [], "total": 0})
    _check("EX_6 input untouched", sorted(stock.items()),
           [("bag", 1), ("book", 3), ("cup", 8), ("pen", 0)])

    print(f"[PASS] All 6/6 exercises passed successfully.")


if __name__ == "__main__":
    main()
