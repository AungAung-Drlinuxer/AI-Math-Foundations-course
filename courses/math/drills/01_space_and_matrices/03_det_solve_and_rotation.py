"""Determinant, singular matrix, rotation နှင့် Gaussian elimination ကို လေ့ကျင့်သည့် drill — run: python3 drills/01_space_and_matrices/03_det_solve_and_rotation.py"""

# det(A) = ad − bc သည် transformation ကြောင့် ဧရိယာ မည်မျှ ပြောင်းသည်ကို ဆိုသည်။ det = 0 ဖြစ်လျှင် singular ဖြစ်သည်။
# Rotation သည် အလျား (norm) နှင့် ဧရိယာကို မပြောင်းစေပါ။
# နောက်ဆုံး exercise သည် Gaussian elimination ဖြင့် Ax = b ကို ဖြေ၍ residual ကို စစ်သည်။


import math


def det2(A):
    return A[0][0] * A[1][1] - A[0][1] * A[1][0]


def matvec(A, x):
    return [sum(A[i][j] * x[j] for j in range(len(x))) for i in range(len(A))]


def solve(A, b):
    n = len(A)
    M = [row[:] + [b[i]] for i, row in enumerate(A)]
    for k in range(n):
        p = max(range(k, n), key=lambda r: abs(M[r][k]))
        M[k], M[p] = M[p], M[k]
        for r in range(k + 1, n):
            f = M[r][k] / M[k][k]
            for c in range(k, n + 1):
                M[r][c] -= f * M[k][c]
    x = [0.0] * n
    for r in range(n - 1, -1, -1):
        x[r] = (M[r][n] - sum(M[r][c] * x[c] for c in range(r + 1, n))) / M[r][r]
    return x


def exercise_1() -> bool:
    """det ကို ကိန်းများဖြင့် တွက်သည်။"""
    A = [[1.5, 0.5], [0.2, 1.1]]
    dA = det2(A)
    print("det(A) =", round(dA, 6), "| det(I) =", det2([[1, 0], [0, 1]]))   # → det(A) = 1.55 | det(I) = 1
    return abs(dA - 1.55) < 1e-12 and det2([[1, 0], [0, 1]]) == 1


def exercise_2() -> bool:
    """Singular matrix သည် input နှစ်ခုကို output တစ်ခုသို့ ရောက်စေကြောင်း စစ်သည်။"""
    B = [[2, 1], [4, 2]]
    kernel = matvec(B, [1, -2])
    print("det(B) =", det2(B), "| B·[1, -2] =", kernel)   # → det(B) = 0 | B·[1, -2] = [0, 0]
    return det2(B) == 0 and kernel == [0, 0]


def exercise_3() -> bool:
    """Rotation သည် vector ၏ အလျားကို မပြောင်းကြောင်း စစ်သည်။"""
    R = [[0, -1], [1, 0]]
    v = [3, 4]
    rotated = matvec(R, v)
    norm_before = math.hypot(*v)
    norm_after = math.hypot(*rotated)
    print("R·[3, 4] =", rotated, "| ‖v‖ =", norm_before, "| ‖Rv‖ =", norm_after, "| det(R) =", det2(R))   # → R·[3, 4] = [-4, 3] | ‖v‖ = 5.0 | ‖Rv‖ = 5.0 | det(R) = 1
    return rotated == [-4, 3] and norm_before == 5.0 and norm_after == 5.0 and det2(R) == 1


def exercise_4() -> bool:
    """Gaussian elimination ဖြင့် ဖြေ၍ residual ကို စစ်သည် (solve + det ပေါင်းစပ်)။"""
    A = [[3.0, 2.0], [1.0, 4.0]]
    rhs = [19.0, 22.0]
    sol = solve(A, rhs)
    residual = [sum(A[i][j] * sol[j] for j in range(2)) - rhs[i] for i in range(2)]
    det_ok = abs(det2(A) - 10.0) < 1e-12
    print("x =", [round(s, 6) for s in sol], "| residual =", [round(r, 12) for r in residual], "| det(A) =", det2(A))   # → x = [3.2, 4.7] | residual = [0.0, 0.0] | det(A) = 10.0
    return abs(sol[0] - 3.2) < 1e-9 and abs(sol[1] - 4.7) < 1e-9 and all(abs(r) < 1e-9 for r in residual) and det_ok


if __name__ == "__main__":
    names = ["determinant", "singular_kernel", "rotation_preserves_length", "gauss_solve_residual"]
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
