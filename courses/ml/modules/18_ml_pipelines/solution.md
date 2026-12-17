# Module 18 — Solutions

အောက်ပါ အဖြေများသည် `lab.py` ၏ logic ကို ထင်ဟပ်သည်။ Output အားလုံးသည် `python3 modules/18_ml_pipelines/lab.py` ကို course root မှ ကိုယ်တိုင် run ခဲ့သည့် တကယ်ရလဒ်များ ဖြစ်သည်။ `StandardScaler`, `RidgeModel`, `Pipeline`, `make_dataset`, `rmse` တို့သည် `lab.py` တွင် အဓိပ္ပာယ်ဖွင့်ထားပြီး exercise function များက ယင်းတို့ကို သုံးသည်။

## Exercise 1 — pipeline_fit_transform

```python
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


def exercise_1():
    X, y = make_dataset()
    X_train, y_train = X[:120], y[:120]
    X_test, y_test = X[120:], y[120:]
    pipe = Pipeline([("scaler", StandardScaler()), ("model", RidgeModel())])
    pipe.fit(X_train, y_train)
    scaler = pipe.steps[0][1]
    train_means = [sum(col) / len(col) for col in zip(*X_train)]
    for got, want in zip(scaler.means, train_means):
        assert abs(got - want) < 1e-12, "scaler must be fitted on train rows only"
    full_means = [sum(col) / len(col) for col in zip(*X)]
    assert abs(scaler.means[1] - full_means[1]) > 1.0, "fitted mean must differ from full-data mean"
    before = scaler.means[:]
    pipe.predict(X_test)
    assert scaler.means == before, "predict must not refit the scaler"
    score = rmse(y_test, pipe.predict(X_test))
    assert score < 2.0, f"pipeline test RMSE too high: {score}"
    print(f"scaler train means = [{scaler.means[0]:.4f}, {scaler.means[1]:.4f}] (full-data mean 2 = {full_means[1]:.4f})")
    print(f"pipeline test RMSE = {score:.4f}")
```

**ဘာကြောင့် ဤနည်းလမ်း မှန်သနည်း** — Pipeline ၏ fit သည် transformer တိုင်းကို `fit_transform` ဖြင့် ဖြတ်သန်းပြီးမှ model ကို fit လုပ်သည်။ Predict သည် `transform` သာ ခေါ်သဖြင့် fitted statistics မပြောင်းလဲ။ Scaler ၏ mean သည် train mean နှင့် တူပြီး full-data mean နှင့် ကွဲကြောင်း စစ်ခြင်းက fit-on-train contract ကို တိုက်ရိုက် သက်သေပြသည်။ Scale ကွာခြားကြီးသော feature နှစ်ခု (0–10 နှင့် 1000–5000) ကို scaling ဖြင့် ညှိပေးသဖြင့် gradient descent သည် တည်ငြိမ်စွာ converge ဖြစ်သည်။

တကယ် run ရလဒ် —

```text
scaler train means = [4.9039, 2938.4440] (full-data mean 2 = 2965.9516)
pipeline test RMSE = 0.8171
[OK] exercise_1 — pipeline_fit_transform: fit on train only, transform both, no refit at predict
```

## Exercise 2 — column_transformer_sim

```python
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
    for r in M:
        assert sum(r[2:5]) == 1.0 and sum(r[5:7]) == 1.0, "each one-hot group must sum to 1"
    for j in range(2):
        assert abs(sum(r[j] for r in M) / len(M)) < 1e-9, "scaled columns must have mean 0"
    new = ct.transform([[50.0, 90000.0, "taunggyi", "basic"]])[0]
    assert sum(new[2:5]) == 0.0, "unknown city must map to a zero vector"
    assert sum(new[5:7]) == 1.0
    print(f"combined feature matrix: {len(M)} rows x {width} cols")
    print(f"unknown city 'taunggyi' -> one-hot block {new[2:5]} (no crash)")
```

