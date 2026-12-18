"""Module 02 lab 01 — derivative နှင့် chain rule: လေ့ကျင့်ခန်း → အဖြေ → quiz.

run: python3 labs/02_change_and_learning/01_derivative_and_chain.py

ဤ lab သည် numeric difference၊ power rule နှင့် chain rule ကို ကိန်းများဖြင့် စစ်သည်။
Formula တိုင်းကို LaTeX ($f'(x)$ စသည်) ဖြင့် comment တွင် ရေးထားသည်။
"""

import math

# --- ပိုင်း ၁ — လေ့ကျင့်ခန်း ---


def exercise_1() -> bool:
    """Forward difference ဖြင့် $f(x) = x^{3}$ ၏ x = 2 ရှိ derivative ကို ခန့်မှန်းပါ။"""
    # $(f(x + h) - f(x)) / h$ ဖြင့် ရိုးရှင်းစွာ တွက်သည်
    # -> power rule $3x^{2}$ အတိုင်း 12 ခန့် ရရမည်

    def f(x):
        return x ** 3

    x, h = 2.0, 1e-5
    approx = (f(x + h) - f(x)) / h
    exact = 3.0 * x * x
    print(f"exercise 1: forward difference f'(2) = {approx:.6f} (power rule 3x² = {exact:.0f})")
    return abs(approx - exact) < 1e-3


def exercise_2() -> bool:
    """$(3x + 2)^{2}$ ၏ x = 1 ရှိ derivative ကို အရင် ဖြန့်ချဲ့၍ တွက်ပါ။"""
    # $(3x + 2)^{2} = 9x^{2} + 12x + 4$ ဖြစ်သဖြင့် derivative သည် $18x + 12$ ဖြစ်သည်
    # -> x = 1 တွင် 30 ရရမည်
    x = 1.0
    d_expanded = 18.0 * x + 12.0
    print(f"exercise 2: expand ၍ differentiate → d/dx[(3x+2)²](1) = {d_expanded:.1f}")
    return abs(d_expanded - 30.0) < 1e-9


def exercise_3() -> bool:
    """$f(x) = (x - 2)^{2}$ အတွက် x = 5 မှ lr = 0.1 ဖြင့် gradient descent တစ်ဆင့် ရွှေ့ပါ။"""
    # $grad(x) = 2(x - 2)$; $x \\leftarrow x - \\eta \\, grad(x)$
    # -> 5 - 0.1 x 6 = 4.4 ရရမည်

    def grad(x):
        return 2.0 * (x - 2.0)

    x, lr = 5.0, 0.1
    x_new = x - lr * grad(x)
    print(f"exercise 3: one step from x = {x:.1f}: grad = {grad(x):.1f}, x_new = {x_new:.1f}")
    return abs(x_new - 4.4) < 1e-9


# --- ပိုင်း ၂ — အဖြေ ---


def answer_1() -> bool:
    """Central difference ဖြင့် တိကျစွာ ခန့်မှန်း၍ error ကို forward difference နှင့် နှိုင်းယှဉ်ပါ။"""
    # $f'(x) \\approx (f(x + h) - f(x - h)) / (2h)$ သည် $O(h^{2})$ တိကျသည်
    # -> central error သည် forward error ထက် ငယ်ရမည်

    def f(x):
        return x ** 3

    x, h = 2.0, 1e-5
    central = (f(x + h) - f(x - h)) / (2 * h)
    forward = (f(x + h) - f(x)) / h
    exact = 3.0 * x * x
    print(f"answer 1: exact f'(2) = 3x² = {exact:.0f}")
    print(f"          central difference = {central:.8f} (error {abs(central - exact):.2e})")
    print(f"          forward difference = {forward:.8f} (error {abs(forward - exact):.2e})")
    return abs(central - exact) < 1e-6 and abs(central - exact) < abs(forward - exact)


def answer_2() -> bool:
    """Chain rule ဖြင့် $u = 3x + 2$ ထားပြီး $dL/dx = (dL/du)(du/dx)$ ကို တွက်ပါ။"""
    # $L = u^{2}$ ဖြစ်သဖြင့် $dL/du = 2u$; $du/dx = 3$; မြှောက်လဒ် = $6(3x + 2)$
    # -> x = 1 တွင် 30 ရပြီး numeric derivative နှင့် ကိုက်ရမည်
    x = 1.0
    u = 3.0 * x + 2.0
    du_dx = 3.0
    dL_du = 2.0 * u
    dL_dx = dL_du * du_dx

    def L(t):
        return (3.0 * t + 2.0) ** 2

    h = 1e-6
    numeric = (L(x + h) - L(x - h)) / (2 * h)
    print(f"answer 2: u = {u:.1f}, dL/du = 2u = {dL_du:.1f}, du/dx = {du_dx:.1f}")
    print(f"          chain rule dL/dx = {dL_dx:.1f} (= 6(3x+2)); numeric = {numeric:.6f}")
    return abs(dL_dx - numeric) < 1e-3


