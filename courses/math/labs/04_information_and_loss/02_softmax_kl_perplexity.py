"""Module 04 lab 02 — softmax၊ KL နှင့် perplexity: လေ့ကျင့်ခန်း → အဖြေ → quiz စစ်ဆေးချက်။

run: python3 labs/04_information_and_loss/02_softmax_kl_perplexity.py

ဤ lab သည် stable softmax၊ NLL၊ cross-entropy gradient နှင့် KL divergence ၏
symmetry မရှိမှုကို ကိန်းများဖြင့် စစ်သည်။
"""

import math

# --- ပိုင်း ၁ — လေ့ကျင့်ခန်း ---


def exercise_1() -> bool:
    r"""$z = [2.0, 1.0, 0.1]$ ၏ stable softmax ကို တွက်ပါ။"""
    # $\operatorname{softmax}(z)_i = \exp(z_i - m) / \sum_j \exp(z_j - m)$၊ $m = \max(z)$
    # -> [0.659001, 0.242433, 0.098566]; sum = 1.0
    z = [2.0, 1.0, 0.1]
    m = max(z)
    e = [math.exp(v - m) for v in z]
    s = sum(e)
    p = [x / s for x in e]
    print(f"exercise 1: softmax([2.0, 1.0, 0.1]) = [{p[0]:.6f}, {p[1]:.6f}, {p[2]:.6f}]")
    print(f"           sum = {sum(p):.6f}; s = {s:.6f}")
    return abs(sum(p) - 1.0) < 1e-12 and abs(p[0] - 0.659001) < 1e-3 and abs(p[2] - 0.098566) < 1e-3


def exercise_2() -> bool:
    r"""Label $y = [0, 1, 0]$ အတွက် gradient $\partial L / \partial z = p - y$ ကို တွက်ပါ။"""
    # softmax + cross-entropy ပေါင်းစပ်မှု၏ gradient သည် $p - \operatorname{onehot}(y)$ ဖြစ်သည်
    # -> [0.659001, -0.757567, 0.098566]; sum(grad) = 0
    z = [2.0, 1.0, 0.1]
    y = [0, 1, 0]
    m = max(z)
    e = [math.exp(v - m) for v in z]
    s = sum(e)
    p = [x / s for x in e]
    grad = [pi - yi for pi, yi in zip(p, y)]
    print(f"exercise 2: grad p - y (y = [0,1,0]) = [{grad[0]:.6f}, {grad[1]:.6f}, {grad[2]:.6f}]")
    print(f"           sum(grad) = {sum(grad):.2e}")
    return abs(sum(grad)) < 1e-12 and abs(grad[1] + 0.757567) < 1e-3


def exercise_3() -> bool:
    r"""KL divergence သည် symmetry မရှိကြောင်း ကိန်းနှစ်ခုဖြင့် ပြပါ။"""
    # $KL(p \| q) = \sum p \log_{2}(p / q)$ ဖြစ်ပြီး $KL(p \| q) \ne KL(q \| p)$ ဖြစ်တတ်သည်
    # -> KL([0.5,0.5] || [0.9,0.1]) ≈ 0.736966; KL([0.9,0.1] || [0.5,0.5]) ≈ 0.531004
    pa, pb = [0.5, 0.5], [0.9, 0.1]
    kl_ab = sum(x * math.log2(x / y) for x, y in zip(pa, pb)) + 0.0
    kl_ba = sum(x * math.log2(x / y) for x, y in zip(pb, pa)) + 0.0
    print(f"exercise 3: KL(pa||pb) = {kl_ab:.6f}; KL(pb||pa) = {kl_ba:.6f} — symmetry မရှိ")
    return abs(kl_ab - 0.736966) < 1e-6 and abs(kl_ba - 0.531004) < 1e-6


# --- ပိုင်း ၂ — အဖြေ ---


def answer_1() -> bool:
    r"""$z = [2.0, 1.0, 0.1]$ ၏ softmax ကို အဆင့်လိုက် ပြပါ။"""
    # $m = 2.0$ ကို နုတ်ပြီး $\exp$ ယူသည်; $z - m = [0, -1.0, -1.9]$
    # -> exp = [1.0, 0.367879, 0.149569]; s = 1.517448
    z = [2.0, 1.0, 0.1]
    m = max(z)
    e = [math.exp(v - m) for v in z]
    s = sum(e)
    p = [x / s for x in e]
    print(f"answer 1: m = {m}; z - m = [{z[0] - m:.1f}, {z[1] - m:.1f}, {z[2] - m:.1f}]")
    print(f"answer 1: exp = [{e[0]:.6f}, {e[1]:.6f}, {e[2]:.6f}]; s = {s:.6f}")
    print(f"answer 1: p = [{p[0]:.6f}, {p[1]:.6f}, {p[2]:.6f}]")
    return abs(s - 1.517448) < 1e-5 and abs(p[1] - 0.242433) < 1e-5


