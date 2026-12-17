"""Module 07 — Support Vector Machines lab (standard library only).

Run from the course root:
    python3 modules/07_support_vector_machines/lab.py

Exercises:
    1. margin_and_hinge          — geometric margin + hinge loss properties
    2. svm_subgradient_step      — linear SVM via subgradient descent
    3. svm_vs_logistic_boundary  — SVM vs logistic regression decision boundaries
    4. soft_margin_c_effect      — C parameter: margin width vs misclassifications
"""

import math
import random


def dot(a, b):
    return sum(ai * bi for ai, bi in zip(a, b))


def norm(a):
    return math.sqrt(dot(a, a))


def decision(w, b, x):
    return dot(w, x) + b


def hinge_loss(X, y, w, b):
    """Mean hinge loss: (1/n) * sum(max(0, 1 - y_i * (w . x_i + b)))."""
    n = len(X)
    total = 0.0
    for i in range(n):
        margin = y[i] * decision(w, b, X[i])
        total += max(0.0, 1.0 - margin)
    return total / n


def svm_objective(X, y, w, b, lambda_param):
    """L(w, b) = (lambda/2)||w||^2 + mean hinge loss."""
    return 0.5 * lambda_param * dot(w, w) + hinge_loss(X, y, w, b)


def train_linear_svm(X, y, lr=0.01, lambda_param=0.01, n_epochs=500):
    """Primal linear SVM via per-sample subgradient descent (SOURCE Step 2)."""
    n_features = len(X[0])
    w = [0.0] * n_features
    b = 0.0
    for _ in range(n_epochs):
        for i in range(len(X)):
            margin = y[i] * decision(w, b, X[i])
            if margin >= 1:
                w = [wj - lr * lambda_param * wj for wj in w]
            else:
                w = [wj - lr * (lambda_param * wj - y[i] * X[i][j])
                     for j, wj in enumerate(w)]
                b -= lr * (-y[i])
    return w, b


def sigmoid(z):
    if z >= 0:
        return 1.0 / (1.0 + math.exp(-z))
    ez = math.exp(z)
    return ez / (1.0 + ez)


def train_logistic(X, y, lr=0.1, n_epochs=500):
    """Full-batch gradient descent on logistic loss log(1 + exp(-y f(x)))."""
    n = len(X)
    d = len(X[0])
    w = [0.0] * d
    b = 0.0
    for _ in range(n_epochs):
        gw = [0.0] * d
        gb = 0.0
        for i in range(n):
            f = decision(w, b, X[i])
            # d/df log(1 + exp(-y f)) = -y * sigmoid(-y f)
            coeff = -y[i] * sigmoid(-y[i] * f) / n
            for j in range(d):
                gw[j] += coeff * X[i][j]
            gb += coeff
        w = [w[j] - lr * gw[j] for j in range(d)]
        b -= lr * gb
    return w, b


def accuracy(X, y, w, b):
    correct = 0
    for i in range(len(X)):
        pred = 1 if decision(w, b, X[i]) >= 0 else -1
        if pred == y[i]:
            correct += 1
    return correct / len(X)


def make_separable_data(seed=42, n_per_class=20):
    rng = random.Random(seed)
    X, y = [], []
    for _ in range(n_per_class):
        X.append([2.0 + rng.gauss(0.0, 0.5), 2.0 + rng.gauss(0.0, 0.5)])
        y.append(1)
    for _ in range(n_per_class):
        X.append([-2.0 + rng.gauss(0.0, 0.5), -2.0 + rng.gauss(0.0, 0.5)])
        y.append(-1)
    return X, y


def make_noisy_data(seed=42, n_per_class=20):
    """Separable clusters plus one outlier just across the boundary."""
    X, y = make_separable_data(seed, n_per_class)
    X.append([-1.0, 0.5])   # outlier labelled +1, just across the boundary
    y.append(1)
    return X, y


def exercise_1():
    # Geometric margin: distance from point to hyperplane w^T x + b = 0.
    w, b = [3.0, 4.0], -10.0  # ||w|| = 5
    x = [2.0, 2.0]            # w.x + b = 6 + 8 - 10 = 4
    dist = abs(decision(w, b, x)) / norm(w)
    print(f"exercise_1: point {x}, w={w}, b={b}")
    print(f"  w.x + b = {decision(w, b, x):.4f}, ||w|| = {norm(w):.4f}")
    print(f"  geometric distance = |w.x + b| / ||w|| = {dist:.4f}")
    assert abs(dist - 0.8) < 1e-12, "geometric margin must be 4/5 = 0.8"

    # Hinge loss: max(0, 1 - y f(x)).
    cases = [(1, 1.5, 0.0), (1, 1.0, 0.0), (1, 0.5, 0.5), (1, 0.0, 1.0), (1, -1.0, 2.0)]
    for label, f, expected in cases:
        loss = max(0.0, 1.0 - label * f)
        print(f"  y={label:+d}, f(x)={f:+.1f} -> hinge loss = {loss:.4f}")
        assert abs(loss - expected) < 1e-12, f"hinge loss wrong for y*f={label * f}"
    # Zero loss whenever the functional margin y*f(x) >= 1.
    for f in (1.0, 1.2, 5.0, 100.0):
        assert max(0.0, 1.0 - f) == 0.0, "hinge loss must be 0 when y*f >= 1"
    print("[OK] exercise_1 — margin_and_hinge: geometric margin 0.8 and hinge loss zero beyond margin verified")


