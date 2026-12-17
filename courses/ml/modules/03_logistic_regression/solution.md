# Module 03 — Solutions

အောက်ပါ အဖြေများသည် [lab.py](lab.py) ၏ logic ကို ကိုယ်စားပြုသည်။ `text` block များသည် ကိုယ်တိုင် run ခဲ့သော `python3 modules/03_logistic_regression/lab.py` ၏ တကယ် output ဖြစ်သည်။

## Exercise 1 — sigmoid_and_logloss

```python
import math

def sigmoid(z):
    z = max(-500.0, min(500.0, z))
    return 1.0 / (1.0 + math.exp(-z))

def bce_loss(y_true, probs):
    n = len(y_true)
    total = 0.0
    for y, p in zip(y_true, probs):
        p = max(1e-15, min(1 - 1e-15, p))
        total += y * math.log(p) + (1 - y) * math.log(1 - p)
    return -total / n

assert sigmoid(0.0) == 0.5
for z in (-1000.0, -50.0, -1.0, 0.0, 1.0, 50.0, 1000.0):
    assert 0.0 <= sigmoid(z) <= 1.0
loss_half = bce_loss([1, 0], [0.5, 0.5])
assert abs(loss_half - math.log(2)) < 1e-12
loss_good = bce_loss([1, 0], [1 - 1e-12, 1e-12])
loss_bad = bce_loss([1, 0], [1e-12, 1 - 1e-12])
assert loss_good < 1e-10 and loss_bad > 20.0
```

**ဘာကြောင့် ဤနည်းဖြင့် ရေးသနည်း** — `exp(1000)` သည် overflow ဖြစ်စေနိုင်သဖြင့် `z` ကို ±500 အတွင်း clamp လုပ်သည်။ `e^-500` သည် 0 နီးပါးသာ ဖြစ်၍ ရလဒ် မပြောင်းလဲပေ။ Loss တွင် `p` ကို `1e-15` ဖြင့် clip ခြင်းက `log(0)` ၏ negative infinity ကို ကာကွယ်သည်။ `p = 0.5` တွင် label မည်သို့ပင်ဖြစ်စေ loss သည် `−log(0.5) = ln 2` ဖြစ်သည်။

တကယ် run ရလဒ် —

```text
sigmoid(0) = 0.5, sigmoid(50) = 1.000000, sigmoid(-50) = 0.000000
log loss at p=0.5: 0.693147 (ln 2 = 0.693147)
loss near-perfect: 1.00e-12, loss confident-wrong: 27.6310
[OK] exercise_1 — sigmoid_and_logloss: stable sigmoid, bounds, ln 2 at p=0.5
```

## Exercise 2 — logistic_gradient_step

```python
X = [[1.0], [2.0], [3.0], [4.0]]
y = [0, 0, 1, 1]
w, b, lr = 0.0, 0.0, 0.5

probs_before = [predict_proba([w], b, x) for x in X]
loss_before = bce_loss(y, probs_before)
n = len(y)
dw = sum((p - yi) * x[0] for p, yi, x in zip(probs_before, y, X)) / n
db = sum(p - yi for p, yi in zip(probs_before, y)) / n
w -= lr * dw
b -= lr * db
probs_after = [predict_proba([w], b, x) for x in X]
loss_after = bce_loss(y, probs_after)
assert abs(dw - (-0.5)) < 1e-12 and abs(db) < 1e-12
assert loss_after < loss_before
```

**ဘာကြောင့် ဤနည်းဖြင့် ရေးသနည်း** — `w = b = 0` တွင် sample တိုင်း၏ `p = 0.5` ဖြစ်သည်။ ထို့ကြောင့် `dw = (1/4)((0.5−0)·1 + (0.5−0)·2 + (0.5−1)·3 + (0.5−1)·4) = (1/4)(0.5 + 1 − 1.5 − 2) = −0.5`၊ `db = (1/4)(0.5 + 0.5 − 0.5 − 0.5) = 0` ဖြစ်သည်။ Gradient သည် Loss လျှော့ချမည့် ဆန့်ကျင်ဘက် ဦးတည်ချက်ကို ညွှန်သဖြင့် `w` တိုးလာပြီး loss ကျဆင်းသည်။ ဤသည်မှာ gradient descent တစ်ဆင့်၏ အနှစ်သာရ ဖြစ်သည်။

တကယ် run ရလဒ် —

```text
before step: w=0.0000, b=0.0000, loss=0.693147
gradients: dw=-0.5000, db=0.0000
after step:  w=0.2500, b=0.0000, loss=0.625037
[OK] exercise_2 — logistic_gradient_step: one GD step decreases loss
```

## Exercise 3 — train_logistic_separable

