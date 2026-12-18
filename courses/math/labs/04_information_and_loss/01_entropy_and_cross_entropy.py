"""Module 04 lab 01 — entropy နှင့် cross-entropy: လေ့ကျင့်ခန်း → အဖြေ → quiz စစ်ဆေးချက်။

run: python3 labs/04_information_and_loss/01_entropy_and_cross_entropy.py

ဤ lab သည် entropy (bit)၊ cross-entropy၊ KL divergence နှင့် perplexity ကို
ကိန်းများဖြင့် စစ်သည်။
"""

import math

# --- ပိုင်း ၁ — လေ့ကျင့်ခန်း ---


def exercise_1() -> bool:
    r"""$H(p) = -\sum p \log_{2} p$ ကို ဖြန့်ဖြူးမှု လေးခုအတွက် တွက်ပါ။"""
    # $p > 0$ ဖြစ်သော ဝက်များကိုသာ ထည့်တွက်သည် ($0 \log 0 = 0$)
    # -> H(fair coin) = 1.0၊ H(uniform 4) = 2.0၊ H(uniform 8) = 3.0၊ H([1.0]) = 0.0
    def H(ps):
        return -sum(p * math.log2(p) for p in ps if p > 0) + 0.0

    fair = H([0.5, 0.5])
    u4 = H([0.25] * 4)
    u8 = H([0.125] * 8)
    det = H([1.0])
    print(f"exercise 1: H(fair coin) = {fair:.6f} bits; H(uniform 4) = {u4:.6f} bits")
    print(f"           H(uniform 8) = {u8:.6f} bits; H(deterministic) = {det:.6f} bits")
    return abs(fair - 1.0) < 1e-12 and abs(u4 - 2.0) < 1e-12 and abs(u8 - 3.0) < 1e-12 and abs(det - 0.0) < 1e-12


def exercise_2() -> bool:
    r"""$p = [0.5, 0.25, 0.25]$ နှင့် $q = [0.4, 0.4, 0.2]$ အတွက် $CE - H = KL$ ကို စစ်ပါ။"""
    # $CE(p, q) = -\sum p \log_{2} q$; $KL(p \| q) = \sum p \log_{2}(p / q)$
    # -> H = 1.5၊ CE ≈ 1.571928၊ KL ≈ 0.071928
    p, q = [0.5, 0.25, 0.25], [0.4, 0.4, 0.2]
    ce = -sum(pi * math.log2(qi) for pi, qi in zip(p, q) if pi > 0) + 0.0
    h = -sum(pi * math.log2(pi) for pi in p if pi > 0) + 0.0
    kl = sum(pi * math.log2(pi / qi) for pi, qi in zip(p, q) if pi > 0) + 0.0
    print(f"exercise 2: H(p) = {h:.6f}, CE(p, q) = {ce:.6f}, KL = {kl:.6f}")
    return abs(ce - 1.5719280948873622) < 1e-9 and abs(h - 1.5) < 1e-12 and abs((ce - h) - kl) < 1e-12 and kl >= 0


def exercise_3() -> bool:
    r"""perplexity $= \exp(H_{nats}) = 2^{H_{bits}}$ ကို စစ်ပါ။"""
    # $H_{nats} = -\sum p \ln p$; uniform 4 ၏ perplexity = 4၊ uniform 8 = 8
    # -> exp(H_nats(uniform 4)) = 4.0၊ 2^H_bits([0.5, 0.25, 0.25]) ≈ 2.828427
    def H_nats(ps):
        return -sum(p * math.log(p) for p in ps if p > 0) + 0.0

    def H_bits(ps):
        return -sum(p * math.log2(p) for p in ps if p > 0) + 0.0

    pp4 = math.exp(H_nats([0.25] * 4))
    pp8 = math.exp(H_nats([0.125] * 8))
    pp15 = 2 ** H_bits([0.5, 0.25, 0.25])
    print(f"exercise 3: perplexity(uniform 4) = {pp4:.6f}; perplexity(uniform 8) = {pp8:.6f}")
    print(f"           perplexity(H = 1.5 bits) = {pp15:.6f}")
    return abs(pp4 - 4.0) < 1e-9 and abs(pp8 - 8.0) < 1e-9 and abs(pp15 - 2.8284271247461903) < 1e-9


# --- ပိုင်း ၂ — အဖြေ ---


def answer_1() -> bool:
    r"""$p = [0.9, 0.1]$ ၏ entropy ကို surprisal များဖြင့် အဆင့်လိုက် ပြပါ။"""
    # $I(0.9) = -\log_{2} 0.9 \approx 0.152003$၊ $I(0.1) \approx 3.321928$
    # -> weighted terms 0.136803 + 0.332193 = 0.468996
    surv_hi = -math.log2(0.9)
    surv_lo = -math.log2(0.1)
    terms = [0.9 * surv_hi, 0.1 * surv_lo]
    h = sum(terms)
    print(f"answer 1: surprisal(0.9) = {surv_hi:.6f} bit; surprisal(0.1) = {surv_lo:.6f} bit")
    print(f"answer 1: weighted terms = {terms[0]:.6f} + {terms[1]:.6f} = {h:.6f} bit (fair coin = 1.0)")
    return abs(h - 0.468996) < 1e-6


