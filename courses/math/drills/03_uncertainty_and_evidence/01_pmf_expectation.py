"""Discrete PMF validity, expectation and variance — run: python3 drills/03_uncertainty_and_evidence/01_pmf_expectation.py"""

# ဤ drill တွင် discrete probability distribution တစ်ခု၏ ဂုဏ်သတ္တိ (element အားလုံး ≥ 0၊ ပေါင်းလဒ် 1) ကို စစ်သည်။
# ထို့နောက် expectation E[X] = Σ x P(x) နှင့် variance Var(X) = E[X²] − E[X]² ကို လက်တွေ့ တွက်သည်။
# Exercise တစ်ခုချင်းစီသည် လက်ဖြင့် တွက်ထားသည့် ကိန်းတန်ဖိုးနှင့် တိုက်ဆိုင် စစ်ဆေးသည်။

import math


def exercise_1() -> bool:
    """categorical PMF [0.2, 0.5, 0.3] ၏ ပေါင်းလဒ်နှင့် E[X] ကို စစ်သည်။"""
    p = [0.2, 0.5, 0.3]
    values = [0, 1, 2]
    total = sum(p)                                            # → 1.0
    mean = sum(x * pi for x, pi in zip(values, p))            # → 0×0.2 + 1×0.5 + 2×0.3 = 1.1
    print(f"sum(p) = {total:.1f}, E[X] = {mean:.4f}")
    return abs(total - 1.0) < 1e-12 and all(pi >= 0 for pi in p) and abs(mean - 1.1) < 1e-12


def exercise_2() -> bool:
    """ထို PMF ၏ variance ကို E[X²] − E[X]² ဖြင့် တွက်သည်။"""
    p = [0.2, 0.5, 0.3]
    values = [0, 1, 2]
    mean = sum(x * pi for x, pi in zip(values, p))            # → 1.1
    second = sum(x * x * pi for x, pi in zip(values, p))      # → 1.7
    var = second - mean * mean                                # → 0.49
    sigma = var ** 0.5                                        # → 0.7
    print(f"E[X²] = {second:.4f}, Var = {var:.6f}, σ = {sigma:.4f}")
    return abs(var - 0.49) < 1e-9 and abs(sigma - 0.7) < 1e-9


def exercise_3() -> bool:
    """fair die (uniform 1..6) ၏ E[X] နှင့် variance ကို စစ်သည်။"""
    faces = [1, 2, 3, 4, 5, 6]
    n = len(faces)
    mean = sum(faces) / n                                     # → 3.5
    second = sum(f * f for f in faces) / n                    # → 91/6 ≈ 15.1667
    var = second - mean * mean                                # → 35/12 ≈ 2.9167
    print(f"die mean = {mean:.4f}, variance = {var:.6f} (35/12 = {35 / 12:.6f})")
    return abs(mean - 3.5) < 1e-12 and abs(var - 35 / 12) < 1e-12


def exercise_4() -> bool:
    """Poisson(λ = 3) တွင် mean နှင့် variance နှစ်ခုလုံး λ ဖြစ်ခြင်းကို စစ်သည်။"""
    lam = 3.0
    pmf = [math.exp(-lam) * lam ** k / math.factorial(k) for k in range(0, 30)]
    total = sum(pmf)                                          # → 1.0000000000
    mean = sum(k * pk for k, pk in enumerate(pmf))            # → 3.000000
    var = sum((k - mean) ** 2 * pk for k, pk in enumerate(pmf))  # → 3.000000
    print(f"Σ pmf = {total:.10f}, mean = {mean:.6f}, variance = {var:.6f}")
    return abs(total - 1.0) < 1e-9 and abs(mean - 3.0) < 1e-9 and abs(var - 3.0) < 1e-9


if __name__ == "__main__":
    exercises = [
        (exercise_1, "pmf_and_expectation"),
        (exercise_2, "variance_definition"),
        (exercise_3, "die_mean_and_variance"),
        (exercise_4, "poisson_mean_equals_variance"),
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
