"""Convexity, convexity inequality, Jensen နှင့် Mahalanobis distance — run: python3 drills/07_measuring_and_judging/03_convexity_and_jensen.py"""

# ဤ drill သည် function တစ်ခု convex ဟုတ်မဟုတ်ကို ကိန်းများဖြင့် စစ်သည်။ Second difference ဖြင့်
# f(x) = x^2 (convex) နှင့် g(x) = x^3 (convex မဟုတ်) ကို ခွဲခြားပြီး convexity inequality
# f(tx + (1-t)y) ≤ t f(x) + (1-t) f(y) ကို စစ်သည်။ Jensen inequality f(E[X]) ≤ E[f(X)] နှင့်
# covariance ကို ထည့်တွက်သည့် Mahalanobis distance ကိုလည်း တွက်ပြသည်။ `# →` တွင် ရလဒ် မှတ်ထားသည်။

import math


def exercise_1() -> bool:
    """Second difference ဖြင့် convexity ကို စစ်သည်။"""
    f = lambda x: x * x
    g = lambda x: x ** 3
    sd_f = f(1) - 2 * f(0) + f(-1)      # 1 - 0 + 1 = 2 > 0 → convex
    sd_g = g(0) - 2 * g(-1) + g(-2)     # 0 + 2 - 8 = -6 < 0 → convex မဟုတ်
    print(f"f(x) = x²: second difference = {sd_f} (> 0, convex); g(x) = x³: second difference = {sd_g} (< 0, convex မဟုတ်)")
    return sd_f > 0 and sd_g < 0 and sd_f == 2 and sd_g == -6


def exercise_2() -> bool:
    """Convexity inequality ကို [0, 4] ပေါ်တွင် စစ်သည်။"""
    f = lambda x: x * x
    ok = True
    for t in (0.25, 0.5, 0.75):
        lhs = f(t * 0 + (1 - t) * 4)
        rhs = t * f(0) + (1 - t) * f(4)
        ok = ok and lhs <= rhs + 1e-12
    print(f"t = 0.5: f(2) = {f(2)} ≤ 0.5 f(0) + 0.5 f(4) = {0.5 * f(0) + 0.5 * f(4)}; t = 0.25: f(3) = {f(3)} ≤ {0.25 * f(0) + 0.75 * f(4)}")
    return ok


def exercise_3() -> bool:
    """Jensen inequality f(E[X]) ≤ E[f(X)] ကို စစ်သည်။"""
    f = lambda x: x * x
    xs = [1.0, 3.0]
    f_mean = f(sum(xs) / len(xs))              # f(2) = 4
    mean_f = sum(f(v) for v in xs) / len(xs)   # (1 + 9) / 2 = 5
    xs5 = [1.0, 2.0, 3.0, 4.0, 5.0]
    j5 = f(sum(xs5) / len(xs5)) <= sum(f(v) for v in xs5) / len(xs5)   # f(3) = 9 ≤ 11
    print(f"[1, 3]: f(mean) = {f_mean} ≤ mean(f) = {mean_f}; [1..5]: {f(3.0)} ≤ {sum(f(v) for v in xs5) / len(xs5)}")
    return f_mean <= mean_f and abs(f_mean - 4.0) < 1e-12 and abs(mean_f - 5.0) < 1e-12 and j5


def mahalanobis(diff, cov):
    """d = sqrt((x - y)^T Σ^-1 (x - y)) — 2x2 covariance အတွက် တွက်သည်။"""
    det = cov[0][0] * cov[1][1] - cov[0][1] * cov[1][0]
    inv = [[cov[1][1] / det, -cov[0][1] / det], [-cov[1][0] / det, cov[0][0] / det]]
    v = [inv[i][0] * diff[0] + inv[i][1] * diff[1] for i in range(2)]
    return math.sqrt(diff[0] * v[0] + diff[1] * v[1])


def exercise_4() -> bool:
    """Σ = I ဖြစ်လျှင် Mahalanobis သည် Euclidean နှင့် တူသည်; Σ မတူလျှင် ပြောင်းသည်။"""
    diff = (3, 4)
    euclid = math.sqrt(sum(v * v for v in diff))      # → 5.0
    d_ident = mahalanobis(diff, [[1, 0], [0, 1]])     # Σ = I → 5.0
    d_corr = mahalanobis(diff, [[4, 1], [1, 2]])      # → 2.8784916685156974
    print(f"Euclidean = {euclid}; Mahalanobis(Σ = I) = {d_ident}; Mahalanobis(Σ = [[4,1],[1,2]]) = {d_corr}")
    return abs(d_ident - euclid) < 1e-12 and abs(d_corr - 2.8784916685156974) < 1e-12


if __name__ == "__main__":
    ok = 0
    names = [
        "convexity_second_difference",
        "convexity_inequality",
        "jensen_inequality",
        "mahalanobis_distance",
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
