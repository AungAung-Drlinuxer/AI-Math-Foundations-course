"""Descriptive statistics (mean, median, variance, z-score) နှင့် Pearson/Spearman — run: python3 drills/07_measuring_and_judging/02_stats_and_correlation.py"""

# ဤ drill သည် data တစ်ခု၏ center (mean, median) နှင့် spread (variance, sd) ကို တိုင်းသည်။
# Mean, median, population variance နှင့် sample variance (Bessel correction) ကို နှိုင်းယှဉ်ပြီး
# z-score ပြောင်းလျှင် mean 0, variance 1 ဖြစ်ကြောင်း စစ်သည်။ Pearson correlation သည်
# linear relationship ကိုသာ တိုင်းပြီး Spearman correlation သည် monotonic relationship ကို ဖမ်းကြောင်း
# y = x^3 ဖြင့် ပြသည်။ `# →` တွင် ရလဒ် မှတ်ထားသည်။

import math


def mean(a):
    return sum(a) / len(a)


def pearson(a, b):
    """Pearson correlation — covariance ကို sd နှစ်ခု၏ ထုတ်ကုန်ဖြင့် စားသည်။"""
    ma, mb = mean(a), mean(b)
    num = sum((x - ma) * (y - mb) for x, y in zip(a, b))
    den = math.sqrt(sum((x - ma) ** 2 for x in a) * sum((y - mb) ** 2 for y in b))
    return num / den


def ranks(a):
    """တန်ဖိုးများကို အစဉ်လိုက် နံပါတ် (rank) သို့ ပြောင်းသည်။"""
    order = sorted(range(len(a)), key=lambda i: a[i])
    r = [0.0] * len(a)
    for pos, i in enumerate(order):
        r[i] = pos + 1.0
    return r


def exercise_1() -> bool:
    """Mean, median, variance နှစ်မျိုးနှင့် sd ကို တွက်သည်။"""
    d = [2, 4, 4, 4, 5, 5, 7, 9]
    n = len(d)
    m = mean(d)                                        # → 5.0
    s = sorted(d)
    median = (s[n // 2 - 1] + s[n // 2]) / 2           # → 4.5
    pvar = sum((v - m) ** 2 for v in d) / n            # → 4.0
    svar = sum((v - m) ** 2 for v in d) / (n - 1)      # → 4.571428571428571
    print(f"data = {d}: mean = {m}, median = {median}, pop var = {pvar}, sample var = {svar:.6f}, sd = {math.sqrt(pvar)}")
    return abs(m - 5.0) < 1e-12 and abs(median - 4.5) < 1e-12 and abs(pvar - 4.0) < 1e-12 and abs(svar - 4.571428571428571) < 1e-9


def exercise_2() -> bool:
    """Z-score ပြောင်းလျှင် mean 0, variance 1 ဖြစ်သည်။"""
    d = [2, 4, 4, 4, 5, 5, 7, 9]
    m = mean(d)
    sd = math.sqrt(sum((v - m) ** 2 for v in d) / len(d))
    z = [(v - m) / sd for v in d]                      # → [-1.5, -0.5, -0.5, -0.5, 0, 0, 1, 2]
    print(f"z-scores = {z}; sum(z) = {sum(z):.2e}, mean(z²) = {sum(v * v for v in z) / len(z)}")
    return abs(sum(z)) < 1e-12 and abs(sum(v * v for v in z) / len(z) - 1.0) < 1e-12 and z[0] == -1.5 and z[-1] == 2.0


def exercise_3() -> bool:
    """Pearson သည် linear အတွက် 1.0; covariance သည် unit ပေါ်တွင် မူတည်သည်။"""
    xs = [1, 2, 3, 4, 5]
    lin = [2 * v + 1 for v in xs]
    r1 = pearson(xs, lin)                              # → 1.0
    cov1 = sum((xs[i] - mean(xs)) * (lin[i] - mean(lin)) for i in range(len(xs))) / len(xs)
    lin10 = [10 * v for v in lin]
    cov10 = sum((xs[i] - mean(xs)) * (lin10[i] - mean(lin10)) for i in range(len(xs))) / len(xs)
    r10 = pearson(xs, lin10)                           # → 1.0 (မပြောင်း)
    print(f"y = 2x + 1: Pearson = {r1}; covariance = {cov1:.3f} → 10 ဆ ချဲ့လျှင် cov = {cov10:.3f}, Pearson = {r10}")
    return abs(r1 - 1.0) < 1e-12 and abs(r10 - 1.0) < 1e-12 and abs(cov10 - 10 * cov1) < 1e-9


def exercise_4() -> bool:
    """y = x^3 တွင် Pearson < 1 ဖြစ်သော်လည်း Spearman = 1 ဖြစ်သည်။"""
    xs = [1, 2, 3, 4, 5]
    cube = [v ** 3 for v in xs]
    rp = pearson(xs, cube)                             # → 0.9431175138077005
    rs = pearson(ranks(xs), ranks(cube))               # → 1.0
    print(f"y = x³: Pearson = {rp:.6f} (linear မဟုတ်), Spearman = {rs} (monotonic)")
    return abs(rp - 0.9431175138077005) < 1e-9 and abs(rs - 1.0) < 1e-12 and rp < 1.0


if __name__ == "__main__":
    ok = 0
    names = [
        "spread_and_center",
        "zscore_properties",
        "pearson_and_covariance",
        "pearson_vs_spearman",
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
