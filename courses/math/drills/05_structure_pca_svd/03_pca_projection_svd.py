"""PCA projection and SVD rank-1 reconstruction — run: python3 drills/05_structure_pca_svd/03_pca_projection_svd.py"""

# ဤ drill တွင် PCA ၏ projection အဆင့်ကို လေ့လာသည် — data ကို PC1 ပေါ်သို့ project ၍ variance ကို တိုင်းသည်။
# PC1 တစ်လျှောက် variance သည် ထို eigenvalue λ1 နှင့် တူညီခြင်းကို ကိန်းများဖြင့် အတည်ပြုသည်။
# နောက်ဆုံး exercise နှစ်ခုတွင် SVD ၏ singular values နှင့် low-rank reconstruction ကို စစ်သည်။

import math


def _matvec(A, v):
    """matrix A နှင့် vector v ကို မြှောက်သည် (A v)။"""
    return [sum(A[i][j] * v[j] for j in range(len(v))) for i in range(len(A))]


def _power(A, steps=200):
    """power iteration ဖြင့် အကြီးဆုံး eigenvalue နှင့် unit eigenvector ကို ပြန်ပေးသည်။"""
    v = [1.0, 0.0]
    for _ in range(steps):
        w = _matvec(A, v)
        norm = math.hypot(w[0], w[1])
        v = [x / norm for x in w]
    lam = sum(v[i] * _matvec(A, v)[i] for i in range(len(v)))
    return lam, v


def _covariance(data):
    """data list မှ covariance matrix 2×2 ကို တွက်သည်။"""
    n = len(data)
    xs = [p[0] for p in data]
    ys = [p[1] for p in data]
    mx = sum(xs) / n
    my = sum(ys) / n
    cxx = sum((x - mx) ** 2 for x in xs) / (n - 1)
    cyy = sum((y - my) ** 2 for y in ys) / (n - 1)
    cxy = sum((x - mx) * (y - my) for x, y in data) / (n - 1)
    return [[cxx, cxy], [cxy, cyy]], mx, my


def exercise_1() -> bool:
    """lab data ပေါ်တွင် PC1 ၏ explained variance ratio ကို တွက်သည် (0.80 ထက် ကြီးရမည်)။"""
    data = [(1, 2), (3, 4), (5, 7), (7, 8)]
    C, _, _ = _covariance(data)
    lam1, v = _power(C)
    total = C[0][0] + C[1][1]
    ratio = lam1 / total                                     # → ≈ 0.9923
    print(f"PC1 = {[round(x, 6) for x in v]}, λ1 = {lam1:.6f}, ratio = {ratio:.4f}")
    return ratio > 0.80 and abs(ratio - 0.9923) < 1e-3


def exercise_2() -> bool:
    """PC1 ပေါ်သို့ project ၍ ရသည့် variance သည် λ1 နှင့် တူခြင်းကို စစ်သည်။"""
    data = [(1, 2), (3, 4), (5, 7), (7, 8)]
    n = len(data)
    C, mx, my = _covariance(data)
    lam1, v = _power(C)
    scores = [(x - mx) * v[0] + (y - my) * v[1] for x, y in data]
    proj_var = sum(s * s for s in scores) / (n - 1)          # → ≈ λ1
    print(f"projected variance = {proj_var:.6f}, λ1 = {lam1:.6f}, scores = {[round(s, 4) for s in scores]}")
    return abs(proj_var - lam1) < 1e-9


def exercise_3() -> bool:
    """A = [[3, 1], [1, 3]] ၏ singular values နှင့် rank-1 approximation error ကို စစ်သည် (Eckart-Young)။"""
    A = [[3.0, 1.0], [1.0, 3.0]]
    AtA = [[sum(A[k][i] * A[k][j] for k in range(2)) for j in range(2)] for i in range(2)]
    lam1, _ = _power(AtA)
    sigma1 = math.sqrt(lam1)                                 # → 4.0
    sigma2 = math.sqrt((AtA[0][0] + AtA[1][1]) - lam1)       # → 2.0 (trace − λ1 = 4)
    print(f"singular values = [{sigma1:.6f}, {sigma2:.6f}], rank-1 error = {sigma2:.6f}")
    return abs(sigma1 - 4.0) < 1e-6 and abs(sigma2 - 2.0) < 1e-6


def exercise_4() -> bool:
    """rank-1 matrix A = u vᵀ တွင် singular value တစ်ခုသာ ရှိပြီး reconstruction တိကျခြင်းကို စစ်သည်။"""
    u = [1.0, 2.0]
    v = [3.0, 1.0]
    A = [[u[i] * v[j] for j in range(2)] for i in range(2)]     # → [[3, 1], [6, 2]]
    det = A[0][0] * A[1][1] - A[0][1] * A[1][0]                 # → 0.0
    AtA = [[sum(A[k][i] * A[k][j] for k in range(2)) for j in range(2)] for i in range(2)]
    lam1, w = _power(AtA)
    sigma1 = math.sqrt(lam1)                                    # → √50 ≈ 7.071068
    sigma2 = math.sqrt((AtA[0][0] + AtA[1][1]) - lam1)          # → 0.0
    u1 = [x / sigma1 for x in _matvec(A, w)]
    rec = [[sigma1 * u1[i] * w[j] for j in range(2)] for i in range(2)]
    err = math.sqrt(sum((A[i][j] - rec[i][j]) ** 2 for i in range(2) for j in range(2)))
    print(f"A = {A}, det = {det}, σ1 = {sigma1:.6f} (√50), σ2 = {sigma2:.2e}, error = {err:.2e}")
    return abs(det) < 1e-12 and abs(sigma1 - math.sqrt(50)) < 1e-6 and sigma2 < 1e-6 and err < 1e-9


if __name__ == "__main__":
    exercises = [
        (exercise_1, "pca_explained_variance_ratio"),
        (exercise_2, "projected_variance_equals_eigenvalue"),
        (exercise_3, "svd_singular_values"),
        (exercise_4, "rank_one_reconstruction"),
    ]
    ok = 0
    for i, (fn, name) in enumerate(exercises, start=1):
        try:
            good = fn()
        except Exception as exc:  # exercise တစ်ခု ကျရှုံးလျှင် ကျန် exercise များ ဆက်လုပ်သည်
            print(f"[FAIL] exercise_{i} — {type(exc).__name__}: {exc}")
            continue
        if good:
            print(f"[OK] exercise_{i} — {name}")
            ok += 1
    print(f"[OK] {ok}/{len(exercises)} exercises passed.")