**ဘာကြောင့် ဤနည်းလမ်း မှန်သနည်း** — Numeric feature များသည် scaling လိုအပ်ပြီး categorical feature များသည် one-hot encoding လိုအပ်သဖြင့် branch ခွဲခြင်းသည် သဘာဝကျသည်။ Category list ကို train row မှသာ မှတ်သဖြင့် fit-on-train contract ကို လိုက်နာသည်။ Unknown category အတွက် zero vector ထုတ်ခြင်းသည် sklearn ၏ `handle_unknown="ignore"` အတိုင်း ဖြစ်ပြီး production တွင် category အသစ်ကြောင့် crash မဖြစ်စေ။

တကယ် run ရလဒ် —

```text
combined feature matrix: 4 rows x 7 cols
unknown city 'taunggyi' -> one-hot block [0.0, 0.0, 0.0] (no crash)
[OK] exercise_2 — column_transformer_sim: numeric + one-hot branches combined, unknown handled
```

## Exercise 3 — leakage_free_preprocessing

```python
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
            src = list(range(n)) if leaky else train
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
```

**ဘာကြောင့် ဤနည်းလမ်း မှန်သနည်း** — Target encoding တွင် feature value သည် y ၏ ပျမ်းမျှ ဖြစ်သည်။ Data အားလုံးပေါ် fit လုပ်လျှင် test row တစ်ခုစီ၏ y ကိုယ်တိုင် ၎င်း၏ feature ထဲ ပါဝင်နေသဖြင့် model က အဖြေကို တစ်ဝက် ကြိုမြင်ထားသည်။ Clean path တွင် mapping ကို train row မှသာ တွက်သဖြင့် test row ၏ y သည် feature ထဲ မပါ။ ထို့ကြောင့် leaky score သည် အမြဲ ပိုကောင်းဟန် ထင်ရပြီး clean score သာ production ၏ အမှန်တကယ် error ကို ကိုယ်စားပြုသည်။ Scaler leakage သည် i.i.d. data တွင် သေးငယ်တတ်သော်လည်း target encoding leakage သည် ဤကဲ့သို့ ကြီးမားသည်။

တကယ် run ရလဒ် —

```text
leaky CV RMSE (encoding fit on all data) = 2.584313
clean CV RMSE (encoding fit per fold)    = 3.302101
difference = 0.717788 — leakage flatters the estimate
[OK] exercise_3 — leakage_free_preprocessing: per-fold fit beats leaky global fit in honesty
```

## Exercise 4 — pipeline_reproducibility

```python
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
    assert json.dumps(preds_a) == json.dumps(preds_b), "same seed must give byte-identical predictions"
    assert hash_a == hash_b, "run fingerprints must match"
    preds_c, hash_c = run_seeded_pipeline(seed=7)
    assert hash_c != hash_a, "different seed must change the run fingerprint"
    print(f"run A sha256 = {hash_a[:16]}...")
    print(f"run B sha256 = {hash_b[:16]}... (identical: {hash_a == hash_b})")
    print(f"run C (seed 7) sha256 = {hash_c[:16]}... (differs: {hash_c != hash_a})")
```

**ဘာကြောင့် ဤနည်းလမ်း မှန်သနည်း** — Randomness အားလုံးကို seeded `random.Random` instance များမှသာ လာစေခြင်းဖြင့် run တိုင်း၏ split, data, gradient descent လမ်းကြောင်း အတိအကျ တူညီသည်။ Fingerprint တွင် prediction သာမက weights, bias, scaler means ပါ ထည့်ထားသဖြင့် model ၏ အတွင်းပိုင်း အခြေအနေပါ reproduce ဖြစ်ကြောင်း စစ်နိုင်သည်။ `json.dumps(sort_keys=True)` က key order ကို တည်ငြိမ်စေသဖြင့် hash သည် byte-wise နှိုင်းယှဉ်မှု ဖြစ်လာသည်။ ဤသည်မှာ MLflow/DVC တို့၏ run fingerprint အယူအဆကို သုညမှ ပြသခြင်း ဖြစ်သည်။

တကယ် run ရလဒ် —

```text
run A sha256 = bf73fc14fe5772d6...
run B sha256 = bf73fc14fe5772d6... (identical: True)
run C (seed 7) sha256 = 408264463f557533... (differs: True)
[OK] exercise_4 — pipeline_reproducibility: seeded runs are byte-wise identical
```

Lab တစ်ခုလုံး၏ နောက်ဆုံးလိုင်း —

```text
[PASS] All 4/4 exercises passed successfully.
```
