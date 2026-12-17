"""Module 08 — Ensemble Methods lab (standard library only).

Run from the course root:
    python3 modules/08_ensemble_methods/lab.py

Exercises:
    1. bootstrap_sample      — seeded resampling with replacement, ~63.2% unique
    2. bagging_variance      — averaging noisy predictors reduces variance
    3. random_forest_tiny    — 5 depth-2 trees + majority vote on overlapping classes
    4. adaboost_stumps       — weighted stumps, 10 rounds, training error drops
"""

import math
import random
from collections import Counter


# ---------- shared helpers ----------

def gini(labels):
    n = len(labels)
    if n == 0:
        return 0.0
    counts = Counter(labels)
    return 1.0 - sum((c / n) ** 2 for c in counts.values())


def make_toy_data(seed=42, n_per_class=30):
    """3-feature, 2-class data: classes differ on features 0 and 1, feature 2 is noise."""
    rng = random.Random(seed)
    X, y = [], []
    for _ in range(n_per_class):
        X.append([2.0 + rng.gauss(0.0, 1.0), 1.5 + rng.gauss(0.0, 1.0),
                  rng.gauss(0.0, 2.0)])
        y.append(1)
    for _ in range(n_per_class):
        X.append([-2.0 + rng.gauss(0.0, 1.0), -1.5 + rng.gauss(0.0, 1.0),
                  rng.gauss(0.0, 2.0)])
        y.append(-1)
    return X, y


def make_hard_data(seed=7, n_per_class=40, sigma=2.0):
    rng = random.Random(seed)
    X, y = [], []
    for _ in range(n_per_class):
        X.append([rng.gauss(1.0, sigma), rng.gauss(1.0, sigma)])
        y.append(1)
    for _ in range(n_per_class):
        X.append([rng.gauss(-1.0, sigma), rng.gauss(-1.0, sigma)])
        y.append(-1)
    return X, y


def best_split(X, y, feature_indices, weights=None):
    """Find (feature, threshold) minimising weighted Gini impurity."""
    n = len(y)
    if weights is None:
        weights = [1.0 / n] * n
    best = None  # (impurity, feature, threshold)
    for f in feature_indices:
        values = sorted(set(row[f] for row in X))
        thresholds = [(a + b) / 2.0 for a, b in zip(values, values[1:])]
        for t in thresholds:
            left_w = [weights[i] for i in range(n) if X[i][f] <= t]
            right_w = [weights[i] for i in range(n) if X[i][f] > t]
            left_y = [y[i] for i in range(n) if X[i][f] <= t]
            right_y = [y[i] for i in range(n) if X[i][f] > t]
            if not left_y or not right_y:
                continue
            wl, wr = sum(left_w), sum(right_w)
            imp = (wl * gini(left_y) + wr * gini(right_y)) / (wl + wr)
            if best is None or imp < best[0]:
                best = (imp, f, t)
    return best


class Tree:
    """Small CART classifier: dict nodes, depth-limited, Gini splits."""

    def __init__(self, max_depth=2, feature_bag=None, rng=None):
        self.max_depth = max_depth
        self.feature_bag = feature_bag  # None = all features
        self.rng = rng
        self.root = None

    def fit(self, X, y, weights=None):
        n_features = len(X[0])
        self.root = self._grow(X, y, weights, depth=0, n_features=n_features)
        return self

    def _grow(self, X, y, weights, depth, n_features):
        if len(set(y)) == 1 or depth >= self.max_depth:
            return {"leaf": Counter(y).most_common(1)[0][0]}
        if self.feature_bag is not None and self.rng is not None:
            k = max(1, int(math.sqrt(n_features)))
            feats = self.rng.sample(range(n_features), k)
        else:
            feats = list(range(n_features))
        split = best_split(X, y, feats, weights)
        if split is None:
            return {"leaf": Counter(y).most_common(1)[0][0]}
        _, f, t = split
        li = [i for i in range(len(X)) if X[i][f] <= t]
        ri = [i for i in range(len(X)) if X[i][f] > t]
        if not li or not ri:
            return {"leaf": Counter(y).most_common(1)[0][0]}
        wl = [weights[i] for i in li] if weights else None
        wr = [weights[i] for i in ri] if weights else None
        return {
            "f": f, "t": t,
            "left": self._grow([X[i] for i in li], [y[i] for i in li], wl,
                               depth + 1, n_features),
            "right": self._grow([X[i] for i in ri], [y[i] for i in ri], wr,
                                depth + 1, n_features),
        }

    def predict_one(self, x):
        node = self.root
        while "leaf" not in node:
            node = node["left"] if x[node["f"]] <= node["t"] else node["right"]
        return node["leaf"]

    def predict(self, X):
        return [self.predict_one(x) for x in X]


