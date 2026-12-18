"""Matrix ကို vector ပေါ် သက်ရောက်ခြင်းနှင့် matrix မြှောက်ခြင်းကို လေ့ကျင့်သည့် drill — run: python3 drills/01_space_and_matrices/02_matrix_apply_and_multiply.py"""

# matrix သည် vector ကို အခြား vector တစ်ခုသို့ ပြောင်းပေးသည့် စက် ဖြစ်သည်။
# C_{ij} = Σ_k A_{ik} B_{kj} — A ၏ row i နှင့် B ၏ column j ၏ dot product ဖြစ်သည်။
# နောက်ဆုံး exercise သည် AB နှင့် BA မတူကြောင်း (non-commutative) ကို စစ်သည်။


def matvec(A, x):
    return [sum(A[i][j] * x[j] for j in range(len(x))) for i in range(len(A))]


def matmul(A, B):
    n, k, m = len(A), len(B), len(B[0])
    return [[sum(A[i][t] * B[t][j] for t in range(k)) for j in range(m)] for i in range(n)]


def exercise_1() -> bool:
    """Identity သည် မပြောင်းလဲကြောင်းနှင့် scaling ကို စစ်သည်။"""
    I = [[1, 0], [0, 1]]
    scale2 = [[2, 0], [0, 3]]
    unchanged = matvec(I, [5, 6])
    stretched = matvec(scale2, [1, 2])
    print("I·[5, 6] =", unchanged, "| [[2,0],[0,3]]·[1, 2] =", stretched)   # → I·[5, 6] = [5, 6] | stretched = [2, 6]
    return unchanged == [5, 6] and stretched == [2, 6]


def exercise_2() -> bool:
    """Matrix–vector Ax ကို row × vector dot product အလိုက် တွက်သည်။"""
    A = [[1, 2], [3, 4]]
    x = [5, 6]
    Ax = matvec(A, x)
    print("Ax =", Ax)   # → Ax = [17, 39]
    return Ax == [17, 39]


def exercise_3() -> bool:
    """(2×3) × (3×2) matrix မြှောက်ခြင်းနှင့် ရလဒ် shape ကို စစ်သည်။"""
    A = [[1, 2, 3], [4, 5, 6]]
    B = [[7, 8], [9, 10], [11, 12]]
    C = matmul(A, B)
    shape_ok = len(C) == 2 and len(C[0]) == 2   # (2×2)
    print("AB =", C, "| shape =", len(C), "x", len(C[0]))   # → AB = [[58, 64], [139, 154]] | shape = 2 x 2
    return C == [[58, 64], [139, 154]] and shape_ok


def exercise_4() -> bool:
    """Matrix မြှောက်ခြင်းသည် commutative မဟုတ်ကြောင်း စစ်သည်။"""
    A = [[1, 2], [3, 4]]
    B = [[0, 1], [1, 0]]
    AB = matmul(A, B)
    BA = matmul(B, A)
    print("AB =", AB, "| BA =", BA, "| AB == BA ?", AB == BA)   # → AB = [[2, 1], [4, 3]] | BA = [[3, 4], [1, 2]] | False
    return AB == [[2, 1], [4, 3]] and BA == [[3, 4], [1, 2]] and AB != BA


if __name__ == "__main__":
    names = ["identity_and_scaling", "matrix_vector_apply", "matrix_multiply_shape", "non_commutative"]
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
