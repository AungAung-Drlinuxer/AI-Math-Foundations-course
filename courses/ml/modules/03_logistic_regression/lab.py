#!/usr/bin/env python3
"""Lab 03 — Logistic Regression: sigmoid, log loss, gradient descent, threshold tuning.

Standard library only. Deterministic via random.Random(42).
Run: python3 modules/03_logistic_regression/lab.py
"""
import math
import random


def sigmoid(z):
    """Numerically stable sigmoid: sigma(z) = 1 / (1 + e^-z), z clamped."""
    z = max(-500.0, min(500.0, z))
    return 1.0 / (1.0 + math.exp(-z))


def bce_loss(y_true, probs):
    """Binary cross-entropy (log loss) with probability clipping."""
    n = len(y_true)
    total = 0.0
    for y, p in zip(y_true, probs):
        p = max(1e-15, min(1 - 1e-15, p))
        total += y * math.log(p) + (1 - y) * math.log(1 - p)
    return -total / n


def predict_proba(weights, bias, x):
    z = sum(w * xi for w, xi in zip(weights, x)) + bias
    return sigmoid(z)


def train_logistic(X, y, epochs=500, lr=0.1):
    """Full-batch gradient descent for logistic regression, from scratch."""
    n = len(y)
    d = len(X[0])
    weights = [0.0] * d
    bias = 0.0
    loss_history = []
    for _ in range(epochs):
        dw = [0.0] * d
        db = 0.0
        probs = []
        for i in range(n):
            p = predict_proba(weights, bias, X[i])
            probs.append(p)
            error = p - y[i]
            for j in range(d):
                dw[j] += error * X[i][j]
            db += error
        for j in range(d):
            weights[j] -= lr * (dw[j] / n)
        bias -= lr * (db / n)
        loss_history.append(bce_loss(y, probs))
    return weights, bias, loss_history


def accuracy(weights, bias, X, y, threshold=0.5):
    correct = sum(
        1 for i in range(len(y))
        if (1 if predict_proba(weights, bias, X[i]) >= threshold else 0) == y[i]
    )
    return correct / len(y)


def confusion_counts(y_true, y_pred):
    tp = sum(1 for t, p in zip(y_true, y_pred) if t == 1 and p == 1)
    tn = sum(1 for t, p in zip(y_true, y_pred) if t == 0 and p == 0)
    fp = sum(1 for t, p in zip(y_true, y_pred) if t == 0 and p == 1)
    fn = sum(1 for t, p in zip(y_true, y_pred) if t == 1 and p == 0)
    return tp, tn, fp, fn


def precision_recall_f1(y_true, y_pred):
    tp, tn, fp, fn = confusion_counts(y_true, y_pred)
    precision = tp / (tp + fp) if (tp + fp) > 0 else 0.0
    recall = tp / (tp + fn) if (tp + fn) > 0 else 0.0
    f1 = 2 * precision * recall / (precision + recall) if (precision + recall) > 0 else 0.0
    return precision, recall, f1


def make_blobs(rng, n_per_class, center0, center1, sd):
    X, y = [], []
    for _ in range(n_per_class):
        X.append([rng.gauss(center0[0], sd), rng.gauss(center0[1], sd)])
        y.append(0)
    for _ in range(n_per_class):
        X.append([rng.gauss(center1[0], sd), rng.gauss(center1[1], sd)])
        y.append(1)
    combined = list(zip(X, y))
    rng.shuffle(combined)
    X = [row for row, _ in combined]
    y = [label for _, label in combined]
    return X, y


def exercise_1():
    # Sigmoid bounds and midpoint
    assert sigmoid(0.0) == 0.5, "sigmoid(0) must equal 0.5"
    for z in (-1000.0, -50.0, -1.0, 0.0, 1.0, 50.0, 1000.0):
        s = sigmoid(z)
        assert 0.0 <= s <= 1.0, f"sigmoid({z}) out of [0, 1]: {s}"
    assert sigmoid(50.0) > 0.99 and sigmoid(-50.0) < 0.01
    # Log loss: p = 0.5 gives ln 2; perfect predictions ~0; confident wrong huge
    loss_half = bce_loss([1, 0], [0.5, 0.5])
    assert abs(loss_half - math.log(2)) < 1e-12, "loss at p=0.5 must be ln 2"
    loss_good = bce_loss([1, 0], [1 - 1e-12, 1e-12])
    loss_bad = bce_loss([1, 0], [1e-12, 1 - 1e-12])
    assert loss_good < 1e-10, "near-perfect predictions must have near-zero loss"
    assert loss_bad > 20.0, "confident wrong predictions must be heavily penalized"
    print(f"sigmoid(0) = {sigmoid(0.0)}, sigmoid(50) = {sigmoid(50.0):.6f}, sigmoid(-50) = {sigmoid(-50.0):.6f}")
    print(f"log loss at p=0.5: {loss_half:.6f} (ln 2 = {math.log(2):.6f})")
    print(f"loss near-perfect: {loss_good:.2e}, loss confident-wrong: {loss_bad:.4f}")
    print("[OK] exercise_1 — sigmoid_and_logloss: stable sigmoid, bounds, ln 2 at p=0.5")