def answer_2() -> bool:
    r"""NLL $= -\log p_y$ ကို တွက်ပြီး gradient နှင့် ဆက်စပ်ပြပါ။"""
    # target class 1 ဖြစ်လျှင် $NLL = -\ln p_1$; $\operatorname{perplexity} = \exp(NLL) = 1 / p_1$
    # -> NLL ≈ 1.417030; perplexity ≈ 4.124851
    z = [2.0, 1.0, 0.1]
    y = [0, 1, 0]
    m = max(z)
    e = [math.exp(v - m) for v in z]
    s = sum(e)
    p = [x / s for x in e]
    nll = -math.log(p[1])
    grad = [pi - yi for pi, yi in zip(p, y)]
    print(f"answer 2: NLL = -ln p[1] = {nll:.6f} nats; perplexity = exp(NLL) = {math.exp(nll):.6f}")
    print(f"answer 2: grad[1] = {grad[1]:.6f} (negative → p[1] တိုးစေသည်)")
    return abs(nll - 1.417030) < 1e-5 and abs(math.exp(nll) - 1 / p[1]) < 1e-9


def answer_3() -> bool:
    r"""$KL(p \| q) = CE(p, q) - H(p) \ge 0$ ကို ကိန်းဖြင့် စစ်ပါ။"""
    # Gibbs' inequality အရ $KL \ge 0$; $CE$ သည် $H$ ထက် ငယ်နိုင်သည် မဟုတ်ပါ
    # -> H = 1.0; CE = 1.736966; KL = 0.736966
    pa, pb = [0.5, 0.5], [0.9, 0.1]
    h = -sum(x * math.log2(x) for x in pa) + 0.0
    ce = sum(x * -math.log2(y) for x, y in zip(pa, pb)) + 0.0
    kl = sum(x * math.log2(x / y) for x, y in zip(pa, pb)) + 0.0
    print(f"answer 3: H(pa) = {h:.6f}; CE(pa, pb) = {ce:.6f}; KL = CE - H = {kl:.6f}")
    print(f"answer 3: KL >= 0 is {kl >= 0}; CE >= H is {ce >= h}")
    return abs((ce - h) - kl) < 1e-12 and kl > 0


# --- ပိုင်း ၃ — quiz စစ်ဆေးချက် ---


def quiz_1() -> bool:
    """Quiz 1 — KL(p||q) = 0 ဖြစ်လျှင် ဘာကို ဆိုလိုသည် (module 04 quiz မေးခွန်း ၄)။"""
    print("quiz 1: KL(p||q) = 0 ဖြစ်လျှင် ဘာကို ဆိုလိုသနည်း။")
    print("  A) p နှင့် q ထပ်တူဖြစ်သည်    B) p သုညဖြစ်သည်    C) q သုညဖြစ်သည်    D) နှစ်ခုလုံး uniform ဖြစ်သည်")
    p = [0.3, 0.7]
    kl_self = sum(x * math.log2(x / x) for x in p) + 0.0
    kl_diff = sum(x * math.log2(x / y) for x, y in zip(p, [0.5, 0.5])) + 0.0
    print(f"  အဖြေ — A: KL(p||p) = {kl_self:.6f}; KL(p||[0.5,0.5]) = {kl_diff:.6f} > 0")
    return abs(kl_self) < 1e-12 and kl_diff > 0


def quiz_2() -> bool:
    """Quiz 2 — probability 0.01 ပေးလျှင် cross-entropy loss (module 04 quiz မေးခွန်း ၅)။"""
    print("quiz 2: မှန်ကန်သော class ကို probability 0.01 ဖြင့် ခန့်မှန်းလျှင် cross-entropy loss (ln ဖြင့်) မည်မျှနည်း။")
    print("  A) 0.01    B) 0.36    C) 4.61    D) 1.0")
    loss = -math.log(0.01)
    print(f"  အဖြေ — C: -ln(0.01) = {loss:.6f} nats")
    return abs(loss - 4.605170) < 1e-5


def quiz_3() -> bool:
    """Quiz 3 — H_nats = ln 4 ၏ perplexity (module 04 မှ ကိန်းအသစ်)။"""
    print("quiz 3: natural log entropy H_nats = ln 4 ဖြစ်သော distribution ၏ perplexity (exp(H)) သည် ဘာနည်း။")
    print("  A) 2    B) 4    C) ln 4    D) 8")
    pp = math.exp(math.log(4.0))
    print(f"  အဖြေ — B: perplexity = exp(ln 4) = {pp:.6f} (ရွေးချယ်စရာ 4 ခုနှင့် ကိုက်ညီသည်)")
    return abs(pp - 4.0) < 1e-12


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
