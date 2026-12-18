"""Module 00, lab 1 — sum, mean and shapes: လေ့ကျင့်ခန်း → အဖြေ → quiz.

run: python3 labs/00_start_here/01_sum_mean_and_shapes.py
"""

import math
import random

# ကျပန်းကိန်းများကို seed 42 ရှိသည့် instance တစ်ခုတည်းမှ ထုတ်သဖြင့် run တိုင်း တူညီသည်။
rng = random.Random(42)


# --- ပိုင်း ၁ — လေ့ကျင့်ခန်း ---


def sigma(n: int) -> int:
    r"""$\sum_{i=1}^{n} i$ ကို for loop ဖြင့် ပေါင်းသည်။"""
    total = 0
    for i in range(1, n + 1):
        total += i
    return total


def exercise_1() -> bool:
    r"""$\sum_{i=1}^{5} i$ ကို loop ဖြင့် တွက်ပါ။ မျှော်မှန်းရလဒ် 15 ဖြစ်သည်။"""
    value = sigma(5)
    print(f"exercise 1: loop sum i = 1..5 -> {value}")
    # -> 15
    return value == 15


def exercise_2() -> bool:
    """ကိန်းစာရင်း [2, 4, 6, 8, 10] ၏ mean ကို တွက်ပါ။ mean သည် 6.0 ဖြစ်သည်။"""
    data = [2, 4, 6, 8, 10]
    mean = sum(data) / len(data)
    print(f"exercise 2: data = {data}, mean = {mean}")
    # -> 6.0
    return abs(mean - 6.0) < 1e-12


def exercise_3() -> bool:
    """ကိန်း 6 ခုကို row 2 ခု၊ column 3 ခုအဖြစ် စီပါ။ shape သည် (2, 3) ဖြစ်သည်။"""
    flat = [rng.randint(1, 9) for _ in range(6)]
    grid = [flat[0:3], flat[3:6]]
    rows, cols = len(grid), len(grid[0])
    print(f"exercise 3: flat = {flat}, grid = {grid}, shape = ({rows}, {cols})")
    # -> shape (2, 3)
    return (rows, cols) == (2, 3) and rows * cols == len(flat)


# --- ပိုင်း ၂ — အဖြေ ---


def answer_1() -> bool:
    r"""$\sum_{i=1}^{n} i = n(n + 1) / 2$ ဖြင့် loop ရလဒ်ကို တိုက်စစ်သည်။"""
    for n in (5, 10):
        loop_value = sigma(n)
        formula = n * (n + 1) // 2
        print(f"answer 1: n = {n}: loop = {loop_value}, formula n(n+1)/2 = {formula}")
        assert loop_value == formula
    return sigma(10) == 55


def answer_2() -> bool:
    """mean ကို sum / count အဖြစ် အဆင့်လိုက် တွက်ပြသည်။"""
    data = [2, 4, 6, 8, 10]
    total = 0
    for v in data:
        total += v
    count = len(data)
    mean = total / count
    print(f"answer 2: sum = {total}, count = {count}, mean = {total} / {count} = {mean}")
    return abs(mean - 6.0) < 1e-12


def answer_3() -> bool:
    """Row-by-column စီပုံနှင့် transpose ၏ shape ကို ပြသည်။"""
    flat = [rng.randint(1, 9) for _ in range(6)]
    grid = [flat[i:i + 3] for i in range(0, 6, 3)]
    transposed = [list(col) for col in zip(*grid)]
    print(f"answer 3: grid shape = ({len(grid)}, {len(grid[0])})")
    print(f"answer 3: transpose shape = ({len(transposed)}, {len(transposed[0])})")
    return (len(grid), len(grid[0])) == (2, 3) and (len(transposed), len(transposed[0])) == (3, 2)


# --- ပိုင်း ၃ — quiz စစ်ဆေးချက် ---


def quiz_1() -> bool:
    """မေးခွန်း — sum i (i = 1..5) ၏ တန်ဖိုး။"""
    print("quiz 1: sum i, i = 1..5 ၏ တန်ဖိုးသည် မည်မျှနည်း။")
    print("  A) 10   B) 15   C) 20   D) 25")
    total = sum(range(1, 6))
    print(f"  အဖြေ — B: 1 + 2 + 3 + 4 + 5 = {total}")
    return total == 15


def quiz_2() -> bool:
    """မေးခွန်း — log2(32) ၏ တန်ဖိုး။"""
    print("quiz 2: log2(32) ၏ တန်ဖိုးသည် မည်မျှနည်း။")
    print("  A) 4   B) 5   C) 6   D) 8")
    value = math.log2(32)
    print(f"  အဖြေ — B: 2^5 = 32 ဖြစ်သဖြင့် log2(32) = {value:.1f}")
    return abs(value - 5.0) < 1e-12


def quiz_3() -> bool:
    """မေးခွန်း — f(x) = 3x - 2 ၏ slope။"""
    print("quiz 3: f(x) = 3x - 2 ၏ slope သည် မည်မျှနည်း။")
    print("  A) -2   B) 2   C) 3   D) 6")
    f = lambda x: 3 * x - 2
    slope = (f(1) - f(0)) / (1 - 0)
    print(f"  အဖြေ — C: slope = (f(1) - f(0)) / 1 = {slope:.1f}")
    return abs(slope - 3.0) < 1e-12


if __name__ == "__main__":
    checks = [
        ("exercise_1", exercise_1), ("exercise_2", exercise_2), ("exercise_3", exercise_3),
        ("answer_1", answer_1), ("answer_2", answer_2), ("answer_3", answer_3),
        ("quiz_1", quiz_1), ("quiz_2", quiz_2), ("quiz_3", quiz_3),
    ]
    passed = 0
    for name, fn in checks:
        try:
            good = fn()
        except Exception as exc:  # a failing check must not stop the rest
            print(f"[FAIL] {name} — {type(exc).__name__}: {exc}")
            continue
        print(f"[{'OK' if good else 'FAIL'}] {name}")
        passed += 1 if good else 0
    print(f"[OK] {passed}/{len(checks)} checks passed.")
