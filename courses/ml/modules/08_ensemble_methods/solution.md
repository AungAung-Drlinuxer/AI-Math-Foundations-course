# Module 08 — Solutions

အောက်ပါ အဖြေများသည် `lab.py` တွင် တကယ် run ထားသော code ဖြစ်ပြီး output တိုင်းသည် တကယ် run ရလဒ် ဖြစ်သည်။ Shared helper များ (`gini`, `Tree`, `best_split`, `accuracy`) သည် lab.py တွင် အပြည့်အစုံ ပါဝင်သည်။

## Exercise 1 — bootstrap_sample

Bootstrap sample ဆိုသည်မှာ မူရင်း data မှ အရွယ်အစားတူညီစွာ with replacement ဆွဲထုတ်ခြင်း ဖြစ်သည်။ `rng.randrange(n)` ကို n ကြိမ် ခေါ်ခြင်းက ထိုသဘောကို တိုက်ရိုက် ဖော်ဆောင်သည် — index တစ်ခု ထပ်ခါထပ်ခါ ရွေးမိနိုင်သဖြင့် duplicate ရှိလာပြီး unique အရေအတွက်သည် n အောက် ငယ်သည်။ Unique fraction ၏ သီအိုရီတန်ဖိုး `1 − (1 − 1/n)^n ≈ 0.632` ကိုလည်း print လုပ်၍ နှိုင်းယှဉ်သည်။ Seed တူညီလျှင် sample တူညီကြောင်း စစ်ခြင်းက lab ၏ determinism ကို သက်သေပြသည်။

```python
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
```

တကယ် run ရလဒ် —

```text
exercise_1: bootstrap of n=100
  sample size = 100, unique items = 61 (61.0%)
  theory: 1 - (1 - 1/n)^n = 0.6340 (~63.2%)
[OK] exercise_1 — bootstrap_sample: size n, duplicates present, unique fraction near 63.2%
```

## Exercise 2 — bagging_variance

Independent predictor `N` ခု၏ average variance သည် `σ²/N` ဖြစ်သည်။ အဘယ်ကြောင့်ဆိုသော် independent noise များ၏ variance သည် ပေါင်းလဒ်ဖြစ်ပြီး `N²` ဖြင့် စားသောကြောင့် `Nσ²/N² = σ²/N` ရသည်။ Trial ၄၀၀ ကြိမ်ဖြင့် variance ကို တိုင်းတာသောအခါ bagged average ၏ variance သည် single predictor ထက် ၉ ဆခန့် ငယ်ကြောင်း တွေ့ရသည်။ ဤသည်မှာ bagging ၏ variance reduction သဘောတရားကို တိုက်ရိုက် သက်သေပြခြင်း ဖြစ်သည်။

```python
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
```

တကယ် run ရလဒ် —

```text
exercise_2: 400 trials, averaging 10 noisy predictors (sigma=1.0)
  variance of single predictor = 0.9135
  variance of bagged average   = 0.0998
  theory: sigma^2 / N = 0.1000
  variance reduction factor = 9.2x
[OK] exercise_2 — bagging_variance: averaging 10 predictors reduced variance ~10x
```

## Exercise 3 — random_forest_tiny

Random forest ၏ diversity အရင်းအမြစ် နှစ်ခုကို ပေါင်းစပ်ထားသည် — bootstrap sample (row randomness) နှင့် split တိုင်းတွင် `sqrt(n_features)` feature သာ ရွေးခြင်း (column randomness)။ Overlapping class data (σ = 1.8) တွင် single tree ၏ accuracy သည် 0.7875 ဖြစ်ပြီး member တစ်ခုချင်းစီသည် ၎င်းထက် နိမ့်သည့်တိုင် majority vote သည် 0.8125 ရရှိသည် — အမှားမတူညီသောကြောင့် ချေဖျက်ခံရခြင်း ဖြစ်သည်။

```python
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
```

`Tree` class သည် Gini impurity ဖြင့် best split ရှာသော depth-limited CART ဖြစ်ပြီး `feature_bag=True` ပေးလျှင် split တိုင်းတွင် `rng.sample(range(n_features), max(1, int(math.sqrt(n_features))))` ဖြင့် feature subset ရွေးသည်။ တကယ် run ရလဒ် —

```text
exercise_3: 5 depth-2 trees, bootstrap + sqrt-feature subsampling
  single tree accuracy (full data) = 0.7875
  member accuracies = ['0.750', '0.787', '0.713', '0.762', '0.787']
  forest majority-vote accuracy    = 0.8125
[OK] exercise_3 — random_forest_tiny: majority vote >= single tree accuracy
```

## Exercise 4 — adaboost_stumps

Weighted stump သည် feature တိုင်း၊ threshold တိုင်း၊ polarity ±1 တိုင်းအတွက် weighted error တွက်ပြီး အနည်းဆုံး error ရသည့် split ကို ရွေးသည်။ Round တိုင်းတွင် `alpha = 0.5·ln((1−err)/err)` တွက်ပြီး sample weight ကို `exp(−alpha·y·pred)` ဖြင့် မြှောက်ကာ normalize လုပ်သည် — မှားသော sample (`y·pred = −1`) ၏ weight တိုးလာသည်။ သီအိုရီအရ exponential loss ၏ upper bound သည် `Π Z_t` (`Z_t = 2√(err(1−err))`) ဖြစ်ပြီး `err < 0.5` ဖြစ်နေသမျှ တင်းကျပ်စွာ ကျဆင်းသည်။ Training error သည် round တိုင်း တင်းကျပ်စွာ မကျနိုင်ပါ (ဥပမာ round 4 တွင် ပြန်တက်သည်) — ထို့ကြောင့် bound ကို assert လုပ်ပြီး နောက်ဆုံး error သည် round 1 ထက် ငယ်ကြောင်းသာ ထပ်စစ်သည်။

```python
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
```

တကယ် run ရလဒ် —

```text
exercise_4: AdaBoost, 10 weighted stump rounds
  round  1: stump weighted err = 0.2625, alpha = 0.5165, exp-loss bound = 0.879986, train error = 0.2625
  round  2: stump weighted err = 0.3071, alpha = 0.4069, exp-loss bound = 0.811861, train error = 0.2625
  round  3: stump weighted err = 0.3624, alpha = 0.2824, exp-loss bound = 0.780531, train error = 0.2375
  round  4: stump weighted err = 0.3608, alpha = 0.2859, exp-loss bound = 0.749673, train error = 0.2625
  round  5: stump weighted err = 0.3907, alpha = 0.2221, exp-loss bound = 0.731548, train error = 0.2250
  round  6: stump weighted err = 0.4181, alpha = 0.1653, exp-loss bound = 0.721667, train error = 0.2625
  round  7: stump weighted err = 0.4118, alpha = 0.1783, exp-loss bound = 0.710344, train error = 0.1875
  round  8: stump weighted err = 0.4107, alpha = 0.1806, exp-loss bound = 0.698911, train error = 0.2375
  round  9: stump weighted err = 0.3752, alpha = 0.2550, exp-loss bound = 0.676785, train error = 0.1875
  round 10: stump weighted err = 0.4001, alpha = 0.2025, exp-loss bound = 0.663143, train error = 0.2125
[OK] exercise_4 — adaboost_stumps: exponential loss bound dropped every round, final error below round 1
[PASS] All 4/4 exercises passed successfully.
```
