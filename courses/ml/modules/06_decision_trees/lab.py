"""Module 06 — Decision Trees lab.

Stdlib only. Deterministic: random.Random(42) for the noisy dataset.
Run from the course root:  python3 modules/06_decision_trees/lab.py
"""

import math
import random
from collections import Counter


def gini_impurity(labels):
    """Gini(S) = 1 - sum_k p_k^2."""
    n = len(labels)
    if n == 0:
        return 0.0
    counts = Counter(labels)
    return 1.0 - sum((c / n) ** 2 for c in counts.values())


def entropy(labels):
    """Entropy(S) = -sum_k p_k * log2(p_k)."""
    n = len(labels)
    if n == 0:
        return 0.0
    counts = Counter(labels)
    return -sum((c / n) * math.log2(c / n) for c in counts.values() if c > 0)


def information_gain(parent_labels, left_labels, right_labels, measure=gini_impurity):
    """IG = Impurity(parent) - weighted average of child impurities."""
    n = len(parent_labels)
    n_left, n_right = len(left_labels), len(right_labels)
    if n_left == 0 or n_right == 0:
        return 0.0
    child = (n_left / n) * measure(left_labels) + (n_right / n) * measure(right_labels)
    return measure(parent_labels) - child


def best_split(X, y, measure=gini_impurity):
    """Scan every feature and every midpoint threshold; return (feature, threshold, gain)."""
    best = (None, None, -1.0)
    n_features = len(X[0])
    for j in range(n_features):
        values = sorted({row[j] for row in X})
        for i in range(len(values) - 1):
            threshold = (values[i] + values[i + 1]) / 2.0
            left_y = [y[k] for k in range(len(X)) if X[k][j] <= threshold]
            right_y = [y[k] for k in range(len(X)) if X[k][j] > threshold]
            gain = information_gain(y, left_y, right_y, measure)
            if gain > best[2]:
                best = (j, threshold, gain)
    return best


def make_leaf(y):
    counts = Counter(y)
    return {"leaf": True, "value": max(counts, key=counts.get)}


def build_tree(X, y, depth=0, max_depth=None):
    """Recursive CART with Gini criterion and pre-pruning by max depth."""
    if len(set(y)) == 1:
        return make_leaf(y)
    if max_depth is not None and depth >= max_depth:
        return make_leaf(y)
    if len(y) < 2:
        return make_leaf(y)
    feature, threshold, gain = best_split(X, y)
    if feature is None or gain <= 0:
        return make_leaf(y)
    left_X, left_y, right_X, right_y = [], [], [], []
    for row, lab in zip(X, y):
        if row[feature] <= threshold:
            left_X.append(row)
            left_y.append(lab)
        else:
            right_X.append(row)
            right_y.append(lab)
    return {
        "leaf": False,
        "feature": feature,
        "threshold": threshold,
        "left": build_tree(left_X, left_y, depth + 1, max_depth),
        "right": build_tree(right_X, right_y, depth + 1, max_depth),
    }


def predict_one(x, node):
    if node["leaf"]:
        return node["value"]
    if x[node["feature"]] <= node["threshold"]:
        return predict_one(x, node["left"])
    return predict_one(x, node["right"])


def accuracy(tree, X, y):
    hits = sum(predict_one(x, tree) == lab for x, lab in zip(X, y))
    return hits / len(y)


def tree_depth(node):
    if node["leaf"]:
        return 0
    return 1 + max(tree_depth(node["left"]), tree_depth(node["right"]))


def exercise_1():
    """Impurity of pure and mixed nodes; hand-checkable values."""
    pure = [1, 1, 1, 1]
    mixed_half = [0, 0, 1, 1]
    cats_dogs = ["cat"] * 6 + ["dog"] * 4
    g_pure, e_pure = gini_impurity(pure), entropy(pure)
    g_half, e_half = gini_impurity(mixed_half), entropy(mixed_half)
    g_cd, e_cd = gini_impurity(cats_dogs), entropy(cats_dogs)
    assert g_pure == 0.0 and e_pure == 0.0, "pure node must have zero impurity"
    assert abs(g_half - 0.5) < 1e-12, "50/50 binary Gini must be 0.5"
    assert abs(e_half - 1.0) < 1e-12, "50/50 binary entropy must be 1.0 bit"
    assert abs(g_cd - 0.48) < 1e-12, "6 cats / 4 dogs Gini must be 0.48"
    assert abs(e_cd - 0.9709505944546686) < 1e-9, "6/4 entropy must be ~0.971 bits"
    print(f"  pure: Gini = {g_pure}, Entropy = {e_pure}")
    print(f"  50/50: Gini = {g_half}, Entropy = {e_half}")
    print(f"  6 cats / 4 dogs: Gini = {g_cd:.4f}, Entropy = {e_cd:.4f} bits")
    print("[OK] exercise_1 — gini_and_entropy: pure=0, 50/50 entropy=1.0, 6/4 Gini=0.48 verified")


