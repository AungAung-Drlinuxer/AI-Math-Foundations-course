#!/usr/bin/env python3
"""Lab 04 — KNN and Distances: metrics, voting, K sweep, feature scaling.

Standard library only. Deterministic via random.Random(42).
Run: python3 modules/04_knn_and_distances/lab.py
"""
import math
import random
from collections import Counter


def l2_distance(a, b):
    return math.sqrt(sum((ai - bi) ** 2 for ai, bi in zip(a, b)))


def l1_distance(a, b):
    return sum(abs(ai - bi) for ai, bi in zip(a, b))


def cosine_distance(a, b):
    dot_val = sum(ai * bi for ai, bi in zip(a, b))
    norm_a = math.sqrt(sum(ai ** 2 for ai in a))
    norm_b = math.sqrt(sum(bi ** 2 for bi in b))
    if norm_a == 0 or norm_b == 0:
        return 1.0
    return 1.0 - dot_val / (norm_a * norm_b)


def knn_neighbors(X_train, query, k, distance_fn=l2_distance):
    """Return indices of the k nearest training points, sorted by distance."""
    dists = [(distance_fn(query, x), i) for i, x in enumerate(X_train)]
    dists.sort(key=lambda pair: (pair[0], pair[1]))
    return [i for _, i in dists[:k]]


def knn_classify(X_train, y_train, query, k, distance_fn=l2_distance):
    """Majority vote; ties are resolved toward the class of the nearest tied neighbor."""
    idx = knn_neighbors(X_train, query, k, distance_fn)
    counts = Counter(y_train[i] for i in idx)
    best = max(counts.values())
    tied = {label for label, c in counts.items() if c == best}
    if len(tied) == 1:
        return next(iter(tied))
    for i in idx:  # idx is distance-sorted: first tied class seen wins
        if y_train[i] in tied:
            return y_train[i]
    raise AssertionError("unreachable")


def knn_regress(X_train, y_train, query, k, distance_fn=l2_distance):
    idx = knn_neighbors(X_train, query, k, distance_fn)
    return sum(y_train[i] for i in idx) / len(idx)


def standardize(X):
    """z-score scaling; returns scaled data, means, stds (population std)."""
    n = len(X)
    d = len(X[0])
    means = [sum(X[i][j] for i in range(n)) / n for j in range(d)]
    stds = [
        max(1e-10, (sum((X[i][j] - means[j]) ** 2 for i in range(n)) / n) ** 0.5)
        for j in range(d)
    ]
    scaled = [[(X[i][j] - means[j]) / stds[j] for j in range(d)] for i in range(n)]
    return scaled, means, stds


def apply_scale(X, means, stds):
    return [[(row[j] - means[j]) / stds[j] for j in range(len(row))] for row in X]


def make_noisy_blobs(rng, n_per_class, center0, center1, sd):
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
    # Hand-computed distances on fixed vectors
    a, b = [3.0, 4.0], [0.0, 0.0]
    assert abs(l2_distance(a, b) - 5.0) < 1e-12, "L2 of (3,4)-(0,0) must be 5"
    assert abs(l1_distance(a, b) - 7.0) < 1e-12, "L1 of (3,4)-(0,0) must be 7"
    u, v = [1.0, 0.0], [0.0, 1.0]
    assert abs(l2_distance(u, v) - math.sqrt(2)) < 1e-12
    assert abs(l1_distance(u, v) - 2.0) < 1e-12
    assert abs(cosine_distance(u, v) - 1.0) < 1e-12, "orthogonal vectors: cosine distance 1"
    p, q = [1.0, 2.0], [2.0, 4.0]
    assert abs(cosine_distance(p, q)) < 1e-12, "parallel vectors: cosine distance 0"
    assert abs(cosine_distance([0.0, 0.0], q) - 1.0) < 1e-12, "zero vector guard"
    assert abs(l1_distance(a, b) - l2_distance(a, b)) > 0, "L1 >= L2, strict here"
    print(f"L2((3,4),(0,0)) = {l2_distance(a, b):.6f}, L1 = {l1_distance(a, b):.6f}")
    print(f"L2((1,0),(0,1)) = {l2_distance(u, v):.6f} (sqrt 2), L1 = {l1_distance(u, v):.6f}")
    print(f"cosine distance: orthogonal = {cosine_distance(u, v):.6f}, parallel = {cosine_distance(p, q):.6f}")
    print("[OK] exercise_1 — distance_metrics: L2, L1, cosine match hand-computed values")


