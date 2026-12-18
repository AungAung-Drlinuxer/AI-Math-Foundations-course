"""Function, slope, set နှင့် shape ကို လေ့ကျင့်သည့် drill — run: python3 drills/00_start_here/03_function_slope_and_read.py"""

# function သည် input တစ်ခုကို output တစ်ခုသို့ ပြောင်းသည့် စည်းမျဉ်း ဖြစ်သည်၊ slope သည် "တစ်လှမ်းလျှင် ဘယ်လောက်" ကို ဆိုသည်။
# set သည် ထပ်မနေသော အရာများ၏ စုစည်းမှု ဖြစ်ပြီး ∈ သည် အဖွဲ့ဝင် ဖြစ်ခြင်းကို ဆိုသည်။
# နောက်ဆုံး exercise သည် shape ဖတ်ခြင်းနှင့် Loss ဖတ်ခြင်းကို ပေါင်းစပ်သည်။


import math


def exercise_1() -> bool:
    """f(x) = 2x + 1 ၏ တန်ဖိုးဇယားကို တွက်သည်။"""
    def f(x):
        return 2 * x + 1

    table = [f(x) for x in range(4)]
    print("f(0..3) =", table)   # → f(0..3) = [1, 3, 5, 7]
    return table == [1, 3, 5, 7]


def exercise_2() -> bool:
    """မျဉ်းဖြောင့်၏ slope နှင့် y-intercept ကို တွက်သည်။"""
    def f(x):
        return 2 * x + 1

    slope = (f(3) - f(1)) / (3 - 1)
    intercept = f(0)
    print("slope =", slope, "| y-intercept =", intercept)   # → slope = 2.0 | y-intercept = 1
    return slope == 2.0 and intercept == 1


def exercise_3() -> bool:
    """Set ၏ ∈ နှင့် union/intersection ကို စစ်သည်။"""
    member_ok = (2 in {1, 2, 3}) and (5 not in {1, 2, 3})
    union_ok = ({1, 2} | {2, 3}) == {1, 2, 3}
    inter_ok = ({1, 2} & {2, 3}) == {2}
    print("2 ∈ {1,2,3} =", 2 in {1, 2, 3}, "| {1,2} ∩ {2,3} =", {1, 2} & {2, 3})   # → True | {2}
    return member_ok and union_ok and inter_ok


def exercise_4() -> bool:
    """Shape ဖတ်ခြင်း (v ∈ R^n, W ∈ R^m x n) နှင့် Loss ဖတ်ခြင်းကို ပေါင်းစပ်စစ်သည်။"""
    v = [3, 4]
    is_r2 = len(v) == 2                       # v ∈ R^2
    W = [[1, 2], [3, 4]]
    is_2x2 = len(W) == 2 and len(W[0]) == 2    # W ∈ R^2x2
    y_true = [0, 1, 0]
    y_hat = [0.05, 0.9, 0.05]
    loss = -sum(t * math.log(p) for t, p in zip(y_true, y_hat))
    print("len(v) =", len(v), "| len(W) =", len(W), "| loss =", round(loss, 6))   # → len(v) = 2 | len(W) = 2 | loss = 0.105361
    return is_r2 and is_2x2 and abs(loss - 0.105361) < 1e-5


if __name__ == "__main__":
    names = ["function_table", "slope_and_intercept", "set_membership", "shape_and_loss"]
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
