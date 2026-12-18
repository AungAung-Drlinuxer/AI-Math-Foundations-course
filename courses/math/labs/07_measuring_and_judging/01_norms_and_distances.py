"""Module 07 — norms, distances, cosine and set/string metrics: လေ့ကျင့်ခန်း → အဖြေ → quiz — run: python3 labs/07_measuring_and_judging/01_norms_and_distances.py"""

import math

# --- ပိုင်း ၁ — လေ့ကျင့်ခန်း ---


def dot(a, b):
    return sum(x * y for x, y in zip(a, b))


def norm2(a):
    return math.sqrt(dot(a, a))


def l1(a, b):
    return sum(abs(x - y) for x, y in zip(a, b))


def l2(a, b):
    return math.sqrt(sum((x - y) ** 2 for x, y in zip(a, b)))


def linf(a, b):
    return max(abs(x - y) for x, y in zip(a, b))


def levenshtein(a, b):
    """Edit distance (insert / delete / substitute) — dynamic programming O(mn)။"""
    prev = list(range(len(b) + 1))
    for i, ca in enumerate(a, 1):
        cur = [i]
        for j, cb in enumerate(b, 1):
            cost = 0 if ca == cb else 1
            cur.append(min(prev[j] + 1, cur[j - 1] + 1, prev[j - 1] + cost))
        prev = cur
    return prev[-1]


def pearson(a, b):
    ma, mb = sum(a) / len(a), sum(b) / len(b)
    num = sum((x - ma) * (y - mb) for x, y in zip(a, b))
    den = math.sqrt(sum((x - ma) ** 2 for x in a) * sum((y - mb) ** 2 for y in b))
    return num / den


def ranks(a):
    order = sorted(range(len(a)), key=lambda i: a[i])
    r = [0.0] * len(a)
    for pos, i in enumerate(order):
        r[i] = pos + 1.0
    return r


def exercise_1() -> bool:
    """x = (1, 2), y = (4, 6) အတွက် L1, L2, L∞ ကို တွက်သည် — 7, 5, 4 ရသည်။"""
    x, y = (1, 2), (4, 6)
    print(f"exercise 1: x = {x}, y = {y}; L1 = {l1(x, y)}, L2 = {l2(x, y)}, L∞ = {linf(x, y)}")
    return l1(x, y) == 7 and abs(l2(x, y) - 5.0) < 1e-12 and linf(x, y) == 4


def exercise_2() -> bool:
    """Homogeneity — vector နှစ်ခုလုံးကို 2 ဆ ချဲ့လျှင် L1, L2 သည် 2 ဆ ဖြစ်သည်။"""
    x, y = (1, 2), (4, 6)
    sx, sy = tuple(2 * a for a in x), tuple(2 * b for b in y)
    print(f"exercise 2: 2x = {sx}, 2y = {sy}; L1 = {l1(sx, sy)}, L2 = {l2(sx, sy)}")
    return abs(l1(sx, sy) - 2 * l1(x, y)) < 1e-12 and abs(l2(sx, sy) - 2 * l2(x, y)) < 1e-12


def exercise_3() -> bool:
    """Set အတွက် Jaccard နှင့် string အတွက် edit distance ကို တွက်သည်။"""
    A, B = {"python", "ml", "math"}, {"ml", "math", "stats"}
    j = len(A & B) / len(A | B)
    ed = levenshtein("kitten", "sitting")
    print(f"exercise 3: Jaccard = {j} (intersection {len(A & B)}, union {len(A | B)}); edit(kitten, sitting) = {ed}")
    return abs(j - 0.5) < 1e-12 and ed == 3


# --- ပိုင်း ၂ — အဖြေ ---


def answer_1() -> bool:
    """L1, L2, L∞ ကို အဆင့်လိုက် တွက်ပြသည်။"""
    x, y = (1, 2), (4, 6)
    diff = tuple(b - a for a, b in zip(x, y))
    print(f"y - x = {diff}")
    print(f"L1 = |3| + |4| = {l1(x, y)}")
    print(f"L2 = sqrt(3^2 + 4^2) = sqrt(25) = {l2(x, y)}")
    print(f"L∞ = max(3, 4) = {linf(x, y)}")
    print(f"ordering L∞ <= L2 <= L1 -> {linf(x, y)} <= {l2(x, y)} <= {l1(x, y)}")
    return diff == (3, 4) and l1(x, y) == 7 and abs(l2(x, y) - 5.0) < 1e-12 and linf(x, y) == 4


