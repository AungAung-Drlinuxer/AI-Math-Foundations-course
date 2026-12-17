# Solution — Module 13: Bias-Variance Tradeoff

အောက်ပါ အဖြေများသည် `lab.py` ၏ logic ကို ထင်ဟပ်ပြထားခြင်း ဖြစ်သည်။ Run ရလဒ်များသည် `python3 modules/13_bias_variance/lab.py` ကို course root မှ တကယ် run ခဲ့သော output အစစ် ဖြစ်သည်။

## Exercise 1 — bias_variance_decomposition

```python
def exercise_1():
    rng = random.Random(42)
    grid = [-2.5 + 5.0 * i / 50 for i in range(51)]
    truth = [true_f(x) for x in grid]
    n_boot = 200
    stats = {}
    for degree in (1, 3, 5):
        preds = []
        for _ in range(n_boot):
            xs, ys = make_data(rng, 30)
            w = fit_poly(xs, ys, degree)
            preds.append(predict_poly(grid, w))
        mean_pred = [sum(col) / n_boot for col in zip(*preds)]
        bias_sq = mse(mean_pred, truth)
        variance = sum(
            sum((p[j] - mean_pred[j]) ** 2 for p in preds) / n_boot
            for j in range(len(grid))
        ) / len(grid)
        total = sum(mse(p, truth) for p in preds) / n_boot
        assert abs(total - (bias_sq + variance)) < 1e-9
        stats[degree] = (bias_sq, variance)
    assert stats[1][0] > stats[5][0]   # simple model: higher bias
    assert stats[5][1] > stats[1][1]   # complex model: higher variance
```

**အဘယ်ကြောင့် ဤနည်းလမ်းက မှန်ကန်သည် —** Decomposition ၏ အဓိပ္ပာယ်ဖွင့်ဆိုချက်အရ bias² သည် ပျမ်းမျှ prediction နှင့် truth ကြား squared gap ဖြစ်ပြီး variance သည် prediction များ၏ ပျမ်းမျှမှ ပြန့်ကျဲမှု ဖြစ်သည်။ Fresh training set ၂၀၀ ၏ ပျမ်းမျှဖြင့် $\mathbb{E}[\hat{f}(x)]$ ကို ခန့်မှန်းသောကြောင့် identity သည် algebra အရ တိတိကျကျ ကျရမည် — cross term $\mathbb{E}[(\hat{f} - \mathbb{E}\hat{f})(\mathbb{E}\hat{f} - f)]$ သည် သုည ဖြစ်သွားသောကြောင့် ဖြစ်သည်။ Truth နှင့် နှိုင်းယှဉ်သောကြောင့် ဤ total တွင် noise မပါဝင်ပါ။ Noisy label နှင့် နှိုင်းယှဉ်လျှင် $\sigma^2 = 0.25$ ထပ်ပေါင်းရမည်။ Degree 1 သည် ကွေးညွတ်မှုကို မမိ၍ bias လွှမ်းမိုးပြီး degree 5 သည် noise ကို လိုက်မီ၍ variance လွှမ်းမိုးသည်။

```text
exercise_1 — bias^2 + variance decomposition (200 fresh training sets, n=30)
  degree  1: bias^2=0.4204  variance=0.0442  total=0.4645  (noise floor sigma^2=0.2500)
  degree  3: bias^2=0.0543  variance=0.0444  total=0.0987  (noise floor sigma^2=0.2500)
  degree  5: bias^2=0.0012  variance=0.0739  total=0.0750  (noise floor sigma^2=0.2500)
  identity total == bias^2 + variance holds for every degree
[OK] exercise_1 — bias_variance_decomposition: error splits into bias^2 + variance (+ irreducible noise)
```

## Exercise 2 — polynomial_degree_sweep