def answer_3() -> bool:
    """$f(x) = (x - 2)^{2}$ ကို x = 5 မှ စ၍ 60 ဆင့် descent ဖြင့် minimize လုပ်ပါ။"""
    # $\\theta \\leftarrow \\theta - \\eta \\nabla f$ ဖြင့် minimum x = 2 သို့ ချဉ်းကပ်ရမည်

    def f(x):
        return (x - 2.0) ** 2

    def grad(x):
        return 2.0 * (x - 2.0)

    x, lr = 5.0, 0.1
    trace = []
    for step in range(60):
        x -= lr * grad(x)
        if step in (0, 4, 9, 19, 39, 59):
            trace.append((step + 1, round(x, 6), round(f(x), 6)))
    print("answer 3: (step, x, f(x)) =", trace)
    print(f"          after 60 steps x = {x:.10f}")
    return abs(x - 2.0) < 1e-3


# --- ပိုင်း ၃ — quiz စစ်ဆေးချက် ---


def quiz_1() -> bool:
    """Quiz 1 — $f(x) = 3x^{2}$ ၏ x = 2 ရှိ derivative (module 02 quiz မေးခွန်း ၁)။"""
    print("quiz 1: f(x) = 3x² ၏ x = 2 ရှိ derivative သည် မည်မျှနည်း။")
    print("  A) 6    B) 12    C) 18    D) 36")

    def f(x):
        return 3.0 * x * x

    h = 1e-6
    numeric = (f(2.0 + h) - f(2.0 - h)) / (2 * h)
    print(f"အဖြေ — B: 3x² ၏ derivative သည် 6x ဖြစ်သဖြင့် x = 2 တွင် {numeric:.6f} ဖြစ်သည်")
    return abs(numeric - 12.0) < 1e-3


def quiz_2() -> bool:
    """Quiz 2 — $L = (2x + 1)^{2}$ ၏ $dL/dx$ (module 02 quiz မေးခွန်း ၂)။"""
    print("quiz 2: L = (2x + 1)² အတွက် dL/dx ကို chain rule ဖြင့် ရှာလျှင် ဘာရသနည်း။")
    print("  A) 2(2x + 1)    B) 4(2x + 1)    C) (2x + 1)²    D) 4x")

    def L(x):
        return (2.0 * x + 1.0) ** 2

    x, h = 3.0, 1e-6
    numeric = (L(x + h) - L(x - h)) / (2 * h)
    letter_b = 4.0 * (2.0 * x + 1.0)
    letter_a = 2.0 * (2.0 * x + 1.0)
    print(f"အဖြေ — B: u = 2x + 1 ထားလျှင် dL/dx = 2u x 2 = 4(2x+1); x = 3 တွင် {letter_b:.1f} (numeric {numeric:.6f})")
    print(f"          A ဖြစ်လျှင် {letter_a:.1f} ဖြစ်သဖြင့် numeric {numeric:.6f} နှင့် မကိုက်ညီ")
    return abs(numeric - letter_b) < 1e-3 and abs(numeric - letter_a) > 1.0


def quiz_3() -> bool:
    """Quiz 3 — gradient descent တွင် ဆန့်ကျင်ဘက်သို့ ရွှေ့ရသည့် အကြောင်း (module 02 quiz မေးခွန်း ၃)။"""
    print("quiz 3: gradient descent တွင် gradient ၏ ဆန့်ကျင်ဘက်သို့ အဘယ်ကြောင့် ရွှေ့သနည်း။")
    print("  A) gradient က မှားနေသဖြင့်")
    print("  B) loss တိုးရာဘက်ကို ညွှန်သဖြင့်")
    print("  C) တွက်ရလွယ်သဖြင့်")
    print("  D) weight ကို ကြီးစေချင်သဖြင့်")

    def f(x):
        return (x - 1.0) ** 2

    x, step = 3.0, 0.1
    g = 2.0 * (x - 1.0)
    toward = f(x + step * g)
    opposite = f(x - step * g)
    print(f"အဖြေ — B: gradient သည် loss တိုးရာဘက် ညွှန်သည်; toward = {toward:.4f} > f(x) = {f(x):.4f} > opposite = {opposite:.4f}")
    return toward > f(x) > opposite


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
