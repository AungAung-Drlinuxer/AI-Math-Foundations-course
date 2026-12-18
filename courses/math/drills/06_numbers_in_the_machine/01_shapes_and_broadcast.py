"""Tensor shape, broadcasting နှင့် matmul shape ကို လေ့ကျင့်သည် — run: python3 drills/06_numbers_in_the_machine/01_shapes_and_broadcast.py"""

# ဤ drill သည် tensor ၏ rank၊ shape၊ element count ကို အရင် စစ်သည်။ ထို့နောက်
# broadcasting ၏ right-align စည်းမျဉ်း၊ matmul ၏ shape စည်းမျဉ်း (m, k) x (k, n) -> (m, n)
# နှင့် FLOPs = 2 m k n ခန့်မှန်းချက်ကို ကိန်းအစစ်ဖြင့် တွက်ပြသည်။
# မျှော်လင့်ရလဒ်တိုင်းကို `# →` comment ဖြင့် မှတ်ထားသည် — run ပြီး တိုက်စစ်နိုင်သည်။

import math


def broadcast_shapes(a: tuple, b: tuple) -> tuple:
    """shape နှစ်ခုကို right-align ၍ broadcast shape ကို ပြန်သည်။"""
    n = max(len(a), len(b))
    a = (1,) * (n - len(a)) + tuple(a)
    b = (1,) * (n - len(b)) + tuple(b)
    out = []
    for x, y in zip(a, b):
        if x != y and x != 1 and y != 1:
            raise ValueError(f"broadcast မဖြစ်နိုင်ပါ: {a} နှင့် {b}")
        out.append(max(x, y))
    return tuple(out)


def matmul_shape(a: tuple, b: tuple) -> tuple:
    """matmul ၏ ရလဒ် shape — အတွင်းအကျယ် (inner) နှစ်ခု တူရမည်။"""
    if a[-1] != b[-2]:
        raise ValueError(f"inner dimension မကိုက်ပါ: {a} x {b}")
    return a[:-1] + (b[-1],)


def exercise_1() -> bool:
    """Tensor ၏ rank နှင့် element count ကို စစ်သည်။"""
    scalar, vector, matrix, tensor3 = (), (5,), (2, 3), (2, 3, 4)
    ranks = [len(s) for s in (scalar, vector, matrix, tensor3)]                     # → [0, 1, 2, 3]
    counts = [math.prod(s) if s else 1 for s in (scalar, vector, matrix, tensor3)]  # → [1, 5, 6, 24]
    print(f"rank = {ranks}; element count = {counts}")
    return ranks == [0, 1, 2, 3] and counts == [1, 5, 6, 24]


def exercise_2() -> bool:
    """Shape မှ memory bytes ကို တွက်သည်။"""
    shape = (2, 3, 4)
    elements = math.prod(shape)          # → 24
    bytes32 = elements * 4               # float32 itemsize 4 → 96
    bytes16 = elements * 2               # float16 itemsize 2 → 48
    print(f"{shape}: {elements} elements; float32 = {bytes32} B, float16 = {bytes16} B, float64 = {elements * 8} B")
    return elements == 24 and bytes32 == 96 and bytes16 == 48 and elements * 8 == 192


def exercise_3() -> bool:
    """Broadcasting သည် right-align စည်းမျဉ်းကို လိုက်ကြောင်း စစ်သည်။"""
    ok = broadcast_shapes((2, 3), (3,)) == (2, 3)                    # → (2, 3)
    ok = ok and broadcast_shapes((2, 1), (1, 3)) == (2, 3)           # → (2, 3)
    ok = ok and broadcast_shapes((4, 1, 5), (1, 3, 5)) == (4, 3, 5)  # → (4, 3, 5)
    ok = ok and broadcast_shapes((), (2, 3)) == (2, 3)               # scalar သည် အရာတိုင်းသို့
    bad = False
    try:
        broadcast_shapes((2, 3), (2, 4))                             # axis 1 တွင် 3 နှင့် 4 → error
    except ValueError:
        bad = True
    print(f"(2,3)+(3,) → {broadcast_shapes((2, 3), (3,))}; (2,1)+(1,3) → {broadcast_shapes((2, 1), (1, 3))}; (2,3)+(2,4) → error = {bad}")
    return ok and bad


def exercise_4() -> bool:
    """Matmul shape နှင့် FLOPs ကို တွက်သည်။"""
    ok = matmul_shape((2, 3), (3, 4)) == (2, 4)
    ok = ok and matmul_shape((5, 2, 3), (3, 4)) == (5, 2, 4)          # batch ၏ ရှေ့ axis များ အညီ
    flops = 2 * 3 * 4 * 5                                             # (3,4) x (4,5) → 120
    big = 2 * 1024 ** 3                                              # (1024,1024) → ~2.1e9
    print(f"(2,3)x(3,4) → (2,4); (5,2,3)x(3,4) → (5,2,4); FLOPs(3,4,5) = {flops}; 1024³ matmul ≈ {big:.4g}")
    return ok and flops == 120 and abs(big - 2.147483648e9) < 1.0


if __name__ == "__main__":
    ok = 0
    names = [
        "rank_and_element_count",
        "memory_bytes",
        "broadcast_shapes",
        "matmul_shape_and_flops",
    ]
    for i, fn in enumerate([exercise_1, exercise_2, exercise_3, exercise_4], start=1):
        try:
            good = fn()
        except Exception as exc:  # exercise တစ်ခု ကျဆုံးလျှင် ကျန်ကို မရပ်ရ
            print(f"[FAIL] exercise_{i} — {type(exc).__name__}: {exc}")
            continue
        if good:
            print(f"[OK] exercise_{i} — {names[i - 1]}")
            ok += 1
    print(f"[OK] {ok}/4 exercises passed.")
