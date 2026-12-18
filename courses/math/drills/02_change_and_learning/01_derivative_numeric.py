"""Derivative ကို central difference ဖြင့် ခန့်မှန်းသည့် drill — run: python3 drills/02_change_and_learning/01_derivative_numeric.py"""

# derivative သည် "x ကို အနည်းငယ် တိုးလျှင် f မည်မျှ ပြောင်းမည်" ကို ဆိုသည်၊ graph ပေါ်ရှိ slope ဖြစ်သည်။
# Computer တွင် limit ကို မတွက်နိုင်သဖြင့် (f(x+h) − f(x−h)) / (2h) ဖြင့် ခန့်မှန်းသည်။
# chain rule ဖြစ်သည့် L = (2x + 1)^2 ကို analytic နှင့် numeric နှိုင်းယှဉ်သည်။


import math


def central_diff(f, x, h=1e-5):
    return (f(x + h) - f(x - h)) / (2 * h)


def exercise_1() -> bool:
    """f(x) = x^2 ၏ x = 3 ရှိ derivative ကို စစ်သည်။"""
    def f(x):
        return x * x

    numeric = central_diff(f, 3.0)
    analytic = 2 * 3
    print("numeric f'(3) =", round(numeric, 6), "| analytic =", analytic)   # → numeric f'(3) = 6.0 | analytic = 6
    return abs(numeric - 6.0) < 1e-6 and analytic == 6


def exercise_2() -> bool:
    """Sigmoid σ(x) ၏ x = 0 ရှိ derivative သည် 0.25 ဖြစ်ကြောင်း စစ်သည်။"""
    def sigmoid(x):
        return 1.0 / (1.0 + math.exp(-x))

    numeric = central_diff(sigmoid, 0.0)
    analytic = sigmoid(0.0) * (1.0 - sigmoid(0.0))
    print("σ'(0) numeric =", round(numeric, 6), "| σ(0)(1−σ(0)) =", analytic)   # → σ'(0) numeric = 0.25 | σ(0)(1−σ(0)) = 0.25
    return abs(numeric - 0.25) < 1e-6 and abs(analytic - 0.25) < 1e-12


def exercise_3() -> bool:
    """Gradient check — numeric နှင့် analytic gradient ကို နှိုင်းယှဉ်သည်။"""
    def loss(w):
        return (w - 3.0) ** 2

    w = 0.0
    numeric = central_diff(loss, w, h=1e-6)
    analytic = 2 * (w - 3.0)
    print("numeric dL/dw =", round(numeric, 9), "| analytic =", analytic, "| diff =", abs(numeric - analytic))   # → numeric ≈ −6.0 | analytic = −6.0 | diff < 1e-6
    return abs(numeric - analytic) < 1e-6


def exercise_4() -> bool:
    """Chain rule — L = (2x + 1)^2 ၏ dL/dx ကို analytic နှင့် numeric ဖြင့် စစ်သည်။"""
    def L(x):
        return (2 * x + 1) ** 2

    x = 3.0
    numeric = central_diff(L, x)
    analytic = 4 * (2 * x + 1)   # dL/dx = 4(2x + 1)
    print("numeric dL/dx =", round(numeric, 6), "| 4(2x + 1) =", analytic)   # → numeric dL/dx = 28.0 | 4(2x + 1) = 28
    return abs(numeric - 28.0) < 1e-5 and analytic == 28.0


if __name__ == "__main__":
    names = ["derivative_x_squared", "sigmoid_derivative", "gradient_check", "chain_rule"]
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