def exercise_2():
    """Scan thresholds on a 1D feature; best split must match hand calculation."""
    X = [[1.0], [2.0], [3.0], [4.0], [5.0], [6.0]]
    y = [0, 0, 0, 1, 1, 1]
    feature, threshold, gain = best_split(X, y)
    # hand calc: parent Gini = 1 - (0.5^2 + 0.5^2) = 0.5;
    # threshold 3.5 gives two pure children -> gain = 0.5 - 0 = 0.5
    assert feature == 0, "only feature 0 exists"
    assert abs(threshold - 3.5) < 1e-12, f"best threshold must be 3.5, got {threshold}"
    assert abs(gain - 0.5) < 1e-12, f"best gain must be 0.5, got {gain}"
    # every other candidate threshold must be strictly worse
    for t in (1.5, 2.5, 4.5, 5.5):
        left_y = [y[k] for k in range(6) if X[k][0] <= t]
        right_y = [y[k] for k in range(6) if X[k][0] > t]
        assert information_gain(y, left_y, right_y) < gain
    print(f"  best split: feature {feature}, threshold {threshold}, Gini gain {gain}")
    print("[OK] exercise_2 — best_split_search: threshold 3.5 with gain 0.5 matches hand calculation")


def exercise_3():
    """Depth-limited CART on tiny 2-feature data; leaf predictions verified."""
    X = [[1.0, 1.0], [2.0, 1.0], [1.0, 2.0], [5.0, 5.0], [6.0, 5.0], [5.0, 6.0]]
    y = [0, 0, 0, 1, 1, 1]
    tree = build_tree(X, y, max_depth=1)
    assert tree["leaf"] is False, "root must split"
    assert tree["feature"] == 0 and abs(tree["threshold"] - 3.5) < 1e-12
    assert tree["left"]["leaf"] and tree["left"]["value"] == 0
    assert tree["right"]["leaf"] and tree["right"]["value"] == 1
    assert tree_depth(tree) == 1, "max_depth=1 must stop after the root split"
    assert predict_one([1.5, 1.5], tree) == 0
    assert predict_one([5.5, 5.5], tree) == 1
    assert accuracy(tree, X, y) == 1.0
    print(f"  root: feature {tree['feature']} <= {tree['threshold']} -> left leaf 0, right leaf 1")
    print(f"  train accuracy = {accuracy(tree, X, y):.3f}, depth = {tree_depth(tree)}")
    print("[OK] exercise_3 — build_tree_recursive: depth-1 tree leaves predict 0 and 1 correctly")


def exercise_4():
    """Depth 1 vs unlimited depth on noisy data: train/test accuracy gap."""
    rng = random.Random(42)

    def make_data(n):
        X, y = [], []
        for _ in range(n):
            x = rng.random()
            label = 1 if x >= 0.5 else 0
            if rng.random() < 0.2:  # 20% label noise
                label = 1 - label
            X.append([x])
            y.append(label)
        return X, y

    X_train, y_train = make_data(40)
    X_test, y_test = make_data(60)

    shallow = build_tree(X_train, y_train, max_depth=1)
    deep = build_tree(X_train, y_train, max_depth=None)

    train_shallow = accuracy(shallow, X_train, y_train)
    test_shallow = accuracy(shallow, X_test, y_test)
    train_deep = accuracy(deep, X_train, y_train)
    test_deep = accuracy(deep, X_test, y_test)

    assert train_deep == 1.0, "unlimited tree must memorize the noisy training set"
    assert train_shallow < 1.0, "depth-1 tree cannot memorize label noise"
    assert test_shallow > test_deep, "depth-1 tree must generalize better than the memorizing tree"
    gap_deep = train_deep - test_deep
    gap_shallow = train_shallow - test_shallow
    assert gap_deep > gap_shallow, "overfitting gap must be larger for the unlimited tree"
    assert tree_depth(deep) > tree_depth(shallow)

    print(f"  depth 1   : train = {train_shallow:.3f}, test = {test_shallow:.3f}, gap = {gap_shallow:.3f}, depth = {tree_depth(shallow)}")
    print(f"  unlimited : train = {train_deep:.3f}, test = {test_deep:.3f}, gap = {gap_deep:.3f}, depth = {tree_depth(deep)}")
    print("[OK] exercise_4 — tree_overfit_depth: unlimited tree memorizes noise; depth 1 generalizes better")


def main():
    exercise_1()
    exercise_2()
    exercise_3()
    exercise_4()
    print("[PASS] All 4/4 exercises passed successfully.")


if __name__ == "__main__":
    main()