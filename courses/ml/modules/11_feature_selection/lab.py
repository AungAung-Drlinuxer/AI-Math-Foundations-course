"""Module 11 — Feature Selection lab.

Standard library only. Deterministic via random.Random(42).
Run from the course root:  python3 modules/11_feature_selection/lab.py
"""

import math
import random


# ---------------------------------------------------------------- data ----
def make_data(n=120, seed=42):
    """Synthetic data with known structure.

    Columns: 0 signal_a, 1 signal_b, 2 duplicate_a (copy of 0 + tiny noise),
             3 constant_col (near-constant), 4 noise_a, 5 noise_b.
    Label:   y = 1 if 2*a - 1.5*b + small noise > 0 else 0.
    """
    rng = random.Random(seed)
    X, y = [], []
    for _ in range(n):
        a = rng.gauss(0.0, 1.0)
        b = rng.gauss(0.0, 1.0)
        dup = a + rng.gauss(0.0, 0.05)
        const = 0.05 if rng.random() < 0.01 else 0.0
        na = rng.gauss(0.0, 0.5)
        nb = rng.gauss(0.0, 0.5)
        X.append([a, b, dup, const, na, nb])
        y.append(1 if 2.0 * a - 1.5 * b + rng.gauss(0.0, 0.3) > 0.0 else 0)
    names = ["signal_a", "signal_b", "duplicate_a", "constant_col", "noise_a", "noise_b"]
    return X, y, names


def column(X, j):
    return [row[j] for row in X]


def mean(xs):
    return sum(xs) / len(xs)


def variance(xs):
    m = mean(xs)
    return sum((v - m) ** 2 for v in xs) / len(xs)


# ------------------------------------------------------- nearest centroid --
class NearestCentroid:
    """Tiny from-scratch classifier: one mean vector per class."""

    def fit(self, X, y):
        groups = {}
        for row, label in zip(X, y):
            groups.setdefault(label, []).append(row)
        self.centroids = {c: [mean(column(rows, j)) for j in range(len(rows[0]))]
                          for c, rows in groups.items()}
        return self

    def predict(self, x):
        best_c, best_d = None, float("inf")
        for c, centroid in self.centroids.items():
            d = sum((a - b) ** 2 for a, b in zip(x, centroid))
            if d < best_d:
                best_c, best_d = c, d
        return best_c


def cv_accuracy(X, y, cols, k=3, seed=42):
    """k-fold CV accuracy of NearestCentroid restricted to `cols`."""
    if not cols:
        # majority-class baseline
        counts = {}
        for label in y:
            counts[label] = counts.get(label, 0) + 1
        majority = max(counts, key=lambda c: counts[c])
        return sum(1 for label in y if label == majority) / len(y)
    rng = random.Random(seed)
    idx = list(range(len(X)))
    rng.shuffle(idx)
    folds = [idx[i::k] for i in range(k)]
    scores = []
    for f in range(k):
        val_idx = folds[f]
        train_idx = [i for g in range(k) if g != f for i in folds[g]]
        Xtr = [[X[i][j] for j in cols] for i in train_idx]
        ytr = [y[i] for i in train_idx]
        Xva = [[X[i][j] for j in cols] for i in val_idx]
        yva = [y[i] for i in val_idx]
        model = NearestCentroid().fit(Xtr, ytr)
        correct = sum(1 for row, t in zip(Xva, yva) if model.predict(row) == t)
        scores.append(correct / len(yva))
    return mean(scores)


# ------------------------------------------------------------- exercise 1 --
def variance_filter(X, threshold=0.01):
    """Drop columns whose population variance is <= threshold."""
    kept, dropped, variances = [], [], []
    for j in range(len(X[0])):
        v = variance(column(X, j))
        variances.append(v)
        (kept if v > threshold else dropped).append(j)
    return kept, dropped, variances


def exercise_1():
    X, y, names = make_data()
    kept, dropped, variances = variance_filter(X, threshold=0.01)
    for j, v in enumerate(variances):
        print(f"  variance({names[j]}) = {v:.6f}")
    assert dropped == [3], f"expected only constant_col dropped, got {dropped}"
    assert kept == [0, 1, 2, 4, 5], f"unexpected kept set {kept}"
    assert variances[3] <= 0.01 < min(variances[j] for j in kept)
    print(f"  kept columns: {[names[j] for j in kept]}")
    print(f"  dropped columns: {[names[j] for j in dropped]}")
    print("[OK] exercise_1 — variance_filter: near-constant column dropped, others kept")


# ------------------------------------------------------------- exercise 2 --
def pearson(x, y):
    mx, my = mean(x), mean(y)
    cov = sum((a - mx) * (b - my) for a, b in zip(x, y))
    sx = math.sqrt(sum((a - mx) ** 2 for a in x))
    sy = math.sqrt(sum((b - my) ** 2 for b in y))
    if sx == 0.0 or sy == 0.0:
        return 0.0
    return cov / (sx * sy)


def correlation_filter(X, threshold=0.9):
    """For each pair with |r| >= threshold, drop the later column."""
    d = len(X[0])
    corr = [[pearson(column(X, i), column(X, j)) for j in range(d)] for i in range(d)]
    dropped = set()
    for i in range(d):
        if i in dropped:
            continue
        for j in range(i + 1, d):
            if j not in dropped and abs(corr[i][j]) >= threshold:
                dropped.add(j)
    kept = [j for j in range(d) if j not in dropped]
    return kept, sorted(dropped), corr


