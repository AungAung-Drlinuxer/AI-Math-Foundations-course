#!/usr/bin/env python3
"""Lab 13 — Bias-Variance Tradeoff: decomposition, degree sweep, ridge path, learning curves.

Standard library only. Deterministic: every random source is random.Random(42)
(or a fixed derived seed). Polynomial fits use the normal equations with
Gaussian elimination (partial pivoting); x is scaled by /3 for conditioning.
"""
import math
import random


def true_f(x):
    """The known data-generating function f(x) = sin(1.5x) + 0.5x."""
    return math.sin(1.5 * x) + 0.5 * x


def make_data(rng, n, noise_std=0.5):
    xs, ys = [], []
    for _ in range(n):
        x = rng.uniform(-3.0, 3.0)
        xs.append(x)
        ys.append(true_f(x) + rng.gauss(0.0, noise_std))
    return xs, ys


def solve_linear(A, b):
    """Gaussian elimination with partial pivoting (from scratch)."""
    n = len(b)
    M = [row[:] + [b[i]] for i, row in enumerate(A)]
    for col in range(n):
        piv = max(range(col, n), key=lambda r: abs(M[r][col]))
        if abs(M[piv][col]) < 1e-14:
            raise ValueError("singular system")
        M[col], M[piv] = M[piv], M[col]
        for r in range(col + 1, n):
            factor = M[r][col] / M[col][col]
            for c in range(col, n + 1):
                M[r][c] -= factor * M[col][c]
    x = [0.0] * n
    for i in range(n - 1, -1, -1):
        x[i] = (M[i][n] - sum(M[i][j] * x[j] for j in range(i + 1, n))) / M[i][i]
    return x


def fit_poly(xs, ys, degree, lam=1e-8):
    """Ridge polynomial fit on u = x/3 (same span, better conditioning).

    Solves (X^T X + lam*I) w = X^T y with the intercept unpenalized,
    mirroring SOURCE.md fit_polynomial. lam=1e-8 is a numerical jitter
    standing in for the lstsq branch used when lam == 0.
    """
    p = degree + 1
    XtX = [[0.0] * p for _ in range(p)]
    Xty = [0.0] * p
    for x, y in zip(xs, ys):
        u = x / 3.0
        powers = [u ** d for d in range(p)]
        for i in range(p):
            Xty[i] += powers[i] * y
            row = XtX[i]
            pi = powers[i]
            for j in range(p):
                row[j] += pi * powers[j]
    for i in range(1, p):
        XtX[i][i] += lam
    return solve_linear(XtX, Xty)


def predict_poly(xs, w):
    return [sum(w[d] * (x / 3.0) ** d for d in range(len(w))) for x in xs]


def mse(preds, targets):
    return sum((p - y) ** 2 for p, y in zip(preds, targets)) / len(targets)


def exercise_1():
    """bias_variance_decomposition — bootstrap fits, error = bias^2 + variance (+ noise)."""
    rng = random.Random(42)
    # Interior grid [-2.5, 2.5]: unregularized high-degree fits oscillate
    # violently at the domain edges; the decomposition stays readable inside.
    grid = [-2.5 + 5.0 * i / 50 for i in range(51)]
    truth = [true_f(x) for x in grid]
    n_boot = 200
    print("exercise_1 — bias^2 + variance decomposition (200 fresh training sets, n=30)")
    stats = {}
    for degree in (1, 3, 5):
        preds = []
        for _ in range(n_boot):
            xs, ys = make_data(rng, 30)
            w = fit_poly(xs, ys, degree)
            preds.append(predict_poly(grid, w))
        mean_pred = [sum(col) / n_boot for col in zip(*preds)]
        bias_sq = mse(mean_pred, truth)
        variance = sum(
            sum((p[j] - mean_pred[j]) ** 2 for p in preds) / n_boot
            for j in range(len(grid))
        ) / len(grid)
        total = sum(mse(p, truth) for p in preds) / n_boot
        identity_gap = abs(total - (bias_sq + variance))
        assert identity_gap < 1e-9, (
            f"degree {degree}: total {total} != bias^2 {bias_sq} + variance {variance}"
        )
        stats[degree] = (bias_sq, variance)
        print(
            f"  degree {degree:>2}: bias^2={bias_sq:.4f}  variance={variance:.4f}  "
            f"total={total:.4f}  (noise floor sigma^2=0.2500)"
        )
    assert stats[1][0] > stats[5][0], "simple model must have higher bias"
    assert stats[5][1] > stats[1][1], "complex model must have higher variance"
    print("  identity total == bias^2 + variance holds for every degree")
    print("[OK] exercise_1 — bias_variance_decomposition: error splits into bias^2 + variance (+ irreducible noise)")


