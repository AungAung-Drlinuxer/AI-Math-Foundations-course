"""Module 03 lab 02 — Bayes နှင့် sampling: လေ့ကျင့်ခန်း → အဖြေ → quiz.

run: python3 labs/03_uncertainty_and_evidence/02_bayes_and_sampling.py

ဤ lab သည် Bayes theorem၊ Monty Hall enumeration နှင့် inverse CDF sampling ကို စစ်သည်။
"""

import math
import random

# --- ပိုင်း ၁ — လေ့ကျင့်ခန်း ---


def exercise_1() -> bool:
    """Prior 0.05၊ sensitivity 0.80၊ specificity 0.90 အတွက် posterior $P(H | E)$ ကို တွက်ပါ။"""
    # $P(E) = P(E | H) P(H) + P(E | \\lnot H) P(\\lnot H)$; $post = P(E | H) P(H) / P(E)$
    # -> $P(E) = 0.1350$၊ posterior ≈ 0.2963
    prior, sens, spec = 0.05, 0.80, 0.90
    fpr = 1 - spec
    p_e = sens * prior + fpr * (1 - prior)
    post = sens * prior / p_e
    print(f"exercise 1: P(E) = {sens * prior:.4f} + {fpr * (1 - prior):.4f} = {p_e:.4f}; posterior = {post:.6f}")
    return abs(p_e - 0.135) < 1e-9 and abs(post - 0.2962962962962963) < 1e-9


def exercise_2() -> bool:
    """Monty Hall ကို seeded ရေတွက်မှုဖြင့် ခန့်မှန်းပါ; switch အောင်နှုန်းသည် 2/3 ခန့် ရရမည်။"""
    # host သည် ရွေးမထားသည့် ဆိတ်တံခါးကို အမြဲဖွင့်သည်; switch သည် ကျန်တံခါး ဖြစ်သည်
    rng = random.Random(42)
    n = 3000
    wins_switch = 0
    for _ in range(n):
        car = rng.randrange(3)
        choice = rng.randrange(3)
        goats = [d for d in range(3) if d != choice and d != car]
        open_door = goats[rng.randrange(len(goats))] if goats else choice
        switch = [d for d in range(3) if d != choice and d != open_door][0]
        wins_switch += (switch == car)
    rate = wins_switch / n
    print(f"exercise 2: switch win rate over {n} runs = {rate:.4f} (theory 2/3 = {2 / 3:.4f})")
    return abs(rate - 2 / 3) < 0.03


def exercise_3() -> bool:
    """Inverse CDF ဖြင့် exponential(2) မှ နမူနာယူ၍ mean ကို စစ်ပါ။"""
    # $F(x) = 1 - e^{-2x}$ ဖြစ်သဖြင့် $X = -\\ln(1 - U)/2$
    # -> mean ≈ 0.5၊ variance ≈ 0.25
    rng = random.Random(42)
    n = 4000
    samples = [-math.log(1 - rng.random()) / 2.0 for _ in range(n)]
    mean = sum(samples) / n
    var = sum(s * s for s in samples) / n - mean * mean
    print(f"exercise 3: exponential(2) via inverse CDF: n = {n}, mean = {mean:.4f} (0.5), var = {var:.4f} (0.25)")
    return abs(mean - 0.5) < 0.05 and abs(var - 0.25) < 0.05


# --- ပိုင်း ၂ — အဖြေ ---


def answer_1() -> bool:
    """Posterior ကို လူ 10000 ၏ အရေအတွက်ဖြင့် တွက်၍ ဖော်မြူလာနှင့် ကိုက်သည်ကို ပြပါ။"""
    # true positive နှင့် false positive ကို ရေတွက်၍ posterior ကို စစ်သည်
    prior, sens, spec = 0.05, 0.80, 0.90
    fpr = 1 - spec
    n_people = 10000
    sick = prior * n_people
    tp = sens * sick
    fp = fpr * (n_people - sick)
    post = tp / (tp + fp)
    print(f"answer 1: 10000 ဦးတွင် ရောဂါရှိ {sick:.0f}; true positive = {tp:.0f}, false positive = {fp:.0f}")
    print(f"          posterior = {tp:.0f} / ({tp:.0f} + {fp:.0f}) = {post:.6f}")
    return abs(post - 0.2962962962962963) < 1e-6


