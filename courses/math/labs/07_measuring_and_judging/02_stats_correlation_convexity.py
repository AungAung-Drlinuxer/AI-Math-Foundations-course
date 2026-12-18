"""Module 07 — descriptive statistics, correlation, convexity and Jensen: လေ့ကျင့်ခန်း → အဖြေ → quiz — run: python3 labs/07_measuring_and_judging/02_stats_correlation_convexity.py"""

import math

# --- ပိုင်း ၁ — လေ့ကျင့်ခန်း ---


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
    """[2, 4, 4, 4, 5, 5, 7, 9] ၏ mean, median, population/sample variance ကို တွက်သည်။"""
    d = [2, 4, 4, 4, 5, 5, 7, 9]
    n = len(d)
    m = sum(d) / n
    pvar = sum((v - m) ** 2 for v in d) / n
    svar = sum((v - m) ** 2 for v in d) / (n - 1)
    s = sorted(d)
    med = (s[n // 2 - 1] + s[n // 2]) / 2
    print(f"exercise 1: mean = {m}, median = {med}, pop var = {pvar}, sample var = {svar:.6f}")
    return abs(m - 5.0) < 1e-12 and abs(med - 4.5) < 1e-12 and abs(pvar - 4.0) < 1e-12 and abs(svar - 4.571428571428571) < 1e-9


def exercise_2() -> bool:
    """Pearson နှင့် Spearman — y = 2x + 1 အတွက် 1.0; y = x^3 အတွက် 0.943118 နှင့် 1.0 ရသည်။"""
    xs = [1, 2, 3, 4, 5]
    lin = [2 * v + 1 for v in xs]
    cube = [v ** 3 for v in xs]
    print(f"exercise 2: Pearson(x, 2x+1) = {pearson(xs, lin):.6f}; Pearson(x, x^3) = {pearson(xs, cube):.6f}; Spearman(x, x^3) = {pearson(ranks(xs), ranks(cube)):.6f}")
    return abs(pearson(xs, lin) - 1.0) < 1e-12 and abs(pearson(xs, cube) - 0.9431175138077005) < 1e-9 and abs(pearson(ranks(xs), ranks(cube)) - 1.0) < 1e-12


def exercise_3() -> bool:
    """Convexity နှင့် Jensen — x^2 သည် convex ဖြစ်သည်; x^3 သည် convex မဟုတ်ပါ။"""
    f = lambda t: t * t
    g = lambda t: t ** 3
    f2 = f(1) - 2 * f(0) + f(-1)
    g2 = g(0) - 2 * g(-1) + g(-2)
    xs = [1.0, 3.0]
    jensen = f(sum(xs) / len(xs)) <= sum(f(v) for v in xs) / len(xs)
    print(f"exercise 3: f(x)=x^2 second difference = {f2} > 0; g(x)=x^3 second difference = {g2} < 0; Jensen[1, 3]: {f(2.0)} <= {sum(f(v) for v in xs) / len(xs)} -> {jensen}")
    return f2 == 2 and g2 == -6 and jensen and abs(f(2.0) - 4.0) < 1e-12


# --- ပိုင်း ၂ — အဖြေ ---


def answer_1() -> bool:
    """Mean, variance နှင့် z-score ကို အဆင့်လိုက် တွက်သည်။"""
    d = [2, 4, 4, 4, 5, 5, 7, 9]
    n = len(d)
    m = sum(d) / n
    devs = [v - m for v in d]
    sq = sum(x * x for x in devs)
    pvar = sq / n
    svar = sq / (n - 1)
    sd = math.sqrt(pvar)
    z = [x / sd for x in devs]
    print(f"sum = {sum(d)}; mean = {sum(d)} / {n} = {m}")
    print(f"deviations = {devs}; squared sum = {sq}")
    print(f"population variance = {sq} / {n} = {pvar}; sd = {sd}; sample variance = {sq} / {n - 1} = {svar:.6f}")
    print(f"z-scores = {z}; sum(z) = {sum(z)}; mean(z^2) = {sum(v * v for v in z) / n}")
    return m == 5.0 and sq == 32.0 and pvar == 4.0 and abs(svar - 4.571428571428571) < 1e-9 and abs(sum(z)) < 1e-12 and abs(sum(v * v for v in z) / n - 1.0) < 1e-12


def answer_2() -> bool:
    """Pearson correlation ကို လက်ဖြင့်တွက်သည့် အဆင့်များဖြင့် ပြပြီး Spearman နှင့် နှိုင်းယှဉ်သည်။"""
    xs = [1, 2, 3, 4, 5]
    cube = [v ** 3 for v in xs]
    mx, my = sum(xs) / 5, sum(cube) / 5
    num = sum((x - mx) * (y - my) for x, y in zip(xs, cube))
    dx = sum((x - mx) ** 2 for x in xs)
    dy = sum((y - my) ** 2 for y in cube)
    den = math.sqrt(dx * dy)
    r = num / den
    rs = pearson(ranks(xs), ranks(cube))
    print(f"mean x = {mx}, mean y = {my}; sum((x-mx)(y-my)) = {num}; sum (x-mx)^2 = {dx}; sum (y-my)^2 = {dy}")
    print(f"denominator = sqrt({dx} × {dy}) = {den:.6f}; Pearson = {num} / {den:.6f} = {r:.6f}")
    print(f"ranks -> Spearman = {rs:.6f}; y = 2x + 1 (linear): Pearson = {pearson(xs, [2 * v + 1 for v in xs]):.6f}")
    return num == 304 and abs(den - 322.33522922572394) < 1e-9 and abs(r - 0.9431175138077005) < 1e-9 and abs(rs - 1.0) < 1e-12


def answer_3() -> bool:
    """Convexity စစ်ဆေးခြင်းနှင့် Jensen's inequality ကို ကိန်းများဖြင့် ပြသည်။"""
    f = lambda t: t * t
    g = lambda t: t ** 3
    print(f"f(x)=x^2 second difference at 0: f(1) - 2f(0) + f(-1) = {f(1) - 2 * f(0) + f(-1)} > 0 (convex)")
    print(f"g(x)=x^3 second difference at -1: g(0) - 2g(-1) + g(-2) = {g(0) - 2 * g(-1) + g(-2)} < 0 (not convex)")
    for t in (0.25, 0.5, 0.75):
        lhs = f(t * 0 + (1 - t) * 4)
        rhs = t * f(0) + (1 - t) * f(4)
        print(f"t = {t}: f(t*0 + (1-t)*4) = {lhs} <= {rhs}")
    xs = [1.0, 3.0]
    print(f"Jensen [1, 3]: f(mean) = {f(2.0)} <= mean(f) = {sum(f(v) for v in xs) / len(xs)}")
    print(f"Jensen [1..5]: f(3) = {f(3)} <= mean(f) = {sum(f(v) for v in range(1, 6)) / 5}")
    return f(1) - 2 * f(0) + f(-1) == 2 and g(0) - 2 * g(-1) + g(-2) == -6 and f(2.0) == 4.0 and abs(sum(f(v) for v in xs) / len(xs) - 5.0) < 1e-12


# --- ပိုင်း ၃ — quiz စစ်ဆေးချက် ---


def quiz_1() -> bool:
    """quiz (module 07 · မေးခွန်း 4): f(x) = x^2 convex ဖြစ်ကြောင်း မည်သို့ ပြသနည်း။"""
    print("quiz 1: f(x) = x^2 convex ဖြစ်ကြောင်း မည်သို့ ပြသနည်း။")
    print("A) f(0) = 0 ဖြစ်သဖြင့်   B) f''(x) = 2 > 0 ဖြစ်သဖြင့်   C) f'(x) တိုးသဖြင့် မဟုတ်   D) graph ဆွဲ၍သာ")
    f = lambda t: t * t
    f2 = f(1) - 2 * f(0) + f(-1)
    jensen = f(2.0) <= (f(1.0) + f(3.0)) / 2
    print(f"အဖြေ — B: second derivative f''(x) = 2 > 0; Jensen(x = 1, 3): f(2) = {f(2.0)} <= 5 -> {jensen}")
    return f2 == 2 and jensen


def quiz_2() -> bool:
    """quiz (module 07 · မေးခွန်း 5): feature များ ဆက်စပ်နေလျှင် မည်သည့် distance က ပိုသင့်တော်သနည်း။"""
    print("quiz 2: feature များအကြား correlation ရှိနေလျှင် မည်သည့် distance က ပိုသင့်တော်သနည်း။")
    print("A) L1   B) Euclidean   C) Mahalanobis   D) L∞")
    x, y = (1.0, 2.0), (4.0, 6.0)
    d0, d1 = x[0] - y[0], x[1] - y[1]
    l2v = math.sqrt(d0 ** 2 + d1 ** 2)
    maha_i = math.sqrt(d0 ** 2 + d1 ** 2)                                   # covariance Σ = I
    inv = 1.0 / (1 - 0.8 * 0.8)                                             # Σ = [[1, 0.8], [0.8, 1]]
    maha_c = math.sqrt(inv * (d0 ** 2 - 2 * 0.8 * d0 * d1 + d1 ** 2))
    print(f"အဖြေ — C: Σ = I ဖြစ်လျှင် Mahalanobis = {maha_i:.6f} (L2 = {l2v:.6f} နှင့် တူ); ဆက်စပ်နေသော Σ တွင် = {maha_c:.6f} (ကွာခြားသည်)")
    return abs(maha_i - l2v) < 1e-12 and abs(maha_c - l2v) > 1e-6


def quiz_3() -> bool:
    """quiz (module 07 material): convex f အတွက် Jensen's inequality ၏ ဦးတည်ချက်။"""
    print("quiz 3: convex f အတွက် Jensen's inequality ၏ ဦးတည်ချက် မှန်သည်မှာ ဘာနည်း။")
    print("A) f(E[X]) <= E[f(X)]   B) f(E[X]) >= E[f(X)]   C) f(E[X]) = E[f(X)]   D) မဆိုနိုင်ပါ")
    xs = [1, 2, 3, 4, 5]
    f = lambda t: t * t
    mean = sum(xs) / len(xs)
    lhs = f(mean)
    rhs = sum(f(v) for v in xs) / len(xs)
    print(f"အဖြေ — A: x = 1..5 အတွက် f(mean) = {lhs} <= mean(f) = {rhs}")
    return lhs <= rhs and lhs == 9.0 and rhs == 11.0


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
