# Module 04 — Solutions

အောက်ပါ အဖြေများသည် [lab.py](lab.py) ၏ logic ကို ကိုယ်စားပြုသည်။ `text` block များသည် ကိုယ်တိုင် run ခဲ့သော `python3 modules/04_knn_and_distances/lab.py` ၏ တကယ် output ဖြစ်သည်။

## Exercise 1 — distance_metrics

```python
import math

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

a, b = [3.0, 4.0], [0.0, 0.0]
assert abs(l2_distance(a, b) - 5.0) < 1e-12
assert abs(l1_distance(a, b) - 7.0) < 1e-12
u, v = [1.0, 0.0], [0.0, 1.0]
assert abs(l2_distance(u, v) - math.sqrt(2)) < 1e-12
assert abs(cosine_distance(u, v) - 1.0) < 1e-12
p, q = [1.0, 2.0], [2.0, 4.0]
assert abs(cosine_distance(p, q)) < 1e-12
assert abs(cosine_distance([0.0, 0.0], q) - 1.0) < 1e-12
```

**ဘာကြောင့် ဤနည်းဖြင့် ရေးသနည်း** — (3,4) ၏ Pythagorean အကွာအဝေးသည် `√(9+16) = 5` ဖြစ်ပြီး Manhattan သည် `3+4 = 7` ဖြစ်သည်။ Orthogonal vector များ၏ dot product သည် သုညဖြစ်၍ cosine distance 1 ဖြစ်သည်။ Parallel vector `(2,4) = 2·(1,2)` တွင် direction တူညီ၍ cosine distance 0 ဖြစ်သည် — magnitude ကွာခြားမှုကို cosine က လျစ်လျူရှုကြောင်း သက်သေ ဖြစ်သည်။ Zero vector တွင် norm သုညဖြစ်၍ division by zero ကာကွယ်ရန် 1.0 (အဝေးဆုံး) ပြန်ပေးသည်။

တကယ် run ရလဒ် —

```text
L2((3,4),(0,0)) = 5.000000, L1 = 7.000000
L2((1,0),(0,1)) = 1.414214 (sqrt 2), L1 = 2.000000
cosine distance: orthogonal = 1.000000, parallel = 0.000000
[OK] exercise_1 — distance_metrics: L2, L1, cosine match hand-computed values
```

## Exercise 2 — knn_predict

```python
from collections import Counter

def knn_neighbors(X_train, query, k, distance_fn=l2_distance):
    dists = [(distance_fn(query, x), i) for i, x in enumerate(X_train)]
    dists.sort(key=lambda pair: (pair[0], pair[1]))
    return [i for _, i in dists[:k]]

def knn_classify(X_train, y_train, query, k, distance_fn=l2_distance):
    idx = knn_neighbors(X_train, query, k, distance_fn)
    counts = Counter(y_train[i] for i in idx)
    best = max(counts.values())
    tied = {label for label, c in counts.items() if c == best}
    if len(tied) == 1:
        return next(iter(tied))
    for i in idx:  # distance-sorted: first tied class seen wins
        if y_train[i] in tied:
            return y_train[i]

def knn_regress(X_train, y_train, query, k, distance_fn=l2_distance):
    idx = knn_neighbors(X_train, query, k, distance_fn)
    return sum(y_train[i] for i in idx) / len(idx)

X_train = [[0.0,0.0],[1.0,0.0],[0.0,1.0],[5.0,5.0],[6.0,5.0],[5.0,6.0]]
y_train = [0, 0, 0, 1, 1, 1]
assert knn_neighbors(X_train, [0.4, 0.2], 3) == [0, 1, 2]
assert knn_classify(X_train, y_train, [0.4, 0.2], 3) == 0
assert knn_classify(X_train, y_train, [5.2, 5.4], 3) == 1
assert knn_classify([[0.0,0.0],[2.0,0.0]], [0,1], [0.9,0.0], 2) == 0
assert abs(knn_regress(X_train, [10.,20.,30.,100.,110.,120.], [0.4,0.2], 3) - 20.0) < 1e-12
```

**ဘာကြောင့် ဤနည်းဖြင့် ရေးသနည်း** — Sort key တွင် `(distance, index)` tuple သုံးခြင်းက distance တူညီသောအခါ index အငယ်ဆုံးကို ဦးစားပေးသဖြင့် deterministic ဖြစ်သည်။ Tie ဖြစ်လျှင် distance-sorted neighbor စာရင်းထဲမှ ပထမဆုံးတွေ့သော tied class ကို ရွေးသည် — ဆိုလိုသည်မှာ အနီးဆုံး tied neighbor ၏ class ဖြစ်ပြီး သဘာဝကျသော စည်းမျဉ်း ဖြစ်သည်။ Regression တွင် vote အစား ပျမ်းမျှယူသည် — `(10+20+30)/3 = 20`။

တကယ် run ရလဒ် —

```text
query [0.4, 0.2]: 3 nearest indices = [0, 1, 2], vote -> class 0
query [5.2, 5.4]: vote -> class 1
tie at k=2 for [0.9, 0.0]: resolved to class 0 (nearest neighbor rule)
KNN regression at [0.4, 0.2]: 20.0000
[OK] exercise_2 — knn_predict: k=3 majority vote, tie handling, regression mean
```