def exercise_2():
    # Tiny 2D set: majority vote at k=3, plus a tie at k=2 resolved by nearest neighbor
    X_train = [
        [0.0, 0.0],  # 0: class 0
        [1.0, 0.0],  # 1: class 0
        [0.0, 1.0],  # 2: class 0
        [5.0, 5.0],  # 3: class 1
        [6.0, 5.0],  # 4: class 1
        [5.0, 6.0],  # 5: class 1
    ]
    y_train = [0, 0, 0, 1, 1, 1]
    query_a = [0.4, 0.2]
    idx = knn_neighbors(X_train, query_a, 3)
    assert idx == [0, 1, 2], f"nearest 3 of {query_a} must be indices 0,1,2, got {idx}"
    assert knn_classify(X_train, y_train, query_a, 3) == 0
    query_b = [5.2, 5.4]
    assert knn_classify(X_train, y_train, query_b, 3) == 1
    # Tie case: query equidistant-ish between one class-0 and one class-1 point, k=2
    X_tie = [[0.0, 0.0], [2.0, 0.0]]
    y_tie = [0, 1]
    query_tie = [0.9, 0.0]  # distances 0.9 (class 0) and 1.1 (class 1) -> 1:1 tie
    assert knn_classify(X_tie, y_tie, query_tie, 2) == 0, \
        "tie must resolve toward the nearest tied neighbor's class"
    # Regression: average of neighbor values
    y_reg = [10.0, 20.0, 30.0, 100.0, 110.0, 120.0]
    pred = knn_regress(X_train, y_reg, query_a, 3)
    assert abs(pred - 20.0) < 1e-12, f"regression mean must be 20, got {pred}"
    print(f"query {query_a}: 3 nearest indices = {idx}, vote -> class 0")
    print(f"query {query_b}: vote -> class {knn_classify(X_train, y_train, query_b, 3)}")
    print(f"tie at k=2 for {query_tie}: resolved to class 0 (nearest neighbor rule)")
    print(f"KNN regression at {query_a}: {pred:.4f}")
    print("[OK] exercise_2 — knn_predict: k=3 majority vote, tie handling, regression mean")


def exercise_3():
    # k sweep on noisy overlapping blobs; k=1 must memorize the training set
    rng = random.Random(42)
    X, y = make_noisy_blobs(rng, 60, (0.0, 0.0), (2.0, 2.0), 1.2)
    split = int(0.8 * len(y))
    X_train, X_test = X[:split], X[split:]
    y_train, y_test = y[:split], y[split:]
    print(f"{'k':>3} {'train_acc':>10} {'test_acc':>10}")
    train_accs, test_accs = {}, {}
    for k in range(1, 8):
        train_pred = [knn_classify(X_train, y_train, x, k) for x in X_train]
        test_pred = [knn_classify(X_train, y_train, x, k) for x in X_test]
        train_acc = sum(p == t for p, t in zip(train_pred, y_train)) / len(y_train)
        test_acc = sum(p == t for p, t in zip(test_pred, y_test)) / len(y_test)
        train_accs[k], test_accs[k] = train_acc, test_acc
        print(f"{k:>3} {train_acc:>10.4f} {test_acc:>10.4f}")
    assert train_accs[1] == 1.0, "k=1 must give train accuracy 1.0 (memorization)"
    assert max(test_accs.values()) >= test_accs[1], \
        "some larger k must match or beat k=1 on noisy test data"
    assert min(train_accs[k] for k in range(2, 8)) <= train_accs[1], \
        "larger k must not exceed k=1 train accuracy"
    print("[OK] exercise_3 — k_sweep: k=1 train acc 1.0, larger k generalizes better")


def exercise_4():
    # Scale mismatch: income (thousands) vs a small meaningful score.
    # Without scaling the huge-scale feature dominates the neighbor list.
    X_train = [
        [20.0, 0.90],   # 0: class 1 (high score)
        [21.0, 0.85],   # 1: class 1
        [22.0, 0.95],   # 2: class 1
        [80.0, 0.10],   # 3: class 0 (low score)
        [81.0, 0.15],   # 4: class 0
        [82.0, 0.05],   # 5: class 0
    ]
    y_train = [1, 1, 1, 0, 0, 0]
    query = [79.0, 0.92]  # score says class 1; raw income says class 0
    idx_raw = knn_neighbors(X_train, query, 3)
    pred_raw = knn_classify(X_train, y_train, query, 3)
    X_scaled, means, stds = standardize(X_train)
    query_scaled = apply_scale([query], means, stds)[0]
    idx_scaled = knn_neighbors(X_scaled, query_scaled, 3)
    pred_scaled = knn_classify(X_scaled, y_train, query_scaled, 3)
    assert idx_raw == [3, 4, 5], f"raw neighbors must be the income-close points, got {idx_raw}"
    assert pred_raw == 0, "unscaled KNN must be misled by the large-scale feature"
    assert idx_scaled != idx_raw, "standardization must change the neighbor set"
    assert pred_scaled == 1, "scaled KNN must follow the meaningful score feature"
    print(f"query = {query} (score 0.92 -> class 1)")
    print(f"unscaled neighbors = {idx_raw}, prediction = {pred_raw} (wrong)")
    print(f"scaled   neighbors = {idx_scaled}, prediction = {pred_scaled} (correct)")
    print(f"means = [{means[0]:.4f}, {means[1]:.4f}], stds = [{stds[0]:.4f}, {stds[1]:.4f}]")
    print("[OK] exercise_4 — standardize_effect: scaling changes neighbors and fixes prediction")


def main():
    exercise_1()
    exercise_2()
    exercise_3()
    exercise_4()
    print("[PASS] All 4/4 exercises passed successfully.")


if __name__ == "__main__":
    main()