# Module 17 — Solutions

အောက်ပါ အဖြေများသည် `lab.py` ၏ logic ကို ထင်ဟပ်သည်။ Output အားလုံးသည် `python3 modules/17_time_series/lab.py` ကို course root မှ ကိုယ်တိုင် run ခဲ့သည့် တကယ်ရလဒ်များ ဖြစ်သည်။

## Exercise 1 — naive_forecast_baselines

```python
def mae(true_vals, pred_vals):
    return sum(abs(a - b) for a, b in zip(true_vals, pred_vals)) / len(true_vals)


def exercise_1():
    # Weekly pattern, second week repeats the first exactly (pure seasonality).
    series = [10, 12, 11, 13, 12, 14, 13, 10, 12, 11, 13, 12, 14, 13]
    period = 7
    test_idx = list(range(period, len(series)))
    y_true = [series[t] for t in test_idx]
    persistence = [series[t - 1] for t in test_idx]
    seasonal_naive = [series[t - period] for t in test_idx]
    mae_persist = mae(y_true, persistence)
    mae_season = mae(y_true, seasonal_naive)
    assert mae_season == 0.0, "seasonal naive must be exact on a perfectly seasonal series"
    assert abs(mae_persist - 12.0 / 7.0) < 1e-12, "persistence MAE must equal 12/7"
    print(f"clean weekly series: persistence MAE = {mae_persist:.6f}, seasonal-naive MAE = {mae_season:.6f}")

    rng = random.Random(42)
    base = [10, 12, 11, 13, 12, 14, 13]
    noisy = [base[t % 7] + rng.gauss(0.0, 0.5) for t in range(42)]
    test_idx = list(range(28, 42))
    y_true = [noisy[t] for t in test_idx]
    mae_persist = mae(y_true, [noisy[t - 1] for t in test_idx])
    mae_season = mae(y_true, [noisy[t - 7] for t in test_idx])
    assert mae_season < mae_persist, "seasonal naive must beat persistence when weekly seasonality dominates"
    print(f"noisy weekly series: persistence MAE = {mae_persist:.6f}, seasonal-naive MAE = {mae_season:.6f}")
```

**ဘာကြောင့် ဤနည်းလမ်း မှန်သနည်း** — Seasonality လွှမ်းမိုးသော series တွင် အတိတ်အပတ် တူညီနေ့၏ တန်ဖိုးသည် ယနေ့၏ အကောင်းဆုံး ရိုးရှင်းခန့်မှန်းချက် ဖြစ်သည်။ Clean series တွင် pattern အတိအကျ ထပ်ကာပြသဖြင့် seasonal-naive ၏ error သုည ဖြစ်သည်။ Persistence သည် နေ့စဉ်အတက်အကျကို လိုက်နေသဖြင့် error ပိုကြီးသည်။ Model တစ်ခုသည် ဤ baseline ကို မနိုင်လျှင် seasonality ကိုပင် မသင်ယူထားဟု ဆိုနိုင်သည်။

တကယ် run ရလဒ် —

```text
clean weekly series: persistence MAE = 1.714286, seasonal-naive MAE = 0.000000
noisy weekly series: persistence MAE = 1.791174, seasonal-naive MAE = 0.671791
[OK] exercise_1 — naive_forecast_baselines: last-value and seasonal-naive MAE verified
```

## Exercise 2 — moving_average_and_exp_smoothing