def exercise_2():
    X, y, names = make_data()
    kept, dropped, corr = correlation_filter(X, threshold=0.9)
    r_dup = corr[0][2]
    print(f"  pearson(signal_a, duplicate_a) = {r_dup:.4f}")
    print(f"  pearson(signal_a, noise_a)     = {corr[0][4]:.4f}")
    assert r_dup >= 0.9, "duplicate column must be highly correlated"
    assert dropped == [2], f"expected duplicate_a dropped, got {dropped}"
    assert 0 in kept and 1 in kept, "signal columns must survive"
    for a in range(len(kept)):
        for b in range(a + 1, len(kept)):
            assert abs(corr[kept[a]][kept[b]]) < 0.9, "redundant pair survived"
    # threshold behavior: a stricter threshold keeps the duplicate
    kept_loose, dropped_loose, _ = correlation_filter(X, threshold=0.999999)
    assert 2 in kept_loose and dropped_loose == [], "loose threshold must keep all"
    print(f"  kept columns: {[names[j] for j in kept]}")
    print("[OK] exercise_2 — correlation_filter: redundant pair removed at |r| >= 0.9")


# ------------------------------------------------------------- exercise 3 --
def forward_selection(X, y, min_gain=0.01, k=3):
    """Greedy forward selection: add the feature that most improves CV score."""
    selected = []
    current = cv_accuracy(X, y, selected, k=k)
    trace = [(list(selected), current)]
    while len(selected) < len(X[0]):
        best_j, best_score = None, current
        for j in range(len(X[0])):
            if j in selected:
                continue
            score = cv_accuracy(X, y, selected + [j], k=k)
            if score > best_score + 1e-12:
                best_j, best_score = j, score
        if best_j is None or best_score - current < min_gain:
            break
        selected.append(best_j)
        current = best_score
        trace.append((list(selected), current))
    return selected, current, trace


def exercise_3():
    X, y, names = make_data()
    selected, score, trace = forward_selection(X, y)
    for cols, s in trace:
        print(f"  selected={[names[j] for j in cols]}  cv_accuracy={s:.4f}")
    # duplicate_a is a near-copy of signal_a: greedy may pick either one,
    # but it must pick signal_b and must NOT pick any noise/constant column.
    assert 1 in selected, f"signal_b missing from {selected}"
    assert len(selected) == 2, f"expected exactly 2 features, got {selected}"
    assert len(set(selected) & {0, 2}) == 1, "exactly one of signal_a/duplicate_a"
    assert not (set(selected) & {3, 4, 5}), "noise/constant columns must not be selected"
    assert score >= 0.8, f"selected subset quality too low: {score:.4f}"
    full_score = cv_accuracy(X, y, list(range(len(X[0]))))
    assert score >= full_score - 0.05, "subset should not be much worse than full set"
    print(f"  full-feature cv_accuracy = {full_score:.4f}")
    print("[OK] exercise_3 — forward_selection: greedy CV search keeps only signal features")


# ------------------------------------------------------------- exercise 4 --
def permutation_importance(X, y, n_repeats=10, seed=42):
    """Shuffle each validation column; importance = baseline acc - mean shuffled acc."""
    rng = random.Random(seed)
    idx = list(range(len(X)))
    rng.shuffle(idx)
    cut = int(len(idx) * 0.8)
    tr, va = idx[:cut], idx[cut:]
    Xtr = [X[i] for i in tr]
    ytr = [y[i] for i in tr]
    Xva = [X[i] for i in va]
    yva = [y[i] for i in va]
    model = NearestCentroid().fit(Xtr, ytr)

    def acc(rows):
        return sum(1 for row, t in zip(rows, yva) if model.predict(row) == t) / len(rows)

    baseline = acc(Xva)
    importances = []
    for j in range(len(X[0])):
        drops = []
        for rep in range(n_repeats):
            shuffled = [row[:] for row in Xva]
            colvals = column(Xva, j)
            rng.shuffle(colvals)
            for i in range(len(shuffled)):
                shuffled[i][j] = colvals[i]
            drops.append(baseline - acc(shuffled))
        importances.append(mean(drops))
    return baseline, importances


def exercise_4():
    X_full, y, names_full = make_data()
    # Correlated copies mask each other's permutation importance: drop the
    # redundant duplicate_a first (exercise 2), then measure importance.
    kept, _, _ = correlation_filter(X_full, threshold=0.9)
    X = [[row[j] for j in kept] for row in X_full]
    names = [names_full[j] for j in kept]
    baseline, importances = permutation_importance(X, y)
    print(f"  baseline validation accuracy = {baseline:.4f}")
    for j, imp in enumerate(importances):
        print(f"  importance({names[j]}) = {imp:.4f}")
    ia, ib = names.index("signal_a"), names.index("signal_b")
    na, nb = names.index("noise_a"), names.index("noise_b")
    assert baseline >= 0.75, f"baseline too low: {baseline:.4f}"
    assert importances[ia] > importances[na], "signal_a must outrank noise_a"
    assert importances[ia] > importances[nb], "signal_a must outrank noise_b"
    assert importances[ib] > importances[na], "signal_b must outrank noise_a"
    assert importances[ia] > 0.1, f"signal_a importance too small: {importances[ia]:.4f}"
    assert max(importances[na], importances[nb]) < 0.05, "noise importance must be ~0"
    print("[OK] exercise_4 — permutation_importance: signal features outrank noise features")


def main():
    exercise_1()
    exercise_2()
    exercise_3()
    exercise_4()
    print("[PASS] All 4/4 exercises passed successfully.")


if __name__ == "__main__":
    main()