"""Vector, norm, dot product နှင့် projection ကို လေ့ကျင့်သည့် drill — run: python3 drills/01_space_and_matrices/01_vectors_and_norms.py"""

# vector သည် "ဦးတည်ချက်တိုင်းအတွက် ဘယ်လောက်" ကို ဖော်ပြသည့် ကိန်းစာရင်း ဖြစ်သည်။
# norm သည် အလျား၊ dot product သည် ဦးတည်ချက် မည်မျှ တူသည်ကို တိုင်းတာသည်။
# နောက်ဆုံး exercise သည် Projection နှင့် residual ကို ထောင့်မှန်ကျကြောင်း ပေါင်းစပ်စစ်သည်။


import math


def exercise_1() -> bool:
    """Vector ပေါင်းခြင်းနှင့် scalar မြှောက်ခြင်းကို စစ်သည်။"""
    a = [1, 2]
    b = [3, 4]
    added = [a[i] + b[i] for i in range(2)]
    scaled = [3 * a[i] for i in range(2)]
    print("a + b =", added, "| 3a =", scaled)   # → a + b = [4, 6] | 3a = [3, 6]
    return added == [4, 6] and scaled == [3, 6]


def exercise_2() -> bool:
    """Norm (အလျား) ကို √(Σ v_i^2) ဖြင့် တွက်သည်။"""
    v = [3.0, 4.0]
    norm = math.sqrt(sum(x * x for x in v))
    print("‖[3, 4]‖ =", norm, "| math.hypot =", math.hypot(*v))   # → ‖[3, 4]‖ = 5.0 | math.hypot = 5.0
    return norm == 5.0 and math.hypot(*v) == 5.0


def exercise_3() -> bool:
    """Dot product နှင့် cosine similarity ကို တွက်သည်။"""
    a = [1.0, 2.0]
    b = [3.0, 4.0]
    dot = sum(a[i] * b[i] for i in range(2))
    cos = dot / (math.hypot(*a) * math.hypot(*b))
    orthogonal = sum(x * y for x, y in zip([1, 0], [0, 1]))
    print("a·b =", dot, "| cos θ =", round(cos, 6), "| [1,0]·[0,1] =", orthogonal)   # → a·b = 11 | cos θ = 0.98387
    return dot == 11.0 and abs(cos - 11 / (5 * math.sqrt(5))) < 1e-12 and orthogonal == 0


def exercise_4() -> bool:
    """Projection နှင့် residual ကို တွက်၍ residual ထောင့်မှန်ကျကြောင်း စစ်သည်။"""
    a = [3.0, 4.0]
    b = [1.0, 1.0]
    coeff = (a[0] * b[0] + a[1] * b[1]) / (b[0] * b[0] + b[1] * b[1])
    proj = [coeff * b[0], coeff * b[1]]
    residual = [a[0] - proj[0], a[1] - proj[1]]
    dot_res_b = residual[0] * b[0] + residual[1] * b[1]
    print("proj =", proj, "| residual =", residual, "| residual·b =", dot_res_b)   # → proj = [3.5, 3.5] | residual = [-0.5, 0.5] | residual·b = 0.0
    return proj == [3.5, 3.5] and residual == [-0.5, 0.5] and abs(dot_res_b) < 1e-12


if __name__ == "__main__":
    names = ["vector_add_scalar", "norm_length", "dot_and_cosine", "projection_residual"]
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
