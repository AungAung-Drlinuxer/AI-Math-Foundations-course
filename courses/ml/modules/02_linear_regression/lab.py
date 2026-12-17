"""Module 02 — Linear Regression: from-scratch lab.

Standard library only. Deterministic via random.Random(42).
Run from the course root:  python3 modules/02_linear_regression/lab.py
"""

import math
import random


def mse(X, y, w, b):
    """Mean Squared Error for the line y_hat = w*x + b."""
    n = len(y)
    return sum((w * x + b - yi) ** 2 for x, yi in zip(X, y)) / n


def gradients(X, y, w, b):
    """Analytic partial derivatives of MSE with respect to w and b."""
    n = len(y)
    dw = (2 / n) * sum((w * x + b - yi) * x for x, yi in zip(X, y))
    db = (2 / n) * sum(w * x + b - yi for x, yi in zip(X, y))
    return dw, db


def make_line_data(seed=42, n=100, true_w=2.0, true_b=1.0, noise_std=0.5):
    rng = random.Random(seed)
    X = [rng.uniform(0, 4) for _ in range(n)]
    y = [true_w * x + true_b + rng.gauss(0, noise_std) for x in X]
    return X, y


def gd_fit(X, y, lr, epochs, w0=0.0, b0=0.0, clip=1e6):
    """Batch gradient descent with divergence guard. Returns w, b, history, diverged."""
    w, b = w0, b0
    history = [mse(X, y, w, b)]
    diverged = False
    for _ in range(epochs):
        dw, db = gradients(X, y, w, b)
        w -= lr * dw
        b -= lr * db
        cost = mse(X, y, w, b)
        if not math.isfinite(cost) or abs(w) > clip or abs(b) > clip or cost > clip:
            diverged = True
            break
        history.append(cost)
    return w, b, history, diverged


def exercise_1():
    print("--- Exercise 1: mse_and_gradients ---")
    X = [1.0, 2.0, 3.0, 4.0]
    y = [3.0, 5.0, 7.0, 9.0]  # exact line y = 2x + 1
    w, b = 1.5, 0.5  # deliberately wrong parameters

    cost = mse(X, y, w, b)
    dw, db = gradients(X, y, w, b)
    print(f"MSE(w=1.5, b=0.5) = {cost:.6f}")
    print(f"analytic gradients: dw = {dw:.6f}, db = {db:.6f}")
    assert abs(cost - 3.375) < 1e-12, "hand-computed MSE must be 3.375 (errors -1,-1.5,-2,-2.5)"

    # Numerical central-difference check: (f(t+h) - f(t-h)) / (2h).
    h = 1e-6
    num_dw = (mse(X, y, w + h, b) - mse(X, y, w - h, b)) / (2 * h)
    num_db = (mse(X, y, w, b + h) - mse(X, y, w, b - h)) / (2 * h)
    print(f"numeric gradients:  dw = {num_dw:.6f}, db = {num_db:.6f}")
    assert abs(dw - num_dw) < 1e-6, f"dw mismatch: {dw} vs {num_dw}"
    assert abs(db - num_db) < 1e-6, f"db mismatch: {db} vs {num_db}"

    # At the true parameters both gradients vanish.
    dw0, db0 = gradients(X, y, 2.0, 1.0)
    assert abs(dw0) < 1e-12 and abs(db0) < 1e-12, "gradients must be zero at the optimum"
    print("[OK] exercise_1 — mse_and_gradients: analytic vs numeric central difference agree within 1e-6")


def exercise_2():
    print("--- Exercise 2: gradient_descent_line ---")
    X, y = make_line_data(seed=42, n=100, true_w=2.0, true_b=1.0, noise_std=0.5)
    w, b, history, diverged = gd_fit(X, y, lr=0.01, epochs=3000)
    print(f"start cost = {history[0]:.4f}, final cost = {history[-1]:.4f}")
    print(f"learned line: y = {w:.4f}x + {b:.4f}   (true: y = 2x + 1)")
    assert not diverged, "training must not diverge at lr=0.01"
    assert history[-1] < history[0] / 10, "loss must drop by more than 10x"
    assert all(c2 <= c1 + 1e-12 for c1, c2 in zip(history, history[1:])), "loss must decrease monotonically"
    assert abs(w - 2.0) < 0.15, f"w must be within 0.15 of 2, got {w:.4f}"
    assert abs(b - 1.0) < 0.15, f"b must be within 0.15 of 1, got {b:.4f}"
    print("[OK] exercise_2 — gradient_descent_line: w and b recovered within 0.15, loss fell monotonically")