def answer_2() -> bool:
    """Cosine similarity ကို အဆင့်လိုက် တွက်၍ scale-invariance ကို ပြသည်။"""
    x, y = (1, 2), (4, 6)
    d = dot(x, y)
    nx, ny = norm2(x), norm2(y)
    cos = d / (nx * ny)
    sx, sy = tuple(2 * a for a in x), tuple(2 * b for b in y)
    cos_scaled = dot(sx, sy) / (norm2(sx) * norm2(sy))
    print(f"dot(x, y) = {d}; ||x|| = {nx:.6f}; ||y|| = {ny:.6f}; denominator = {nx * ny:.6f}")
    print(f"cos = {d} / {nx * ny:.6f} = {cos:.6f}")
    print(f"2 ဆ ချဲ့လျှင် cos = {cos_scaled:.6f} (scale-invariant); L1 = {l1(sx, sy)}, L2 = {l2(sx, sy)} (2 ဆ)")
    return abs(cos - 0.9922778767136677) < 1e-12 and abs(cos_scaled - cos) < 1e-12


def answer_3() -> bool:
    """Jaccard နှင့် edit distance ကို အဆင့်လိုက် တွက်ပြသည်။"""
    A, B = {"python", "ml", "math"}, {"ml", "math", "stats"}
    print(f"A ∩ B = {sorted(A & B)} (size {len(A & B)}); A ∪ B size = {len(A | B)}")
    print(f"Jaccard = |A ∩ B| / |A ∪ B| = {len(A & B)} / {len(A | B)} = {len(A & B) / len(A | B)}")
    print(f"edit(kitten, sitting) = {levenshtein('kitten', 'sitting')} (substitute k->s, e->i, insert g)")
    return abs(len(A & B) / len(A | B) - 0.5) < 1e-12 and levenshtein("kitten", "sitting") == 3


# --- ပိုင်း ၃ — quiz စစ်ဆေးချက် ---


def quiz_1() -> bool:
    """quiz (module 07 · မေးခွန်း 1): x = (1, 2), y = (4, 6) အတွက် L1 distance။"""
    print("quiz 1: x = (1, 2), y = (4, 6) အတွက် L1 distance သည် မည်မျှနည်း။")
    print("A) 5   B) 7   C) 4   D) 16")
    val = l1((1, 2), (4, 6))
    print(f"အဖြေ — B: |4 - 1| + |6 - 2| = 3 + 4 = {val}")
    return val == 7


def quiz_2() -> bool:
    """quiz (module 07 · မေးခွန်း 2): [2, 4, 4, 4, 5, 5, 7, 9] ၏ population variance။"""
    print("quiz 2: [2, 4, 4, 4, 5, 5, 7, 9] ၏ population variance သည် မည်မျှနည်း။")
    print("A) 4   B) 4.571429   C) 5   D) 32")
    d = [2, 4, 4, 4, 5, 5, 7, 9]
    m = sum(d) / len(d)
    sq = sum((v - m) ** 2 for v in d)
    pvar = sq / len(d)
    print(f"အဖြေ — A: mean = {m}; squared deviations ပေါင်းလဒ် = {sq}; ÷ 8 = {pvar}")
    return abs(pvar - 4.0) < 1e-12


def quiz_3() -> bool:
    """quiz (module 07 · မေးခွန်း 3): y = x^3 (x > 0) အတွက် Pearson နှင့် Spearman။"""
    print("quiz 3: y = x^3 (x > 0) အတွက် Pearson နှင့် Spearman မည်သို့ ကွာသနည်း။")
    print("A) နှစ်ခုလုံး 1.0   B) Pearson < 1, Spearman = 1   C) Pearson = 1, Spearman < 1   D) နှစ်ခုလုံး 0")
    xs = [1, 2, 3, 4, 5]
    cube = [v ** 3 for v in xs]
    rp = pearson(xs, cube)
    rs = pearson(ranks(xs), ranks(cube))
    print(f"အဖြေ — B: ဆက်စပ်မှုသည် monotonic ဖြစ်သည်; Pearson = {rp:.6f} < 1, Spearman = {rs:.6f}")
    return rp < 1.0 and abs(rs - 1.0) < 1e-12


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
