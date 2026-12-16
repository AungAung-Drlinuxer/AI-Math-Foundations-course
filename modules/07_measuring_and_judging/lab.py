#!/usr/bin/env python3
"""Lab 07 — Measuring & Judging: distances, correlation, spread/z-scores, convexity and Jensen."""
import math


def dot(a, b):
    return sum(x * y for x, y in zip(a, b))


def norm(a):
    return math.sqrt(dot(a, a))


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


def exercise_1():
    x, y = (1, 2), (4, 6)
    l1 = sum(abs(a - b) for a, b in zip(x, y))
    l2 = math.sqrt(sum((a - b) ** 2 for a, b in zip(x, y)))
    linf = max(abs(a - b) for a, b in zip(x, y))
    cos = dot(x, y) / (norm(x) * norm(y))
    assert l1 == 7 and abs(l2 - 5.0) < 1e-12 and linf == 4
    assert abs(cos - 0.99228) < 1e-3
    # homogeneity: scaling both vectors
    sx, sy = tuple(2 * a for a in x), tuple(2 * b for b in y)
    assert abs(sum(abs(a - b) for a, b in zip(sx, sy)) - 2 * l1) < 1e-12
    assert abs(math.sqrt(sum((a - b) ** 2 for a, b in zip(sx, sy))) - 2 * l2) < 1e-12
    # cosine is scale-invariant
    cos_scaled = dot(sx, sy) / (norm(sx) * norm(sy))
    assert abs(cos_scaled - cos) < 1e-12
    # L∞ ≤ L2 ≤ L1
    assert linf <= l2 <= l1
    print(f"x={x}, y={y}: L1 = {l1}, L2 = {l2}, L∞ = {linf}, cosine = {cos:.6f}")
    print(f"scaled by 2: L1 = {2*l1}, L2 = {2*l2} (homogeneous); cosine unchanged = {cos_scaled:.6f}")
    print("[OK] exercise_1 — distance_metrics: L1, L2, L∞; cosine is scale-invariant")


def exercise_2():
    xs = [1, 2, 3, 4, 5]
    lin = [2 * v + 1 for v in xs]
    assert abs(pearson(xs, lin) - 1.0) < 1e-12
    cube = [v ** 3 for v in xs]
    r_p = pearson(xs, cube)
    r_s = pearson(ranks(xs), ranks(cube))
    assert abs(r_s - 1.0) < 1e-12
    assert 0.5 < r_p < 0.99
    assert abs(r_p - 0.943118) < 1e-5
    # monotone decreasing too
    assert abs(pearson(ranks(xs), ranks(list(reversed(xs)))) + 1.0) < 1e-12
    print(f"y = 2x + 1: Pearson = {pearson(xs, lin):.6f}")
    print(f"y = x³: Pearson = {r_p:.6f} (linear only 0.943), Spearman = {r_s:.6f} (perfectly monotone)")
    print("[OK] exercise_2 — correlation_pearson_spearman: rank correlation captures monotone nonlinearity")


def exercise_3():
    d = [2, 4, 4, 4, 5, 5, 7, 9]
    n = len(d)
    m = sum(d) / n
    pvar = sum((v - m) ** 2 for v in d) / n
    svar = sum((v - m) ** 2 for v in d) / (n - 1)
    sd = math.sqrt(pvar)
    z = [(v - m) / sd for v in d]
    s = sorted(d)
    median = (s[n // 2 - 1] + s[n // 2]) / 2
    assert abs(m - 5.0) < 1e-12
    assert abs(pvar - 4.0) < 1e-12
    assert abs(svar - 4.571428571428571) < 1e-9
    assert abs(math.sqrt(pvar) - 2.0) < 1e-12
    assert abs(sum(z)) < 1e-12
    assert abs(sum(zi * zi for zi in z) / n - 1.0) < 1e-12
    assert abs(median - 4.5) < 1e-12
    print(f"data = {d}: mean = {m}, median = {median}, pop var = {pvar} (sd {sd}), sample var = {svar:.6f}")
    print(f"z-scores = {z}; Σz = {sum(z):.2e}, mean(z²) = {sum(v*v for v in z)/n}")
    print("[OK] exercise_3 — spread_and_zscore: population vs sample variance; z-scores sum to 0")


def exercise_4():
    def f(x):
        return x * x

    def g(x):
        return x ** 3

    # second difference of f at 0 with h = 1 → 2 > 0 (convex)
    assert f(1) - 2 * f(0) + f(-1) > 0
    # second difference of g at -1 → g(0) - 2g(-1) + g(-2) = 0 + 2 - 8 = -6 < 0 (not convex)
    sd_g = g(0) - 2 * g(-1) + g(-2)
    assert sd_g < 0
    # convexity inequality: f(t x + (1-t) y) <= t f(x) + (1-t) f(y)
    for t in (0.25, 0.5, 0.75):
        assert f(t * 0 + (1 - t) * 4) <= t * f(0) + (1 - t) * f(4) + 1e-12
    # Jensen: f(mean) <= mean(f)
    xs = [1.0, 3.0]
    jensen = f(sum(xs) / len(xs)) <= sum(f(v) for v in xs) / len(xs)
    assert jensen
    assert abs(sum(f(v) for v in xs) / len(xs) - 5.0) < 1e-12   # (1+9)/2
    assert abs(f(sum(xs) / len(xs)) - 4.0) < 1e-12
    assert g(0) - 0 == 0
    print("f(x)=x²: second difference at 0 → 2 > 0 (convex); g(x)=x³: second difference at −1 → −6 < 0 (not convex)")
    print(f"Jensen for x² on [1, 3]: f(mean) = {f(2.0)} ≤ mean(f) = {sum(f(v) for v in xs)/len(xs)}")
    print("[OK] exercise_4 — convexity_and_jensen: f(tx+(1−t)y) ≤ tf(x)+(1−t)f(y); f(E[X]) ≤ E[f(X)]")


def main():
    exercise_1()
    exercise_2()
    exercise_3()
    exercise_4()
    print("[PASS] All 4/4 exercises passed successfully.")


if __name__ == "__main__":
    main()