```python
def ses(series, alpha):
    """Simple Exponential Smoothing: s_t = alpha*y_t + (1-alpha)*s_{t-1}."""
    out = [series[0]]
    for y in series[1:]:
        out.append(alpha * y + (1.0 - alpha) * out[-1])
    return out


def exercise_2():
    rng = random.Random(42)
    raw = [50.0 + rng.gauss(0.0, 3.0) for _ in range(120)]
    raw_std = statistics.pstdev(raw)

    ma5 = [sum(raw[i - 4:i + 1]) / 5.0 for i in range(4, len(raw))]
    ma_std = statistics.pstdev(ma5)
    assert ma_std < raw_std, "moving average must reduce noise"

    alphas = [0.1, 0.3, 0.6, 0.9]
    stds = [statistics.pstdev(ses(raw, a)) for a in alphas]
    for a, s in zip(alphas, stds):
        assert s < raw_std, f"SES alpha={a} must reduce noise"
    assert stds[0] < stds[1] < stds[2] < stds[3], "smaller alpha must smooth more"

    y_true = raw[1:]
    mae_naive = mae(y_true, raw[:-1])
    smoothed = ses(raw, 0.3)
    mae_ses = mae(y_true, smoothed[:-1])
    assert mae_ses < mae_naive, "SES forecast must beat naive on stationary noise"
    print(f"raw std = {raw_std:.4f}; moving-average(5) std = {ma_std:.4f}")
    for a, s in zip(alphas, stds):
        print(f"SES alpha={a}: smoothed std = {s:.4f}")
    print(f"one-step MAE: naive = {mae_naive:.4f}, SES(0.3) = {mae_ses:.4f}")
```

**ဘာကြောင့် ဤနည်းလမ်း မှန်သနည်း** — SES သည် အတိတ်တန်ဖိုးများကို exponentially လျော့ကျသော Weight (အလေးချိန်တန်ဖိုး) ဖြင့် ပေါင်းသည်။ Alpha ငယ်လေ အဟောင်းကို ပိုမှတ်မိလေ ဖြစ်၍ noise ပိုဖယ်ရှားနိုင်သည်။ Stationary series တွင် အမှန်တန်ဖိုးသည် mean အနီး၌ တည်ငြိမ်နေသဖြင့် smoothed value သည် ကျပန်းတန်ဖိုးတစ်ခုထက် ပိုကောင်းသော ခန့်မှန်းချက် ဖြစ်သည်။ Alpha ကြီးလျှင် raw series နှင့် နီးကပ်လာပြီး smoothing အာနိသင် ပျောက်သည်။

တကယ် run ရလဒ် —

```text
raw std = 2.7075; moving-average(5) std = 1.1957
SES alpha=0.1: smoothed std = 0.5449
SES alpha=0.3: smoothed std = 1.1014
SES alpha=0.6: smoothed std = 1.7837
SES alpha=0.9: smoothed std = 2.4601
one-step MAE: naive = 3.0080, SES(0.3) = 2.3691
[OK] exercise_2 — moving_average_and_exp_smoothing: noise reduced, alpha ordering verified
```

## Exercise 3 — train_test_time_split

```python
def exercise_3():
    rng = random.Random(42)
    # Regime change: mean jumps from 10 to 30 after t = 80.
    series = [10.0 + rng.gauss(0.0, 1.0) for _ in range(80)]
    series += [30.0 + rng.gauss(0.0, 1.0) for _ in range(20)]
    n = len(series)

    def mean_model_mae(train_idx, test_idx):
        mu = sum(series[i] for i in train_idx) / len(train_idx)
        return mae([series[i] for i in test_idx], [mu] * len(test_idx))

    train_chrono = list(range(80))
    test_chrono = list(range(80, n))
    assert max(train_chrono) < min(test_chrono), "chronological train must precede test"
    mae_chrono = mean_model_mae(train_chrono, test_chrono)

    rng2 = random.Random(42)
    idx = list(range(n))
    rng2.shuffle(idx)
    train_rand, test_rand = idx[:80], idx[80:]
    assert max(train_rand) > min(test_rand), "random split mixes past and future"
    mae_rand = mean_model_mae(train_rand, test_rand)

    assert mae_chrono > 2.0 * mae_rand, "random split must badly underestimate the true error"
    print(f"chronological split MAE = {mae_chrono:.4f} (honest: model never saw the new regime)")
    print(f"random split MAE        = {mae_rand:.4f} (optimistic: future leaked into training)")
    print(f"optimism factor = {mae_chrono / mae_rand:.2f}x")
```