def exercise_2():
    X, y = make_separable_data()
    lambda_param = 0.01
    w0, b0 = [0.0, 0.0], 0.0
    loss_before = svm_objective(X, y, w0, b0, lambda_param)
    w, b = train_linear_svm(X, y, lr=0.01, lambda_param=lambda_param, n_epochs=500)
    loss_after = svm_objective(X, y, w, b, lambda_param)
    acc = accuracy(X, y, w, b)
    width = 2.0 / norm(w)
    min_margin = min(y[i] * decision(w, b, X[i]) for i in range(len(X)))
    print(f"exercise_2: separable data n={len(X)}")
    print(f"  objective before = {loss_before:.6f}, after = {loss_after:.6f}")
    print(f"  w = [{w[0]:.4f}, {w[1]:.4f}], b = {b:.4f}")
    print(f"  train accuracy = {acc:.4f}, margin width 2/||w|| = {width:.4f}")
    print(f"  min functional margin y*f(x) = {min_margin:.4f}")
    assert loss_after < loss_before, "SVM objective must decrease during training"
    assert acc == 1.0, "separable data must be classified perfectly"
    assert min_margin > 0.0, "every point must lie on the correct side (margin > 0)"
    print("[OK] exercise_2 — svm_subgradient_step: loss decreased, accuracy 1.0, all margins positive")


def exercise_3():
    X, y = make_separable_data()
    w_svm, b_svm = train_linear_svm(X, y, lr=0.01, lambda_param=0.01, n_epochs=500)
    w_log, b_log = train_logistic(X, y, lr=0.1, n_epochs=500)
    acc_svm = accuracy(X, y, w_svm, b_svm)
    acc_log = accuracy(X, y, w_log, b_log)
    print(f"exercise_3: same data, two boundaries")
    print(f"  SVM      boundary: {w_svm[0]:.4f}*x1 + {w_svm[1]:.4f}*x2 + ({b_svm:.4f}) = 0, acc = {acc_svm:.4f}")
    print(f"  Logistic boundary: {w_log[0]:.4f}*x1 + {w_log[1]:.4f}*x2 + ({b_log:.4f}) = 0, acc = {acc_log:.4f}")
    # Direction agreement: both weight vectors must point the same way.
    cos_sim = dot(w_svm, w_log) / (norm(w_svm) * norm(w_log))
    print(f"  cosine similarity of weight vectors = {cos_sim:.4f}")
    assert acc_svm >= 0.9, "SVM accuracy must be >= 0.9"
    assert acc_log >= 0.9, "logistic accuracy must be >= 0.9"
    assert cos_sim > 0.9, "both boundaries must have nearly the same orientation"
    # Hinge loss is exactly zero for well-classified points; logistic loss never is.
    f = decision(w_svm, b_svm, X[0])
    logistic_point_loss = math.log(1.0 + math.exp(-y[0] * f))
    print(f"  point 0: y*f = {y[0] * f:.4f}, logistic loss = {logistic_point_loss:.6f} (> 0 always)")
    assert logistic_point_loss > 0.0, "logistic loss is never exactly zero"
    print("[OK] exercise_3 — svm_vs_logistic_boundary: both accuracies >= 0.9 with aligned boundaries")


def exercise_4():
    X, y = make_noisy_data()
    n = len(X)
    results = {}
    for C in (0.1, 10.0):
        # (1/2)||w||^2 + C * sum(hinge)  <=>  lambda = 1/(C*n) in the averaged form.
        lambda_param = 1.0 / (C * n)
        w, b = train_linear_svm(X, y, lr=0.01, lambda_param=lambda_param, n_epochs=3000)
        width = 2.0 / norm(w)
        errors = sum(1 for i in range(n)
                     if (1 if decision(w, b, X[i]) >= 0 else -1) != y[i])
        results[C] = (width, errors)
        print(f"exercise_4: C={C:>5}, lambda=1/(C*n)={lambda_param:.5f}")
        print(f"  margin width 2/||w|| = {width:.4f}, train misclassifications = {errors}")
    width_small, err_small = results[0.1]
    width_large, err_large = results[10.0]
    assert width_small > width_large, "small C must give a wider margin"
    assert err_small > err_large, "small C must tolerate more errors than large C"
    print(f"  width ratio (C=0.1 / C=10) = {width_small / width_large:.2f}x")
    print("[OK] exercise_4 — soft_margin_c_effect: small C -> wide margin, large C -> fewer errors")


def main():
    exercise_1()
    exercise_2()
    exercise_3()
    exercise_4()
    print("[PASS] All 4/4 exercises passed successfully.")


if __name__ == "__main__":
    main()
