"""Logarithm နှင့် exp ကို လေ့ကျင့်သည့် drill — run: python3 drills/00_start_here/02_log_and_exp.py"""

# log သည် "မည်သည့် ပါဝါကို ထည့်လျှင် ဤကိန်း ရမည်နည်း" ဟူသော မေးခွန်းကို ဖြေသည်၊ exp သည် ဆန့်ကျင်ဘက် ဖြစ်သည်။
# Base ကို သတိပြုရမည် — math.log(x) သည် base e (ln) ဖြစ်ပြီး math.log2(x) သည် base 2 ဖြစ်သည်။
# float ကိန်းများကို == ဖြင့် မနှိုင်းယှဉ်ဘဲ tolerance ဖြင့် စစ်သည်။


import math


def exercise_1() -> bool:
    """log2 သည် ပါဝါကို ရှာကြောင်း စစ်သည်။"""
    a = math.log2(8)
    b = math.log2(32)
    print("log2(8) =", a, "| log2(32) =", b)   # → log2(8) = 3.0 | log2(32) = 5.0
    return a == 3.0 and b == 5.0


def exercise_2() -> bool:
    """log(ab) = log a + log b ဖြစ်ကြောင်း ကိန်းများဖြင့် စစ်သည်။"""
    a, b = 6.0, 7.0
    lhs = math.log(a * b)
    rhs = math.log(a) + math.log(b)
    print("ln(42) =", round(lhs, 6), "| ln6 + ln7 =", round(rhs, 6))   # → ln(42) = 3.73767 | ln6 + ln7 = 3.73767
    return abs(lhs - rhs) < 1e-12


def exercise_3() -> bool:
    """exp သည် log ၏ Inverse ဖြစ်ကြောင်းနှင့် log(a^k) = k log a ကို စစ်သည်။"""
    x = 5.0
    inverse_ok = abs(math.exp(math.log(x)) - x) < 1e-9
    power_ok = abs(math.log(8.0) - 3.0 * math.log(2.0)) < 1e-12
    print("exp(ln 5) =", round(math.exp(math.log(x)), 6), "| ln(8) =", round(math.log(8.0), 6))   # → exp(ln 5) = 5.0 | ln(8) = 2.079442
    return inverse_ok and power_ok


def exercise_4() -> bool:
    """Loss တွင် သုံးသည့် -ln(p) သည် p ငယ်လျှင် ကြီးကြောင်း စစ်သည်။"""
    confident_correct = -math.log(0.99)   # → 0.01005 (Loss နည်း)
    confident_wrong = -math.log(0.01)      # → 4.60517 (Loss ကြီး)
    print("−ln(0.99) =", round(confident_correct, 6), "| −ln(0.01) =", round(confident_wrong, 6))
    return abs(confident_correct - 0.010050) < 1e-5 and abs(confident_wrong - 4.605170) < 1e-5


if __name__ == "__main__":
    names = ["log2_power", "log_product_rule", "exp_inverse_and_power", "loss_from_log"]
    fns = [exercise_1, exercise_2, exercise_3, exercise_4]
    ok = 0
    for i, fn in enumerate(fns, start=1):
        try:
            good = fn()
        except Exception as exc:  # exercise တစ်ခု မအောင်မြင်လျှင် ကျန်ကို ဆက်လုပ်သည်
            print(f"[FAIL] exercise_{i} — {type(exc).__name__}: {exc}")
            continue
        if good:
            print(f"[OK] exercise_{i} — {names[i - 1]}")
            ok += 1
    print(f"[OK] {ok}/{len(fns)} exercises passed.")
