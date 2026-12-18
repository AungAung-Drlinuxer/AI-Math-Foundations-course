"""Module 01, lab 1 — vectors, dot product and norm: လေ့ကျင့်ခန်း → အဖြေ → quiz.

run: python3 labs/01_space_and_matrices/01_vectors_dot_norm.py
"""

import math
import random

# ကျပန်းကိန်းများကို seed 42 ရှိသည့် instance တစ်ခုတည်းမှ ထုတ်သဖြင့် run တိုင်း တူညီသည်။
rng = random.Random(42)


# --- ပိုင်း ၁ — လေ့ကျင့်ခန်း ---


def add(a, b):
    """Element-wise vector addition ဖြစ်သည်။"""
    return [x + y for x, y in zip(a, b)]


def dot(a, b):
    r"""$a \cdot b = \sum_i a_i b_i$ ဖြစ်သည်။"""
    return sum(x * y for x, y in zip(a, b))


def norm(v):
    r"""$\lVert v \rVert = \sqrt{\sum_i v_i^2}$ ဖြစ်သည်။"""
    return math.sqrt(sum(x * x for x in v))


def exercise_1() -> bool:
    """add([1, 2, 3], [4, 5, 6]) နှင့် dot([1, 2], [3, 4]) ကို တွက်ပါ။"""
    s = add([1, 2, 3], [4, 5, 6])
    d = dot([1, 2], [3, 4])
    print(f"exercise 1: a + b = {s}, a · b = {d}")
    # -> a + b = [5, 7, 9], a · b = 11
    return s == [5, 7, 9] and d == 11


def exercise_2() -> bool:
    """norm([3, 4]) နှင့် math.hypot(3, 4) ကို တွက်ပါ။ နှစ်ခုလုံး 5.0 ဖြစ်သည်။"""
    value = norm([3, 4])
    print(f"exercise 2: norm([3, 4]) = {value}, math.hypot(3, 4) = {math.hypot(3, 4)}")
    # -> 5.0
    return abs(value - 5.0) < 1e-12 and math.hypot(3, 4) == 5.0


def exercise_3() -> bool:
    """[3, 4] ၏ [1, 0] ပေါ်ရှိ projection နှင့် residual ကို တွက်ပါ။"""
    a, b = [3.0, 4.0], [1.0, 0.0]
    scale = dot(a, b) / dot(b, b)
    proj = [scale * y for y in b]
    residual = [x - px for x, px in zip(a, proj)]
    print(f"exercise 3: projection = {proj}, residual = {residual}")
    # -> projection = [3.0, 0.0], residual = [0.0, 4.0]
    return proj == [3.0, 0.0] and residual == [0.0, 4.0]


# --- ပိုင်း ၂ — အဖြေ ---


def answer_1() -> bool:
    """dot product ကို term တစ်ခုချင်း ပြသည်။"""
    a, b = [1, 2], [3, 4]
    terms = [x * y for x, y in zip(a, b)]
    print(f"answer 1: a · b = {terms[0]} + {terms[1]} = {sum(terms)}")
    print(f"answer 1: a + b = {add(a, b)}")
    return sum(terms) == 11


def answer_2() -> bool:
    """norm ကို နှစ်ထပ်ကိန်း ပေါင်းလဒ်၏ square root အဖြစ် တွက်သည်။"""
    v = [3, 4]
    squares = [x * x for x in v]
    total = sum(squares)
    print(f"answer 2: squares = {squares}, sum = {total}, sqrt = {math.sqrt(total)}")
    return abs(math.sqrt(total) - 5.0) < 1e-12


def answer_3() -> bool:
    r"""projection formula $(a \cdot b / b \cdot b) b$ ကို အဆင့်လိုက် ပြသည်။"""
    a, b = [3.0, 4.0], [1.0, 0.0]
    num = dot(a, b)
    den = dot(b, b)
    scale = num / den
    proj = [scale * y for y in b]
    residual = [x - px for x, px in zip(a, proj)]
    print(f"answer 3: a · b = {num}, b · b = {den}, scale = {scale}")
    print(f"answer 3: projection = {proj}, residual = {residual}, residual · b = {dot(residual, b)}")
    return abs(dot(residual, b)) < 1e-12


# --- ပိုင်း ၃ — quiz စစ်ဆေးချက် ---


def quiz_1() -> bool:
    """မေးခွန်း — a = [1, 2], b = [3, 4] အတွက် dot product (module ၏ မေးခွန်း 1)။"""
    print("quiz 1: a = [1, 2], b = [3, 4] အတွက် dot product သည် မည်မျှနည်း။")
    print("  A) 7   B) 10   C) 11   D) 25")
    value = dot([1, 2], [3, 4])
    print(f"  အဖြေ — C: 1·3 + 2·4 = {value}")
    return value == 11


def quiz_2() -> bool:
    """မေးခွန်း — A = [[1.5, 0.5], [0.2, 1.1]] ၏ determinant (module ၏ မေးခွန်း 2)။"""
    print("quiz 2: A = [[1.5, 0.5], [0.2, 1.1]] ၏ determinant သည် မည်မျှနည်း။")
    print("  A) 1.45   B) 1.55   C) 1.65   D) 0.10")
    A = [[1.5, 0.5], [0.2, 1.1]]
    det = A[0][0] * A[1][1] - A[0][1] * A[1][0]
    print(f"  အဖြေ — B: 1.5·1.1 - 0.5·0.2 = {det}")
    return abs(det - 1.55) < 1e-12


def quiz_3() -> bool:
    """မေးခွန်း — matrix တစ်ခု singular ဖြစ်ခြင်း၏ အဓိပ္ပာယ် (module ၏ မေးခွန်း 3)။"""
    print("quiz 3: matrix တစ်ခု singular ဖြစ်သည်ဆိုလျှင် ဘာနည်း။")
    print("  A) determinant သုညဖြစ်ခြင်း   B) determinant 1 ဖြစ်ခြင်း")
    print("  C) row နှစ်ခုရှိခြင်း   D) symmetric ဖြစ်ခြင်း")
    S = [[1, 2], [2, 4]]
    det = S[0][0] * S[1][1] - S[0][1] * S[1][0]
    print(f"  အဖြေ — A: det([[1, 2], [2, 4]]) = {det} ဖြစ်သဖြင့် singular ဖြစ်သည်")
    return det == 0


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
