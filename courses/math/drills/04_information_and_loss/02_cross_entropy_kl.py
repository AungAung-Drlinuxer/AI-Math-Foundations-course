"""cross-entropy and KL divergence — run: python3 drills/04_information_and_loss/02_cross_entropy_kl.py"""

# ဤ drill တွင် cross-entropy CE(p, q) = −Σ p log₂ q နှင့် KL divergence Σ p log₂(p / q) ကို တွက်သည်။
# အရေးကြီးသည့် ဆက်နွယ်မှု CE(p, q) = H(p) + KL(p ‖ q) ကို ကိန်းများဖြင့် အတည်ပြုသည်။
# KL သည် symmetry မရှိကြောင်း (KL(p ‖ q) ≠ KL(q ‖ p)) နှင့် bits/nats ပြောင်းလဲမှုကို စစ်သည်။

import math


def _kl(p, q) -> float:
    """KL(p ‖ q) = Σ p log₂(p / q)။"""
    return sum(pi * math.log2(pi / qi) for pi, qi in zip(p, q))


def exercise_1() -> bool:
    """one-hot label ၏ cross-entropy သည် −log₂ q_true ဖြစ်သည်ကို စစ်သည်။"""
    q = [0.7, 0.2, 0.1]
    true_class = 0
    ce_bits = -math.log2(q[true_class])     # → 0.514573 bit
    nll_nats = -math.log(q[true_class])     # → 0.356675 nats
    print(f"CE = {ce_bits:.6f} bit = {nll_nats:.6f} nats")
    return abs(ce_bits - 0.514573) < 1e-6 and abs(nll_nats - 0.356675) < 1e-6


def exercise_2() -> bool:
    """CE(p, q) = H(p) + KL(p ‖ q) ဆက်နွယ်မှုကို ကိန်းများဖြင့် စစ်သည်။"""
    p = [0.5, 0.25, 0.25]
    q = [0.4, 0.4, 0.2]
    h_p = -sum(pi * math.log2(pi) for pi in p)                 # → 1.5 bit
    ce = -sum(pi * math.log2(qi) for pi, qi in zip(p, q))      # → 1.571928 bit
    kl = _kl(p, q)                                             # → 0.071928 bit
    print(f"H(p) = {h_p:.6f}, CE = {ce:.6f}, KL = {kl:.6f}")
    return abs(ce - (h_p + kl)) < 1e-12 and abs(kl - 0.071928) < 1e-6 and kl >= 0


def exercise_3() -> bool:
    """KL(p ‖ p) = 0 ဖြစ်ခြင်းနှင့် KL သည် symmetry မရှိခြင်းကို စစ်သည်။"""
    p = [0.5, 0.25, 0.25]
    q = [0.4, 0.4, 0.2]
    same = _kl(p, p)                    # → 0.0
    forward = _kl(p, q)                 # → 0.071928
    backward = _kl(q, p)                # → 0.078072
    print(f"KL(p ‖ p) = {same:.6f}, KL(p ‖ q) = {forward:.6f}, KL(q ‖ p) = {backward:.6f}")
    return abs(same) < 1e-12 and abs(forward - backward) > 1e-6 and forward >= 0 and backward >= 0


def exercise_4() -> bool:
    """bits နှင့် nats ယူနစ် ပြောင်းလဲခြင်းကို စစ်သည် (nats = bits × ln 2)။"""
    p = [0.5, 0.25, 0.25]
    q = [0.4, 0.4, 0.2]
    ce_bits = -sum(pi * math.log2(qi) for pi, qi in zip(p, q))    # → 1.571928 bit
    ce_nats = -sum(pi * math.log(qi) for pi, qi in zip(p, q))     # → ≈ 1.089514 nats
    converted = ce_bits * math.log(2)                            # → equals ce_nats
    print(f"CE = {ce_bits:.6f} bit = {ce_nats:.6f} nats (bits × ln 2 = {converted:.6f})")
    return abs(ce_nats - converted) < 1e-12


if __name__ == "__main__":
    exercises = [
        (exercise_1, "one_hot_cross_entropy"),
        (exercise_2, "ce_equals_entropy_plus_kl"),
        (exercise_3, "kl_zero_and_asymmetry"),
        (exercise_4, "bits_to_nats_conversion"),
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
