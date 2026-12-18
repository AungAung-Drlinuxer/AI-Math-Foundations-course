"""Module 03 lab 01 — distribution နှင့် expectation: လေ့ကျင့်ခန်း → အဖြေ → quiz.

run: python3 labs/03_uncertainty_and_evidence/01_distributions_and_expectation.py

ဤ lab သည် PMF၊ expectation၊ variance နှင့် Monte Carlo ကို ကိန်းများဖြင့် စစ်သည်။
"""

import math
import random

# --- ပိုင်း ၁ — လေ့ကျင့်ခန်း ---


def exercise_1() -> bool:
    """PMF $p = [0.1, 0.2, 0.4, 0.3]$ ၏ expectation နှင့် variance ကို တွက်ပါ။"""
    # $E[X] = \\sum x p$; $E[X^{2}] = \\sum x^{2} p$; $Var = E[X^{2}] - (E[X])^{2}$
    # -> $E[X] = 1.9$၊ $E[X^{2}] = 4.5$၊ $Var = 0.89$
    p = [0.1, 0.2, 0.4, 0.3]
    values = [0, 1, 2, 3]
    total = sum(p)
    mean = sum(x * pi for x, pi in zip(values, p))
    second = sum(x * x * pi for x, pi in zip(values, p))
    var = second - mean * mean
    print(f"exercise 1: PMF sum = {total}, E[X] = {mean}, E[X²] = {second}, Var = {var}")
    return abs(total - 1.0) < 1e-12 and abs(mean - 1.9) < 1e-12 and abs(var - 0.89) < 1e-9


def exercise_2() -> bool:
    """Poisson(λ = 2) ၏ PMF ကို k = 0…39 အတွက် တွက်၍ mean နှင့် variance ကို စစ်ပါ။"""
    # $P(X = k) = e^{-\\lambda} \\lambda^{k} / k!$; Poisson တွင် mean = variance = λ
    # -> mean ≈ 2.0၊ variance ≈ 2.0
    lam = 2.0
    pmf = [math.exp(-lam) * lam ** k / math.factorial(k) for k in range(0, 40)]
    s = sum(pmf)
    mean = sum(k * pk for k, pk in enumerate(pmf))
    var = sum(k * k * pk for k, pk in enumerate(pmf)) - mean * mean
    print(f"exercise 2: Poisson(2) k = 0..39 → Σ pmf = {s:.10f}, mean = {mean:.6f}, var = {var:.6f}")
    return abs(s - 1.0) < 1e-9 and abs(mean - 2.0) < 1e-6 and abs(var - 2.0) < 1e-6


def exercise_3() -> bool:
    """Uniform(0, 1) ၏ mean နှင့် variance ကို seeded နမူနာ 5000 ဖြင့် ခန့်မှန်းပါ။"""
    # $mean = (a + b)/2 = 0.5$၊ $Var = (b - a)^{2}/12 = 0.08333$
    # -> နမူနာတန်ဖိုးများ ထို ကိန်းနှစ်ခုအနီး ရှိရမည်
    rng = random.Random(42)
    n = 5000
    vals = [rng.random() for _ in range(n)]
    mean = sum(vals) / n
    var = sum(v * v for v in vals) / n - mean * mean
    true_var = 1.0 / 12.0
    print(f"exercise 3: Uniform(0,1) MC(n = {n}): mean = {mean:.4f} (0.5), var = {var:.5f} ({true_var:.5f})")
    return abs(mean - 0.5) < 0.05 and abs(var - true_var) < 0.02


# --- ပိုင်း ၂ — အဖြေ ---


def answer_1() -> bool:
    """Variance ကို အဓိပ္ပာယ်မှ တိုက်ရိုက်တွက်၍ shortcut ဖော်မြူလာနှင့် ညီသည်ကို ပြပါ။"""
    # $Var(X) = E[(X - E[X])^{2}]$ နှင့် $E[X^{2}] - (E[X])^{2}$ သည် တူညီရမည်
    p = [0.1, 0.2, 0.4, 0.3]
    values = [0, 1, 2, 3]
    mean = sum(x * pi for x, pi in zip(values, p))
    var_def = sum((x - mean) ** 2 * pi for x, pi in zip(values, p))
    var_short = sum(x * x * pi for x, pi in zip(values, p)) - mean * mean
    print(f"answer 1: E[X] = {mean}; Var by definition E[(X-μ)²] = {var_def:.6f}")
    print(f"          Var by E[X²] - μ² = {var_short:.6f} (both agree)")
    return abs(var_def - var_short) < 1e-9 and abs(var_def - 0.89) < 1e-9