def answer_2() -> bool:
    """Monty Hall ကို (car, choice) တွဲ 9 ခုဖြင့် အတိအကျ enumerate ပါ။"""
    # တွဲ 9 ခုသည် equally likely; stay သည် 3/9၊ switch သည် 6/9 အနိုင်ရသည်
    wins_stay = wins_switch = total = 0
    for car in range(3):
        for choice in range(3):
            goats = [d for d in range(3) if d != choice and d != car]
            open_door = goats[0] if goats else (choice + 1) % 3
            switch = [d for d in range(3) if d != choice and d != open_door][0]
            total += 1
            wins_stay += (choice == car)
            wins_switch += (switch == car)
    print(f"answer 2: (car, choice) pairs = {total}; stay wins = {wins_stay}/{total} = {wins_stay / total:.4f}; switch wins = {wins_switch}/{total} = {wins_switch / total:.4f}")
    return total == 9 and wins_stay == 3 and wins_switch == 6


def answer_3() -> bool:
    """Exponential(2) ၏ inverse CDF ကို ဆင်ခြေ၊ $P(X > 1)$ ကို MC နှင့် စစ်ပါ။"""
    # $P(X > 1) = e^{-2 \\times 1} = e^{-2} \\approx 0.1353$
    rng = random.Random(1)
    n = 100000
    samples = [-math.log(1 - rng.random()) / 2.0 for _ in range(n)]
    mean = sum(samples) / n
    p_gt1 = sum(1 for s in samples if s > 1.0) / n
    exact = math.exp(-2.0)
    print(f"answer 3: exponential(2) MC(n = {n}): mean = {mean:.4f} (0.5)")
    print(f"          P(X > 1) = {p_gt1:.4f} (e^-2 = {exact:.4f})")
    return abs(mean - 0.5) < 0.02 and abs(p_gt1 - exact) < 0.01


# --- ပိုင်း ၃ — quiz စစ်ဆေးချက် ---


def quiz_1() -> bool:
    """Quiz 1 — Monty Hall တံခါးပြောင်းလျှင် နိုင်ခြေ (module 03 quiz မေးခွန်း ၄)။"""
    print("quiz 1: Monty Hall ပြဿနာတွင် တံခါးပြောင်းလျှင် နိုင်ခြေ မည်မျှနည်း။")
    print("  A) 1/3    B) 1/2    C) 2/3    D) 1")
    wins_switch = total = 0
    for car in range(3):
        for choice in range(3):
            goats = [d for d in range(3) if d != choice and d != car]
            open_door = goats[0] if goats else (choice + 1) % 3
            switch = [d for d in range(3) if d != choice and d != open_door][0]
            total += 1
            wins_switch += (switch == car)
    print(f"အဖြေ — C: switch အောင်နှုန်း = {wins_switch}/{total} = {wins_switch / total:.4f} = 2/3")
    return abs(wins_switch / total - 2 / 3) < 1e-12


def quiz_2() -> bool:
    """Quiz 2 — Uniform(0, 1) မှ exponential(λ = 2) နမူနာယူသည့် ဖော်မြူလာ (module 03 quiz မေးခွန်း ၅)။"""
    print("quiz 2: U ~ Uniform(0, 1) မှ exponential(λ = 2) နမူနာယူသည့် ဖော်မြူလာမှာ ဘာနည်း။")
    print("  A) X = -ln(1 - U)/2    B) X = 2U    C) X = ln(U)/2    D) X = U²")
    rng = random.Random(42)
    n = 40000
    xs = [-math.log(1 - rng.random()) / 2.0 for _ in range(n)]
    mean = sum(xs) / n
    b_mean = 2.0 * 0.5
    print(f"အဖြေ — A: inverse CDF X = -ln(1 - U)/2; MC mean = {mean:.4f} (theory 0.5)")
    print(f"          B (X = 2U) ဖြစ်လျှင် mean = {b_mean:.1f} ဖြစ်သဖြင့် မမှန်")
    return abs(mean - 0.5) < 0.02


def quiz_3() -> bool:
    """Quiz 3 — prior 0.02၊ sensitivity 0.90၊ specificity 0.90 ၏ posterior (base-rate ဥပမာ)။"""
    print("quiz 3: prior 0.02, sensitivity 0.90, specificity 0.90 ဖြစ်လျှင် posterior P(H|E) သည် မည်မျှနည်း။")
    print("  A) 0.90    B) 0.018    C) 0.1552 ခန့်    D) 0.5")
    prior, sens, spec = 0.02, 0.90, 0.90
    fpr = 1 - spec
    p_e = sens * prior + fpr * (1 - prior)
    post = sens * prior / p_e
    print(f"အဖြေ — C: P(E) = {sens * prior:.4f} + {fpr * (1 - prior):.4f} = {p_e:.4f}; posterior = {post:.6f}")
    return abs(post - 0.15517241379310343) < 1e-9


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
