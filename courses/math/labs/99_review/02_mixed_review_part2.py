"""Mixed review part 2 (modules 05-08) — eigenvalues, softmax, distances and positional encoding: လေ့ကျင့်ခန်း → အဖြေ → quiz — run: python3 labs/99_review/02_mixed_review_part2.py"""

import math

# --- ပိုင်း ၁ — လေ့ကျင့်ခန်း ---


def exercise_1() -> bool:
    """A = [[3, 1], [1, 3]] ၏ eigenvalue များကို ရှာပါ (module 05)။"""
    # trace = 6, det = 8 -> lambda^2 - 6 lambda + 8 = 0 -> lambda = 4, 2
    # -> 4.0, 2.0
    A = [[3, 1], [1, 3]]
    trace = A[0][0] + A[1][1]
    det = A[0][0] * A[1][1] - A[0][1] * A[1][0]
    disc = math.sqrt(trace * trace - 4 * det)
    lam1 = (trace + disc) / 2
    lam2 = (trace - disc) / 2
    print(f"exercise 1: trace = {trace}, det = {det}, eigenvalues = {lam1:.1f}, {lam2:.1f}")
    return abs(lam1 - 4) < 1e-9 and abs(lam2 - 2) < 1e-9


def exercise_2() -> bool:
    """logits = [1, 2, 3] အတွက် softmax ကို stable နည်းဖြင့် တွက်ပါ (module 06)။"""
    # softmax about [0.0900, 0.2447, 0.6652] ဖြစ်ပြီး sum = 1 ဖြစ်ရမည်။
    # -> [0.09, 0.2447, 0.6652]
    logits = [1.0, 2.0, 3.0]
    m = max(logits)
    exps = [math.exp(v - m) for v in logits]
    s = sum(exps)
    probs = [e / s for e in exps]
    print(f"exercise 2: softmax = {[round(p, 4) for p in probs]}, sum = {sum(probs):.4f}")
    return abs(probs[0] - 0.0900) < 1e-3 and abs(sum(probs) - 1) < 1e-12


def exercise_3() -> bool:
    """Positional encoding ကို d = 4, pos = 5 အတွက် တွက်ပါ (module 08)။"""
    # pair0 = [sin 5, cos 5], pair1 = [sin 0.05, cos 0.05] ဖြစ်ရမည်။
    # -> [-0.9589, 0.2837, 0.05, 0.9988]
    pos, d = 5, 4

    def pe(p, i):
        freq = p / (10000 ** (2 * i / d))
        return math.sin(freq), math.cos(freq)

    a = pe(pos, 0)
    b = pe(pos, 1)
    print(f"exercise 3: pair0 = [{a[0]:.4f}, {a[1]:.4f}], pair1 = [{b[0]:.4f}, {b[1]:.4f}]")
    return abs(a[0] - math.sin(5)) < 1e-12 and abs(b[0] - math.sin(0.05)) < 1e-12


# --- ပိုင်း ၂ — အဖြေ ---


def answer_1() -> bool:
    """Eigenvalue နှင့် explained variance ratio ကို တွက်ပါ။"""
    A = [[3, 1], [1, 3]]
    print(f"answer 1: A = [[3,1],[1,3]]; trace = {A[0][0] + A[1][1]}, det = {A[0][0] * A[1][1] - A[0][1] * A[1][0]}")
    print("answer 1: lambda^2 - 6 lambda + 8 = 0 -> (lambda - 4)(lambda - 2) = 0")
    for v, lam in (([1, 1], 4.0), ([1, -1], 2.0)):
        Av = [A[0][0] * v[0] + A[0][1] * v[1], A[1][0] * v[0] + A[1][1] * v[1]]
        print(f"answer 1: A*{v} = {Av}; lambda*v = {[lam * x for x in v]}")
    ratio = 4 / (4 + 1)
    print(f"answer 1: PC1 explained variance ratio for C = [[4,0],[0,1]] = {ratio}")
    return abs(ratio - 0.8) < 1e-12


