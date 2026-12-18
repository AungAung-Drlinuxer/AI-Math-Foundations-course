"""inverse-CDF sampling and Monte Carlo estimation — run: python3 drills/03_uncertainty_and_evidence/03_sampling_and_monte_carlo.py"""

# ဤ drill တွင် distribution တစ်ခုမှ နမူနာယူခြင်းနှင့် Monte Carlo ခန့်မှန်းခြင်းကို လေ့လာသည်။
# နမူနာအားလုံးသည် fixed seed ရှိသည့် random.Random(seed) မှ ထွက်သဖြင့် run တိုင်း ရလဒ် တူညီသည်။
# Monte Carlo ခန့်မှန်းချက်၏ အမှားသည် နမူနာအရေအတွက် တိုးလျှင် လျော့သည်ကို နောက်ဆုံး exercise တွင် မြင်ရမည်။

import math
import random


def exercise_1() -> bool:
    """inverse CDF ဖြင့် exponential(1) မှ နမူနာယူ၍ ပျမ်းမျှနှင့် variance ကို စစ်သည်။"""
    rng = random.Random(42)
    n = 4000
    samples = [-math.log(1 - rng.random()) for _ in range(n)]  # → exponential(1) နမူနာများ
    mean = sum(samples) / n                                    # → ≈ 1.0122
    var = sum(s * s for s in samples) / n - mean * mean        # → ≈ 1.0564
    print(f"n = {n}, mean = {mean:.4f}, variance = {var:.4f} (true mean/variance = 1.0)")
    return abs(mean - 1.0) < 0.1 and abs(var - 1.0) < 0.2 and all(s >= 0 for s in samples)


def exercise_2() -> bool:
    """ထို နမူနာများမှ P(X > 2) ကို ခန့်မှန်း၍ သီအိုရီတန်ဖိုး e^-2 နှင့် နှိုင်းယှဉ်သည်။"""
    rng = random.Random(42)
    n = 4000
    samples = [-math.log(1 - rng.random()) for _ in range(n)]
    p_gt2 = sum(1 for s in samples if s > 2) / n               # → ≈ 0.1288
    exact = math.exp(-2)                                       # → ≈ 0.1353
    print(f"Monte Carlo P(X > 2) = {p_gt2:.4f}, exact e^-2 = {exact:.4f}")
    return abs(p_gt2 - exact) < 0.03


def exercise_3() -> bool:
    """Monte Carlo ဖြင့် ∫₀¹ x² dx = 1/3 ကို ခန့်မှန်းသည်။"""
    rng = random.Random(7)
    n = 20000
    total = 0.0
    for _ in range(n):
        x = rng.random()                                       # → Uniform(0, 1)
        total += x * x
    estimate = total / n                                       # → ≈ 0.3333
    print(f"n = {n}, Monte Carlo ∫₀¹ x² dx = {estimate:.4f} (true 1/3 = {1 / 3:.4f})")
    return abs(estimate - 1 / 3) < 0.01


def exercise_4() -> bool:
    """law of large numbers — အန်စာတုံးကို အကြိမ်များစွာ လှဲ၍ ပျမ်းမျှသည် 3.5 သို့ ချဉ်းကပ်သည်ကို စစ်သည်။"""
    rng = random.Random(123)
    faces = [1, 2, 3, 4, 5, 6]
    n = 60000
    total = 0
    for _ in range(n):
        total += faces[rng.randrange(6)]
    mean = total / n                                           # → ≈ 3.5
    print(f"n = {n} rolls, sample mean = {mean:.4f} (true expectation = 3.5)")
    return abs(mean - 3.5) < 0.05


if __name__ == "__main__":
    exercises = [
        (exercise_1, "inverse_cdf_exponential"),
        (exercise_2, "monte_carlo_tail_probability"),
        (exercise_3, "monte_carlo_integral"),
        (exercise_4, "law_of_large_numbers"),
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