def accuracy(y_true, y_pred):
    return sum(1 for a, b in zip(y_true, y_pred) if a == b) / len(y_true)


# ---------- exercises ----------

def exercise_1():
    rng = random.Random(42)
    data = list(range(100))
    n = len(data)
    sample = [data[rng.randrange(n)] for _ in range(n)]  # with replacement
    unique = len(set(sample))
    frac = unique / n
    print(f"exercise_1: bootstrap of n={n}")
    print(f"  sample size = {len(sample)}, unique items = {unique} ({frac:.1%})")
    print(f"  theory: 1 - (1 - 1/n)^n = {1 - (1 - 1 / n) ** n:.4f} (~63.2%)")
    assert len(sample) == n, "bootstrap sample must have the same size as the data"
    assert unique < n, "sampling with replacement must produce duplicates"
    assert 0.5 <= frac <= 0.8, "unique fraction should be near 63.2%"
    # Determinism: same seed reproduces the same sample.
    rng2 = random.Random(42)
    sample2 = [data[rng2.randrange(n)] for _ in range(n)]
    assert sample == sample2, "seeded bootstrap must be reproducible"
    print("[OK] exercise_1 — bootstrap_sample: size n, duplicates present, unique fraction near 63.2%")


def exercise_2():
    rng = random.Random(42)
    truth = 5.0
    sigma = 1.0
    n_predictors = 10
    n_trials = 400
    singles, bagged = [], []
    for _ in range(n_trials):
        preds = [truth + rng.gauss(0.0, sigma) for _ in range(n_predictors)]
        singles.append(preds[0])
        bagged.append(sum(preds) / n_predictors)

    def variance(vals):
        m = sum(vals) / len(vals)
        return sum((v - m) ** 2 for v in vals) / len(vals)

    var_single = variance(singles)
    var_bag = variance(bagged)
    print(f"exercise_2: {n_trials} trials, averaging {n_predictors} noisy predictors (sigma={sigma})")
    print(f"  variance of single predictor = {var_single:.4f}")
    print(f"  variance of bagged average   = {var_bag:.4f}")
    print(f"  theory: sigma^2 / N = {sigma ** 2 / n_predictors:.4f}")
    assert var_bag < var_single / 2, "bagging must cut variance by more than half"
    assert abs(var_bag - sigma ** 2 / n_predictors) < 0.05, "bagged variance should be near sigma^2/N"
    print(f"  variance reduction factor = {var_single / var_bag:.1f}x")
    print("[OK] exercise_2 — bagging_variance: averaging 10 predictors reduced variance ~10x")


