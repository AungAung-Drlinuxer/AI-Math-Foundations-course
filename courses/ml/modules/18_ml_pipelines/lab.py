#!/usr/bin/env python3
"""Lab 18 — ML Pipelines.

From-scratch Pipeline (fit/transform contract), ColumnTransformer simulation,
leakage-free cross-validation and byte-wise reproducible runs.
Standard library only, deterministic (random.Random(42)).
"""
import hashlib
import json
import random


class StandardScaler:
    """Fit mean/std on training rows only; transform any rows with them."""

    def fit(self, X):
        cols = list(zip(*X))
        self.means = [sum(c) / len(c) for c in cols]
        self.stds = []
        for c, mu in zip(cols, self.means):
            var = sum((v - mu) ** 2 for v in c) / len(c)
            sd = var ** 0.5
            self.stds.append(sd if sd > 0 else 1.0)
        return self

    def transform(self, X):
        return [[(v - mu) / sd for v, mu, sd in zip(row, self.means, self.stds)] for row in X]

    def fit_transform(self, X):
        return self.fit(X).transform(X)


class RidgeModel:
    """Linear regression with L2 penalty, solved by gradient descent."""

    def __init__(self, alpha=0.1, lr=0.05, steps=400):
        self.alpha, self.lr, self.steps = alpha, lr, steps

    def fit(self, X, y):
        n, d = len(X), len(X[0])
        self.w = [0.0] * d
        self.b = 0.0
        for _ in range(self.steps):
            preds = [self.b + sum(wj * xj for wj, xj in zip(self.w, row)) for row in X]
            errs = [p - t for p, t in zip(preds, y)]
            grad_w = [2.0 / n * sum(e * row[j] for e, row in zip(errs, X)) + 2.0 * self.alpha * self.w[j]
                      for j in range(d)]
            grad_b = 2.0 / n * sum(errs)
            self.w = [wj - self.lr * g for wj, g in zip(self.w, grad_w)]
            self.b -= self.lr * grad_b
        return self

    def predict(self, X):
        return [self.b + sum(wj * xj for wj, xj in zip(self.w, row)) for row in X]


class Pipeline:
    """Ordered transformers followed by a final model — the sklearn contract."""

    def __init__(self, steps: list):
        self.steps = steps  # list of (name, object); last must have fit(X, y)/predict

    def fit(self, X, y):
        cur = [row[:] for row in X]
        for _, step in self.steps[:-1]:
            cur = step.fit_transform(cur)
        self.steps[-1][1].fit(cur, y)
        return self

    def predict(self, X):
        cur = [row[:] for row in X]
        for _, step in self.steps[:-1]:
            cur = step.transform(cur)  # transform only — never refit
        return self.steps[-1][1].predict(cur)


def rmse(y_true, y_pred):
    return (sum((a - b) ** 2 for a, b in zip(y_true, y_pred)) / len(y_true)) ** 0.5


def make_dataset(seed=42, n=160):
    """Two numeric features, huge scale gap; target depends on both."""
    rng = random.Random(seed)
    X, y = [], []
    for _ in range(n):
        a = rng.uniform(0.0, 10.0)
        b = rng.uniform(1000.0, 5000.0)
        X.append([a, b])
        y.append(3.0 * a + 0.002 * b + rng.gauss(0.0, 0.5))
    return X, y


