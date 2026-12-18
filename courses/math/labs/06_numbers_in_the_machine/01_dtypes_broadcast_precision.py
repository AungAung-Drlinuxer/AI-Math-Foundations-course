"""Module 06 — dtype, broadcasting and floating-point precision: လေ့ကျင့်ခန်း → အဖြေ → quiz — run: python3 labs/06_numbers_in_the_machine/01_dtypes_broadcast_precision.py"""

import math

# --- ပိုင်း ၁ — လေ့ကျင့်ခန်း ---


def broadcast_shape(a, b):
    """Tensor နှစ်ခု၏ shape ကို ညာဘက်မှ စီ၍ broadcast လုပ်နိုင်သည့် ရလဒ် shape ကို ပြန်သည်။"""
    n = max(len(a), len(b))
    a2 = (1,) * (n - len(a)) + tuple(a)
    b2 = (1,) * (n - len(b)) + tuple(b)
    out = []
    for x, y in zip(a2, b2):
        if x != y and x != 1 and y != 1:
            raise ValueError(f"cannot broadcast {a} with {b}")
        out.append(max(x, y))
    return tuple(out)


def exercise_1() -> bool:
    """Broadcasting စည်းမျဉ်းကို စမ်းသည် — (2, 3) ကို (3,) နှင့် broadcast လုပ်လျှင် (2, 3) ရမည်။"""
    r1 = broadcast_shape((2, 3), (3,))
    r2 = broadcast_shape((2, 1), (1, 3))
    print(f"exercise 1: (2,3) with (3,) -> {r1}; (2,1) with (1,3) -> {r2}")
    return r1 == (2, 3) and r2 == (2, 3)


def exercise_2() -> bool:
    """Element count နှင့် itemsize ကို မြှောက်၍ tensor တစ်ခု၏ memory ကို ရှာသည် — (2, 3, 4) အတွက် 24 elements။"""
    shape = (2, 3, 4)
    count = shape[0] * shape[1] * shape[2]
    f32 = count * 4
    f16 = count * 2
    print(f"exercise 2: shape {shape} -> {count} elements; float32 = {f32} B; float16 = {f16} B")
    return count == 24 and f32 == 96 and f16 == 48


def exercise_3() -> bool:
    """တိကျမှု ကန့်သတ်ချက်များကို စမ်းသည် — machine epsilon, ulp နှင့် 0.1 + 0.2။"""
    eps = 2.0 ** -52
    absorbed = (1.0 + 1e-16 == 1.0)
    u = math.ulp(1e16)
    s = 0.1 + 0.2
    print(f"exercise 3: epsilon = {eps!r}; 1.0 + 1e-16 == 1.0 -> {absorbed}; ulp(1e16) = {u}; 0.1 + 0.2 = {s!r}")
    return abs(eps - 2.220446049250313e-16) < 1e-30 and absorbed and u == 2.0 and s == 0.30000000000000004


# --- ပိုင်း ၂ — အဖြေ ---


def answer_1() -> bool:
    """Broadcasting စည်းမျဉ်းကို အဆင့်လိုက် တွက်ပြသည် — ညာဘက်မှ စီ၊ axis တိုင်း 1 က ဆွဲဆန့်သည်။"""
    p1 = broadcast_shape((2, 3), (3,))
    p2 = broadcast_shape((2, 1), (1, 3))
    p3 = broadcast_shape((4, 1, 5), (1, 3, 5))
    p4 = broadcast_shape((), (2, 3))
    print(f"(2,3) + (3,) -> {p1}   (right-aligned: 3 with 3)")
    print(f"(2,1) + (1,3) -> {p2}   (1 stretches to 3; 1 stretches to 2)")
    print(f"(4,1,5) + (1,3,5) -> {p3}")
    print(f"scalar () + (2,3) -> {p4}")
    return p1 == (2, 3) and p2 == (2, 3) and p3 == (4, 3, 5) and p4 == (2, 3)


