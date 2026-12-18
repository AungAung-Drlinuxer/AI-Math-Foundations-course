"""Gradient descent ကို အဆင့်ဆင့် လေ့ကျင့်သည့် drill — run: python3 drills/02_change_and_learning/02_gradient_descent_steps.py"""

# Gradient descent သည် θ ← θ − η ∇L(θ) ဖြင့် အနိမ့်ဆုံးသို့ အဆင့်ဆင့် ရွှေ့သည်။
# ဤ drill တွင် L(w) = (w − 3)^2 ကို သုံးသည်၊ ၎င်း၏ gradient သည် 2(w − 3) ဖြစ်သည်။
# နောက်ဆုံး exercise သည် အဆင့်အရေအတွက် လုံလောက်ခြင်းကို (convergence) စစ်သည်။


def grad(w):
    return 2.0 * (w - 3.0)


def loss(w):
    return (w - 3.0) ** 2


def descend(w, eta, steps):
    history = [w]
    for _ in range(steps):
        w = w - eta * grad(w)
        history.append(w)
    return history


def exercise_1() -> bool:
    """တစ်ဆင့် update ကို လက်ဖြင့် စစ်သည်။"""
    w0, eta = 0.0, 0.1
    w1 = w0 - eta * grad(w0)
    l1 = loss(w1)
    print("w after 1 step =", w1, "| L(w1) =", l1)   # → w after 1 step = 0.6 | L(w1) = 5.76
    return abs(w1 - 0.6) < 1e-12 and abs(l1 - 5.76) < 1e-12


def exercise_2() -> bool:
    """ငါးဆင့် လျှောက်၍ w ၏ အဆင့်ဆင့် တန်ဖိုးများကို စစ်သည်။"""
    hist = descend(0.0, 0.1, 5)
    rounded = [round(w, 6) for w in hist]
    print("w history =", rounded)   # → [0.0, 0.6, 1.08, 1.464, 1.7712, 2.01696]
    return abs(hist[1] - 0.6) < 1e-12 and abs(hist[5] - 2.01696) < 1e-9


def exercise_3() -> bool:
    """Error သည် အဆင့်တိုင်းတွင် (1 − 2η) = 0.8 ဆ ဖြစ်သွားကြောင်း စစ်သည်။"""
    hist = descend(0.0, 0.1, 3)
    ratio1 = abs(hist[1] - 3.0) / abs(hist[0] - 3.0)
    ratio2 = abs(hist[2] - 3.0) / abs(hist[1] - 3.0)
    print("error ratios =", round(ratio1, 6), round(ratio2, 6))   # → error ratios = 0.8 0.8
    return abs(ratio1 - 0.8) < 1e-12 and abs(ratio2 - 0.8) < 1e-12


def exercise_4() -> bool:
    """အဆင့် ၆၀ အကြာတွင် minimum နှင့် နီးကြောင်း (convergence) စစ်သည်။"""
    hist = descend(0.0, 0.1, 60)
    w60 = hist[-1]
    print("w after 60 steps =", round(w60, 10), "| L =", round(loss(w60), 12))   # → w after 60 steps = 2.9999954025 | L ≈ 2.1e-11
    return abs(w60 - 2.9999954025) < 1e-8 and loss(w60) < 1e-9


if __name__ == "__main__":
    names = ["one_step", "five_steps", "error_ratio", "convergence_60_steps"]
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
