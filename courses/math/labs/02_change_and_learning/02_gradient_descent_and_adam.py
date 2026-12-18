"""Module 02 lab 02 — gradient descent နှင့် optimizer: လေ့ကျင့်ခန်း → အဖြေ → quiz.

run: python3 labs/02_change_and_learning/02_gradient_descent_and_adam.py

ဤ lab သည် descent step၊ momentum နှင့် Adam ၏ bias correction ကို ကိန်းများဖြင့် စစ်သည်။
"""

import math

# --- ပိုင်း ၁ — လေ့ကျင့်ခန်း ---


def exercise_1() -> bool:
    """$f(x) = (x - 4)^{2}$ အတွက် x = 0 မှ lr = 0.1 ဖြင့် နှစ်ဆင့် ရွှေ့ပါ။"""
    # $grad(x) = 2(x - 4)$; $x \\leftarrow x - \\eta \\, grad(x)$
    # -> step 1 တွင် 0.8၊ step 2 တွင် 1.44 ရရမည်

    def grad(x):
        return 2.0 * (x - 4.0)

    x, lr = 0.0, 0.1
    x -= lr * grad(x)
    first = x
    x -= lr * grad(x)
    second = x
    print(f"exercise 1: (x-4)² from 0, lr 0.1 → step1 x = {first:.2f}, step2 x = {second:.2f}")
    return abs(first - 0.8) < 1e-9 and abs(second - 1.44) < 1e-9


def exercise_2() -> bool:
    """Momentum update $v \\leftarrow \\beta v + g$ ကို နှစ်ဆင့် တွက်ပါ။"""
    # $\\beta = 0.8$, lr = 0.5, g = 1.0, $\\theta_{0} = 0$
    # -> (1, v = 1.0, theta = -0.5)၊ (2, v = 1.8, theta = -1.4) ရရမည်
    beta, lr, g = 0.8, 0.5, 1.0
    theta, v = 0.0, 0.0
    trace = []
    for step in range(2):
        v = beta * v + g
        theta -= lr * v
        trace.append((step + 1, round(v, 6), round(theta, 6)))
    print("exercise 2: momentum (β=0.8, lr=0.5, g=1.0):", trace)
    return abs(trace[0][1] - 1.0) < 1e-12 and abs(trace[1][2] + 1.4) < 1e-12


def exercise_3() -> bool:
    """Adam ၏ ပထမဆင့်တွင် moment နှစ်ခုကို တွက်ပါ။"""
    # $\\beta_{1} = 0.9$, $\\beta_{2} = 0.999$, $g_{1} = 2.0$ ဖြင့်
    # $m_{1} = (1 - \\beta_{1}) g_{1} = 0.2$၊ $v_{1} = (1 - \\beta_{2}) g_{1}^{2} = 0.004$
    b1, b2, g = 0.9, 0.999, 2.0
    m1 = (1 - b1) * g
    v1 = (1 - b2) * g * g
    print(f"exercise 3: Adam step1 → m1 = {m1}, v1 = {v1}")
    return abs(m1 - 0.2) < 1e-12 and abs(v1 - 0.004) < 1e-12


# --- ပိုင်း ၂ — အဖြေ ---


def answer_1() -> bool:
    """Descent ကို 60 ဆင့် ဆက်လုပ်ပြီး minimum x = 4 သို့ ရောက်သည်ကို ပြပါ။"""
    # error တိုင်းသည် $(1 - 2\\eta) = 0.8$ ဆ ဖြင့် လျော့သည်ကို trace ဖြင့် စစ်သည်

    def f(x):
        return (x - 4.0) ** 2

    def grad(x):
        return 2.0 * (x - 4.0)

    x, lr = 0.0, 0.1
    for _ in range(60):
        x -= lr * grad(x)
    print(f"answer 1: 60 steps of lr 0.1 → x = {x:.10f}, f(x) = {f(x):.2e}")
    return abs(x - 4.0) < 1e-4


def answer_2() -> bool:
    """Momentum နှင့် ရိုးရိုး SGD ကို ဆင့်တူစွာ ရွှေ့ပြီး momentum ပိုမြန်သည်ကို ပြပါ။"""
    # $v \\leftarrow \\beta v + g$ သည် ယခင်အရှိန်ကို ထိန်းသဖြင့် တူညီသော ရွှေ့ခြင်းကို ပိုကြီးစေသည်
    beta, lr, g = 0.8, 0.5, 1.0
    theta_m, v = 0.0, 0.0
    theta_p = 0.0
    for _ in range(2):
        v = beta * v + g
        theta_m -= lr * v
        theta_p -= lr * g
    print(f"answer 2: after 2 steps → momentum θ = {theta_m:.4f}, plain SGD θ = {theta_p:.4f}")
    return abs(theta_m) > abs(theta_p)