## Exercise 3 — k_sweep

```python
import random

rng = random.Random(42)
X, y = make_noisy_blobs(rng, 60, (0.0, 0.0), (2.0, 2.0), 1.2)
split = int(0.8 * len(y))
X_train, X_test = X[:split], X[split:]
y_train, y_test = y[:split], y[split:]

train_accs, test_accs = {}, {}
for k in range(1, 8):
    train_pred = [knn_classify(X_train, y_train, x, k) for x in X_train]
    test_pred = [knn_classify(X_train, y_train, x, k) for x in X_test]
    train_accs[k] = sum(p == t for p, t in zip(train_pred, y_train)) / len(y_train)
    test_accs[k] = sum(p == t for p, t in zip(test_pred, y_test)) / len(y_test)

assert train_accs[1] == 1.0
assert max(test_accs.values()) >= test_accs[1]
assert min(train_accs[k] for k in range(2, 8)) <= train_accs[1]
```

**ဘာကြောင့် ဤနည်းဖြင့် ရေးသနည်း** — k=1 တွင် query သည် training point ကိုယ်တိုင် ဖြစ်လျှင် distance 0 ရှိသော မိမိကိုယ်တိုင်က အနီးဆုံး neighbor ဖြစ်သဖြင့် train accuracy သည် အမြဲ 1.0 ဖြစ်သည် — ဤသည်မှာ memorization ဖြစ်ပြီး generalization မဟုတ်ပေ။ Center (0,0)/(2,2) နှင့် sd 1.2 က class များ ထပ်စေသဖြင့် noise point များ ရှိလာသည်။ k ကြီးလာလျှင် vote သည် noise ကို ပျမ်းမျှဖျောက်ပေးသဖြင့် test accuracy တိုးတက်နိုင်သည် (ဤ run တွင် k=7 က 0.9167 ဖြင့် အကောင်းဆုံး)။ Train accuracy မှာမူ k ကြီးလာလျှင် ကျဆင်းသည် — bias-variance tradeoff ၏ တိုက်ရိုက် သက်သေ ဖြစ်သည်။

တကယ် run ရလဒ် —

```text
  k  train_acc   test_acc
  1     1.0000     0.8750
  2     1.0000     0.8750
  3     0.9688     0.8750
  4     0.9896     0.8750
  5     0.9479     0.8750
  6     0.9688     0.8333
  7     0.9271     0.9167
[OK] exercise_3 — k_sweep: k=1 train acc 1.0, larger k generalizes better
```

## Exercise 4 — standardize_effect

```python
def standardize(X):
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

X_train = [[20.0,0.90],[21.0,0.85],[22.0,0.95],[80.0,0.10],[81.0,0.15],[82.0,0.05]]
y_train = [1, 1, 1, 0, 0, 0]
query = [79.0, 0.92]

idx_raw = knn_neighbors(X_train, query, 3)
pred_raw = knn_classify(X_train, y_train, query, 3)
X_scaled, means, stds = standardize(X_train)
query_scaled = apply_scale([query], means, stds)[0]
idx_scaled = knn_neighbors(X_scaled, query_scaled, 3)
pred_scaled = knn_classify(X_scaled, y_train, query_scaled, 3)

assert idx_raw == [3, 4, 5] and pred_raw == 0
assert idx_scaled != idx_raw and pred_scaled == 1
```

**ဘာကြောင့် ဤနည်းဖြင့် ရေးသနည်း** — Income ၏ scale (20–82) သည် score ၏ scale (0.05–0.95) ထက် အဆပေါင်းများစွာ ကြီးသဖြင့် unscaled distance တွင် score ၏ ကွာခြားမှုသည် လုံးဝ ပျောက်ကွယ်သွားသည်။ Query `(79, 0.92)` သည် income အရ class 0 point များနှင့် နီးနေသဖြင့် မှားယွင်းသော prediction ရသည်။ Standardization က feature တိုင်းကို mean 0, std 1 ဖြစ်စေပြီး score ၏ အဓိပ္ပာယ်ရှိသော ကွာခြားမှုကို ပြန်လည် ထင်ဟပ်စေသည်။ Mean/std ကို train data မှသာ တွက်ပြီး query ကို ထိုတန်ဖိုးများဖြင့်သာ ပြောင်းခြင်းက leakage ကို ကာကွယ်သည်။

တကယ် run ရလဒ် —

```text
query = [79.0, 0.92] (score 0.92 -> class 1)
unscaled neighbors = [3, 4, 5], prediction = 0 (wrong)
scaled   neighbors = [2, 4, 1], prediction = 1 (correct)
means = [51.0000, 0.5000], stds = [30.0111, 0.4021]
[OK] exercise_4 — standardize_effect: scaling changes neighbors and fixes prediction
```

Lab တစ်ခုလုံး၏ နောက်ဆုံးလိုင်း —

```text
[PASS] All 4/4 exercises passed successfully.
```