def answer_2() -> bool:
    """Poisson ဖော်မြူလာမှ mean နှင့် variance ကို k = 0…59 ဖြင့် ပိုတိကျစွာ တွက်ပါ။"""
    # $E[X] = \\lambda$ ဖြစ်သဖြင့် mean = variance = λ ဖြစ်သည်ကို စစ်သည်
    lam = 2.0
    pmf = [math.exp(-lam) * lam ** k / math.factorial(k) for k in range(0, 60)]
    mean = sum(k * pk for k, pk in enumerate(pmf))
    var = sum(k * k * pk for k, pk in enumerate(pmf)) - mean * mean
    print(f"answer 2: Poisson(2) mean = {mean:.6f}, variance = {var:.6f} — mean = variance = λ")
    return abs(mean - lam) < 1e-6 and abs(var - lam) < 1e-6


def answer_3() -> bool:
    """Uniform(0, 1) ၏ exact mean/variance ကို ဖော်မြူလာဖြင့် တွက်၍ MC နှင့် နှိုင်းယှဉ်ပါ။"""
    # $mean = (a + b)/2$၊ $Var = (b - a)^{2}/12$; နမူနာအရေအတွက် ကြီးလျှင် MC သည် ပိုတိကျသည်
    a, b = 0.0, 1.0
    mean = (a + b) / 2.0
    var = (b - a) ** 2 / 12.0
    rng = random.Random(7)
    n = 20000
    samples = [rng.random() for _ in range(n)]
    m = sum(samples) / n
    var_mc = sum(s * s for s in samples) / n - m * m
    print(f"answer 3: Uniform(0,1) exact mean = {mean}, Var = {var:.6f}")
    print(f"          MC(n = {n}) mean = {m:.4f}, Var = {var_mc:.5f}")
    return abs(m - mean) < 0.02 and abs(var_mc - var) < 0.01


# --- ပိုင်း ၃ — quiz စစ်ဆေးချက် ---


def quiz_1() -> bool:
    """Quiz 1 — $p = [0.2, 0.5, 0.3]$ ၏ $E[X]$ (module 03 quiz မေးခွန်း ၁)။"""
    print("quiz 1: p = [0.2, 0.5, 0.3] (values 0, 1, 2) ၏ E[X] သည် မည်မျှနည်း။")
    print("  A) 1.0    B) 1.1    C) 1.7    D) 0.49")
    values = [0, 1, 2]
    p = [0.2, 0.5, 0.3]
    mean = sum(x * pi for x, pi in zip(values, p))
    var = sum(x * x * pi for x, pi in zip(values, p)) - mean * mean
    print(f"အဖြေ — B: E[X] = 0x0.2 + 1x0.5 + 2x0.3 = {mean}; Var = {var:.4f}")
    return abs(mean - 1.1) < 1e-12


def quiz_2() -> bool:
    """Quiz 2 — rare-disease posterior (module 03 quiz မေးခွန်း ၂)။"""
    print("quiz 2: prior 0.01, sensitivity 0.95, specificity 0.95 ဖြစ်လျှင် posterior P(H|E) သည် မည်မျှနည်း။")
    print("  A) 0.95    B) 0.1610 ခန့်    C) 0.0095    D) 0.5")
    prior, sens, spec = 0.01, 0.95, 0.95
    fpr = 1 - spec
    p_e = sens * prior + fpr * (1 - prior)
    post = sens * prior / p_e
    print(f"အဖြေ — B: P(E) = {sens * prior:.4f} + {fpr * (1 - prior):.4f} = {p_e:.4f}; posterior = {post:.6f}")
    return abs(post - 0.16101694915254236) < 1e-6


def quiz_3() -> bool:
    """Quiz 3 — Poisson(λ) ၏ mean နှင့် variance (module 03 quiz မေးခွန်း ၃)။"""
    print("quiz 3: Poisson(λ) ၏ mean နှင့် variance သည် မည်သို့ရှိသနည်း။")
    print("  A) mean λ၊ variance λ²    B) နှစ်ခုလုံး λ    C) mean λ၊ variance 1    D) mean 1၊ variance λ")
    lam = 3.0
    pmf = [math.exp(-lam) * lam ** k / math.factorial(k) for k in range(0, 60)]
    mean = sum(k * pk for k, pk in enumerate(pmf))
    var = sum(k * k * pk for k, pk in enumerate(pmf)) - mean * mean
    print(f"အဖြေ — B: λ = {lam:.0f} အတွက် mean = {mean:.6f}, variance = {var:.6f} — နှစ်ခုလုံး λ")
    return abs(mean - var) < 1e-6 and abs(mean - lam) < 1e-6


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
