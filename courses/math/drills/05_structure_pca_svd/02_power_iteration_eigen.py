"""power iteration and the dominant eigenpair — run: python3 drills/05_structure_pca_svd/02_power_iteration_eigen.py"""

# ဤ drill တွင် power iteration v ← A v / ‖A v‖ ဖြင့် symmetric matrix ၏ အကြီးဆုံး eigenpair ကို ရှာသည်။
# eigenvalue ကို λ ≈ vᵀ A v ဖြင့် ရပြီး A v = λ v ဖြစ်ခြင်းကို စစ်ဆေးသည်။
# နောက်ဆုံး exercise တွင် covariance matrix ၏ PC1 နှင့် explained variance ratio ကို တွက်သည်။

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


def exercise_1() -> bool:
    """power iteration ဖြင့် [[4, 1], [1, 3]] ၏ အကြီးဆုံး eigenvalue ကို ရှာသည်။"""
    A = [[4.0, 1.0], [1.0, 3.0]]
    lam, v = _power(A)
    exact = (7 + math.sqrt(5)) / 2                            # → ≈ 4.618034
    print(f"dominant eigenvalue = {lam:.6f} (exact (7 + √5) / 2 = {exact:.6f})")
    return abs(lam - exact) < 1e-6 and abs(math.hypot(v[0], v[1]) - 1.0) < 1e-12


def exercise_2() -> bool:
    """A v = λ v ဖြစ်ခြင်းနှင့် eigenvalue များ၏ ပေါင်းလဒ်သည် trace ဖြစ်ခြင်းကို စစ်သည်။"""
    A = [[4.0, 1.0], [1.0, 3.0]]
    lam, v = _power(A)
    Av = _matvec(A, v)
    lam2 = (7 - math.sqrt(5)) / 2                             # → ≈ 2.381966
    residual = max(abs(Av[i] - lam * v[i]) for i in range(2))
    print(f"residual |A v − λ v| = {residual:.2e}; λ1 + λ2 = {lam + lam2:.6f} = trace = 7")
    return residual < 1e-6 and abs((lam + lam2) - 7.0) < 1e-6


def exercise_3() -> bool:
    """covariance C = [[2.5, 1.5], [1.5, 1.5]] ၏ PC1 ဦးတည်ချက်ကို ရှာသည်။"""
    C = [[2.5, 1.5], [1.5, 1.5]]
    lam1, v = _power(C)
    print(f"λ1 = {lam1:.6f}, PC1 = {[round(x, 6) for x in v]}")
    return (abs(lam1 - 3.581139) < 1e-6
            and abs(abs(v[0]) - 0.811242) < 1e-5 and abs(abs(v[1]) - 0.584710) < 1e-5)


def exercise_4() -> bool:
    """PC1 နှင့် PC2 ထောင့်မှန်ကျခြင်းနှင့် explained variance ratio ကို စစ်သည်။"""
    C = [[2.5, 1.5], [1.5, 1.5]]
    lam1, v1 = _power(C)
    v2 = [-v1[1], v1[0]]                                     # → v1 နှင့် ထောင့်မှန်ကျသော ဦးတည်ချက်
    dot = v1[0] * v2[0] + v1[1] * v2[1]                       # → 0.0
    trace = C[0][0] + C[1][1]                                 # → 4.0
    ratio = lam1 / trace                                      # → 0.8953
    print(f"v1 · v2 = {dot:.2e}, explained variance ratio = {ratio:.4f}")
    return abs(dot) < 1e-12 and abs(ratio - 0.8953) < 1e-4


if __name__ == "__main__":
    exercises = [
        (exercise_1, "power_iteration_dominant_eigenvalue"),
        (exercise_2, "eigen_equation_and_trace"),
        (exercise_3, "pc1_direction_of_covariance"),
        (exercise_4, "orthogonality_and_explained_variance"),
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
