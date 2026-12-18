"""Norms (L1, L2, L-inf)၊ distance, cosine similarity နှင့် Jaccard/edit distance — run: python3 drills/07_measuring_and_judging/01_norms_and_distances.py"""

# ဤ drill သည် vector နှစ်ခုကြား norm နှင့် distance ကို လေ့ကျင့်သည်။ L1၊ L2၊ L∞ ကို တွက်ပြီး
# homogeneity d(2x, 2y) = 2 d(x, y) နှင့် L∞ ≤ L2 ≤ L1 ကို စစ်သည်။ Cosine similarity သည်
# scale-invariant ဖြစ်ကြောင်း၊ set အတွက် Jaccard နှင့် string အတွက် edit distance ကို ပြသည်။
# မျှော်လင့်ရလဒ်တိုင်းကို `# →` comment ဖြင့် မှတ်ထားသည်။

import math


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


def exercise_1() -> bool:
    """L1၊ L2၊ L∞ ကို x = (1, 2), y = (4, 6) ဖြင့် တွက်သည်။"""
    x, y = (1, 2), (4, 6)
    diff = tuple(b - a for a, b in zip(x, y))                  # → (3, 4)
    print(f"x = {x}, y = {y}; diff = {diff}; L1 = {l1(x, y)}, L2 = {l2(x, y)}, L∞ = {linf(x, y)}")
    return diff == (3, 4) and l1(x, y) == 7 and abs(l2(x, y) - 5.0) < 1e-12 and linf(x, y) == 4


def exercise_2() -> bool:
    """Homogeneity နှင့် L∞ ≤ L2 ≤ L1 ကို စစ်သည်။"""
    x, y = (1, 2), (4, 6)
    sx, sy = tuple(2 * a for a in x), tuple(2 * b for b in y)
    ok = abs(l1(sx, sy) - 2 * l1(x, y)) < 1e-12          # 14 == 2 * 7
    ok = ok and abs(l2(sx, sy) - 2 * l2(x, y)) < 1e-12   # 10 == 2 * 5
    ok = ok and linf(x, y) <= l2(x, y) <= l1(x, y)       # 4 ≤ 5 ≤ 7
    print(f"2 ဆ ချဲ့လျှင်: L1 = {l1(sx, sy)}, L2 = {l2(sx, sy)}; L∞ ≤ L2 ≤ L1 → {linf(x, y)} ≤ {l2(x, y)} ≤ {l1(x, y)}")
    return ok


def exercise_3() -> bool:
    """Cosine similarity နှင့် scale-invariance ကို စစ်သည်။"""
    x, y = (1, 2), (4, 6)
    cos = dot(x, y) / (norm2(x) * norm2(y))              # → 0.9922778767136677
    sx, sy = tuple(3 * a for a in x), tuple(3 * b for b in y)
    cos_scaled = dot(sx, sy) / (norm2(sx) * norm2(sy))
    print(f"cos((1,2), (4,6)) = {cos:.6f}; 3 ဆ ချဲ့လျှင် = {cos_scaled:.6f} (မပြောင်း)")
    return abs(cos - 0.9922778767136677) < 1e-12 and abs(cos_scaled - cos) < 1e-12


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


def exercise_4() -> bool:
    """Set အတွက် Jaccard နှင့် string အတွက် edit distance ကို တွက်သည်။"""
    A, B = {"python", "ml", "math"}, {"ml", "math", "stats"}
    j = len(A & B) / len(A | B)                 # → 0.5
    ed = levenshtein("kitten", "sitting")       # → 3
    print(f"Jaccard = {j} (intersection = {len(A & B)}, union = {len(A | B)}); edit(kitten, sitting) = {ed}")
    return abs(j - 0.5) < 1e-12 and ed == 3


if __name__ == "__main__":
    ok = 0
    names = [
        "distance_metrics",
        "homogeneity_and_ordering",
        "cosine_similarity",
        "jaccard_and_edit_distance",
    ]
    for i, fn in enumerate([exercise_1, exercise_2, exercise_3, exercise_4], start=1):
        try:
            good = fn()
        except Exception as exc:  # exercise တစ်ခု ကျဆုံးလျှင် ကျန်ကို မရပ်ရ
            print(f"[FAIL] exercise_{i} — {type(exc).__name__}: {exc}")
            continue
        if good:
            print(f"[OK] exercise_{i} — {names[i - 1]}")
            ok += 1
    print(f"[OK] {ok}/4 exercises passed.")
