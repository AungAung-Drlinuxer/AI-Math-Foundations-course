"""Momentum, Adam နှင့် chain rule ဖြင့် သင်ယူမှု တစ်ဆင့်ကို လေ့ကျင့်သည့် drill — run: python3 drills/02_change_and_learning/03_momentum_and_chain.py"""

# Momentum သည် ယခင် gradient ကို အရှိန်အဖြစ် သိမ်းထားသည်၊ Adam သည် moment နှစ်ခုကို bias correction ဖြင့် ချိန်ညှိသည်။
# Chain rule သည် function ဆက်စပ်မှုတစ်လျှောက် local derivative များကို မြှောက်ခြင်း ဖြစ်သည်။
# နောက်ဆုံး exercise သည် neuron တစ်ခု၏ forward, backward နှင့် optimizer step ကို ပေါင်းစပ်သည်။


import math


def exercise_1() -> bool:
    """Momentum ကို နှစ်ဆင့် တွက်သည် (β = 0.9၊ η = 0.1၊ g = 2.0)။"""
    beta, eta, g = 0.9, 0.1, 2.0
    v, theta = 0.0, 0.0
    v = beta * v + g
    theta = theta - eta * v
    v2 = beta * v + g
    theta2 = theta - eta * v2
    print("step1: v =", round(v, 6), "θ =", round(theta, 6), "| step2: v =", round(v2, 6), "θ =", round(theta2, 6))   # → step1: v = 2.0 θ = -0.2 | step2: v = 3.8 θ = -0.58
    return abs(v - 2.0) < 1e-12 and abs(theta - -0.2) < 1e-12 and abs(v2 - 3.8) < 1e-12 and abs(theta2 - -0.58) < 1e-12


def exercise_2() -> bool:
    """Momentum မပါသော ရိုးရိုး GD နှင့် နှိုင်းယှဉ်သည်။"""
    eta, g = 0.1, 2.0
    theta = 0.0
    for _ in range(2):
        theta = theta - eta * g
    momentum_theta = -0.58
    print("plain GD θ =", round(theta, 6), "| momentum θ =", momentum_theta, "| momentum further ?", abs(momentum_theta) > abs(theta))   # → plain GD θ = -0.4 | momentum θ = -0.58 | True
    return abs(theta - -0.4) < 1e-12 and abs(momentum_theta) > abs(theta)


def exercise_3() -> bool:
    """Adam ၏ ပထမဆင့်ကို bias correction ဖြင့် တွက်သည်။"""
    b1, b2, eps, eta, g1 = 0.9, 0.999, 1e-8, 0.1, 2.0
    m = b1 * 0 + (1 - b1) * g1
    v = b2 * 0 + (1 - b2) * g1 ** 2
    m_hat = m / (1 - b1 ** 1)
    v_hat = v / (1 - b2 ** 1)
    step = eta * m_hat / (math.sqrt(v_hat) + eps)
    print("m1 =", m, "| v1 =", v, "| m̂ =", m_hat, "| v̂ =", v_hat, "| step ≈", round(step, 6))   # → m1 = 0.2 | v1 = 0.004 | m̂ = 2.0 | v̂ = 4.0 | step ≈ 0.1
    return abs(m - 0.2) < 1e-12 and abs(v - 0.004) < 1e-12 and abs(m_hat - 2.0) < 1e-12 and abs(v_hat - 4.0) < 1e-12 and abs(step - 0.1) < 1e-6


def exercise_4() -> bool:
    """Neuron တစ်ခု၏ forward → backward → optimizer step တစ်ဆင့်ကို ပေါင်းစပ်စစ်သည်။"""
    w, x, target = 2.0, 3.0, 7.0
    y = w * x
    L = (y - target) ** 2
    dL_dy = 2 * (y - target)
    dL_dw = x * dL_dy            # chain rule: dL/dw = (dL/dy)(dy/dw)
    w_new = w - 0.1 * dL_dw
    L_new = (w_new * x - target) ** 2
    print("y =", y, "| L =", L, "| dL/dw =", dL_dw, "| w' =", round(w_new, 6), "| L' =", L_new)   # → y = 6.0 | L = 1.0 | dL/dw = -6.0 | w' = 2.6 | L' = 0.64
    return abs(L - 1.0) < 1e-12 and abs(dL_dw - -6.0) < 1e-12 and abs(w_new - 2.6) < 1e-9 and abs(L_new - 0.64) < 1e-9


if __name__ == "__main__":
    names = ["momentum_two_steps", "momentum_vs_plain_gd", "adam_first_step", "neuron_learn_one_step"]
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