def exercise_3():
    X, y = make_hard_data(seed=42, n_per_class=40, sigma=1.8)
    n = len(X)
    single = Tree(max_depth=2).fit(X, y)
    acc_single = accuracy(y, single.predict(X))

    rng = random.Random(42)
    forest = []
    for _ in range(5):
        idx = [rng.randrange(n) for _ in range(n)]  # bootstrap
        Xb = [X[i] for i in idx]
        yb = [y[i] for i in idx]
        forest.append(Tree(max_depth=2, feature_bag=True, rng=rng).fit(Xb, yb))

    votes = []
    for x in X:
        counts = Counter(t.predict_one(x) for t in forest)
        votes.append(counts.most_common(1)[0][0])
    acc_forest = accuracy(y, votes)
    member_accs = [accuracy(y, t.predict(X)) for t in forest]
    print(f"exercise_3: 5 depth-2 trees, bootstrap + sqrt-feature subsampling")
    print(f"  single tree accuracy (full data) = {acc_single:.4f}")
    print(f"  member accuracies = {[f'{a:.3f}' for a in member_accs]}")
    print(f"  forest majority-vote accuracy    = {acc_forest:.4f}")
    assert acc_forest >= acc_single, "forest must be at least as accurate as the single tree"
    print("[OK] exercise_3 — random_forest_tiny: majority vote >= single tree accuracy")


class Stump:
    """Depth-1 weighted decision stump (SOURCE Build It Step 1, pure Python)."""

    def __init__(self):
        self.feature_idx = None
        self.threshold = None
        self.polarity = 1

    def fit(self, X, y, weights):
        n = len(X)
        best_error = float("inf")
        for f in range(len(X[0])):
            for thresh in sorted(set(row[f] for row in X)):
                for polarity in (1, -1):
                    error = 0.0
                    for i in range(n):
                        pred = -1 if polarity * X[i][f] < polarity * thresh else 1
                        if pred != y[i]:
                            error += weights[i]
                    if error < best_error:
                        best_error = error
                        self.feature_idx = f
                        self.threshold = thresh
                        self.polarity = polarity
        return self

    def predict_one(self, x):
        return -1 if self.polarity * x[self.feature_idx] < self.polarity * self.threshold else 1


def exercise_4():
    X, y = make_hard_data()
    n = len(X)
    weights = [1.0 / n] * n
    stumps, alphas = [], []
    errors = []
    bounds = []
    exp_bound = 1.0
    print("exercise_4: AdaBoost, 10 weighted stump rounds")
    for t in range(10):
        stump = Stump().fit(X, y, weights)
        pred = [stump.predict_one(x) for x in X]
        err = sum(weights[i] for i in range(n) if pred[i] != y[i])
        err = min(max(err, 1e-10), 1 - 1e-10)
        alpha = 0.5 * math.log((1 - err) / err)
        weights = [weights[i] * math.exp(-alpha * y[i] * pred[i]) for i in range(n)]
        total = sum(weights)
        weights = [w / total for w in weights]
        stumps.append(stump)
        alphas.append(alpha)
        # Normalisation factor Z_t = 2*sqrt(err*(1-err)); the exponential-loss
        # upper bound is the product of all Z_t and strictly decreases while err < 0.5.
        z = 2.0 * math.sqrt(err * (1 - err))
        exp_bound *= z
        bounds.append(exp_bound)
        ensemble = [1 if sum(a * s.predict_one(x) for a, s in zip(alphas, stumps)) >= 0 else -1
                    for x in X]
        train_err = 1.0 - accuracy(y, ensemble)
        errors.append(train_err)
        print(f"  round {t + 1:2d}: stump weighted err = {err:.4f}, alpha = {alpha:.4f}, "
              f"exp-loss bound = {exp_bound:.6f}, train error = {train_err:.4f}")
    for t in range(1, len(bounds)):
        assert bounds[t] < bounds[t - 1], "exponential loss bound must strictly decrease each round"
    assert errors[-1] < errors[0], "10 rounds must reduce the training error"
    print("[OK] exercise_4 — adaboost_stumps: exponential loss bound dropped every round, final error below round 1")


def main():
    exercise_1()
    exercise_2()
    exercise_3()
    exercise_4()
    print("[PASS] All 4/4 exercises passed successfully.")


if __name__ == "__main__":
    main()