```python
import random

def train_logistic(X, y, epochs=500, lr=0.1):
    n = len(y)
    d = len(X[0])
    weights = [0.0] * d
    bias = 0.0
    loss_history = []
    for _ in range(epochs):
        dw = [0.0] * d
        db = 0.0
        probs = []
        for i in range(n):
            p = predict_proba(weights, bias, X[i])
            probs.append(p)
            error = p - y[i]
            for j in range(d):
                dw[j] += error * X[i][j]
            db += error
        for j in range(d):
            weights[j] -= lr * (dw[j] / n)
        bias -= lr * (db / n)
        loss_history.append(bce_loss(y, probs))
    return weights, bias, loss_history

rng = random.Random(42)
X, y = make_blobs(rng, 100, (2.0, 2.0), (5.0, 5.0), 1.0)
weights, bias, history = train_logistic(X, y, epochs=500, lr=0.1)
acc = accuracy(weights, bias, X, y)
assert acc >= 0.9
assert history[-1] < history[0]
```

**ဘာကြောင့် ဤနည်းဖြင့် ရေးသနည်း** — Full-batch gradient descent သည် sample အားလုံး၏ gradient ကို ပေါင်းပြီးမှ update လုပ်သဖြင့် update တိုင်း တည်ငြိမ်သည်။ Binary cross-entropy သည် convex ဖြစ်သောကြောင့် step ၅၀၀ အတွင်း global minimum အနီး ရောက်သည်။ Center (2,2) နှင့် (5,5) သည် ကွာဝေးသဖြင့် data သည် linearly separable ဖြစ်ပြီး accuracy 0.9850 ရရှိသည်။ `random.Random(42)` instance ကို သုံးခြင်းက run တိုင်း တူညီသော data ကို အာမခံသည်။

တကယ် run ရလဒ် —

```text
trained on 200 samples, 500 steps, lr=0.1
loss: 0.6931 -> 0.1920
weights = [0.6436, 0.6560], bias = -4.2457
train accuracy = 0.9850
[OK] exercise_3 — train_logistic_separable: accuracy >= 0.9 after 500 steps
```

## Exercise 4 — decision_boundary_threshold

```python
def precision_recall_f1(y_true, y_pred):
    tp = sum(1 for t, p in zip(y_true, y_pred) if t == 1 and p == 1)
    fp = sum(1 for t, p in zip(y_true, y_pred) if t == 0 and p == 1)
    fn = sum(1 for t, p in zip(y_true, y_pred) if t == 1 and p == 0)
    precision = tp / (tp + fp) if (tp + fp) > 0 else 0.0
    recall = tp / (tp + fn) if (tp + fn) > 0 else 0.0
    f1 = 2 * precision * recall / (precision + recall) if (precision + recall) > 0 else 0.0
    return precision, recall, f1

rng = random.Random(42)
X, y = make_blobs(rng, 100, (2.0, 2.0), (4.0, 4.0), 1.5)
split = int(0.8 * len(y))
X_train, X_test = X[:split], X[split:]
y_train, y_test = y[:split], y[split:]
weights, bias, _ = train_logistic(X_train, y_train, epochs=500, lr=0.1)

for x in X_test:
    z = sum(w * xi for w, xi in zip(weights, x)) + bias
    pred = 1 if predict_proba(weights, bias, x) >= 0.5 else 0
    assert pred == (1 if z >= 0 else 0)

probs = [predict_proba(weights, bias, x) for x in X_test]
results = {}
for t in (0.3, 0.5, 0.7):
    y_pred = [1 if p >= t else 0 for p in probs]
    results[t] = precision_recall_f1(y_test, y_pred)
assert results[0.3][1] >= results[0.5][1] >= results[0.7][1]
assert results[0.7][0] >= results[0.3][0]
```

**ဘာကြောင့် ဤနည်းဖြင့် ရေးသနည်း** — `σ(z) ≥ 0.5` ဖြစ်ခြင်းသည် `z ≥ 0` ဖြစ်ခြင်းနှင့် ညီမျှသောကြောင့် prediction သည် `w·x + b` ၏ sign ကိုသာ လိုက်နာသည် — ဤသည်မှာ decision boundary ၏ အဓိပ္ပာယ် ဖြစ်သည်။ Threshold မြှင့်လျှင် positive ဟု ဆုံးဖြတ်ရန် ပိုခက်လာသဖြင့် false positive လျော့၍ precision တိုးသည်၊ သို့သော် true positive အချို့ လွတ်သွား၍ recall ကျသည်။ Center (2,2)/(4,4) နှင့် sd 1.5 က class များ ထပ်စေသဖြင့် tradeoff သည် ရှင်းလင်းစွာ မြင်ရသည်။

တကယ် run ရလဒ် —

```text
decision boundary: 0.6049*x1 + 0.4455*x2 + (-3.1486) = 0
 threshold  precision     recall         f1
       0.3     0.6452     0.9524     0.7692
       0.5     0.8571     0.8571     0.8571
       0.7     1.0000     0.4762     0.6452
[OK] exercise_4 — decision_boundary_threshold: boundary sign + precision/recall tradeoff
```

Lab တစ်ခုလုံး၏ နောက်ဆုံးလိုင်း —

```text
[PASS] All 4/4 exercises passed successfully.
```