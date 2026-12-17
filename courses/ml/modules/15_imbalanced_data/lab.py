#!/usr/bin/env python3
"""Lab 15 — Handling Imbalanced Data: class weights, SMOTE, cost-aware threshold, stratified split.

Standard library only. Deterministic via random.Random(42).
Run from the course root:  python3 modules/15_imbalanced_data/lab.py
"""
import math
import random


def exercise_1():
    """class_weights_loss — weighted loss lifts minority influence; recall improves."""
    rng = random.Random(42)
    # Toy imbalanced set: 40 majority (y=0) near 0, 5 minority (y=1) near 1.
    X = [rng.gauss(0.0, 0.8) for _ in range(40)] + [rng.gauss(1.0, 0.4) for _ in range(5)]
    y = [0] * 40 + [1] * 5
    n = len(y)
    n_pos = sum(y)
    n_neg = n - n_pos
    w_pos = n / (2 * n_pos)   # 45 / (2*5)  = 4.5
    w_neg = n / (2 * n_neg)   # 45 / (2*40) = 0.5625
    weights = [w_pos if yi == 1 else w_neg for yi in y]

    def sigmoid(z):
        z = max(-500.0, min(500.0, z))
        return 1.0 / (1.0 + math.exp(-z))

    def weighted_loss(w, b, use_weights):
        total = 0.0
        for xi, yi, wi in zip(X, y, weights):
            p = sigmoid(w * xi + b)
            term = yi * math.log(p) + (1 - yi) * math.log(1 - p)
            total -= (wi if use_weights else 1.0) * term
        return total

    # At p = 0.5 every sample loses ln 2; balanced weights give each class
    # exactly half of the total loss even though minority is 5/45 of the data.
    loss_flat_w = weighted_loss(0.0, 0.0, True)
    minority_share = (n_pos * w_pos * math.log(2)) / loss_flat_w
    assert abs(minority_share - 0.5) < 1e-9, "balanced weights must give minority half the loss"
    assert abs(w_pos / w_neg - n_neg / n_pos) < 1e-9, "weight ratio must invert count ratio"
    raw_share = n_pos / n
    assert minority_share > raw_share, "minority influence must exceed its raw data share"

    def train(use_weights, lr=0.2, epochs=400):
        w, b = 0.0, 0.0
        for _ in range(epochs):
            gw = gb = 0.0
            for xi, yi, wi in zip(X, y, weights):
                err = (sigmoid(w * xi + b) - yi) * (wi if use_weights else 1.0)
                gw += err * xi
                gb += err
            w -= lr * gw / n
            b -= lr * gb / n
        return w, b

    def recall(w, b):
        tp = fn = 0
        for xi, yi in zip(X, y):
            pred = 1 if sigmoid(w * xi + b) >= 0.5 else 0
            if yi == 1:
                tp += pred
                fn += 1 - pred
        return tp / (tp + fn)

    w_u, b_u = train(False)
    w_w, b_w = train(True)
    rec_u, rec_w = recall(w_u, b_u), recall(w_w, b_w)
    assert rec_w >= rec_u, "class weights must not reduce minority recall"
    assert weighted_loss(w_w, b_w, True) < weighted_loss(w_u, b_u, True), \
        "weighted training must lower the weighted loss"
    print(f"counts: negative={n_neg}, positive={n_pos}; weights: neg={w_neg:.4f}, pos={w_pos:.4f}")
    print(f"minority loss share: raw={raw_share:.3f} -> weighted={minority_share:.3f}")
    print(f"recall at 0.5: unweighted={rec_u:.2f}, weighted={rec_w:.2f}")
    print("[OK] exercise_1 — class_weights_loss: minority loss share 0.5, recall preserved/improved")