def answer_3() -> bool:
    """Adam ၏ bias correction ပါသော update ကို တွက်ပြပါ။"""
    # $\\hat{m} = m / (1 - \\beta_{1}^{t})$၊ $\\hat{v} = v / (1 - \\beta_{2}^{t})$ ဖြင့် ပြန်ချိန်ညှိသည်
    # -> correction မပါလျှင် ပထမဆင့်သည် η ထက် များစွာ ကျော်လွန်သည်
    b1, b2, eps, lr, g = 0.9, 0.999, 1e-8, 0.1, 2.0
    m = (1 - b1) * g
    v = (1 - b2) * g * g
    mhat = m / (1 - b1)
    vhat = v / (1 - b2)
    theta1 = -lr * mhat / (math.sqrt(vhat) + eps)
    theta_nc = -lr * m / (math.sqrt(v) + eps)
    print(f"answer 3: m̂ = {mhat}, v̂ = {vhat}; bias-corrected step = {theta1:.6f}")
    print(f"          without bias correction = {theta_nc:.4f}")
    return abs(abs(theta1) - 0.1) < 1e-4 and abs(theta_nc) > abs(theta1)


# --- ပိုင်း ၃ — quiz စစ်ဆေးချက် ---


def quiz_1() -> bool:
    """Quiz 1 — momentum တွင် $\\beta = 0.9$ ၏ အဓိပ္ပာယ် (module 02 quiz မေးခွန်း ၄)။"""
    print("quiz 1: momentum တွင် β = 0.9 ၏ အဓိပ္ပာယ်မှာ ဘာနည်း။")
    print("  A) ယခု gradient ၏ 90% ကိုသာ သုံးသည်")
    print("  B) ယခင်အရှိန် 90% ထိန်းပြီး ယခု 10% ထည့်သည်")
    print("  C) learning rate 0.9 ဖြစ်သည်")
    print("  D) weight 90% ဖျက်သည်")
    beta = 0.9
    v_prev, g = 0.0, 1.0
    v = beta * v_prev + (1 - beta) * g
    print(f"အဖြေ — B: ယခင် {beta:.0%} ထိန်း၊ ယခု {(1 - beta):.0%} ထည့်သည်; v1 = {v}")
    return abs(v - 0.1) < 1e-12 and abs(beta - 0.9) < 1e-12


def quiz_2() -> bool:
    """Quiz 2 — reverse-mode autodiff စတင်တွက်သည့်ဘက် (module 02 quiz မေးခွန်း ၅)။"""
    print("quiz 2: reverse-mode autodiff သည် မည်သည့်ဘက်မှ စတင်တွက်သနည်း။")
    print("  A) input မှ output သို့")
    print("  B) output မှ input သို့")
    print("  C) အလယ်မှ နှစ်ဘက်သို့")
    print("  D) ကျပန်းနေရာမှ")
    x = 3.0
    u = 2.0 * x
    L = u * u
    dL_dL = 1.0
    dL_du = 2.0 * u
    dL_dx = dL_du * 2.0
    print(f"အဖြေ — B: L မှ စ၍ dL/dL = {dL_dL:.0f}, dL/du = {dL_du:.0f}, dL/dx = {dL_dx:.0f} — output မှ input သို့ ဆင်းသည်")
    return abs(dL_dx - 4.0 * u) < 1e-9 and abs(u - 6.0) < 1e-12


def quiz_3() -> bool:
    """Quiz 3 — Adam ၏ bias-corrected ပထမ moment (module 02 Step-by-Step ဥပမာ ၅)။"""
    print("quiz 3: Adam ၏ ပထမဆင့်တွင် β₁ = 0.9, β₂ = 0.999, g₁ = 2.0 ဖြစ်လျှင် bias-corrected m̂₁ သည် မည်မျှနည်း။")
    print("  A) 0.2    B) 2.0    C) 0.004    D) 4.0")
    b1, g = 0.9, 2.0
    m1 = (1 - b1) * g
    mhat = m1 / (1 - b1)
    print(f"အဖြေ — B: m1 = {m1}, m̂1 = m1 / (1 - β1) = {mhat}")
    return abs(mhat - 2.0) < 1e-12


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