def answer_2() -> bool:
    """Stable နှင့် naive softmax ကို နှိုင်းယှဉ်ပါ။"""
    logits = [1.0, 2.0, 3.0]
    m = max(logits)
    exps = [math.exp(v - m) for v in logits]
    s = sum(exps)
    probs = [e / s for e in exps]
    print(f"answer 2: max logit = {m:.0f}; exp(x - max) = {[round(e, 4) for e in exps]}; sum = {s:.4f}")
    print(f"answer 2: stable softmax = {[round(p, 4) for p in probs]}")
    naive_exps = [math.exp(v) for v in logits]
    naive_s = sum(naive_exps)
    naive = [e / naive_s for e in naive_exps]
    print(f"answer 2: naive softmax  = {[round(p, 4) for p in naive]} (same result)")
    return abs(sum(probs) - 1) < 1e-12 and all(abs(probs[i] - naive[i]) < 1e-12 for i in range(3))


def answer_3() -> bool:
    """Positional encoding ကို frequency pair အလိုက် ပြပါ။"""
    pos, d = 5, 4
    print("answer 3: PE(pos, 2i) = sin(pos / 10000^(2i/d)); PE(pos, 2i+1) = cos(pos / 10000^(2i/d))")
    for i in range(2):
        freq = pos / (10000 ** (2 * i / d))
        print(f"answer 3: i = {i}: 10000^(2i/d) = {10000 ** (2 * i / d):.0f}, x = {freq:.4f} -> sin = {math.sin(freq):.4f}, cos = {math.cos(freq):.4f}")
    return abs(math.sin(5) - (-0.9589)) < 1e-3


# --- ပိုင်း ၃ — quiz ---


def quiz_1() -> bool:
    """Module 05 quiz.md — မေးခွန်း 1 (explained variance ratio)။"""
    print("quiz 1: C = [[4, 0], [0, 1]] အတွက် PC1 ၏ explained variance ratio သည် မည်မျှနည်း။")
    print("  A) 0.2   B) 0.4   C) 0.8   D) 1.0")
    C = [[4, 0], [0, 1]]
    total = C[0][0] + C[1][1]
    ratio = C[0][0] / total
    print(f"  တွက်ချက် — trace = {total}; ratio = 4/5 = {ratio}")
    print("အဖြေ — C: 4/5 = 0.8 ဖြစ်သည်။")
    return abs(ratio - 0.8) < 1e-12


def quiz_2() -> bool:
    """Module 07 quiz.md — မေးခွန်း 1 (L1 distance)။"""
    print("quiz 2: x = (1, 2), y = (4, 6) အတွက် L1 distance သည် မည်မျှနည်း။")
    print("  A) 5   B) 7   C) 4   D) 16")
    x, y = (1, 2), (4, 6)
    l1 = sum(abs(a - b) for a, b in zip(x, y))
    l2 = math.sqrt(sum((a - b) ** 2 for a, b in zip(x, y)))
    print(f"  တွက်ချက် — L1 = {l1}; L2 = {l2:.4f}")
    print("အဖြေ — B: |4 - 1| + |6 - 2| = 7 ဖြစ်သည်။")
    return l1 == 7


def quiz_3() -> bool:
    """Module 06 quiz.md — မေးခွန်း 3 (machine epsilon)။"""
    print("quiz 3: Double precision ၏ machine epsilon သည် မည်မျှခန့်နည်း။")
    print("  A) 1.19e-7   B) 2.22e-16   C) 1e-32   D) 9.88e-324")
    eps = math.ulp(1.0)
    print(f"  တွက်ချက် — machine epsilon = {eps}")
    print("အဖြေ — B: double တွင် epsilon သည် 2.22e-16 ခန့် ဖြစ်သည်။")
    return abs(eps - 2.22e-16) / 2.22e-16 < 1e-3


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