def exercise_1():
    X, y = make_dataset()
    X_train, y_train = X[:120], y[:120]
    X_test, y_test = X[120:], y[120:]
    pipe = Pipeline([("scaler", StandardScaler()), ("model", RidgeModel())])
    pipe.fit(X_train, y_train)
    scaler = pipe.steps[0][1]
    # Scaler statistics must come from the TRAIN rows only.
    train_means = [sum(col) / len(col) for col in zip(*X_train)]
    for got, want in zip(scaler.means, train_means):
        assert abs(got - want) < 1e-12, "scaler must be fitted on train rows only"
    full_means = [sum(col) / len(col) for col in zip(*X)]
    assert abs(scaler.means[1] - full_means[1]) > 1.0, "fitted mean must differ from full-data mean"
    # transform() must not change fitted statistics.
    before = scaler.means[:]
    pipe.predict(X_test)
    assert scaler.means == before, "predict must not refit the scaler"
    score = rmse(y_test, pipe.predict(X_test))
    assert score < 2.0, f"pipeline test RMSE too high: {score}"
    print(f"scaler train means = [{scaler.means[0]:.4f}, {scaler.means[1]:.4f}] (full-data mean 2 = {full_means[1]:.4f})")
    print(f"pipeline test RMSE = {score:.4f}")
    print("[OK] exercise_1 — pipeline_fit_transform: fit on train only, transform both, no refit at predict")


class ColumnTransformerSim:
    """Numeric branch: scale. Categorical branch: one-hot with unknown->zero."""

    def __init__(self, numeric_idx, categorical_idx):
        self.numeric_idx, self.categorical_idx = numeric_idx, categorical_idx

    def fit(self, rows):
        num_rows = [[r[i] for i in self.numeric_idx] for r in rows]
        self.scaler = StandardScaler().fit(num_rows)
        self.categories = []
        for i in self.categorical_idx:
            seen = sorted({r[i] for r in rows})
            self.categories.append(seen)
        return self

    def transform(self, rows):
        num_rows = [[r[i] for i in self.numeric_idx] for r in rows]
        scaled = self.scaler.transform(num_rows)
        out = []
        for row, srow in zip(rows, scaled):
            onehot = []
            for i, cats in zip(self.categorical_idx, self.categories):
                onehot += [1.0 if row[i] == c else 0.0 for c in cats]
            out.append(srow + onehot)
        return out

    def fit_transform(self, rows):
        return self.fit(rows).transform(rows)


def exercise_2():
    rows_train = [
        [25.0, 40000.0, "yangon", "basic"],
        [35.0, 60000.0, "mandalay", "pro"],
        [45.0, 80000.0, "yangon", "pro"],
        [30.0, 50000.0, "bago", "basic"],
    ]
    ct = ColumnTransformerSim(numeric_idx=[0, 1], categorical_idx=[2, 3])
    M = ct.fit_transform(rows_train)
    width = 2 + 3 + 2  # 2 scaled numerics + 3 cities + 2 plans
    assert all(len(r) == width for r in M), "combined matrix must have 7 columns"
    assert len(M) == len(rows_train)
    # One-hot blocks: exactly one 1 per categorical column group.
    for r in M:
        assert sum(r[2:5]) == 1.0 and sum(r[5:7]) == 1.0, "each one-hot group must sum to 1"
    # Numeric block must be standardized (mean ~ 0).
    for j in range(2):
        assert abs(sum(r[j] for r in M) / len(M)) < 1e-9, "scaled columns must have mean 0"
    # Unknown category at inference -> all-zero vector, not a crash.
    new = ct.transform([[50.0, 90000.0, "taunggyi", "basic"]])[0]
    assert sum(new[2:5]) == 0.0, "unknown city must map to a zero vector"
    assert sum(new[5:7]) == 1.0
    print(f"combined feature matrix: {len(M)} rows x {width} cols")
    print(f"unknown city 'taunggyi' -> one-hot block {new[2:5]} (no crash)")
    print("[OK] exercise_2 — column_transformer_sim: numeric + one-hot branches combined, unknown handled")