def answer_2() -> bool:
    """Element count × itemsize ဇယားနှင့် embedding table ၏ memory ကို တွက်သည်။"""
    count = 2 * 3 * 4
    rows = [("float32", 4, count * 4), ("float16", 2, count * 2), ("bfloat16", 2, count * 2), ("int64", 8, count * 8)]
    for name, item, mem in rows:
        print(f"shape (2,3,4): {count} elements · {name} ({item} bytes) -> {mem} B")
    vocab, dim = 50000, 768
    n = vocab * dim
    f32 = n * 4
    f16 = n * 2
    print(f"embedding {vocab} × {dim} = {n} params; fp32 = {f32} B = {f32 / 1e6} MB; fp16 = {f16} B = {f16 / 1e6} MB")
    return count == 24 and rows[0][2] == 96 and rows[1][2] == 48 and n == 38400000 and f32 == 153600000


def answer_3() -> bool:
    """တိကျမှု ကန့်သတ်ချက်များကို အဆင့်လိုက် စစ်သည် — epsilon, ulp, cancellation။"""
    eps = 2.0 ** -52
    print(f"machine epsilon = 2**-52 = {eps!r}")
    print(f"1.0 + 1e-16 == 1.0 -> {1.0 + 1e-16 == 1.0} (1e-16 < epsilon)")
    print(f"ulp(1e16) = {math.ulp(1e16)}; (1e16 + 1.0) - 1e16 = {(1e16 + 1.0) - 1e16} (digit ဆုံးရှုံးသည်)")
    s = 0.1 + 0.2
    naive = (1 - math.cos(1e-8)) / 1e-16
    stable = 2 * math.sin(1e-8 / 2) ** 2 / 1e-16
    print(f"0.1 + 0.2 = {s!r}; isclose(0.3) -> {math.isclose(s, 0.3)}")
    print(f"cancellation: (1 - cos 1e-8)/1e-16 = {naive}; 2 sin^2(x/2)/x^2 = {stable}")
    return abs(eps - 2.220446049250313e-16) < 1e-30 and math.ulp(1e16) == 2.0 and naive == 0.0 and abs(stable - 0.5) < 1e-12


# --- ပိုင်း ၃ — quiz စစ်ဆေးချက် ---


def quiz_1() -> bool:
    """quiz (module 06 · မေးခွန်း 1): (2, 3) ကို (3,) နှင့် broadcast လုပ်လျှင် ရလဒ် shape မည်မျှနည်း။"""
    print("quiz 1: (2, 3) shape ကို (3,) နှင့် broadcast လုပ်လျှင် ရလဒ် shape မှာ ဘာနည်း။")
    print("A) (2,)   B) (3,)   C) (2, 3)   D) (6,)")
    got = broadcast_shape((2, 3), (3,))
    print(f"အဖြေ — C: ညာဘက်မှ စီလျှင် 3 နှင့် 3 တူသဖြင့် broadcast ဖြစ်သည်; ရလဒ် = {got}")
    return got == (2, 3)


def quiz_2() -> bool:
    """quiz (module 06 · မေးခွန်း 2): (2, 3) နှင့် (2, 4) ကို element-wise ပေါင်းနိုင်သလား။"""
    print("quiz 2: (2, 3) နှင့် (2, 4) ကို element-wise ပေါင်းနိုင်သလား။")
    print("A) ပေါင်းနိုင်သည်   B) မပေါင်းနိုင်ပါ — axis 1 တွင် 3 နှင့် 4 မတူပါ   C) (2, 7) ရသည်   D) (4, 3) ရသည်")
    raises = False
    try:
        broadcast_shape((2, 3), (2, 4))
    except ValueError:
        raises = True
    print(f"အဖြေ — B: axis 1 တွင် 3 နှင့် 4 ဖြစ်ပြီး နှစ်ခုလုံး 1 မဟုတ်သဖြင့် broadcast မဖြစ်နိုင်ပါ (ValueError = {raises})")
    return raises


def quiz_3() -> bool:
    """quiz (module 06 · မေးခွန်း 3): double precision ၏ machine epsilon သည် မည်မျှခန့်နည်း။"""
    print("quiz 3: double precision ၏ machine epsilon သည် မည်မျှခန့်နည်း။")
    print("A) 1.19 x 10^-7   B) 2.22 x 10^-16   C) 1 x 10^-32   D) 9.88 x 10^-324")
    eps = 2.0 ** -52
    ok = abs(eps - 2.22e-16) < 1e-18
    print(f"အဖြေ — B: epsilon = 2**-52 = {eps:.3e} approx 2.22 x 10^-16")
    return ok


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
