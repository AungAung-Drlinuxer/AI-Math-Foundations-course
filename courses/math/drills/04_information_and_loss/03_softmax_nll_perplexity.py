"""softmax, NLL and perplexity — run: python3 drills/04_information_and_loss/03_softmax_nll_perplexity.py"""

# ဤ drill တွင် softmax ကို stability နည်းဖြင့် တွက်၍ logits မှ probability သို့ ပြောင်းသည်။
# ထို probability မှ NLL (negative log-likelihood) နှင့် gradient p − onehot(y) ကို စစ်သည်။
# နောက်ဆုံး exercise တွင် perplexity = exp(NLL) ကို uniform ရွေးချယ်မှုနှင့် နှိုင်းယှဉ်သည်။

import math


def _softmax(z):
    """softmax(z) = exp(z − m) / Σ exp(z − m); m = max(z) ဖြစ်သဖြင့် overflow မဖြစ်သည်။"""
    m = max(z)
    exps = [math.exp(v - m) for v in z]
    s = sum(exps)
    return [e / s for e in exps]


def exercise_1() -> bool:
    """logits တူညီလျှင် softmax သည် တူညီသည့် probability ပေးသည်ကို စစ်သည်။"""
    probs = _softmax([0.0, 0.0])                              # → [0.5, 0.5]
    print(f"softmax([0, 0]) = {[round(p, 6) for p in probs]}")
    return abs(probs[0] - 0.5) < 1e-12 and abs(sum(probs) - 1.0) < 1e-12


def exercise_2() -> bool:
    """large logits အတွက် stability နည်းဖြင့် softmax ကို စစ်သည်။"""
    big = _softmax([1000.0, 1001.0])          # → [0.268941, 0.731059]
    z = _softmax([2.0, 1.0, 0.1])            # → [0.659001, 0.242433, 0.098566]
    print(f"softmax([1000, 1001]) = {[round(p, 6) for p in big]}")
    print(f"softmax([2, 1, 0.1]) = {[round(p, 6) for p in z]}")
    return abs(big[0] - 0.268941) < 1e-6 and abs(z[2] - 0.098566) < 1e-6 and abs(sum(z) - 1.0) < 1e-12


def exercise_3() -> bool:
    """NLL နှင့် softmax + cross-entropy ၏ gradient p − y ကို စစ်သည်။"""
    logits = [2.0, 1.0, 0.1]
    label = 1
    probs = _softmax(logits)                  # → [0.659001, 0.242433, 0.098566]
    nll = -math.log(probs[label])             # → 1.417030 nats
    grad = [p - (1.0 if i == label else 0.0) for i, p in enumerate(probs)]
    print(f"NLL(class 1) = {nll:.6f}, gradient = {[round(g, 6) for g in grad]}")
    return abs(nll - 1.417030) < 1e-6 and abs(sum(grad)) < 1e-12 and grad[label] < 0


def exercise_4() -> bool:
    """perplexity = exp(NLL) ကို တွက်၍ uniform 8-way choice နှင့် နှိုင်းယှဉ်သည်။"""
    probs = _softmax([2.0, 1.0, 0.1])
    nll = -math.log(probs[1])                 # → 1.417030 nats
    perplexity = math.exp(nll)                # → ≈ 4.124851
    inverse = 1 / probs[1]                     # → ≈ 4.124851
    uniform8 = 2 ** 3                         # → 8 (H = 3 bits)
    print(f"perplexity = {perplexity:.6f}, 1 / p_true = {inverse:.6f}, uniform 8-way = {uniform8}")
    return abs(perplexity - inverse) < 1e-9 and abs(perplexity - 4.124851) < 1e-6 and uniform8 == 8


if __name__ == "__main__":
    exercises = [
        (exercise_1, "softmax_equal_logits"),
        (exercise_2, "stable_softmax_large_logits"),
        (exercise_3, "nll_and_gradient"),
        (exercise_4, "perplexity_from_nll"),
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
