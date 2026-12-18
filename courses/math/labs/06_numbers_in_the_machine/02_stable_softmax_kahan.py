"""Module 06 — stable softmax, log-sum-exp and Kahan summation: လေ့ကျင့်ခန်း → အဖြေ → quiz — run: python3 labs/06_numbers_in_the_machine/02_stable_softmax_kahan.py"""

import math

# --- ပိုင်း ၁ — လေ့ကျင့်ခန်း ---


def stable_softmax(z):
    """max-subtraction ဖြင့် overflow ကို ရှောင်သည့် softmax။"""
    m = max(z)
    e = [math.exp(v - m) for v in z]
    s = sum(e)
    return [x / s for x in e]


def logsumexp(z):
    """log-sum-exp identity — m + log(sum(exp(z - m))) ဖြင့် တည်ငြိမ်စွာ တွက်သည်။"""
    m = max(z)
    return m + math.log(sum(math.exp(v - m) for v in z))


def exercise_1() -> bool:
    """Stable softmax ကို [1000, 999, 998] ဖြင့် တွက်၍ ပေါင်းလဒ်သည် 1 ဖြစ်သည်။"""
    p = stable_softmax([1000.0, 999.0, 998.0])
    r = [round(x, 6) for x in p]
    print(f"exercise 1: stable softmax([1000, 999, 998]) = {r}; sum = {sum(p):.12f}")
    return abs(sum(p) - 1.0) < 1e-12 and r == [0.665241, 0.244728, 0.090031]


def exercise_2() -> bool:
    """log-sum-exp identity ကို [1000, 999, 998] ဖြင့် စစ်သည် — 1000.407606 ခန့် ရသည်။"""
    lse = logsumexp([1000.0, 999.0, 998.0])
    closed = 1000 + math.log(1 + math.exp(-1) + math.exp(-2))
    print(f"exercise 2: logsumexp([1000, 999, 998]) = {lse:.6f} = 1000 + ln(1 + e^-1 + e^-2) = {closed:.6f}")
    return abs(lse - closed) < 1e-9 and abs(lse - 1000.4076059644444) < 1e-9


def exercise_3() -> bool:
    """Kahan summation — 0.1 ကို 1,000,000 ကြိမ် ပေါင်းလျှင် naive sum ထက် တိကျသည်။"""
    n = 1_000_000
    naive = 0.0
    for _ in range(n):
        naive += 0.1
    total = 0.0
    comp = 0.0
    for _ in range(n):
        y = 0.1 - comp
        t = total + y
        comp = (t - total) - y
        total = t
    print(f"exercise 3: naive = {naive!r} (error {abs(naive - 100000.0):.3e}); Kahan = {total!r} (error {abs(total - 100000.0):.3e})")
    return abs(naive - 100000.0) > 1e-7 and abs(total - 100000.0) < 1e-12


# --- ပိုင်း ၂ — အဖြေ ---


def answer_1() -> bool:
    """Stable softmax ကို အဆင့်လိုက် တွက်သည် — max ကို နုတ်ပြီးမှ exp တင်သည်။"""
    z = [1000.0, 999.0, 998.0]
    m = max(z)
    shifted = [v - m for v in z]
    e = [math.exp(v) for v in shifted]
    s = sum(e)
    p = [x / s for x in e]
    overflow = False
    try:
        math.exp(1000.0)
    except OverflowError:
        overflow = True
    print(f"m = max(z) = {m}; z - m = {shifted}")
    print(f"exp(z - m) = {[round(x, 6) for x in e]}; s = {s!r}")
    print(f"p = e / s = {[round(x, 6) for x in p]}; sum = {sum(p):.12f}")
    print(f"naive exp(1000) overflow -> {overflow}; softmax(z) == softmax(z - max(z))")
    return shifted == [0.0, -1.0, -2.0] and overflow and abs(sum(p) - 1.0) < 1e-12 and round(p[0], 6) == 0.665241


