"""Random walk ၏ √n scaling နှင့် Markov chain stationary distribution — run: python3 drills/08_waves_graphs_random/03_random_walk_and_markov.py"""

# ဤ drill သည် 1D random walk ကို fixed seed ဖြင့် simulation လုပ်ပြီး E[S_n] = 0 နှင့်
# E[S_n²] = n (sd = √n) ကို စစ်သည်။ ထို့နောက် Markov chain ၏ transition matrix ကို သုံး၍
# မည်သည့် အစ state မှစစေ stationary distribution သို့ ရောက်ကြောင်း ကိန်းများဖြင့် အတည်ပြုသည်။
# မျှော်လင့်ရလဒ်တိုင်းကို `# →` comment ဖြင့် မှတ်ထားသည်။

import math
import random


def exercise_1() -> bool:
    """Step တစ်ခု X ၏ mean နှင့် variance သည် 0 နှင့် 1 ဖြစ်သည်။"""
    xs = [1, -1]
    m = sum(xs) / len(xs)                            # → 0.0
    var = sum((v - m) ** 2 for v in xs) / len(xs)    # → 1.0
    print(f"X ∈ {{+1, -1}}: mean = {m}, variance = {var}, sd = {math.sqrt(var)}")
    return m == 0.0 and var == 1.0


def exercise_2() -> bool:
    """Random walk — E[S_n] ≈ 0, E[S_n²] ≈ n ကို simulation ဖြင့် စစ်သည်။"""
    rng = random.Random(3)
    trials, steps = 2000, 400
    total, total_sq = 0, 0
    for _ in range(trials):
        pos = 0
        for _ in range(steps):
            pos += 1 if rng.random() < 0.5 else -1
        total += pos
        total_sq += pos * pos
    msd = total_sq / trials                          # → ~416.62 (သီအိုရီ 400)
    print(f"{trials} trials × {steps} steps: mean S_n = {total / trials:.3f}, mean S_n² = {msd:.2f} (n = {steps}, ratio {msd / steps:.4f})")
    return abs(total / trials) < 4.0 and abs(msd - steps) <= 0.15 * steps


def exercise_3() -> bool:
    """Markov chain — မည်သည့် အစ state မှစစေ stationary distribution သို့ ရောက်သည်။"""
    P = [[0.9, 0.1], [0.5, 0.5]]
    pi = [1.0, 0.0]
    for _ in range(50):
        pi = [sum(pi[i] * P[i][j] for i in range(2)) for j in range(2)]
    print(f"[1, 0] မှ 50 ကြိမ် transition လုပ်လျှင် → {[round(v, 6) for v in pi]} (= 5/6, 1/6)")
    return abs(pi[0] - 5 / 6) < 1e-9 and abs(pi[1] - 1 / 6) < 1e-9


def exercise_4() -> bool:
    """Stationary distribution π သည် πP = π နှင့် row sum = 1 ကို ပြည့်မှီသည်။"""
    P = [[0.9, 0.1], [0.5, 0.5]]
    row_sums_ok = all(abs(sum(row) - 1.0) < 1e-12 for row in P)
    pi = [5 / 6, 1 / 6]
    check = [sum(pi[i] * P[i][j] for i in range(2)) for j in range(2)]
    print(f"row sums = 1 → {row_sums_ok}; [5/6, 1/6] P = {[round(v, 6) for v in check]} = π")
    return row_sums_ok and abs(check[0] - pi[0]) < 1e-12 and abs(check[1] - pi[1]) < 1e-12


if __name__ == "__main__":
    ok = 0
    names = [
        "step_mean_and_variance",
        "random_walk_scaling",
        "markov_stationary",
        "stationary_check",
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