def exercise_2():
    """polynomial_degree_sweep — degree 1/3/15 on noisy sine; U-shaped test error."""
    rng = random.Random(42)
    degrees = (1, 3, 15)
    train_err = {d: [] for d in degrees}
    test_err = {d: [] for d in degrees}
    for _ in range(10):
        xtr, ytr = make_data(rng, 30)
        xte, yte = make_data(rng, 200)
        for d in degrees:
            w = fit_poly(xtr, ytr, d)
            train_err[d].append(mse(predict_poly(xtr, w), ytr))
            test_err[d].append(mse(predict_poly(xte, w), yte))
    tr = {d: sum(v) / len(v) for d, v in train_err.items()}
    te = {d: sum(v) / len(v) for d, v in test_err.items()}
    print("exercise_2 — degree sweep (mean of 10 runs, n_train=30, n_test=200)")
    for d in degrees:
        print(f"  degree {d:>2}: train MSE={tr[d]:.4f}  test MSE={te[d]:.4f}  gap={te[d]-tr[d]:.4f}")
    assert tr[1] > tr[3] > tr[15], "training error must fall as degree grows"
    assert te[3] < te[1], "degree 3 must beat underfitting degree 1 on test"
    assert te[3] < te[15], "degree 3 must beat overfitting degree 15 on test (U-shape)"
    assert (te[15] - tr[15]) > (te[3] - tr[3]), "overfit model must show the larger gap"
    print("  test error is U-shaped: degree 3 sits in the sweet spot")
    print("[OK] exercise_2 — polynomial_degree_sweep: underfitting / sweet spot / overfitting demonstrated")


def exercise_3():
    """regularization_path — ridge lambda sweep; weights shrink, test error U-shape."""
    rng = random.Random(42)
    xtr, ytr = make_data(rng, 30)
    rng_test = random.Random(123)
    xte, yte = make_data(rng_test, 400)
    lambdas = [0.001, 0.01, 0.1, 1.0, 10.0, 100.0]
    norms, tests = [], []
    print("exercise_3 — ridge path, degree 15 fixed (lambda grows left to right)")
    for lam in lambdas:
        w = fit_poly(xtr, ytr, 15, lam=lam)
        norm = math.sqrt(sum(c * c for c in w[1:]))
        te = mse(predict_poly(xte, w), yte)
        norms.append(norm)
        tests.append(te)
        print(f"  lambda={lam:>7.3f}: ||w||={norm:9.4f}  test MSE={te:.4f}")
    assert all(a > b for a, b in zip(norms, norms[1:])), (
        f"coefficient norm must shrink monotonically as lambda grows: {norms}"
    )
    best_idx = min(range(len(tests)), key=lambda i: tests[i])
    assert 0 < best_idx < len(tests) - 1, "best lambda must be interior (U-shape)"
    assert tests[best_idx] < tests[0] and tests[best_idx] < tests[-1]
    print(f"  weights shrink monotonically; best lambda={lambdas[best_idx]} (interior optimum)")
    print("[OK] exercise_3 — regularization_path: lambda trades bias against variance")


def exercise_4():
    """learning_curve_sizes — train size vs error; high-bias vs high-variance signatures."""
    sizes = [20, 40, 80, 160]
    rng_test = random.Random(7)
    xte, yte = make_data(rng_test, 300)
    rng = random.Random(42)
    curves = {}
    print("exercise_4 — learning curves (mean of 8 runs per size)")
    for degree in (1, 15):
        tr_curve, te_curve = [], []
        for n in sizes:
            trs, tes = [], []
            for _ in range(8):
                xtr, ytr = make_data(rng, n)
                w = fit_poly(xtr, ytr, degree)
                trs.append(mse(predict_poly(xtr, w), ytr))
                tes.append(mse(predict_poly(xte, w), yte))
            tr_curve.append(sum(trs) / len(trs))
            te_curve.append(sum(tes) / len(tes))
        curves[degree] = (tr_curve, te_curve)
        for n, a, b in zip(sizes, tr_curve, te_curve):
            print(f"  degree {degree:>2}, n={n:>3}: train MSE={a:.4f}  test MSE={b:.4f}  gap={b-a:.4f}")
    tr1, te1 = curves[1]
    tr15, te15 = curves[15]
    gap15_small = te15[0] - tr15[0]
    gap15_large = te15[-1] - tr15[-1]
    gap1_large = te1[-1] - tr1[-1]
    assert gap15_small > 1.0, "high-variance model must start with a large gap"
    assert gap15_large < gap15_small, "more data must shrink the high-variance gap"
    assert te15[-1] < te15[0], "more data must lower high-variance test error"
    assert gap1_large < 0.3, "high-bias curves must converge (small gap)"
    assert te1[-1] > 0.6, "high-bias error must stay high — more data does not help"
    print(f"  degree 15: gap {gap15_small:.4f} -> {gap15_large:.4f} (data helps)")
    print(f"  degree  1: gap stays {gap1_large:.4f}, test error stays {te1[-1]:.4f} (data does NOT help)")
    print("[OK] exercise_4 — learning_curve_sizes: high-bias plateau vs high-variance shrinking gap")


def main():
    exercise_1()
    exercise_2()
    exercise_3()
    exercise_4()
    print("[PASS] All 4/4 exercises passed successfully.")


if __name__ == "__main__":
    main()