```python
def exercise_2():
    rng = random.Random(42)
    degrees = (1, 3, 15)
    train_err = {d: [] for d in degrees}
    test_err = {d: [] for d in degrees}
    for _ in range(10):
        xtr, ytr = make_data(rng, 30)
        xte, yte = make_data(rng, 200)
        for d in degrees:
            w = fit_poly(xtr, ytr, d)
            train_err[d].append(mse(predict_poly(xtr, w), ytr))
            test_err[d].append(mse(predict_poly(xte, w), yte))
    tr = {d: sum(v) / len(v) for d, v in train_err.items()}
    te = {d: sum(v) / len(v) for d, v in test_err.items()}
    assert tr[1] > tr[3] > tr[15]          # train error falls with degree
    assert te[3] < te[1] and te[3] < te[15]  # U-shape on test
    assert (te[15] - tr[15]) > (te[3] - tr[3])
```

**အဘယ်ကြောင့် ဤနည်းလမ်းက မှန်ကန်သည် —** Run ၁၀ ကြိမ် ပျမ်းမျှယူခြင်းက single-split ၏ ကျပန်းကွဲလွဲမှုကို လျှော့ချပေးသည်။ Degree 1 သည် $\sin(1.5x) + 0.5x$ ၏ ကွေးညွတ်မှုကို မမိနိုင်၍ train/test နှစ်ခုလုံး မြင့်သည် (underfitting)။ Degree 15 သည် training point ၃၀ ကို နီးပါး အလွတ်ကျက်နိုင်၍ train error နိမ့်သော်လည်း point များကြားနှင့် domain အစွန်းများတွင် အကြီးအကျယ် တုန်ခါသဖြင့် test error ပေါက်ကွဲသည် (overfitting)။ Degree 3 သည် signal ကို မိပြီး noise ကို မလိုက်မီသဖြင့် sweet spot ဖြစ်သည်။

```text
exercise_2 — degree sweep (mean of 10 runs, n_train=30, n_test=200)
  degree  1: train MSE=0.6184  test MSE=0.8060  gap=0.1876
  degree  3: train MSE=0.2800  test MSE=0.3986  gap=0.1186
  degree 15: train MSE=0.1264  test MSE=420.9767  gap=420.8503
  test error is U-shaped: degree 3 sits in the sweet spot
[OK] exercise_2 — polynomial_degree_sweep: underfitting / sweet spot / overfitting demonstrated
```

## Exercise 3 — regularization_path

```python
def exercise_3():
    rng = random.Random(42)
    xtr, ytr = make_data(rng, 30)
    xte, yte = make_data(random.Random(123), 400)
    lambdas = [0.001, 0.01, 0.1, 1.0, 10.0, 100.0]
    norms, tests = [], []
    for lam in lambdas:
        w = fit_poly(xtr, ytr, 15, lam=lam)
        norms.append(math.sqrt(sum(c * c for c in w[1:])))
        tests.append(mse(predict_poly(xte, w), yte))
    assert all(a > b for a, b in zip(norms, norms[1:]))  # strict shrinkage
    best_idx = min(range(len(tests)), key=lambda i: tests[i])
    assert 0 < best_idx < len(tests) - 1                 # interior optimum
```

**အဘယ်ကြောင့် ဤနည်းလမ်းက မှန်ကန်သည် —** Ridge objective $\|y - Xw\|^2 + \lambda \|w\|^2$ တွင် $\lambda$ တိုးလျှင် penalty term က weight ကြီးများကို ပိုပြင်းထန်စွာ ဒဏ်ခတ်သဖြင့် ဖြေရှင်းချက်၏ norm သည် monotonic ကျုံ့သည် (intercept ကို မထိသောကြောင့် $w_0$ မှလွဲ၍ တွက်သည်)။ $\lambda$ နိမ့်လျှင် variance လွှမ်းမိုးပြီး $\lambda$ မြင့်လျှင် bias လွှမ်းမိုးသဖြင့် test error သည် အလယ်တွင် အနိမ့်ဆုံး ဖြစ်သော U-shape ပြသည်။ ဤသည် model architecture မပြောင်းဘဲ continuous knob ဖြင့် tradeoff ထိန်းခြင်း၏ အားသာချက် ဖြစ်သည်။

