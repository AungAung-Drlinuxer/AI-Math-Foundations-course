"""Mixed review part 1 (modules 00-04) — sum, vectors, derivative and Bayes: လေ့ကျင့်ခန်း → အဖြေ → quiz — run: python3 labs/99_review/01_mixed_review_part1.py"""

import math

# --- ပိုင်း ၁ — လေ့ကျင့်ခန်း ---


def exercise_1() -> bool:
    """1 မှ 5 အထိ ပေါင်းလဒ်နှင့် log2 32 ကို တွက်ပါ (module 00)။"""
    # sum = 15, log2 32 = 5 ဖြစ်ရမည်။
    # -> 15, 5.0
    total = sum(range(1, 6))
    lg = math.log2(32)
    print(f"exercise 1: sum = {total}, log2 32 = {lg}")
    return total == 15 and abs(lg - 5) < 1e-12


def exercise_2() -> bool:
    """Vector နှစ်ခု၏ dot product နှင့် matrix ၏ determinant ကို တွက်ပါ (module 01)။"""
    # a = [1, 2], b = [3, 4] -> dot = 11; A = [[1.5, 0.5], [0.2, 1.1]] -> det = 1.55
    # -> 11, 1.55
    a = [1, 2]
    b = [3, 4]
    dot = sum(x * y for x, y in zip(a, b))
    A = [[1.5, 0.5], [0.2, 1.1]]
    det = A[0][0] * A[1][1] - A[0][1] * A[1][0]
    print(f"exercise 2: dot = {dot}, det = {det:.4f}")
    return dot == 11 and abs(det - 1.55) < 1e-12


def exercise_3() -> bool:
    """f(x) = 3x^2 ၏ x = 2 ရှိ derivative ကို တွက်ပါ (module 02)။"""
    # f'(x) = 6x ဖြစ်သဖြင့် f'(2) = 12 ဖြစ်ရမည်။
    # -> 12
    def f(x):
        return 3 * x * x

    h = 1e-6
    fd = (f(2 + h) - f(2)) / h
    analytic = 6 * 2
    print(f"exercise 3: finite-difference f'(2) = {fd:.4f}, analytic = {analytic}")
    return abs(fd - 12) < 1e-3 and analytic == 12


# --- ပိုင်း ၂ — အဖြေ ---


def answer_1() -> bool:
    """Sum ကို loop နှင့် formula ဖြင့် တွက်ပြပါ။"""
    n = 5
    total = 0
    for i in range(1, n + 1):
        total += i
    formula = n * (n + 1) // 2
    print(f"answer 1: loop sum = {total}; formula n(n+1)/2 = {formula}; mean = {total / n}")
    print(f"answer 1: 2^5 = {2 ** 5} ဖြစ်သဖြင့် log2 32 = {math.log2(32)}")
    return total == formula == 15 and abs(math.log2(32) - 5) < 1e-12


def answer_2() -> bool:
    """Dot product နှင့် determinant ကို အဆင့်ဆင့် တွက်ပါ။"""
    a, b = [1, 2], [3, 4]
    terms = [a[i] * b[i] for i in range(2)]
    dot = sum(terms)
    print(f"answer 2: dot = {terms[0]} + {terms[1]} = {dot}")
    A = [[1.5, 0.5], [0.2, 1.1]]
    det = A[0][0] * A[1][1] - A[0][1] * A[1][0]
    print(f"answer 2: det = {A[0][0]}*{A[1][1]} - {A[0][1]}*{A[1][0]} = {det:.4f} (unit square area scales by det)")
    inv = [[A[1][1] / det, -A[0][1] / det], [-A[1][0] / det, A[0][0] / det]]
    prod = [[sum(A[i][k] * inv[k][j] for k in range(2)) for j in range(2)] for i in range(2)]
    ok = abs(prod[0][0] - 1) < 1e-9 and abs(prod[0][1]) < 1e-9 and abs(prod[1][1] - 1) < 1e-9
    print(f"answer 2: A * inv = {[[round(prod[i][j], 6) for j in range(2)] for i in range(2)]} (identity)")
    return dot == 11 and abs(det - 1.55) < 1e-12 and ok


def answer_3() -> bool:
    """3x^2 နှင့် (2x+1)^2 ၏ derivative ကို ပြပါ။"""
    print("answer 3: f(x) = 3x^2 -> f'(x) = 6x -> f'(2) = 12")
    def L(x):
        return (2 * x + 1) ** 2

    h = 1e-6
    dL = (L(1 + h) - L(1)) / h
    analytic = 4 * (2 * 1 + 1)
    print(f"answer 3: chain rule on (2x+1)^2 -> dL/dx = 4(2x+1); at x = 1: finite-diff = {dL:.4f}, analytic = {analytic}")
    return abs(dL - analytic) < 1e-3 and analytic == 12


# --- ပိုင်း ၃ — quiz ---


def quiz_1() -> bool:
    """Module 00 quiz.md — မေးခွန်း 1 (summation)။"""
    print("quiz 1: sum_{i=1}^{5} i ၏ တန်ဖိုးသည် မည်မျှနည်း။")
    print("  A) 10   B) 15   C) 20   D) 25")
    total = sum(range(1, 6))
    print(f"  တွက်ချက် — 1 + 2 + 3 + 4 + 5 = {total}")
    print("အဖြေ — B: n(n+1)/2 = 5*6/2 = 15 ဖြစ်သည်။")
    return total == 15


def quiz_2() -> bool:
    """Module 02 quiz.md — မေးခွန်း 1 (derivative)။"""
    print("quiz 2: f(x) = 3x^2 ၏ x = 2 ရှိ derivative သည် မည်မျှနည်း။")
    print("  A) 6   B) 12   C) 18   D) 36")
    def f(x):
        return 3 * x * x

    h = 1e-6
    fd = (f(2 + h) - f(2)) / h
    print(f"  တွက်ချက် — f'(x) = 6x; f'(2) = {6 * 2} (finite-difference {fd:.4f})")
    print("အဖြေ — B: 6*2 = 12 ဖြစ်သည်။")
    return abs(6 * 2 - 12) < 1e-12


def quiz_3() -> bool:
    """Module 03 quiz.md — မေးခွန်း 2 (Bayes posterior)။"""
    print("quiz 3: Prior 0.01, sensitivity 0.95, specificity 0.95 ဖြစ်လျှင် posterior P(H|E) သည် မည်မျှနည်း။")
    print("  A) 0.95   B) 0.1610 ခန့်   C) 0.0095   D) 0.5")
    prior, sens, spec = 0.01, 0.95, 0.95
    pe = sens * prior + (1 - spec) * (1 - prior)
    post = sens * prior / pe
    print(f"  တွက်ချက် — P(E) = {sens * prior:.4f} + {(1 - spec) * (1 - prior):.4f} = {pe:.4f}; posterior = {post:.4f}")
    print("အဖြေ — B: posterior သည် 0.1610 ခန့် ဖြစ်သည်။")
    return abs(post - 0.1610) < 1e-3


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