def exercise_2():
    """smote_from_scratch — k=3 interpolation; every synthetic point lies on a minority segment."""
    rng = random.Random(42)
    minority = [(1.0, 2.0), (1.5, 2.5), (2.0, 1.5), (2.5, 2.0), (1.2, 1.8)]
    k = 3

    def dist(a, b):
        return math.sqrt((a[0] - b[0]) ** 2 + (a[1] - b[1]) ** 2)

    def neighbors(idx):
        ds = sorted((dist(minority[idx], minority[j]), j)
                    for j in range(len(minority)) if j != idx)
        return [j for _, j in ds[:k]]

    synthetic = []
    for i in range(len(minority)):
        nbrs = neighbors(i)
        assert len(nbrs) == k, "each minority point needs k=3 minority neighbors"
        j = nbrs[rng.randrange(k)]
        t = rng.random()
        x, nb = minority[i], minority[j]
        new = (x[0] + t * (nb[0] - x[0]), x[1] + t * (nb[1] - x[1]))
        # On-segment check: distances add up exactly (collinear + between endpoints).
        assert abs(dist(x, new) + dist(new, nb) - dist(x, nb)) < 1e-9, \
            "synthetic point must lie on the segment between x and its neighbor"
        assert new not in minority, "SMOTE must create new points, not copies"
        synthetic.append(new)

    assert len(synthetic) == len(minority), "one synthetic point per minority sample"
    print(f"minority points: {len(minority)}, synthetic points: {len(synthetic)}, k={k}")
    for i, s in enumerate(synthetic):
        print(f"  synthetic[{i}] = ({s[0]:.4f}, {s[1]:.4f})")
    print("[OK] exercise_2 — smote_from_scratch: all synthetic points lie on minority segments")


def exercise_3():
    """threshold_moving_cost — cost matrix C_FN=100, C_FP=1; sweep finds the hand optimum."""
    y_true = [1, 1, 1, 0, 0, 0, 0, 0, 0, 0]
    probs = [0.90, 0.60, 0.35, 0.40, 0.30, 0.20, 0.15, 0.10, 0.05, 0.02]
    c_fn, c_fp = 100, 1

    def total_cost(threshold):
        fp = fn = 0
        for yi, p in zip(y_true, probs):
            pred = 1 if p >= threshold else 0
            if pred == 1 and yi == 0:
                fp += 1
            if pred == 0 and yi == 1:
                fn += 1
        return fp * c_fp + fn * c_fn

    best_t, best_cost = 0.5, float("inf")
    for step in range(5, 96, 5):
        t = step / 100.0
        cost = total_cost(t)
        if cost < best_cost:
            best_t, best_cost = t, cost

    # Hand computation: at t=0.35 all 3 positives are caught (0.35 >= 0.35),
    # only the 0.40 negative is a false alarm -> cost = 1.
    assert abs(best_t - 0.35) < 1e-9, f"hand optimum is 0.35, got {best_t}"
    assert best_cost == 1, f"hand optimum cost is 1, got {best_cost}"
    cost_default = total_cost(0.5)
    assert cost_default == 100, "default 0.5 misses one positive: cost 100"
    assert best_cost < cost_default, "tuned threshold must beat the default"
    print(f"cost matrix: C_FN={c_fn}, C_FP={c_fp}")
    print(f"default threshold 0.50 -> cost {cost_default}")
    print(f"best threshold {best_t:.2f} -> cost {best_cost}")
    print("[OK] exercise_3 — threshold_moving_cost: sweep matches hand optimum (t=0.35, cost=1)")


def exercise_4():
    """stratified_sampling — 80/20 split keeps the 90:10 class ratio in both parts."""
    rng = random.Random(42)
    labels = [0] * 90 + [1] * 10
    indices = list(range(len(labels)))
    rng.shuffle(indices)

    by_class = {0: [], 1: []}
    for idx in indices:
        by_class[labels[idx]].append(idx)

    train_idx, test_idx = [], []
    for cls in (0, 1):
        pool = by_class[cls][:]
        rng.shuffle(pool)
        n_test = round(len(pool) * 0.2)
        test_idx.extend(pool[:n_test])
        train_idx.extend(pool[n_test:])

    assert len(train_idx) == 80 and len(test_idx) == 20, "split sizes must be 80/20"
    assert set(train_idx).isdisjoint(test_idx), "train and test must not overlap"
    assert sorted(train_idx + test_idx) == list(range(len(labels))), "every sample must appear exactly once"
    train_ratio = sum(labels[i] for i in train_idx) / len(train_idx)
    test_ratio = sum(labels[i] for i in test_idx) / len(test_idx)
    overall = sum(labels) / len(labels)
    assert abs(train_ratio - overall) < 1e-9, "train must keep the overall minority ratio"
    assert abs(test_ratio - overall) < 1e-9, "test must keep the overall minority ratio"
    print(f"overall minority ratio = {overall:.2f}")
    print(f"train: {len(train_idx)} samples, minority ratio = {train_ratio:.2f}")
    print(f"test:  {len(test_idx)} samples, minority ratio = {test_ratio:.2f}")
    print("[OK] exercise_4 — stratified_sampling: per-class proportions preserved in both splits")


def main():
    exercise_1()
    exercise_2()
    exercise_3()
    exercise_4()
    print("[PASS] All 4/4 exercises passed successfully.")


if __name__ == "__main__":
    main()