**ဘာကြောင့် ဤနည်းလမ်း မှန်သနည်း** — Chronological split တွင် model သည် regime အဟောင်း (mean 10) ကိုသာ သင်ယူထားရပြီး regime အသစ် (mean 30) ကို မမြင်ဖူးသဖြင့် error ကြီးသည် — ယင်းသည် production တွင် တကယ်ကြုံရမည့် error ဖြစ်သည်။ Random split တွင် regime အသစ်၏ sample အများစု training ထဲ ရောက်နေသဖြင့် model က ပျမ်းမျှကို နှစ် regime ကြားမှ တွက်ထားပြီး error ငယ်သည်။ ဤကွာခြားချက်သည် leakage ၏ တိုက်ရိုက်သက်သေ ဖြစ်သည်။

တကယ် run ရလဒ် —

```text
chronological split MAE = 20.1040 (honest: model never saw the new regime)
random split MAE        = 6.9033 (optimistic: future leaked into training)
optimism factor = 2.91x
[OK] exercise_3 — train_test_time_split: no future leakage in chronological split
```

## Exercise 4 — seasonal_decomposition

```python
def exercise_4():
    rng = random.Random(42)
    n, period = 56, 7
    pattern = [3.0, -2.0, -1.0, 0.0, 1.0, 2.0, -3.0]  # sums to 0
    series = [100.0 + 0.5 * t + pattern[t % period] + rng.gauss(0.0, 0.3) for t in range(n)]

    # Trend: centered moving average, window = period (odd).
    half = period // 2
    trend = {}
    for i in range(half, n - half):
        trend[i] = sum(series[i - half:i + half + 1]) / period

    # Seasonal: average detrended value per position in the cycle, then center.
    detrended = {i: series[i] - trend[i] for i in trend}
    seasonal = []
    for pos in range(period):
        vals = [detrended[i] for i in sorted(detrended) if i % period == pos]
        seasonal.append(sum(vals) / len(vals))
    shift = sum(seasonal) / period
    seasonal = [s - shift for s in seasonal]

    residual = {i: series[i] - trend[i] - seasonal[i % period] for i in trend}

    max_err = max(abs(series[i] - (trend[i] + seasonal[i % period] + residual[i])) for i in trend)
    assert max_err < 1e-9, "trend + seasonal + residual must reconstruct the series"
    res_mean = sum(residual.values()) / len(residual)
    assert abs(res_mean) < 0.2, "residual mean must be near zero"
    assert abs(sum(seasonal)) < 1e-9, "seasonal component must be centered"
    max_pat_err = max(abs(seasonal[p] - pattern[p]) for p in range(period))
    assert max_pat_err < 0.6, "estimated seasonal pattern must be close to the true pattern"
    print(f"reconstruction max error = {max_err:.2e}; residual mean = {res_mean:.4f}")
    print("estimated seasonal pattern = [" + ", ".join(f"{s:.3f}" for s in seasonal) + "]")
    print(f"true pattern max deviation = {max_pat_err:.4f}")
```

**ဘာကြောင့် ဤနည်းလမ်း မှန်သနည်း** — Period အရွယ် centered moving average သည် seasonal cycle တစ်ခုလုံးကို လွှမ်းခြုံသဖြင့် seasonality ကို ပျမ်းမျှဖြင့် ဖယ်ရှားပြီး trend ကိုသာ ကျန်စေသည်။ Detrended တန်ဖိုးများကို cycle position အလိုက် ပျမ်းမျှယူလျှင် noise သည် အပေါင်း/အနှုတ် ချေဖျက်ခံရပြီး seasonal pattern ပေါ်လာသည်။ Seasonal ကို center လုပ်ခြင်းက trend နှင့် seasonal အကြား level ရောထွေးမှုကို တားဆီးသည်။ Residual ကို အဓိပ္ပာယ်ဖွင့်ဆိုချက်အတိုင်း တွက်သဖြင့် reconstruction သည် သင်္ချာအရ အတိအကျ မှန်ရမည်။

တကယ် run ရလဒ် —

```text
reconstruction max error = 0.00e+00; residual mean = -0.0051
estimated seasonal pattern = [2.966, -2.060, -0.936, 0.115, 0.931, 1.990, -3.006]
true pattern max deviation = 0.1153
[OK] exercise_4 — seasonal_decomposition: trend + seasonal + residual reconstruct the series
```

Lab တစ်ခုလုံး၏ နောက်ဆုံးလိုင်း —

```text
[PASS] All 4/4 exercises passed successfully.
```
