#!/usr/bin/env python3
"""Lab 03 — Uncertainty & Evidence: distributions, Bayes, enumeration, inverse-CDF sampling."""
import math
import random


def exercise_1():
    p = [0.2, 0.5, 0.3]
    assert abs(sum(p) - 1.0) < 1e-12
    assert all(pi >= 0 for pi in p)
    values = [0, 1, 2]
    mean = sum(x * pi for x, pi in zip(values, p))
    second = sum(x * x * pi for x, pi in zip(values, p))
    var = second - mean * mean
    assert abs(mean - 1.1) < 1e-12
    assert abs(second - 1.7) < 1e-12
    assert abs(var - 0.49) < 1e-12
    # Poisson(3): mean = variance = 3
    lam = 3.0
    pmf = [math.exp(-lam) * lam ** k / math.factorial(k) for k in range(0, 30)]
    assert abs(sum(pmf) - 1.0) < 1e-9
    pois_mean = sum(k * p for k, p in enumerate(pmf))
    pois_var = sum((k - pois_mean) ** 2 * p for k, p in enumerate(pmf))
    assert abs(pois_mean - 3.0) < 1e-9 and abs(pois_var - 3.0) < 1e-9
    print(f"categorical: sum = {sum(p):.1f}, E[X] = {mean}, E[X²] = {second}, Var = {var}")
    print(f"Poisson(3): Σ pmf = {sum(pmf):.10f}, mean = {pois_mean:.6f}, var = {pois_var:.6f}")
    print("[OK] exercise_1 — categorical_expectation: PMF sums to 1; E[X], Var = E[X²] − E[X]²")


def exercise_2():
    prior, sens, spec = 0.01, 0.95, 0.95
    fpr = 1 - spec
    p_pos = sens * prior + fpr * (1 - prior)
    post = sens * prior / p_pos
    assert abs(p_pos - 0.059) < 1e-12
    assert abs(post - 0.16101694915254236) < 1e-9
    assert abs(post - 0.1610) < 1e-4
    print(f"P(+) = {p_pos:.4f}, P(disease | +) = {post:.6f} (≈ 0.1610)")
    print("[OK] exercise_2 — bayes_posterior: prior × likelihood / evidence")
    print("     (sensitivity 95%, specificity 95% → 16.1% is still a coin flip's distant cousin)")


def exercise_3():
    wins_stay = 0
    wins_switch = 0
    total = 0
    for car in range(3):
        for choice in range(3):
            # host always opens a goat door among the two doors not chosen
            goat_doors = [d for d in range(3) if d != choice and d != car]
            open_door = goat_doors[0] if goat_doors else (choice + 1) % 3   # choice == car → host opens either goat
            switch = [d for d in range(3) if d != choice and d != open_door][0]
            total += 1
            wins_stay += (choice == car)
            wins_switch += (switch == car)
    assert total == 9
    assert wins_stay == 3 and wins_switch == 6
    assert abs(wins_switch / total - 2 / 3) < 1e-12
    assert abs(wins_stay / total - 1 / 3) < 1e-12
    print(f"(car, choice) pairs = {total}; stay wins = {wins_stay}/9 = 1/3; switch wins = {wins_switch}/9 = 2/3")
    print("[OK] exercise_3 — monty_hall_enumeration: 9 equally likely pairs; switching wins 6/9 = 2/3")


def exercise_4():
    rng = random.Random(42)
    n = 4000
    samples = [-math.log(1 - rng.random()) for _ in range(n)]   # exponential(λ=1) by inverse CDF
    assert all(s >= 0 for s in samples)
    mean = sum(samples) / n
    second = sum(s * s for s in samples) / n
    var = second - mean * mean
    assert abs(mean - 1.0) < 0.1
    assert abs(var - 1.0) < 0.2
    # Monte Carlo estimate of P(X > 2) = e^-2 ≈ 0.1353
    p_gt2 = sum(1 for s in samples if s > 2) / n
    assert abs(p_gt2 - math.exp(-2)) < 0.03
    print(f"exponential(1) via −ln(1 − u): n = {n}, mean = {mean:.4f}, var = {var:.4f} (true 1.0)")
    print(f"Monte Carlo P(X > 2) = {p_gt2:.4f} (true e^-2 = {math.exp(-2):.4f})")
    print("[OK] exercise_4 — inverse_cdf_sampling: u ~ Uniform(0,1) → F⁻¹(u) has the right distribution")


def main():
    exercise_1()
    exercise_2()
    exercise_3()
    exercise_4()
    print("[PASS] All 4/4 exercises passed successfully.")


if __name__ == "__main__":
    main()