def exercise_3():
    print("--- Exercise 3: learning_rate_experiment ---")
    X, y = make_line_data(seed=42, n=100, true_w=2.0, true_b=1.0, noise_std=0.5)
    results = {}
    for lr in (0.001, 0.05, 0.5):
        w, b, history, diverged = gd_fit(X, y, lr=lr, epochs=300)
        results[lr] = (history, diverged)
        status = "DIVERGED" if diverged else f"final cost = {history[-1]:.4f}"
        print(f"lr = {lr:<6} | steps = {len(history) - 1:3d} | {status}")

    h_slow, div_slow = results[0.001]
    h_mid, div_mid = results[0.05]
    h_big, div_big = results[0.5]
    assert not div_slow and not div_mid, "small and medium learning rates must converge"
    assert div_big, "lr=0.5 must diverge on this data (steps overshoot the bowl)"
    assert h_slow[-1] > h_mid[-1] + 0.01, "after equal epochs the tiny lr must still be farther from the minimum"
    assert h_mid[-1] < 0.3, "lr=0.05 must be close to the noise floor (~0.25)"
    print("[OK] exercise_3 — learning_rate_experiment: slow vs fast convergence and divergence detected")


def solve_linear(A, b):
    """Gaussian elimination with partial pivoting, written from scratch."""
    n = len(A)
    M = [row[:] + [b[i]] for i, row in enumerate(A)]
    for col in range(n):
        pivot = max(range(col, n), key=lambda r: abs(M[r][col]))
        if abs(M[pivot][col]) < 1e-12:
            raise ValueError("singular system")
        M[col], M[pivot] = M[pivot], M[col]
        for r in range(col + 1, n):
            factor = M[r][col] / M[col][col]
            for c in range(col, n + 1):
                M[r][c] -= factor * M[col][c]
    x = [0.0] * n
    for r in range(n - 1, -1, -1):
        x[r] = (M[r][n] - sum(M[r][c] * x[c] for c in range(r + 1, n))) / M[r][r]
    return x


def normal_equation(X, y):
    """Closed form w = (X^T X)^-1 X^T y via own elimination (no matrix inverse)."""
    n_features = len(X[0])
    # Design matrix with a leading column of ones for the bias term.
    D = [[1.0] + list(row) for row in X]
    p = n_features + 1
    XtX = [[sum(D[i][a] * D[i][b] for i in range(len(D))) for b in range(p)] for a in range(p)]
    Xty = [sum(D[i][a] * y[i] for i in range(len(D))) for a in range(p)]
    return solve_linear(XtX, Xty)  # [b, w1, ..., wn]


def exercise_4():
    print("--- Exercise 4: normal_equation_tiny ---")
    # Tiny 3-point regression: 3x3 normal system (bias + 2 features).
    X = [[1.0, 2.0], [2.0, 1.0], [3.0, 4.0]]
    y = [8.0, 9.0, 18.0]  # generated from y = 3*x1 + 2*x2 + 1 exactly

    theta = normal_equation(X, y)
    b_hat, w1_hat, w2_hat = theta
    print(f"normal equation: b = {b_hat:.6f}, w1 = {w1_hat:.6f}, w2 = {w2_hat:.6f}")
    assert abs(b_hat - 1.0) < 1e-8 and abs(w1_hat - 3.0) < 1e-8 and abs(w2_hat - 2.0) < 1e-8, \
        "closed form must recover b=1, w1=3, w2=2"
    preds = [b_hat + w1_hat * r[0] + w2_hat * r[1] for r in X]
    assert all(abs(p - t) < 1e-8 for p, t in zip(preds, y)), "predictions must hit the exact targets"

    # Gradient descent on the same tiny problem must approach the same solution.
    w1, w2, bb = 0.0, 0.0, 0.0
    lr, n = 0.01, len(y)
    for _ in range(20000):
        errs = [bb + w1 * r[0] + w2 * r[1] - t for r, t in zip(X, y)]
        g1 = (2 / n) * sum(e * r[0] for e, r in zip(errs, X))
        g2 = (2 / n) * sum(e * r[1] for e, r in zip(errs, X))
        gb = (2 / n) * sum(errs)
        w1 -= lr * g1
        w2 -= lr * g2
        bb -= lr * gb
    print(f"gradient descent: b = {bb:.6f}, w1 = {w1:.6f}, w2 = {w2:.6f}")
    assert abs(w1 - w1_hat) < 1e-3 and abs(w2 - w2_hat) < 1e-3 and abs(bb - b_hat) < 1e-3, \
        "GD and the normal equation must agree"
    print("[OK] exercise_4 — normal_equation_tiny: own Gaussian elimination matches GD within 1e-3")


def main():
    exercise_1()
    exercise_2()
    exercise_3()
    exercise_4()
    print("[PASS] All 4/4 exercises passed successfully.")


if __name__ == "__main__":
    main()
