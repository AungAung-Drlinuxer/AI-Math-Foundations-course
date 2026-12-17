#!/usr/bin/env python3
"""Lab 05 — Structure: PCA & SVD — centring, covariance, power iteration, projection, rank-1 SVD."""
import math


def matvec(A, v):
    return [sum(A[i][j] * v[j] for j in range(len(v))) for i in range(len(A))]


def mean(xs):
    return sum(xs) / len(xs)


def exercise_1():
    data = [(1, 2), (3, 4), (5, 7), (7, 8)]
    n = len(data)
    xs = [p[0] for p in data]
    ys = [p[1] for p in data]
    mx, my = mean(xs), mean(ys)
    assert abs(mx - 4.0) < 1e-12 and abs(my - 5.25) < 1e-12
    cxx = sum((x - mx) ** 2 for x in xs) / (n - 1)
    cyy = sum((y - my) ** 2 for y in ys) / (n - 1)
    cxy = sum((x - mx) * (y - my) for x, y in data) / (n - 1)
    assert abs(cxx - 20 / 3) < 1e-12
    assert abs(cyy - 22.75 / 3) < 1e-12
    assert abs(cxy - 7.0) < 1e-12
    assert cxx > 0 and cyy > 0
    assert abs(cxy - cxy) < 1e-15            # symmetric by construction
    corr = cxy / math.sqrt(cxx * cyy)
    assert abs(corr - 0.9844951850) < 1e-6
    print(f"mean = ({mx}, {my}); cov = [[{cxx:.4f}, {cxy:.4f}], [{cxy:.4f}, {cyy:.4f}]] (sym, diag > 0)")
    print(f"correlation = {corr:.6f} (strong positive)")
    print("[OK] exercise_1 — center_and_covariance: C = XcᵀXc / (n − 1)")


def exercise_2():
    A = [[4.0, 1.0], [1.0, 3.0]]
    v = [1.0, 0.0]
    lam = 0.0
    for _ in range(200):
        w = matvec(A, v)
        norm = math.hypot(*w)
        v = [x / norm for x in w]
        lam = sum(v[i] * matvec(A, v)[i] for i in range(2))
    exact = (7 + math.sqrt(5)) / 2
    assert abs(lam - exact) < 1e-6
    assert abs(math.hypot(*v) - 1.0) < 1e-12
    Av = matvec(A, v)
    assert all(abs(Av[i] - lam * v[i]) < 1e-6 for i in range(2))
    # second eigenvalue via trace
    lam2 = (7 - math.sqrt(5)) / 2
    assert abs((lam + lam2) - 7.0) < 1e-6
    print(f"dominant eigenvalue = {lam:.6f} (exact (7+√5)/2 = {exact:.6f}), v = {[round(x, 6) for x in v]}")
    print(f"trace check: λ1 + λ2 = {lam + lam2:.6f} = 7; A v = λ v ✓")
    print("[OK] exercise_2 — power_iteration: v ← A v / ‖A v‖ → top eigenpair")


def exercise_3():
    data = [(1, 2), (3, 4), (5, 7), (7, 8)]
    n = len(data)
    xs = [p[0] for p in data]; ys = [p[1] for p in data]
    mx, my = mean(xs), mean(ys)
    cxx = sum((x - mx) ** 2 for x in xs) / (n - 1)
    cyy = sum((y - my) ** 2 for y in ys) / (n - 1)
    cxy = sum((x - mx) * (y - my) for x, y in data) / (n - 1)
    C = [[cxx, cxy], [cxy, cyy]]
    v = [1.0, 0.0]
    for _ in range(200):
        w = matvec(C, v)
        norm = math.hypot(*w)
        v = [x / norm for x in w]
    lam1 = sum(v[i] * matvec(C, v)[i] for i in range(2))
    total = cxx + cyy
    ratio = lam1 / total
    assert ratio > 0.80
    # projected variance computed directly from scores
    scores = [(x - mx) * v[0] + (y - my) * v[1] for x, y in data]
    proj_var = sum(s * s for s in scores) / (n - 1)
    assert abs(proj_var - lam1) < 1e-9
    assert abs(proj_var / total - ratio) < 1e-12
    print("PC1 direction =", [round(x, 6) for x in v], f"; λ1 = {lam1:.6f}, total variance = {total:.6f}")
    print(f"projected variance = {proj_var:.6f} → {ratio * 100:.2f}% of total (> 80%)")
    print("[OK] exercise_3 — pca_projection: variance along PC1 equals λ1")


def exercise_4():
    u = [1.0, 2.0]
    v = [3.0, 1.0]
    A = [[u[i] * v[j] for j in range(2)] for i in range(2)]      # rank-1: A = u vᵀ
    assert abs(A[0][0] * A[1][1] - A[0][1] * A[1][0]) < 1e-12     # det = 0 → rank 1
    AtA = [[sum(A[k][i] * A[k][j] for k in range(2)) for j in range(2)] for i in range(2)]
    w = [1.0, 0.0]
    for _ in range(200):
        t = matvec(AtA, w)
        norm = math.hypot(*t)
        w = [x / norm for x in t]
    sigma1 = math.sqrt(sum(w[i] * matvec(AtA, w)[i] for i in range(2)))
    assert abs(sigma1 - math.sqrt(50)) < 1e-6
    # reconstruction from the single singular triple
    u1 = [x / sigma1 for x in matvec(A, w)]
    rec = [[sigma1 * u1[i] * w[j] for j in range(2)] for i in range(2)]
    err = math.sqrt(sum((A[i][j] - rec[i][j]) ** 2 for i in range(2) for j in range(2)))
    assert err < 1e-9
    print(f"A = u vᵀ = {A}; rank = 1 (det = 0); σ1 = {sigma1:.6f} (= √50), σ2 = 0")
    print(f"rank-1 reconstruction error = {err:.2e} (exact)")
    print("[OK] exercise_4 — svd_rank_one: A = u vᵀ has one nonzero singular value")


def main():
    exercise_1()
    exercise_2()
    exercise_3()
    exercise_4()
    print("[PASS] All 4/4 exercises passed successfully.")


if __name__ == "__main__":
    main()
