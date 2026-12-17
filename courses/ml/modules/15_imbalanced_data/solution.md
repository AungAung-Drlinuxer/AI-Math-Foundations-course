# Module 15 — Solutions (Handling Imbalanced Data)

အောက်ပါ code များသည် [`lab.py`](lab.py) ၏ အလုပ်လုပ်သော အဖြေများ ဖြစ်သည်။ Output များသည် `python3 modules/15_imbalanced_data/lab.py` ကို ကိုယ်တိုင် run ၍ ရရှိသော တကယ့်ရလဒ်များ ဖြစ်သည်။

## Exercise 1 — class_weights_loss

**အဘယ်ကြောင့် ဤနည်း အလုပ်လုပ်သနည်း** — Balanced weight `n / (2 * n_class)` သည် class တစ်ခုချင်း၏ စုစုပေါင်း weight ကို ညီမျှစေသည်။ Minority ၅ ခု × 4.5 = 22.5၊ majority ၄၀ × 0.5625 = 22.5 ဖြစ်၍ p = 0.5 တွင် class တစ်ခုချင်းက loss ၏ တစ်ဝက်စီ ထမ်းသည်။ Gradient တွင် weight ထည့်လိုက်လျှင် minority အမှား၏ တွန်းအား ကြီးလာပြီး decision boundary သည် minority ဘက်သို့ ရွှေ့ကာ recall တိုးလာသည်။

```python
import math
import random

rng = random.Random(42)
X = [rng.gauss(0.0, 0.8) for _ in range(40)] + [rng.gauss(1.0, 0.4) for _ in range(5)]
y = [0] * 40 + [1] * 5
n = len(y)
n_pos = sum(y)
n_neg = n - n_pos
w_pos = n / (2 * n_pos)
w_neg = n / (2 * n_neg)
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

loss_flat_w = weighted_loss(0.0, 0.0, True)
minority_share = (n_pos * w_pos * math.log(2)) / loss_flat_w
assert abs(minority_share - 0.5) < 1e-9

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
assert rec_w >= rec_u
assert weighted_loss(w_w, b_w, True) < weighted_loss(w_u, b_u, True)
```

တကယ် run ရလဒ် —

```text
counts: negative=40, positive=5; weights: neg=0.5625, pos=4.5000
minority loss share: raw=0.111 -> weighted=0.500
recall at 0.5: unweighted=0.40, weighted=1.00
[OK] exercise_1 — class_weights_loss: minority loss share 0.5, recall preserved/improved
```

## Exercise 2 — smote_from_scratch

**အဘယ်ကြောင့် ဤနည်း အလုပ်လုပ်သနည်း** — `new = x + t * (neighbor - x)` သည် x နှင့် neighbor ကြား line segment ၏ parametric ပုံစံ ဖြစ်သည်။ t ∈ [0, 1] ဖြစ်၍ point အသစ်သည် အမြဲ segment ပေါ်တွင် ရှိသည်။ Collinearity ကို distance ပေါင်းလဒ်ဖြင့် စစ်နိုင်သည် — `dist(x, new) + dist(new, nb) = dist(x, nb)` ဖြစ်လျှင် new သည် segment ပေါ်တွင် ရှိသည်။ Duplicate မဟုတ်သောကြောင့် random oversampling ထက် overfitting နည်းသည်။

```python
import math
import random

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
    j = nbrs[rng.randrange(k)]
    t = rng.random()
    x, nb = minority[i], minority[j]
    new = (x[0] + t * (nb[0] - x[0]), x[1] + t * (nb[1] - x[1]))
    assert abs(dist(x, new) + dist(new, nb) - dist(x, nb)) < 1e-9
    assert new not in minority
    synthetic.append(new)
```

တကယ် run ရလဒ် —

```text
minority points: 5, synthetic points: 5, k=3
  synthetic[0] = (1.1113, 1.9443)
  synthetic[1] = (1.6375, 2.2250)
  synthetic[2] = (2.0698, 1.5698)
  synthetic[3] = (2.1617, 1.6617)
  synthetic[4] = (1.2696, 1.7739)
[OK] exercise_2 — smote_from_scratch: all synthetic points lie on minority segments
```

## Exercise 3 — threshold_moving_cost

**အဘယ်ကြောင့် ဤနည်း အလုပ်လုပ်သနည်း** — C_FN = 100 ဖြစ်၍ positive တစ်ခု လွတ်သွားတိုင်း ကုန်ကျစရိတ် ၁၀၀ တိုးသည်၊ false alarm တစ်ခုလျှင် ၁သာ တိုးသည်။ Threshold 0.5 တွင် probability 0.35 ရှိသော positive လွတ်သွား၍ cost 100 ဖြစ်သည်။ Threshold 0.35 သို့ နိမ့်ချလျှင် positive ၃ ခုလုံး ဖမ်းမိပြီး 0.40 negative တစ်ခုသာ false alarm ဖြစ်၍ cost 1 ဖြစ်သည်။ 0.30 သို့ ဆက်နိမ့်လျှင် false alarm နောက်ထပ် ၁ ခု တိုး၍ cost 2 ဖြစ်သည် — ထို့ကြောင့် 0.35 သည် အနည်းဆုံး ဖြစ်သည်။

```python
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

assert abs(best_t - 0.35) < 1e-9
assert best_cost == 1
assert total_cost(0.5) == 100
```

တကယ် run ရလဒ် —

```text
cost matrix: C_FN=100, C_FP=1
default threshold 0.50 -> cost 100
best threshold 0.35 -> cost 1
[OK] exercise_3 — threshold_moving_cost: sweep matches hand optimum (t=0.35, cost=1)
```

## Exercise 4 — stratified_sampling

**အဘယ်ကြောင့် ဤနည်း အလုပ်လုပ်သနည်း** — Random split သည် minority ၁၀ ခုကို ကျပန်း ခွဲသဖြင့် test တွင် minority ၀ ခု ကျရောက်နိုင်သည်။ Stratified split သည် class တစ်ခုချင်းမှ သီးခြား ခွဲထုတ်သဖြင့် class ratio ကို အာမခံသည် — class 0 ၏ ၉၀ မှ ၁၈ (20%)၊ class 1 ၏ ၁၀ မှ ၂ (20%)။ နှစ်ဖက်လုံး၏ minority ratio သည် 0.10 အတိုင်း ဖြစ်သည်။ Imbalanced ဒေတာတွင် evaluation တည်ငြိမ်ရန် ဤနည်း မဖြစ်မနေ လိုသည်။

```python
import random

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

assert len(train_idx) == 80 and len(test_idx) == 20
assert set(train_idx).isdisjoint(test_idx)
assert sorted(train_idx + test_idx) == list(range(len(labels)))
train_ratio = sum(labels[i] for i in train_idx) / len(train_idx)
test_ratio = sum(labels[i] for i in test_idx) / len(test_idx)
assert abs(train_ratio - 0.10) < 1e-9
assert abs(test_ratio - 0.10) < 1e-9
```

တကယ် run ရလဒ် —

```text
overall minority ratio = 0.10
train: 80 samples, minority ratio = 0.10
test:  20 samples, minority ratio = 0.10
[OK] exercise_4 — stratified_sampling: per-class proportions preserved in both splits
[PASS] All 4/4 exercises passed successfully.
```
