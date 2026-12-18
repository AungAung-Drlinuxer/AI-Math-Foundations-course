"""mean centering and the covariance matrix — run: python3 drills/05_structure_pca_svd/01_center_covariance.py"""

# ဤ drill တွင် data ကို mean centering ၍ covariance matrix C = XcᵀXc / (n − 1) ကို တွက်သည်။
# C သည် symmetric ဖြစ်ပြီး diagonal များသည် variance၊ off-diagonal သည် covariance ဖြစ်ခြင်းကို စစ်သည်။
# နောက်ဆုံး exercise တွင် 2×2 symmetric matrix ၏ eigenvalue များကို quadratic formula ဖြင့် တွက်သည်။

import math


def exercise_1() -> bool:
    """data ကို mean centering ၍ mean တန်ဖိုးနှင့် ပထမ centered point ကို စစ်သည်။"""
    data = [(1, 2), (3, 4), (5, 7), (7, 8)]
    n = len(data)
    xs = [p[0] for p in data]
    ys = [p[1] for p in data]
    mx = sum(xs) / n                                          # → 4.0
    my = sum(ys) / n                                          # → 5.25
    centered = [(x - mx, y - my) for x, y in data]
    first = centered[0]                                       # → (-3.0, -3.25)
    print(f"mean = ({mx}, {my}), first centered point = {first}")
    return (abs(mx - 4.0) < 1e-12 and abs(my - 5.25) < 1e-12
            and abs(first[0] + 3.0) < 1e-12 and abs(first[1] + 3.25) < 1e-12)


def exercise_2() -> bool:
    """covariance matrix ကို တွက်၍ diagonal အပေါင်းဖြစ်ခြင်းနှင့် trace ကို စစ်သည်။"""
    data = [(1, 2), (3, 4), (5, 7), (7, 8)]
    n = len(data)
    xs = [p[0] for p in data]
    ys = [p[1] for p in data]
    mx = sum(xs) / n
    my = sum(ys) / n
    cxx = sum((x - mx) ** 2 for x in xs) / (n - 1)              # → 6.666667
    cyy = sum((y - my) ** 2 for y in ys) / (n - 1)              # → 7.583333
    cxy = sum((x - mx) * (y - my) for x, y in data) / (n - 1)   # → 7.0
    trace = cxx + cyy                                           # → 14.25
    print(f"C = [[{cxx:.6f}, {cxy:.4f}], [{cxy:.4f}, {cyy:.6f}]], trace = {trace:.4f}")
    return abs(cxy - 7.0) < 1e-12 and abs(trace - 14.25) < 1e-9 and cxx > 0 and cyy > 0


def exercise_3() -> bool:
    """feature နှစ်ခု၏ correlation ကို တွက်၍ [-1, 1] အတွင်း ရှိခြင်းကို စစ်သည်။"""
    data = [(1, 2), (3, 4), (5, 7), (7, 8)]
    n = len(data)
    xs = [p[0] for p in data]
    ys = [p[1] for p in data]
    mx = sum(xs) / n
    my = sum(ys) / n
    cxx = sum((x - mx) ** 2 for x in xs) / (n - 1)
    cyy = sum((y - my) ** 2 for y in ys) / (n - 1)
    cxy = sum((x - mx) * (y - my) for x, y in data) / (n - 1)
    corr = cxy / math.sqrt(cxx * cyy)                          # → 0.984495
    print(f"correlation = {corr:.6f} (strong positive)")
    return abs(corr - 0.984495) < 1e-6 and -1.0 <= corr <= 1.0


def exercise_4() -> bool:
    """2×2 symmetric matrix C = [[2.5, 1.5], [1.5, 1.5]] ၏ eigenvalue များကို quadratic formula ဖြင့် တွက်သည်။"""
    a, b, d = 2.5, 1.5, 1.5
    trace = a + d                                             # → 4.0
    det = a * d - b * b                                       # → 1.5
    disc = math.sqrt(trace * trace - 4 * det)                 # → ≈ 3.162278
    l1 = (trace + disc) / 2                                   # → 3.581139
    l2 = (trace - disc) / 2                                   # → 0.418861
    ratio = l1 / trace                                        # → 0.8953
    print(f"λ1 = {l1:.6f}, λ2 = {l2:.6f}, explained variance ratio = {ratio:.4f}")
    return abs(l1 - 3.581139) < 1e-6 and abs(l2 - 0.418861) < 1e-6 and abs(l1 + l2 - trace) < 1e-12


if __name__ == "__main__":
    exercises = [
        (exercise_1, "mean_centering"),
        (exercise_2, "covariance_matrix"),
        (exercise_3, "correlation_coefficient"),
        (exercise_4, "eigenvalues_from_quadratic"),
    ]
    ok = 0
    for i, (fn, name) in enumerate(exercises, start=1):
        try:
            good = fn()
        except Exception as exc:  # exercise တစ်ခု ကျရှုံးလျှင် ကျန် exercise များ ဆက်လုပ်သည်
            print(f"[FAIL] exercise_{i} — {type(exc).__name__}: {exc}")
            continue
        if good:
            print(f"[OK] exercise_{i} — {name}")
            ok += 1
    print(f"[OK] {ok}/{len(exercises)} exercises passed.")