def exercise_3():
    # Target (mean) encoding of a categorical group feature.
    # 20 groups x 5 rows; y = group effect + noise.
    rng = random.Random(42)
    groups, rows_per_group = 20, 5
    effects = [rng.uniform(-10.0, 10.0) for _ in range(groups)]
    X, y = [], []
    for g in range(groups):
        for _ in range(rows_per_group):
            X.append([g])
            y.append(effects[g] + rng.gauss(0.0, 3.0))
    n = len(X)

    def encode(rows_idx, mapping, fallback):
        return [[mapping.get(X[i][0], fallback)] for i in rows_idx]

    def cv_score(leaky):
        rng2 = random.Random(7)
        idx = list(range(n))
        rng2.shuffle(idx)
        folds = [idx[i::5] for i in range(5)]
        scores = []
        for f in range(5):
            test = folds[f]
            train = [j for k in range(5) if k != f for j in folds[k]]
            if leaky:
                # WRONG: encoding fitted on ALL rows — every test row's own y
                # (and its group's future rows) is inside its feature value.
                src = list(range(n))
            else:
                src = train
            sums, counts = {}, {}
            for i in src:
                g = X[i][0]
                sums[g] = sums.get(g, 0.0) + y[i]
                counts[g] = counts.get(g, 0) + 1
            mapping = {g: sums[g] / counts[g] for g in sums}
            fallback = sum(y[i] for i in src) / len(src)
            model = RidgeModel(alpha=0.001, lr=0.01, steps=400)
            model.fit(encode(train, mapping, fallback), [y[i] for i in train])
            preds = model.predict(encode(test, mapping, fallback))
            scores.append(rmse([y[i] for i in test], preds))
        return sum(scores) / 5

    leaky = cv_score(leaky=True)
    clean = cv_score(leaky=False)
    assert leaky < clean, "leaky encoding must underestimate the error"
    assert clean - leaky > 0.3, "the optimism gap must be material"
    print(f"leaky CV RMSE (encoding fit on all data) = {leaky:.6f}")
    print(f"clean CV RMSE (encoding fit per fold)    = {clean:.6f}")
    print(f"difference = {clean - leaky:.6f} — leakage flatters the estimate")
    print("[OK] exercise_3 — leakage_free_preprocessing: per-fold fit beats leaky global fit in honesty")


def run_seeded_pipeline(seed):
    """One full training run; returns predictions + a run fingerprint."""
    X, y = make_dataset(seed=42)
    rng = random.Random(seed)
    idx = list(range(len(X)))
    rng.shuffle(idx)
    train, test = idx[:120], idx[120:]
    pipe = Pipeline([("scaler", StandardScaler()), ("model", RidgeModel())])
    pipe.fit([X[i] for i in train], [y[i] for i in train])
    preds = pipe.predict([X[i] for i in test])
    fingerprint = {
        "seed": seed,
        "weights": pipe.steps[-1][1].w,
        "bias": pipe.steps[-1][1].b,
        "scaler_means": pipe.steps[0][1].means,
        "predictions": preds,
    }
    blob = json.dumps(fingerprint, sort_keys=True).encode("utf-8")
    return preds, hashlib.sha256(blob).hexdigest()


def exercise_4():
    preds_a, hash_a = run_seeded_pipeline(seed=42)
    preds_b, hash_b = run_seeded_pipeline(seed=42)
    # Byte-wise identical predictions and fingerprints.
    assert json.dumps(preds_a) == json.dumps(preds_b), "same seed must give byte-identical predictions"
    assert hash_a == hash_b, "run fingerprints must match"
    # A different seed changes the split, hence the fingerprint.
    preds_c, hash_c = run_seeded_pipeline(seed=7)
    assert hash_c != hash_a, "different seed must change the run fingerprint"
    print(f"run A sha256 = {hash_a[:16]}...")
    print(f"run B sha256 = {hash_b[:16]}... (identical: {hash_a == hash_b})")
    print(f"run C (seed 7) sha256 = {hash_c[:16]}... (differs: {hash_c != hash_a})")
    print("[OK] exercise_4 — pipeline_reproducibility: seeded runs are byte-wise identical")


def main():
    exercise_1()
    exercise_2()
    exercise_3()
    exercise_4()
    print("[PASS] All 4/4 exercises passed successfully.")


if __name__ == "__main__":
    main()
