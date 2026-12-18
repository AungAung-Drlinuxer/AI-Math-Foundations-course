"""Stable softmax, log-sum-exp နှင့် Kahan summation — run: python3 drills/06_numbers_in_the_machine/03_stable_softmax.py"""

# ဤ drill သည် exp ကြီးများ overflow ဖြစ်ခြင်းကို ရှောင်သည့် နည်းလမ်းများကို လေ့ကျင့်သည်။
# softmax(z)_i = exp(z_i - m) / sum_j exp(z_j - m) (m = max z) နှင့် log-sum-exp identity
# log sum exp(z) = m + log sum exp(z - m) ကို စစ်သည်။ အဆုံးတွင် Kahan summation သည်
# naive sum ထက် ပိုတိကျကြောင်း ကိန်းအစစ်ဖြင့် ပြသည်။ `# →` တွင် ရလဒ် မှတ်ထားသည်။

import math


def stable_softmax(z):
    """အကြီးဆုံး m ကို နုတ်ပြီး softmax ကို တွက်သည်။"""
    m = max(z)
    e = [math.exp(v - m) for v in z]
    s = sum(e)
    return [v / s for v in e]


def logsumexp(z):
    """log(sum(exp(z))) ကို တည်ငြိမ်စွာ တွက်သည်။"""
    m = max(z)
    return m + math.log(sum(math.exp(v - m) for v in z))


def exercise_1() -> bool:
    """exp ၏ overflow နှင့် underflow ကို စစ်သည်။"""
    overflow = False
    try:
        math.exp(1000.0)                        # double ၏ အမြင့်ဆုံး ~1.8e308 ထက် ကြီး
    except OverflowError:
        overflow = True
    underflow = (math.exp(-1000.0) == 0.0)      # → True (0.0 သို့ ပျောက်)
    print(f"exp(1000) → OverflowError = {overflow}; exp(-1000) → 0.0 = {underflow}")
    return overflow and underflow


def exercise_2() -> bool:
    """Stable softmax သည် [1000, 999, 998] ကို မှန်စွာ တွက်သည်။"""
    p = stable_softmax([1000.0, 999.0, 998.0])
    ok = abs(sum(p) - 1.0) < 1e-12
    ok = ok and abs(p[0] - 0.6652409557748218) < 1e-12
    ok = ok and abs(p[1] - 0.24472847105479764) < 1e-12
    ok = ok and abs(p[2] - 0.09003057317038046) < 1e-12
    print(f"softmax([1000, 999, 998]) = {[round(v, 6) for v in p]}; sum = {sum(p):.12f}")
    return ok


def exercise_3() -> bool:
    """log-sum-exp identity နှင့် log-softmax — underflow မရှိ။"""
    z = [1000.0, 999.0, 998.0]
    lse = logsumexp(z)
    closed = 1000 + math.log(1 + math.exp(-1) + math.exp(-2))   # m + log(e^0 + e^-1 + e^-2)
    logp = [v - lse for v in z]
    probs = [math.exp(v) for v in logp]
    print(f"logsumexp = {lse:.6f} = 1000 + ln(1 + e^-1 + e^-2); log-softmax exp → {[round(v, 6) for v in probs]}")
    return abs(lse - closed) < 1e-9 and abs(sum(probs) - 1.0) < 1e-12 and abs(lse - 1000.4076059644444) < 1e-9


def exercise_4() -> bool:
    """Kahan summation သည် naive sum ထက် ပိုတိကျကြောင်း စစ်သည်။"""
    n = 1_000_000
    naive = 0.0
    for _ in range(n):
        naive += 0.1
    total = 0.0
    comp = 0.0
    for _ in range(n):                          # ပျောက်သွားသည့် digit ကို comp တွင် သိမ်းထား
        y = 0.1 - comp
        t = total + y
        comp = (t - total) - y
        total = t
    naive_err = abs(naive - n * 0.1)
    kahan_err = abs(total - n * 0.1)
    print(f"0.1 ကို {n} ကြိမ်: naive = {naive!r} (err {naive_err:.3e}); Kahan = {total!r} (err {kahan_err:.3e})")
    return naive_err > 1e-7 and kahan_err < naive_err and kahan_err < 1e-12 and total == 100000.0


if __name__ == "__main__":
    ok = 0
    names = [
        "overflow_underflow",
        "stable_softmax",
        "logsumexp_and_logsoftmax",
        "kahan_sum",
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
