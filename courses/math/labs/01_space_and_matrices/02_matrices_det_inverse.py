"""Module 01, lab 2 — matrices, determinant and inverse: လေ့ကျင့်ခန်း → အဖြေ → quiz.

run: python3 labs/01_space_and_matrices/02_matrices_det_inverse.py
"""

import random

# ကျပန်းကိန်းများကို seed 42 ရှိသည့် instance တစ်ခုတည်းမှ ထုတ်သဖြင့် run တိုင်း တူညီသည်။
rng = random.Random(42)


# --- ပိုင်း ၁ — လေ့ကျင့်ခန်း ---


def matmul(A, B):
    r"""$C[i][j] = \sum_t A[i][t] B[t][j]$ ဖြစ်သည်။"""
    n, k, m = len(A), len(B), len(B[0])
    return [[sum(A[i][t] * B[t][j] for t in range(k)) for j in range(m)] for i in range(n)]


def transpose(A):
    """Row နှင့် column လဲသည်။"""
    return [list(row) for row in zip(*A)]


def det2(A):
    r"""$\det A = ad - bc$ (2x2) ဖြစ်သည်။"""
    return A[0][0] * A[1][1] - A[0][1] * A[1][0]


def inverse2(A):
    r"""$A^{-1} = \frac{1}{\det A}[[d, -b], [-c, a]]$ ဖြစ်သည်။"""
    d = det2(A)
    return [[A[1][1] / d, -A[0][1] / d], [-A[1][0] / d, A[0][0] / d]]


def solve(A, b):
    """Partial pivoting ဖြင့် Gaussian elimination လုပ်ပြီး back substitution ဖြင့် ဖြေသည်။"""
    n = len(A)
    M = [row[:] + [b[i]] for i, row in enumerate(A)]
    for col in range(n):
        piv = max(range(col, n), key=lambda r: abs(M[r][col]))
        M[col], M[piv] = M[piv], M[col]
        for r in range(col + 1, n):
            factor = M[r][col] / M[col][col]
            for c in range(col, n + 1):
                M[r][c] -= factor * M[col][c]
    x = [0.0] * n
    for r in range(n - 1, -1, -1):
        x[r] = (M[r][n] - sum(M[r][c] * x[c] for c in range(r + 1, n))) / M[r][r]
    return x


def exercise_1() -> bool:
    """(2x3) matrix ကို (3x2) matrix နှင့် မြှောက်ပါ။ ရလဒ်တွင် 58 ပါသည်။"""
    A = [[1, 2, 3], [4, 5, 6]]
    B = [[7, 8], [9, 10], [11, 12]]
    C = matmul(A, B)
    print(f"exercise 1: A (2x3) x B (3x2) = {C}")
    # -> [[58, 64], [139, 154]]
    return C == [[58, 64], [139, 154]]


def exercise_2() -> bool:
    """A = [[1.5, 0.5], [0.2, 1.1]] ၏ determinant နှင့် inverse ကို တွက်ပါ။"""
    A = [[1.5, 0.5], [0.2, 1.1]]
    print(f"exercise 2: det = {det2(A)}, inverse = {inverse2(A)}")
    # -> det = 1.55
    return abs(det2(A) - 1.55) < 1e-12


def exercise_3() -> bool:
    """3x3 system တစ်ခုကို pivoting ဖြင့် ဖြေပါ။ x = [2, 3, -1] ဖြစ်သည်။"""
    A = [[2, 1, -1], [-3, -1, 2], [-2, 1, 2]]
    b = [8, -11, -3]
    x = solve(A, b)
    residual = [sum(A[i][j] * x[j] for j in range(3)) - b[i] for i in range(3)]
    print(f"exercise 3: x = {[round(v, 6) for v in x]}, residual = {[round(r, 10) for r in residual]}")
    # -> x = [2.0, 3.0, -1.0], residual = [0.0, 0.0, 0.0]
    return all(abs(v - want) < 1e-9 for v, want in zip(x, [2.0, 3.0, -1.0]))


# --- ပိုင်း ၂ — အဖြေ ---


def answer_1() -> bool:
    """Row-by-column product ကို တစ်နေရာချင်း ပြသည်။"""
    A = [[1, 2, 3], [4, 5, 6]]
    B = [[7, 8], [9, 10], [11, 12]]
    C = matmul(A, B)
    T = transpose(A)
    print(f"answer 1: C[0][0] = 1·7 + 2·9 + 3·11 = {1 * 7 + 2 * 9 + 3 * 11}")
    print(f"answer 1: C = {C}, transpose(A) shape = ({len(T)}, {len(T[0])})")
    return C == [[58, 64], [139, 154]] and (len(T), len(T[0])) == (3, 2)