```text
exercise_3 — ridge path, degree 15 fixed (lambda grows left to right)
  lambda=  0.001: ||w||=  12.2814  test MSE=0.5152
  lambda=  0.010: ||w||=   7.8835  test MSE=0.4330
  lambda=  0.100: ||w||=   4.6070  test MSE=0.3488
  lambda=  1.000: ||w||=   2.0333  test MSE=0.5211
  lambda= 10.000: ||w||=   0.7303  test MSE=0.8768
  lambda=100.000: ||w||=   0.1422  test MSE=1.2909
  weights shrink monotonically; best lambda=0.1 (interior optimum)
[OK] exercise_3 — regularization_path: lambda trades bias against variance
```

## Exercise 4 — learning_curve_sizes

```python
def exercise_4():
    sizes = [20, 40, 80, 160]
    xte, yte = make_data(random.Random(7), 300)
    rng = random.Random(42)
    curves = {}
    for degree in (1, 15):
        tr_curve, te_curve = [], []
        for n in sizes:
            trs, tes = [], []
            for _ in range(8):
                xtr, ytr = make_data(rng, n)
                w = fit_poly(xtr, ytr, degree)
                trs.append(mse(predict_poly(xtr, w), ytr))
                tes.append(mse(predict_poly(xte, w), yte))
            tr_curve.append(sum(trs) / len(trs))
            te_curve.append(sum(tes) / len(tes))
        curves[degree] = (tr_curve, te_curve)
    tr1, te1 = curves[1]
    tr15, te15 = curves[15]
    assert te15[0] - tr15[0] > 1.0          # big initial gap (variance)
    assert te15[-1] - tr15[-1] < te15[0] - tr15[0]  # gap shrinks
    assert te15[-1] < te15[0]               # data lowers test error
    assert te1[-1] - tr1[-1] < 0.3          # bias: small gap
    assert te1[-1] > 0.6                    # bias: error stays high
```

**အဘယ်ကြောင့် ဤနည်းလမ်းက မှန်ကန်သည် —** High-variance model (degree 15) သည် data နည်းလျှင် noise ကို အလွတ်ကျက်နိုင်သဖြင့် gap ကြီးသည်။ Data တိုးလာလျှင် memorization ခက်လာပြီး signal ပိုရသဖြင့် train error အနည်းငယ် တက်ကာ test error ဆင်းပြီး gap ကျုံ့သည် — data ပိုယူခြင်း အလုပ်လုပ်ကြောင်း လက္ခဏာ ဖြစ်သည်။ High-bias model (degree 1) သည် capacity ကိုယ်တိုင်က pattern ကို မမိနိုင်သဖြင့် data မည်မျှတိုးတိုး error နှစ်ခုလုံး မြင့်သော plateau တွင် converge ဖြစ်နေသည် — data ပိုယူခြင်း အလုပ်မလုပ်ကြောင်း လက္ခဏာ ဖြစ်သည်။

```text
exercise_4 — learning curves (mean of 8 runs per size)
  degree  1, n= 20: train MSE=0.6802  test MSE=0.7657  gap=0.0855
  degree  1, n= 40: train MSE=0.7602  test MSE=0.7839  gap=0.0237
  degree  1, n= 80: train MSE=0.7009  test MSE=0.7598  gap=0.0589
  degree  1, n=160: train MSE=0.7264  test MSE=0.7560  gap=0.0296
  degree 15, n= 20: train MSE=0.1078  test MSE=42200.2440  gap=42200.1362
  degree 15, n= 40: train MSE=0.1788  test MSE=1.3014  gap=1.1226
  degree 15, n= 80: train MSE=0.1860  test MSE=0.6110  gap=0.4250
  degree 15, n=160: train MSE=0.2286  test MSE=0.3018  gap=0.0732
  degree 15: gap 42200.1362 -> 0.0732 (data helps)
  degree  1: gap stays 0.0296, test error stays 0.7560 (data does NOT help)
[OK] exercise_4 — learning_curve_sizes: high-bias plateau vs high-variance shrinking gap
[PASS] All 4/4 exercises passed successfully.
```