def exercise_2():
    # One gradient descent step on a tiny 1D dataset must decrease the loss
    X = [[1.0], [2.0], [3.0], [4.0]]
    y = [0, 0, 1, 1]
    w, b, lr = 0.0, 0.0, 0.5
    probs_before = [predict_proba([w], b, x) for x in X]
    loss_before = bce_loss(y, probs_before)
    n = len(y)
    dw = sum((p - yi) * x[0] for p, yi, x in zip(probs_before, y, X)) / n
    db = sum(p - yi for p, yi in zip(probs_before, y)) / n
    w -= lr * dw
    b -= lr * db
    probs_after = [predict_proba([w], b, x) for x in X]
    loss_after = bce_loss(y, probs_after)
    assert abs(dw - (-0.5)) < 1e-12, f"dw expected -0.5, got {dw}"
    assert abs(db) < 1e-12, f"db expected 0, got {db}"
    assert loss_after < loss_before, "one GD step must decrease the loss"
    print(f"before step: w={0.0:.4f}, b={0.0:.4f}, loss={loss_before:.6f}")
    print(f"gradients: dw={dw:.4f}, db={db:.4f}")
    print(f"after step:  w={w:.4f}, b={b:.4f}, loss={loss_after:.6f}")
    print("[OK] exercise_2 — logistic_gradient_step: one GD step decreases loss")


def exercise_3():
    # Fit linearly separable 2D data for 500 steps; accuracy must reach >= 0.9
    rng = random.Random(42)
    X, y = make_blobs(rng, 100, (2.0, 2.0), (5.0, 5.0), 1.0)
    weights, bias, history = train_logistic(X, y, epochs=500, lr=0.1)
    acc = accuracy(weights, bias, X, y)
    assert acc >= 0.9, f"accuracy {acc:.4f} below 0.9 on separable data"
    assert history[-1] < history[0], "loss must fall over training"
    print(f"trained on {len(y)} samples, 500 steps, lr=0.1")
    print(f"loss: {history[0]:.4f} -> {history[-1]:.4f}")
    print(f"weights = [{weights[0]:.4f}, {weights[1]:.4f}], bias = {bias:.4f}")
    print(f"train accuracy = {acc:.4f}")
    print("[OK] exercise_3 — train_logistic_separable: accuracy >= 0.9 after 500 steps")


def exercise_4():
    # Decision boundary + threshold tuning: precision/recall tradeoff
    rng = random.Random(42)
    X, y = make_blobs(rng, 100, (2.0, 2.0), (4.0, 4.0), 1.5)
    split = int(0.8 * len(y))
    X_train, X_test = X[:split], X[split:]
    y_train, y_test = y[:split], y[split:]
    weights, bias, _ = train_logistic(X_train, y_train, epochs=500, lr=0.1)
    # Boundary check: sign of w.x + b decides the class at threshold 0.5
    for x in X_test:
        z = sum(w * xi for w, xi in zip(weights, x)) + bias
        pred = 1 if predict_proba(weights, bias, x) >= 0.5 else 0
        assert pred == (1 if z >= 0 else 0), "prediction must follow sign of w.x+b"
    probs = [predict_proba(weights, bias, x) for x in X_test]
    results = {}
    print(f"decision boundary: {weights[0]:.4f}*x1 + {weights[1]:.4f}*x2 + ({bias:.4f}) = 0")
    print(f"{'threshold':>10} {'precision':>10} {'recall':>10} {'f1':>10}")
    for t in (0.3, 0.5, 0.7):
        y_pred = [1 if p >= t else 0 for p in probs]
        precision, recall, f1 = precision_recall_f1(y_test, y_pred)
        results[t] = (precision, recall, f1)
        print(f"{t:>10.1f} {precision:>10.4f} {recall:>10.4f} {f1:>10.4f}")
    assert results[0.3][1] >= results[0.5][1] >= results[0.7][1], \
        "recall must not increase as the threshold rises"
    assert results[0.7][0] >= results[0.3][0], \
        "precision at 0.7 must be >= precision at 0.3 on this data"
    assert results[0.3][1] > results[0.7][1] or results[0.7][0] > results[0.3][0], \
        "threshold change must show a visible precision/recall tradeoff"
    print("[OK] exercise_4 — decision_boundary_threshold: boundary sign + precision/recall tradeoff")


def main():
    exercise_1()
    exercise_2()
    exercise_3()
    exercise_4()
    print("[PASS] All 4/4 exercises passed successfully.")


if __name__ == "__main__":
    main()