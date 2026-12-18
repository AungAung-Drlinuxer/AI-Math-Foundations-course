"""surprisal I(x) and entropy H(p) in bits — run: python3 drills/04_information_and_loss/01_surprisal_entropy.py"""

# ဤ drill တွင် surprisal I(x) = −log₂ p(x) နှင့် entropy H(p) = −Σ p log₂ p ကို ကိန်းများဖြင့် တွက်သည်။
# ဖြစ်နိုင်ခြေ ငယ်လေ surprisal ကြီးလေ ဖြစ်ပြီး၊ uniform distribution သည် entropy အမြင့်ဆုံး ဖြစ်သည်ကို စစ်သည်။
# နောက်ဆုံး exercise တွင် independent event များ၏ surprisal ပေါင်းထည့်ခြင်းကို စမ်းသည်။

import math


def _entropy(p) -> float:
    """H(p) = −Σ p log₂ p; p = 0 အတွက် p log p သည် 0 ဖြစ်သည်။"""
    return -sum(pi * math.log2(pi) for pi in p if pi > 0)


def exercise_1() -> bool:
    """surprisal I(x) = −log₂ p(x) ကို p တန်ဖိုးများအတွက် တွက်သည်။"""
    i_half = -math.log2(0.5)          # → 1.0 bit
    i_eighth = -math.log2(1 / 8)      # → 3.0 bit
    i_certain = -math.log2(1.0)       # → 0.0 bit
    print(f"I(0.5) = {i_half:.4f}, I(1/8) = {i_eighth:.4f}, I(1.0) = {i_certain:.4f}")
    return abs(i_half - 1.0) < 1e-12 and abs(i_eighth - 3.0) < 1e-12 and abs(i_certain) < 1e-12


def exercise_2() -> bool:
    """fair coin၊ uniform 4၊ uniform 8 ၏ entropy များကို စစ်သည်။"""
    h2 = _entropy([0.5, 0.5])                                 # → 1.0 bit
    h4 = _entropy([0.25] * 4)                                 # → 2.0 bit
    h8 = _entropy([0.125] * 8)                                # → 3.0 bit
    print(f"H(fair coin) = {h2:.4f}, H(uniform 4) = {h4:.4f}, H(uniform 8) = {h8:.4f}")
    return abs(h2 - 1.0) < 1e-12 and abs(h4 - 2.0) < 1e-12 and abs(h8 - 3.0) < 1e-12


def exercise_3() -> bool:
    """deterministic outcome ၏ entropy သည် 0 ဖြစ်ပြီး loaded coin ၏ entropy သည် 0.4690 ဖြစ်သည်ကို စစ်သည်။"""
    h_det = _entropy([1.0])                                   # → 0.0 bit
    h_loaded = _entropy([0.9, 0.1])                           # → 0.468996 bit
    print(f"H([1.0]) = {h_det:.4f}, H([0.9, 0.1]) = {h_loaded:.6f}")
    return abs(h_det) < 1e-12 and abs(h_loaded - 0.468996) < 1e-6


def exercise_4() -> bool:
    """independent event နှစ်ခု၏ surprisal ပေါင်းထည့်ခြင်းကို စစ်သည်။"""
    i_x = -math.log2(0.5)          # → 1.0
    i_y = -math.log2(0.25)         # → 2.0
    i_both = -math.log2(0.5 * 0.25)   # → 3.0
    uniform4 = _entropy([0.25] * 4)                    # → 2.0
    skewed = _entropy([0.7, 0.1, 0.1, 0.1])            # → 1.356780 (uniform ထက် ငယ်သည်)
    print(f"I(x) + I(y) = {i_x + i_y:.4f}, I(x, y) = {i_both:.4f}; uniform {uniform4:.4f} > skewed {skewed:.4f}")
    return abs((i_x + i_y) - i_both) < 1e-12 and uniform4 > skewed


if __name__ == "__main__":
    exercises = [
        (exercise_1, "surprisal_of_events"),
        (exercise_2, "entropy_of_uniform"),
        (exercise_3, "deterministic_and_loaded_coin"),
        (exercise_4, "surprisal_additivity"),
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