def answer_2() -> bool:
    """log-sum-exp နှင့် log-softmax ကို ကိန်းများဖြင့် ဆက်တွက်သည်။"""
    z = [1000.0, 999.0, 998.0]
    m = max(z)
    s = sum(math.exp(v - m) for v in z)
    lse = m + math.log(s)
    logp = [v - lse for v in z]
    probs = [math.exp(x) for x in logp]
    print(f"log(s) = {math.log(s):.6f}; logsumexp = m + log(s) = {lse:.6f}")
    print(f"log-softmax = z - logsumexp = {[round(x, 6) for x in logp]}")
    print(f"exp(log-softmax) = {[round(x, 6) for x in probs]}; sum = {sum(probs):.12f}")
    return abs(lse - 1000.4076059644444) < 1e-9 and abs(sum(probs) - 1.0) < 1e-12 and round(logp[0], 6) == -0.407606


def answer_3() -> bool:
    """Kahan compensation ကို အဆင့်လိုက် ကြည့်ပြီး math.fsum နှင့် နှိုင်းယှဉ်သည်။"""
    n = 1_000_000
    total = 0.0
    comp = 0.0
    for i in range(n):
        y = 0.1 - comp
        t = total + y
        comp = (t - total) - y
        total = t
        if i < 4:
            print(f"step {i + 1}: y = {y!r}, total = {t!r}, comp = {comp!r}")
    fsum = math.fsum([0.1] * n)
    print(f"Kahan = {total!r} (error {abs(total - 100000.0):.3e}); math.fsum = {fsum!r} (error {abs(fsum - 100000.0):.3e})")
    return total == 100000.0 and abs(fsum - 100000.0) < 1e-12


# --- ပိုင်း ၃ — quiz စစ်ဆေးချက် ---


def quiz_1() -> bool:
    """quiz (module 06 · မေးခွန်း 4): stable softmax တွင် exp မတင်မီ ဘာလုပ်သနည်း။"""
    print("quiz 1: stable softmax တွင် exp မတင်မီ ဘာလုပ်သနည်း။")
    print("A) logits အားလုံးကို 2 ဖြင့် စားသည်   B) အကြီးဆုံး logit ကို နုတ်သည်   C) အငယ်ဆုံး logit ကို နုတ်သည်   D) ဘာမှ မလုပ်ပါ")
    z = [1000.0, 999.0, 998.0]
    m = max(z)
    emax = max(math.exp(v - m) for v in z)
    finite = all(math.isfinite(math.exp(v - m)) for v in z)
    print(f"အဖြေ — B: max ကို နုတ်လျှင် exp(z - max) ၏ အကြီးဆုံးသည် exp(0) = {emax} ဖြစ်၍ overflow မဖြစ်ပါ (finite = {finite})")
    return emax == 1.0 and finite


def quiz_2() -> bool:
    """quiz (module 06 · မေးခွန်း 5): (3, 4) x (4, 5) matmul ၏ FLOPs ခန့်မှန်းချက်။"""
    print("quiz 2: (3, 4) x (4, 5) matmul ၏ FLOPs ခန့်မှန်းချက်မှာ ဘာနည်း။")
    print("A) 60   B) 120   C) 240   D) 345")
    flops = 2 * 3 * 4 * 5
    print(f"အဖြေ — B: 2 × m × k × n = 2 × 3 × 4 × 5 = {flops} (မြှောက် 60၊ ပေါင်း 60)")
    return flops == 120


def quiz_3() -> bool:
    """quiz (module 06 material): logsumexp([1000, 999, 998]) ၏ တန်ဖိုး။"""
    print("quiz 3: logsumexp([1000, 999, 998]) ၏ တန်ဖိုးမှာ မည်မျှနည်း။")
    print("A) 1000   B) 1000.407606   C) 1.503215   D) 999.407606")
    lse = logsumexp([1000.0, 999.0, 998.0])
    print(f"အဖြေ — B: m + log(s) = 1000 + log(1.503215) = {lse:.6f}")
    return abs(lse - 1000.407606) < 1e-6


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
