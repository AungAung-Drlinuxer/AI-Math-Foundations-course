"""Floating point — 0.1 + 0.2, epsilon, ulp, catastrophic cancellation — run: python3 drills/06_numbers_in_the_machine/02_floating_point.py"""

# ဤ drill သည် Python float (binary64) ၏ တိကျမှု ကန့်သတ်ချက်များကို ကိန်းအစစ်ဖြင့် ပြသည်။
# 0.1 + 0.2 သည် 0.3 နှင့် တိတိကျကျ တူသည်ဟု မဆိုနိုင်ကြောင်း၊ machine epsilon သည် 2^-52
# ဖြစ်ကြောင်း၊ ကိန်းကြီးများ နုတ်လျှင် digit ဆုံးရှုံးကြောင်း (catastrophic cancellation) ကို စစ်သည်။
# Cancellation ရှောင်ရန် formula ကို အသွင်ပြောင်းနည်းလည်း ပါသည်။ `# →` တွင် ရလဒ် မှတ်ထားသည်။

import math


def exercise_1() -> bool:
    """0.1 + 0.2 သည် 0.3 နှင့် တိတိကျကျ တူသည်ဟု မဆိုနိုင်ကြောင်း စစ်သည်။"""
    s = 0.1 + 0.2
    exact = (s == 0.3)              # → False
    close = math.isclose(s, 0.3)    # → True
    print(f"0.1 + 0.2 = {s!r}; == 0.3 → {exact}; isclose → {close}")
    return (s == 0.30000000000000004) and (not exact) and close


def exercise_2() -> bool:
    """Machine epsilon (2^-52) နှင့် 1.0 ၏ တိကျမှု ကန့်သတ်ချက်။"""
    epsilon = 2.0 ** -52              # → 2.220446049250313e-16
    one_plus = (1.0 + 1e-16 == 1.0)   # → True
    print(f"epsilon = 2^-52 = {epsilon!r}; 1.0 + 1e-16 == 1.0 → {one_plus}")
    return abs(epsilon - 2.220446049250313e-16) < 1e-30 and one_plus


def exercise_3() -> bool:
    """ulp — 1e16 ဝန်းကျင်တွင် ကိန်းငယ်များ ပျောက်သည်။"""
    u = math.ulp(1e16)                                        # → 2.0
    absorbed = (1e16 + 1.0 == 1e16)                           # → True
    print(f"ulp(1e16) = {u}; 1e16 + 1.0 == 1e16 → {absorbed}; (1e16 + 1.0) - 1e16 = {(1e16 + 1.0) - 1e16}")
    return u == 2.0 and absorbed and (1e16 + 1.0) - 1e16 == 0.0 and math.ulp(1.0) == 2.0 ** -52


def exercise_4() -> bool:
    """Catastrophic cancellation နှင့် တည်ငြိမ်သော အသွင်ပြောင်းဖော်မြူလာ။"""
    x = 1e-8
    direct = (1 - math.cos(x)) / x ** 2          # → 0.0 (cancellation ကြောင့် digit ပျောက်)
    stable = 2 * math.sin(x / 2) ** 2 / x ** 2   # → 0.5 (တည်ငြိမ်သည်)
    print(f"x = 1e-8: (1 - cos x)/x² = {direct}; 2 sin²(x/2)/x² = {stable}")
    return direct == 0.0 and abs(stable - 0.5) < 1e-12


if __name__ == "__main__":
    ok = 0
    names = [
        "float_representation",
        "machine_epsilon",
        "ulp_absorption",
        "catastrophic_cancellation",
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
