"""Sigma (sum) နှင့် mean ကို လေ့ကျင့်သည့် drill — run: python3 drills/00_start_here/01_sigma_and_mean.py"""

# ဤ drill တွင် ကိန်းစာရင်းတစ်ခု၏ sum (Σ) နှင့် mean ကို လက်ဖြင့် စစ်သည်။
# သင်္ကေတ Σ သည် "အားလုံးကို ပေါင်းပါ" ဟု ဆိုသည်၊ Python တွင် sum() နှင့် တူသည်။
# သင်္ချာတွင် ကိန်းစာရင်းသည် x_1 မှ စသည်၊ Python list သည် xs[0] မှ စသည်ကို သတိပြုရမည်။


import math


def exercise_1() -> bool:
    """Σ i (i သည် 1 မှ 4 အထိ) ကို loop နှင့် formula နှစ်နည်းဖြင့် တွက်သည်။"""
    xs = [1, 2, 3, 4]
    loop_sum = 0
    for x in xs:
        loop_sum += x
    n = len(xs)
    formula = n * (n + 1) // 2
    print("loop sum =", loop_sum, "| formula n(n+1)/2 =", formula)   # → loop sum = 10 | formula n(n+1)/2 = 10
    return loop_sum == 10 and loop_sum == formula


def exercise_2() -> bool:
    """ကိန်းစာရင်း ys ၏ sum နှင့် mean ကို တွက်သည်။"""
    ys = [3, 5, 7, 9]
    total = sum(ys)
    mean = total / len(ys)
    print("Σ y =", total, "| mean =", mean)   # → Σ y = 24 | mean = 6.0
    return total == 24 and mean == 6.0


def exercise_3() -> bool:
    """List comprehension ဖြင့် Σ x^2 ကို တွက်သည်။"""
    xs = [1, 2, 3, 4]
    squares_sum = sum(x * x for x in xs)
    print("Σ x^2 =", squares_sum)   # → Σ x^2 = 30
    return squares_sum == 30


def exercise_4() -> bool:
    """Σ နှင့် log ကို ပေါင်းစပ်၍ categorical cross-entropy Loss ကို တွက်သည်။"""
    y_true = [1, 0, 0]
    y_hat = [0.7, 0.2, 0.1]
    loss = -sum(t * math.log(p) for t, p in zip(y_true, y_hat))
    print("loss =", round(loss, 6))   # → loss = 0.356675
    return abs(loss - 0.356675) < 1e-5


if __name__ == "__main__":
    names = ["sigma_sum", "sum_and_mean", "sum_of_squares", "cross_entropy_loss"]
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
