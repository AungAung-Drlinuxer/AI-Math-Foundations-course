# Module 07 — Solutions

အောက်ပါ အဖြေများသည် `lab.py` တွင် တကယ် run ထားသော code ဖြစ်သည်။ Run output များသည် `python3 modules/07_support_vector_machines/lab.py` မှ တကယ်ထွက်ခဲ့သည့် လိုင်းများ ဖြစ်သည်။

## Exercise 1 — margin_and_hinge

**အဘယ်ကြောင့် ဤနည်းဖြင့် ရေးသနည်း** — Geometric margin သည် functional value `w·x + b` ကို `‖w‖` ဖြင့် စားမှသာ scale-invariant အကွာအဝေး ဖြစ်လာသည်။ Hinge loss သည် `y f(x) ≥ 1` တွင် သုညဖြစ်ရမည် — ဤ hard cutoff ကြောင့် SVM ၏ solution သည် sparse ဖြစ်သည်။

```python
def dot(a, b):
    return sum(ai * bi for ai, bi in zip(a, b))


def norm(a):
    return math.sqrt(dot(a, a))


def decision(w, b, x):
    return dot(w, x) + b


def exercise_1():
    w, b = [3.0, 4.0], -10.0  # ||w|| = 5
    x = [2.0, 2.0]            # w.x + b = 6 + 8 - 10 = 4
    dist = abs(decision(w, b, x)) / norm(w)
    assert abs(dist - 0.8) < 1e-12, "geometric margin must be 4/5 = 0.8"

    cases = [(1, 1.5, 0.0), (1, 1.0, 0.0), (1, 0.5, 0.5), (1, 0.0, 1.0), (1, -1.0, 2.0)]
    for label, f, expected in cases:
        loss = max(0.0, 1.0 - label * f)
        assert abs(loss - expected) < 1e-12
    for f in (1.0, 1.2, 5.0, 100.0):
        assert max(0.0, 1.0 - f) == 0.0, "hinge loss must be 0 when y*f >= 1"
```

တကယ် run ရလဒ် —

```text
exercise_1: point [2.0, 2.0], w=[3.0, 4.0], b=-10.0
  w.x + b = 4.0000, ||w|| = 5.0000
  geometric distance = |w.x + b| / ||w|| = 0.8000
  y=+1, f(x)=+1.5 -> hinge loss = 0.0000
  y=+1, f(x)=+1.0 -> hinge loss = 0.0000
  y=+1, f(x)=+0.5 -> hinge loss = 0.5000
  y=+1, f(x)=+0.0 -> hinge loss = 1.0000
  y=+1, f(x)=-1.0 -> hinge loss = 2.0000
[OK] exercise_1 — margin_and_hinge: geometric margin 0.8 and hinge loss zero beyond margin verified
```

## Exercise 2 — svm_subgradient_step

**အဘယ်ကြောင့် ဤနည်းဖြင့် ရေးသနည်း** — Hinge loss သည် `y f(x) = 1` တွင် ချိုးကွေးနေသဖြင့် ordinary gradient မရှိပါ။ Subgradient ကို အခြေအနေနှစ်ခုခွဲ၍ သုံးသည် — margin ပြည့်လျှင် regularization term `λw` သာ ကျန်ပြီး၊ margin မပြည့်လျှင် `−y_i x_i` ပေါင်းထည့်သည်။ Bias `b` ကို regularization မလုပ်ပါ။

```python
def train_linear_svm(X, y, lr=0.01, lambda_param=0.01, n_epochs=500):
    n_features = len(X[0])
    w = [0.0] * n_features
    b = 0.0
    for _ in range(n_epochs):
        for i in range(len(X)):
            margin = y[i] * decision(w, b, X[i])
            if margin >= 1:
                w = [wj - lr * lambda_param * wj for wj in w]
            else:
                w = [wj - lr * (lambda_param * wj - y[i] * X[i][j])
                     for j, wj in enumerate(w)]
                b -= lr * (-y[i])
    return w, b


def svm_objective(X, y, w, b, lambda_param):
    return 0.5 * lambda_param * dot(w, w) + hinge_loss(X, y, w, b)
```

Objective ကျဆင်းကြောင်း၊ accuracy = 1.0 နှင့် functional margin > 0 ကို `assert` ဖြင့် စစ်သည်။ Margin width သည် `2/‖w‖` ဖြစ်သည်။

တကယ် run ရလဒ် —

```text
exercise_2: separable data n=40
  objective before = 1.000000, after = 0.001741
  w = [0.4172, 0.4173], b = 0.0300
  train accuracy = 1.0000, margin width 2/||w|| = 3.3896
  min functional margin y*f(x) = 1.0258
[OK] exercise_2 — svm_subgradient_step: loss decreased, accuracy 1.0, all margins positive
```

