"""Module 01 — What Is Machine Learning: from-scratch lab.

Standard library only. Deterministic via random.Random(42).
Run from the course root:  python3 modules/01_what_is_ml/lab.py
"""

import math
import random


def euclidean(a, b):
    """Euclidean distance between two 2D points."""
    return math.sqrt(sum((ai - bi) ** 2 for ai, bi in zip(a, b)))


def make_blobs(rng, n_per_class, centers, std):
    """Two-class 2D Gaussian blobs (synthetic data, no downloads)."""
    X, y = [], []
    for label, (cx, cy) in enumerate(centers):
        for _ in range(n_per_class):
            X.append((rng.gauss(cx, std), rng.gauss(cy, std)))
            y.append(label)
    return X, y


def fit_centroids(X, y):
    """Nearest centroid 'training': one mean vector per class."""
    classes = sorted(set(y))
    centroids = {}
    for c in classes:
        pts = [X[i] for i in range(len(X)) if y[i] == c]
        centroids[c] = (
            sum(p[0] for p in pts) / len(pts),
            sum(p[1] for p in pts) / len(pts),
        )
    return centroids


def predict_centroid(centroids, point):
    """Assign the point to the class whose centroid is closest."""
    return min(centroids, key=lambda c: euclidean(centroids[c], point))


def exercise_1():
    print("--- Exercise 1: nearest_centroid_classifier ---")
    rng = random.Random(42)
    X, y = make_blobs(rng, 60, [(1.0, 1.0), (-1.0, -1.0)], std=0.8)

    # Seeded 80/20 shuffle split.
    idx = list(range(len(X)))
    rng.shuffle(idx)
    n_test = len(X) // 5
    test_idx, train_idx = idx[:n_test], idx[n_test:]
    X_train = [X[i] for i in train_idx]
    y_train = [y[i] for i in train_idx]
    X_test = [X[i] for i in test_idx]
    y_test = [y[i] for i in test_idx]

    centroids = fit_centroids(X_train, y_train)
    print(f"centroid class 0 = ({centroids[0][0]:.3f}, {centroids[0][1]:.3f})")
    print(f"centroid class 1 = ({centroids[1][0]:.3f}, {centroids[1][1]:.3f})")

    # Known points must land on the correct side.
    assert predict_centroid(centroids, (1.0, 1.0)) == 0, "point (1,1) must be class 0"
    assert predict_centroid(centroids, (-1.0, -1.0)) == 1, "point (-1,-1) must be class 1"
    assert predict_centroid(centroids, (0.6, 0.4)) == 0, "point near class 0 center"
    assert predict_centroid(centroids, (-0.6, -0.4)) == 1, "point near class 1 center"
    for c, (cx, cy) in centroids.items():
        true_c = (1.0, 1.0) if c == 0 else (-1.0, -1.0)
        assert euclidean((cx, cy), true_c) < 0.35, "centroid must sit near its true center"

    preds = [predict_centroid(centroids, p) for p in X_test]
    acc = sum(p == t for p, t in zip(preds, y_test)) / len(y_test)
    baseline_preds = [rng.choice([0, 1]) for _ in y_test]
    baseline_acc = sum(p == t for p, t in zip(baseline_preds, y_test)) / len(y_test)
    print(f"test accuracy = {acc:.3f}  (random baseline = {baseline_acc:.3f})")
    assert acc >= 0.85, f"centroid classifier should reach >= 0.85, got {acc:.3f}"
    assert acc > baseline_acc, "model must beat the random baseline"
    print("[OK] exercise_1 — nearest_centroid_classifier: centroids learned, known points correct, beats baseline")


def stratified_train_test_split(y, test_size=0.2, seed=42):
    """Seeded shuffle split that preserves the class balance of each class."""
    rng = random.Random(seed)
    by_class = {}
    for i, label in enumerate(y):
        by_class.setdefault(label, []).append(i)
    train_idx, test_idx = [], []
    for label in sorted(by_class):
        idx = by_class[label][:]
        rng.shuffle(idx)
        n_test = round(len(idx) * test_size)
        test_idx.extend(idx[:n_test])
        train_idx.extend(idx[n_test:])
    return sorted(train_idx), sorted(test_idx)