def answer_2() -> bool:
    """determinant နှင့် inverse ကို အဆင့်လိုက် ပြပြီး A · A^-1 = I ကို စစ်သည်။"""
    A = [[1.5, 0.5], [0.2, 1.1]]
    d = det2(A)
    inv = inverse2(A)
    product = matmul(A, inv)
    print(f"answer 2: det = 1.5·1.1 - 0.5·0.2 = {d}")
    print(f"answer 2: inverse = {[[round(v, 6) for v in row] for row in inv]}")
    print(f"answer 2: A · A^-1 = {[[round(v, 6) for v in row] for row in product]}")
    return abs(d - 1.55) < 1e-12 and abs(product[0][0] - 1.0) < 1e-12 and abs(product[0][1]) < 1e-12


def answer_3() -> bool:
    """Pivot ရွေးပုံကို ပြပြီး ဖြေရှင်းချက် နှင့် residual ကို စစ်သည်။"""
    A = [[2, 1, -1], [-3, -1, 2], [-2, 1, 2]]
    b = [8, -11, -3]
    pivot_row = max(range(3), key=lambda r: abs(A[r][0]))
    x = solve(A, b)
    residual = [sum(A[i][j] * x[j] for j in range(3)) - b[i] for i in range(3)]
    print(f"answer 3: column 0 ၏ pivot row = {pivot_row} (|−3| အကြီးဆုံး)")
    print(f"answer 3: x = {[round(v, 6) for v in x]}")
    print(f"answer 3: residual = {[round(r, 12) for r in residual]}")
    return pivot_row == 1 and all(abs(r) < 1e-9 for r in residual)


# --- ပိုင်း ၃ — quiz စစ်ဆေးချက် ---


def quiz_1() -> bool:
    """မေးခွန်း — partial pivoting တွင် pivot row ရွေးပုံ (module ၏ မေးခွန်း 4)။"""
    print("quiz 1: Gaussian elimination with partial pivoting တွင် pivot row ကို မည်သို့ ရွေးသည်။")
    print("  A) ပထမ row ကို အမြဲယူသည်   B) absolute value အကြီးဆုံး row ကို ရွေးသည်")
    print("  C) random ရွေးသည်   D) အငယ်ဆုံး row ကို ရွေးသည်")
    M = [[0.2, 5.0], [4.0, 1.0]]
    piv = max(range(2), key=lambda r: abs(M[r][0]))
    print(f"  အဖြေ — B: column 0 တွင် |4.0| က အကြီးဆုံးဖြစ်သဖြင့် row {piv} ကို ရွေးသည်")
    return piv == 1


def quiz_2() -> bool:
    """မေးခွန်း — (2x3) နှင့် (3x2) မြှောက်လျှင် ရလဒ်၏ shape (module ၏ မေးခွန်း 5)။"""
    print("quiz 2: (2x3) matrix ကို (3x2) matrix နှင့် မြှောက်လျှင် ရလဒ်၏ shape သည် ဘာနည်း။")
    print("  A) (3×3)   B) (2×2)   C) (2×3)   D) မြှောက်၍မရပါ")
    C = matmul([[1, 2, 3], [4, 5, 6]], [[7, 8], [9, 10], [11, 12]])
    print(f"  အဖြေ — B: shape = ({len(C)}, {len(C[0])})")
    return (len(C), len(C[0])) == (2, 2)


def quiz_3() -> bool:
    """မေးခွန်း — Cramer's rule ကို determinant များဖြင့် တွက်လျှင် ကုန်ကျစရိတ် (module ၏ မေးခွန်း 6)။"""
    print("quiz 3: Cramer's rule ကို determinant အားလုံးကို elimination ဖြင့် တွက်လျှင် စုစုပေါင်း ကုန်ကျစရိတ်သည် ဘာနည်း။")
    print("  A) O(n!)   B) O(n^3)   C) O(n^4)   D) O(n^2)")
    n = 1000
    total = (n + 1) * n ** 3
    ratio = total / n ** 4
    print(f"  အဖြေ — C: determinant {n + 1} ခု x O(n^3) = {total} ဖြစ်ပြီး n^4 နှင့် ratio = {ratio:.6f}")
    return abs(ratio - 1.0) < 0.01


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
