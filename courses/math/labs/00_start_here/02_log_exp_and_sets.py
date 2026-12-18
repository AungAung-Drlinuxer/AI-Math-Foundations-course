"""Module 00, lab 2 — log, exp and sets: လေ့ကျင့်ခန်း → အဖြေ → quiz.

run: python3 labs/00_start_here/02_log_exp_and_sets.py
"""

import math
import random

# ကျပန်းကိန်းများကို seed 42 ရှိသည့် instance တစ်ခုတည်းမှ ထုတ်သဖြင့် run တိုင်း တူညီသည်။
rng = random.Random(42)


# --- ပိုင်း ၁ — လေ့ကျင့်ခန်း ---


def exercise_1() -> bool:
    """exp နှင့် log သည် inverse ဖြစ်ကြောင်း စစ်ပါ — exp(log 5) = 5။"""
    value = math.exp(math.log(5.0))
    print(f"exercise 1: log2(8) = {math.log2(8):.1f}, exp(log 5) = {value:.6f}")
    # -> exp(log 5) = 5.0
    return abs(math.log2(8) - 3.0) < 1e-12 and abs(value - 5.0) < 1e-12


def exercise_2() -> bool:
    """log သည် ထုတ်ကုန်ကို ပေါင်းခြင်းသို့ ပြောင်းကြောင်း စစ်ပါ — log(6*7) = log 6 + log 7။"""
    lhs = math.log(6.0 * 7.0)
    rhs = math.log(6.0) + math.log(7.0)
    print(f"exercise 2: log(6*7) = {lhs:.6f}, log 6 + log 7 = {rhs:.6f}")
    # -> တန်ဖိုး နှစ်ခု တူသည်
    return abs(lhs - rhs) < 1e-12


def exercise_3() -> bool:
    """set (အဖွဲ့) ၏ membership ကို စစ်ပါ — 2 ∈ {1, 2, 3}၊ 5 ∉ {1, 2, 3}။"""
    bag = {1, 2, 3}
    print(f"exercise 3: bag = {sorted(bag)}, 2 in bag = {2 in bag}, 5 in bag = {5 in bag}")
    # -> 2 in bag = True
    return (2 in bag) and (5 not in bag)


# --- ပိုင်း ၂ — အဖြေ ---


def answer_1() -> bool:
    """log နှင့် exp တို့ တစ်ခုနှင့်တစ်ခု inverse ဖြစ်ပုံကို အဆင့်လိုက် ပြသည်။"""
    x = 5.0
    ln_x = math.log(x)
    back = math.exp(ln_x)
    print(f"answer 1: ln(5) = {ln_x:.6f}")
    print(f"answer 1: exp(ln 5) = {back:.6f}")
    return abs(back - x) < 1e-12


def answer_2() -> bool:
    """log(a*b) = log a + log b ကို a = 6, b = 7 အတွက် အဆင့်လိုက် ပြသည်။"""
    a, b = 6.0, 7.0
    print(f"answer 2: ln(6) = {math.log(a):.6f}")
    print(f"answer 2: ln(7) = {math.log(b):.6f}")
    print(f"answer 2: ln(6) + ln(7) = {math.log(a) + math.log(b):.6f}")
    print(f"answer 2: ln(42) = {math.log(a * b):.6f}")
    return abs(math.log(a * b) - (math.log(a) + math.log(b))) < 1e-12


def answer_3() -> bool:
    """set သည် ထပ်နေသည့် အဖွဲ့ဝင်များကို ကျဆင်းစေသည်။ ℝ³ ၏ shape နှင့် တွဲပြသည်။"""
    raw = [1, 2, 2, 3, 3]
    distinct = set(raw)
    v = [1.0, 2.0, 3.0]
    print(f"answer 3: raw = {raw}, set(raw) = {sorted(distinct)}")
    print(f"answer 3: v = {v}, len(v) = {len(v)}, v ∈ R^3")
    return len(distinct) == 3 and len(v) == 3


# --- ပိုင်း ၃ — quiz စစ်ဆေးချက် ---


def quiz_1() -> bool:
    """မေးခွန်း — v ∈ ℝ³ ၏ အဓိပ္ပာယ် (module ၏ မေးခွန်း 4)။"""
    print("quiz 4: v ∈ R^3 သည် ဘာကို ဆိုလိုသည်။")
    print("  A) ကိန်းမှန် ၃ ခုပါသော vector")
    print("  B) row ၃ ခုပါသော matrix")
    print("  C) ပါဝါ ၃ တင်ထားသော ကိန်း")
    print("  D) အဖွဲ့ ၃ ဖွဲ့")
    v = [1.5, -2.0, 0.3]
    print(f"  အဖြေ — A: v = {v}, len(v) = {len(v)}")
    return len(v) == 3


def quiz_2() -> bool:
    """မေးခွန်း — L = -sum y log yhat တွင် y = [1, 0, 0], yhat = [0.7, 0.2, 0.1] အတွက် L (module ၏ မေးခွန်း 5)။"""
    print("quiz 5: L = -Σ y log yhat တွင် y = [1, 0, 0], yhat = [0.7, 0.2, 0.1] ဖြစ်လျှင် L သည် မည်မျှနည်း။")
    print("  A) 0.7 ခန့်   B) 0.356675 ခန့်   C) 4.605170 ခန့်   D) 0")
    y = [1.0, 0.0, 0.0]
    yhat = [0.7, 0.2, 0.1]
    loss = -sum(yi * math.log(pi) for yi, pi in zip(y, yhat) if yi != 0.0)
    print(f"  အဖြေ — B: -ln(0.7) = {loss:.6f}")
    return abs(loss - 0.356675) < 1e-6


def quiz_3() -> bool:
    """မေးခွန်း — Python ၏ math.log(x) သုံးသည့် base (module ၏ မေးခွန်း 6)။"""
    print("quiz 6: Python တွင် math.log(x) သည် မည်သည့် base ကို သုံးသည်။")
    print("  A) 2   B) 10   C) e   D) x")
    value = math.log(math.e)
    print(f"  အဖြေ — C: math.log(e) = {value:.1f} ဖြစ်သဖြင့် base e ဖြစ်သည်")
    return abs(value - 1.0) < 1e-12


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