def answer_2() -> bool:
    r"""$CE - H = KL$ ကို term တစ်ခုချင်း ပြပြီး စစ်ပါ။"""
    # $CE$ ၏ term တိုင်းသည် $p_i \times -\log_{2} q_i$ ဖြစ်သည်; $KL$ သည် $CE - H$
    # -> CE - H = 0.071928 == KL = 0.071928
    p, q = [0.5, 0.25, 0.25], [0.4, 0.4, 0.2]
    ce_terms = [pi * -math.log2(qi) for pi, qi in zip(p, q)]
    kl_terms = [pi * math.log2(pi / qi) for pi, qi in zip(p, q)]
    ce = sum(ce_terms)
    kl = sum(kl_terms)
    h = 1.5
    print(f"answer 2: CE terms = {ce_terms[0]:.6f} + {ce_terms[1]:.6f} + {ce_terms[2]:.6f} = {ce:.6f}")
    print(f"answer 2: CE - H = {ce - h:.6f} == KL = {kl:.6f} (tolerance 1e-12); KL >= 0 is {kl >= 0}")
    return abs((ce - h) - kl) < 1e-12 and abs(ce - 1.5719280948873622) < 1e-9


def answer_3() -> bool:
    r"""perplexity ကို $\exp(H_{nats})$ နှင့် $2^{H_{bits}}$ နှစ်နည်းဖြင့် တွက်၍ ညီသည်ကို ပြပါ။"""
    # nats နှင့် bit သည် $\ln 2$ ဖြင့် ပြောင်းသည်; perplexity သည် နှစ်နည်းလုံးတွင် တူညီသည်
    p = [0.5, 0.25, 0.25]
    h_bits = -sum(x * math.log2(x) for x in p) + 0.0
    h_nats = -sum(x * math.log(x) for x in p) + 0.0
    pp_bits = 2 ** h_bits
    pp_nats = math.exp(h_nats)
    print(f"answer 3: H = {h_bits:.6f} bits = {h_nats:.6f} nats")
    print(f"answer 3: 2^H_bits = {pp_bits:.6f}; exp(H_nats) = {pp_nats:.6f} — တူညီသည်")
    return abs(pp_bits - pp_nats) < 1e-12 and abs(pp_bits - 2.8284271247461903) < 1e-9


# --- ပိုင်း ၃ — quiz စစ်ဆေးချက် ---


def quiz_1() -> bool:
    """Quiz 1 — p = [0.25, 0.25, 0.25, 0.25] ၏ entropy (module 04 quiz မေးခွန်း ၁)။"""
    print("quiz 1: p = [0.25, 0.25, 0.25, 0.25] ၏ entropy သည် မည်မျှနည်း။")
    print("  A) 1 bit    B) 2 bit    C) 4 bit    D) 0.25 bit")
    h = -sum(0.25 * math.log2(0.25) for _ in range(4)) + 0.0
    print(f"  အဖြေ — B: -4 x 0.25 x log2 0.25 = {h:.6f} bit")
    return abs(h - 2.0) < 1e-12


def quiz_2() -> bool:
    """Quiz 2 — p = [1, 0], q = [0.5, 0.5] အတွက် cross-entropy (module 04 quiz မေးခွန်း ၂)။"""
    print("quiz 2: p = [1, 0]၊ q = [0.5, 0.5] အတွက် cross-entropy သည် မည်မျှနည်း။")
    print("  A) 0 bit    B) 1 bit    C) 2 bit    D) 0.5 bit")
    ce = -sum(pi * math.log2(qi) for pi, qi in zip([1, 0], [0.5, 0.5]) if pi > 0) + 0.0
    print(f"  အဖြေ — B: -1 x log2 0.5 = {ce:.6f} bit")
    return abs(ce - 1.0) < 1e-12


def quiz_3() -> bool:
    """Quiz 3 — logits = [0, 0] အတွက် softmax (module 04 quiz မေးခွန်း ၃)။"""
    print("quiz 3: logits = [0, 0] အတွက် softmax ရလဒ်မှာ ဘာနည်း။")
    print("  A) [1, 0]    B) [0, 1]    C) [0.5, 0.5]    D) [0, 0]")
    z = [0.0, 0.0]
    m = max(z)
    e = [math.exp(v - m) for v in z]
    s = sum(e)
    pr = [x / s for x in e]
    print(f"  အဖြေ — C: exp(0) = 1 နှစ်ခုဖြစ်သဖြင့် ပေါင်းလဒ် 2 ဖြင့် စားလျှင် {pr} ရသည်")
    return abs(pr[0] - 0.5) < 1e-12 and abs(pr[1] - 0.5) < 1e-12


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