def exercise_2():
    print("--- Exercise 2: train_test_split ---")
    rng = random.Random(42)
    X, y = make_blobs(rng, 100, [(1.0, 1.0), (-1.0, -1.0)], std=0.8)

    train_idx, test_idx = stratified_train_test_split(y, test_size=0.2, seed=42)
    assert len(train_idx) == 160, f"train size must be 160, got {len(train_idx)}"
    assert len(test_idx) == 40, f"test size must be 40, got {len(test_idx)}"
    assert set(train_idx).isdisjoint(test_idx), "train and test must not overlap (no leakage)"
    assert set(train_idx) | set(test_idx) == set(range(len(X))), "every point used exactly once"

    for label in (0, 1):
        n_train = sum(y[i] == label for i in train_idx)
        n_test = sum(y[i] == label for i in test_idx)
        assert n_train == 80 and n_test == 20, "class balance must be preserved per class"
        print(f"class {label}: train = {n_train}, test = {n_test} (ratio {n_test / (n_train + n_test):.2f})")

    again_train, again_test = stratified_train_test_split(y, test_size=0.2, seed=42)
    assert again_train == train_idx and again_test == test_idx, "same seed must give the same split"
    print("[OK] exercise_2 — train_test_split: 160/40 sizes, no overlap, class balance kept, deterministic")


def confusion_counts(y_true, y_pred, positive=1):
    """Hand-rolled confusion matrix counts."""
    tp = sum(t == positive and p == positive for t, p in zip(y_true, y_pred))
    fp = sum(t != positive and p == positive for t, p in zip(y_true, y_pred))
    fn = sum(t == positive and p != positive for t, p in zip(y_true, y_pred))
    tn = sum(t != positive and p != positive for t, p in zip(y_true, y_pred))
    return tp, fp, fn, tn


def exercise_3():
    print("--- Exercise 3: accuracy_and_confusion ---")
    # 200 cases: 60 actual positives, 140 actual negatives.
    # Predictions: 40 of the positives caught, 20 missed; 10 negatives wrongly flagged.
    y_true = [1] * 60 + [0] * 140
    y_pred = [1] * 40 + [0] * 20 + [1] * 10 + [0] * 130
    tp, fp, fn, tn = confusion_counts(y_true, y_pred)
    print(f"confusion matrix: TP={tp}, FP={fp}, FN={fn}, TN={tn}")
    assert (tp, fp, fn, tn) == (40, 10, 20, 130), "counts must match the hand-built matrix"
    assert tp + fp + fn + tn == len(y_true), "counts must cover every case"

    accuracy = (tp + tn) / (tp + fp + fn + tn)
    precision = tp / (tp + fp)
    recall = tp / (tp + fn)
    print(f"accuracy = {accuracy:.4f}, precision = {precision:.4f}, recall = {recall:.4f}")
    assert abs(accuracy - 0.85) < 1e-9, "accuracy must be 170/200 = 0.85"
    assert abs(precision - 0.8) < 1e-9, "precision must be 40/50 = 0.8"
    assert abs(recall - 40 / 60) < 1e-9, "recall must be 40/60"
    print("[OK] exercise_3 — accuracy_and_confusion: hand matrix verified, accuracy/precision/recall exact")


def knn1_predict(X_train, y_train, point):
    """1-nearest-neighbor: label of the single closest training point."""
    best_i = min(range(len(X_train)), key=lambda i: euclidean(X_train[i], point))
    return y_train[best_i]


def exercise_4():
    print("--- Exercise 4: overfitting_demo (1-NN) ---")
    rng = random.Random(42)
    # Overlapping blobs: memorizing the train set cannot guarantee new-data accuracy.
    X_train, y_train = make_blobs(rng, 40, [(1.0, 1.0), (-1.0, -1.0)], std=1.2)
    X_test, y_test = make_blobs(rng, 40, [(1.0, 1.0), (-1.0, -1.0)], std=1.2)

    train_preds = [knn1_predict(X_train, y_train, p) for p in X_train]
    train_acc = sum(p == t for p, t in zip(train_preds, y_train)) / len(y_train)
    test_preds = [knn1_predict(X_train, y_train, p) for p in X_test]
    test_acc = sum(p == t for p, t in zip(test_preds, y_test)) / len(y_test)
    gap = train_acc - test_acc
    print(f"1-NN train accuracy = {train_acc:.3f}")
    print(f"1-NN test accuracy  = {test_acc:.3f}")
    print(f"generalization gap  = {gap:.3f}")
    assert train_acc == 1.0, "1-NN always memorizes its own training set (nearest point is itself)"
    assert test_acc < train_acc, "noisy test accuracy must fall below perfect train accuracy"
    assert test_acc > 0.5, "the model still learned something real (above chance)"
    print("[OK] exercise_4 — overfitting_demo: train acc 1.0 vs lower noisy test acc, gap printed")


def main():
    exercise_1()
    exercise_2()
    exercise_3()
    exercise_4()
    print("[PASS] All 4/4 exercises passed successfully.")


if __name__ == "__main__":
    main()