## Exercise 3 — svm_vs_logistic_boundary

**အဘယ်ကြောင့် ဤနည်းဖြင့် ရေးသနည်း** — Logistic loss ၏ derivative သည် `−y·sigmoid(−y f)` ဖြစ်သည်။ `sigmoid` ကို `z ≥ 0` နှင့် `z < 0` ခွဲရေးခြင်းက overflow ကို ရှောင်သည်။ Separable data တွင် model နှစ်ခုလုံး boundary ဦးတည်ချက် တူညီသော်လည်း scale ကွာသည် — SVM က margin constraint ကြောင့် `‖w‖` ငယ်ပြီး logistic က loss ကို ဆက်လျော့ရန် `‖w‖` ကြီးထွားနေသည်။

```python
def sigmoid(z):
    if z >= 0:
        return 1.0 / (1.0 + math.exp(-z))
    ez = math.exp(z)
    return ez / (1.0 + ez)


def train_logistic(X, y, lr=0.1, n_epochs=500):
    n = len(X)
    d = len(X[0])
    w = [0.0] * d
    b = 0.0
    for _ in range(n_epochs):
        gw = [0.0] * d
        gb = 0.0
        for i in range(n):
            f = decision(w, b, X[i])
            coeff = -y[i] * sigmoid(-y[i] * f) / n
            for j in range(d):
                gw[j] += coeff * X[i][j]
            gb += coeff
        w = [w[j] - lr * gw[j] for j in range(d)]
        b -= lr * gb
    return w, b
```

Accuracy နှစ်ခုလုံး ≥ 0.9၊ cosine similarity > 0.9၊ logistic loss > 0 ကို စစ်သည်။

တကယ် run ရလဒ် —

```text
exercise_3: same data, two boundaries
  SVM      boundary: 0.4172*x1 + 0.4173*x2 + (0.0300) = 0, acc = 1.0000
  Logistic boundary: 1.6384*x1 + 1.5230*x2 + (-0.0244) = 0, acc = 1.0000
  cosine similarity of weight vectors = 0.9993
  point 0: y*f = 1.6328, logistic loss = 0.178472 (> 0 always)
[OK] exercise_3 — svm_vs_logistic_boundary: both accuracies >= 0.9 with aligned boundaries
```

## Exercise 4 — soft_margin_c_effect

**အဘယ်ကြောင့် ဤနည်းဖြင့် ရေးသနည်း** — Source ၏ `(1/2)‖w‖² + C Σ hinge` ကို `C·n` ဖြင့် စားလျှင် averaged form ရပြီး `λ = 1/(C·n)` ဖြစ်သည်။ ထို့ကြောင့် C ကြီးခြင်းသည် λ ငယ်ခြင်း (regularization လျော့ခြင်း) ဖြစ်သည်။ Boundary အနီးရှိ outlier တစ်ခုသည် C ငယ်သောအခါ လျစ်လျူရှုခံရပြီး C ကြီးသောအခါ boundary ကို ၎င်းဘက်သို့ ဆွဲယူသည်။

```python
def exercise_4():
    X, y = make_noisy_data()  # separable clusters + outlier [-1.0, 0.5], label +1
    n = len(X)
    results = {}
    for C in (0.1, 10.0):
        lambda_param = 1.0 / (C * n)
        w, b = train_linear_svm(X, y, lr=0.01, lambda_param=lambda_param, n_epochs=3000)
        width = 2.0 / norm(w)
        errors = sum(1 for i in range(n)
                     if (1 if decision(w, b, X[i]) >= 0 else -1) != y[i])
        results[C] = (width, errors)
    width_small, err_small = results[0.1]
    width_large, err_large = results[10.0]
    assert width_small > width_large, "small C must give a wider margin"
    assert err_small > err_large, "small C must tolerate more errors than large C"
```

တကယ် run ရလဒ် —

```text
exercise_4: C=  0.1, lambda=1/(C*n)=0.24390
  margin width 2/||w|| = 3.7770, train misclassifications = 1
exercise_4: C= 10.0, lambda=1/(C*n)=0.00244
  margin width 2/||w|| = 1.4939, train misclassifications = 0
  width ratio (C=0.1 / C=10) = 2.53x
[OK] exercise_4 — soft_margin_c_effect: small C -> wide margin, large C -> fewer errors
[PASS] All 4/4 exercises passed successfully.
```

C = 0.1 တွင် margin သည် 2.53 ဆ ပိုကျယ်ပြီး outlier ကို မှားယွင်းစွာ ခွဲခြားသည်။ C = 10 တွင် margin ကျဉ်းသွားသော်လည်း outlier ကိုပါ မှန်ကန်စွာ ခွဲခြားနိုင်သည်။ ဤသည်မှာ soft margin ၏ trade-off အတိအကျ ဖြစ်သည်။
