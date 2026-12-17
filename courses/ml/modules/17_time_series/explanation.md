# Module 17 — Time Series Fundamentals

## ဇာတ်လမ်းအစ

မန္တလေးရှိ လက်လီဆိုင်တစ်ဆိုင်၏ ပိုင်ရှင်သည် နေ့စဉ် အရောင်းစာရင်းကို နှစ်ပေါင်းများစွာ မှတ်တမ်းတင်ထားသည်။ သူသည် လာမည့်အပတ်၏ အရောင်းကို ခန့်မှန်းလိုသည်။ ထို့ကြောင့် သာမန် Machine Learning (စက်သင်ယူမှု — data မှ pattern သင်ယူသည့် နည်းပညာ) လမ်းကြောင်းအတိုင်း random train/test split ပြုလုပ်ကာ model တစ်ခု တည်ဆောက်သည်။ Cross-validation တွင် တိကျမှု ၉၅% ရသည်။ သို့သော် ဆိုင်တွင် တကယ်အသုံးပြုသောအခါ တိကျမှုသည် ၅၅% သာ ရှိတော့သည်။

ပြဿနာသည် model မဟုတ်။ Evaluation နည်းလမ်း ဖြစ်သည်။ Random split သည် အနာဂတ်မှ data ကို အတိတ်က training ထဲသို့ ရောနှောထည့်လိုက်သည်။ ယနေ့၏ အပူချိန်သည် မနေ့၏ အပူချိန်ပေါ် မူတည်သည်။ ဤကဲ့သို့ အချိန်အလိုက် ဆက်စပ်နေသော data ကို ကျပန်းရောမွှေလိုက်လျှင် model သည် အဖြေကို ကြိုမြင်ထားသကဲ့သို့ ဖြစ်သွားသည်။ ဤ module သည် အချိန်ကို လေးစားသော နည်းလမ်းများကို သင်ပေးသည်။

## သမိုင်းနောက်ခံ

Time series analysis ၏ အမြစ်သည် စီးပွားရေးနှင့် နက္ခတ္တဗေဒမှ လာသည်။ ၁၉၂၇ ခုနှစ်တွင် ဗြိတိသျှ စာရင်းအင်းပညာရှင် George Udny Yule သည် နေပြောက် (sunspot) အရေအတွက်၏ အတက်အကျကို ရှင်းပြရန် autoregressive model ကို တင်ပြခဲ့သည်။ ယင်းသည် ယနေ့ AR(p) model ၏ ရှေ့ပြေး ဖြစ်သည်။ ၁၉၃၁ ခုနှစ်တွင် Gilbert Walker သည် moving average အယူအဆကို တိုးချဲ့ခဲ့သည်။

၁၉၅၇ ခုနှစ်တွင် Charles Holt သည် exponential smoothing ကို တင်ပြခဲ့ပြီး၊ ၁၉၆၀ တွင် Peter Winters သည် seasonality ပါဝင်သော Holt-Winters နည်းလမ်းအဖြစ် တိုးချဲ့ခဲ့သည်။ ၁၉၇၀ ပြည့်နှစ်တွင် George Box နှင့် Gwilym Jenkins တို့၏ *Time Series Analysis: Forecasting and Control* စာအုပ်သည် ARIMA ကို စနစ်တကျ နည်းလမ်းအဖြစ် ထူထောင်ခဲ့ပြီး ယနေ့တိုင် အသုံးပြုဆဲ ဖြစ်သည်။ ၁၉၇၉ ခုနှစ်တွင် David Dickey နှင့် Wayne Fuller တို့သည် stationarity စစ်ဆေးသည့် unit root test (ADF ၏ အခြေခံ) ကို တင်ပြခဲ့သည်။

ယနေ့ Machine Learning တွင် time series သည် demand forecasting, anomaly detection, financial modeling နှင့် monitoring system များ၏ အခြေခံ ဖြစ်သည်။ SOURCE ၏ Further Reading တွင် ဖော်ပြသည့် M5 Competition (၂၀၂၂) ကဲ့သို့သော ပြိုင်ပွဲကြီးများတွင် gradient boosting ကဲ့သို့သော ML နည်းလမ်းများသည် statistical နည်းလမ်းများကို ယှဉ်ပြိုင်နိုင်ကြောင်း တွေ့ရှိခဲ့သည်။

## အခြေခံသဘောတရား

### Time Series ကို ထူးခြားစေသည့်အချက်

သာမန် Machine Learning သည် i.i.d. (independent and identically distributed — sample တိုင်း လွတ်လပ်ပြီး distribution တူညီခြင်း) ကို ယူဆသည်။ Time series သည် ယင်းကို ချိုးဖောက်သည်။

- **လွတ်လပ်မှု မရှိ။** ယနေ့၏ stock price သည် မနေ့ပေါ် မူတည်သည်။ ယခုအပတ်၏ အရောင်းသည် ပြီးခဲ့သည့်အပတ်နှင့် correlate ဖြစ်သည်။
- **Distribution တူညီမှု မရှိ။** Distribution သည် အချိန်နှင့်အမျှ ပြောင်းလဲသည်။ December ၏ အရောင်းသည် March နှင့် မတူ။

ဤချိုးဖောက်မှုများသည် feature တည်ဆောက်ပုံ၊ evaluation ပြုလုပ်ပုံနှင့် algorithm ရွေးချယ်ပုံကို ပြောင်းလဲစေသည်။ သာမန် ML တွင် sample များကို ရောမွှေ၍ရသည်။ Time series တွင် အစဉ်သည် အရာအားလုံး ဖြစ်သည်။ ရောမွှေလိုက်လျှင် signal ပျက်စီးသည်။

### Time Series ၏ အစိတ်အပိုင်းများ

Time series တိုင်းသည် အောက်ပါ သုံးမျိုး ပေါင်းစပ်မှု ဖြစ်သည်။

- **Trend** — ရေရှည် ဦးတည်ချက်။ ဥပမာ ဝင်ငွေသည် တစ်နှစ်လျှင် ၁၀% တိုးခြင်း။
- **Seasonality** — ပုံသေ အချိန်အခြားတွင် ထပ်ခါထပ်ခါ ဖြစ်ပေါ်သော pattern။ ဥပမာ လက်လီအရောင်းသည် December တွင် မြင့်တက်ခြင်း။
- **Residual** — trend နှင့် seasonality ကို ဖယ်ရှားပြီးနောက် ကျန်ရှိသည့် ကျပန်းအတက်အကျ။ Residual သည် white noise ကဲ့သို့ ဖြစ်လျှင် decomposition သည် signal ကို ဖမ်းမိသည်ဟု ဆိုနိုင်သည်။

![time series lags](../../images/ch17_time_series_lags.svg)
*Figure — အတိတ်တန်ဖိုးများကို lag feature အဖြစ် သုံး၍ အနာဂတ်ကို ခန့်မှန်းပုံ။*

**Figure 1 — Time Series Decomposition**

```mermaid
flowchart TD
    A[Observed Time Series] --> B[Trend]
    A --> C[Seasonality]
    A --> D[Residual / Noise]
    B --> E[Long-term direction]
    C --> F[Repeating calendar patterns]
    D --> G[Random variation left over]
```

**ပုံရှင်းလင်းချက် (Figure 1):** မူရင်း series တစ်ခုကို အစိတ်အပိုင်း သုံးမျိုး ခွဲထုတ်ပုံ ဖြစ်သည်။ Trend သည် ရေရှည်ဦးတည်ချက်၊ seasonality သည် ထပ်ခါဖြစ်သော pattern၊ residual သည် ကျန်ရှိသည့် noise ဖြစ်သည်။ ဤသုံးမျိုး ပြန်ပေါင်းလျှင် မူရင်း series ကို ပြန်ရရမည်။ Lab ၏ exercise_4 သည် ဤပြန်လည်တည်ဆောက်မှုကို စစ်ဆေးသည်။

### Stationarity

Time series တစ်ခု၏ စာရင်းအင်း ဂုဏ်သတ္တိများ (mean, variance, autocorrelation) သည် အချိန်နှင့်အမျှ မပြောင်းလဲလျှင် ယင်းကို stationary ဟု ခေါ်သည်။ ခန့်မှန်းနည်းလမ်း အများစုသည် stationarity ကို ယူဆသည်။ Mean သည် drift ဖြစ်နေလျှင် January data ပေါ်တွင် train လုပ်ထားသော model သည် February ၏ mean နှင့် ကွဲလွဲနေမည် ဖြစ်၍ စနစ်တကျ မှားယွင်းမည်။

စစ်ဆေးရန် window တစ်ခုအတွင်း rolling mean နှင့် rolling standard deviation ကို တွက်သည်။ ယင်းတို့ drift ဖြစ်လျှင် non-stationary ဖြစ်သည်။ ပြင်ဆင်ရန် differencing ကို သုံးသည် —

```math
\text{diff}[t] = \text{value}[t] - \text{value}[t-1]
```

ဤတွင် `value[t]` သည် အချိန် t ၏ တန်ဖိုး၊ `value[t-1]` သည် ယခင်အဆင့် တန်ဖိုး ဖြစ်သည်။ တစ်ကြိမ် differencing ဖြင့် မလုံလောက်လျှင် ဒုတိယအကြိမ် ထပ်လုပ်သည်။ လက်တွေ့တွင် နှစ်ကြိမ်ထက် ပို၍ မလိုအပ်တတ်။ ဥပမာ —

- Original series: `[100, 102, 106, 112, 120]`
- First difference: `[2, 4, 6, 8]` (တက်ဆဲ)
- Second difference: `[2, 2, 2]` (ကိန်းသေ — stationary)

မူရင်း series တွင် quadratic trend ရှိသည်။ ပထမ differencing က linear trend ဖြစ်စေပြီး ဒုတိယက flat ဖြစ်စေသည်။ တရားဝင် စစ်ဆေးမှုအဖြစ် Augmented Dickey-Fuller (ADF) test ရှိသည်။ Null hypothesis မှာ series သည် non-stationary ဖြစ်သည်ဟူ၍ ဖြစ်ပြီး p-value ၀.၀၅ အောက် ရောက်လျှင် stationarity ကို လက်ခံနိုင်သည်။ ADF ကို သုညမှ implement မလုပ်ပါ (asymptotic distribution table လိုအပ်သောကြောင့်)။ Rolling statistics နည်းလမ်းသည် လက်တွေ့ စစ်ဆေးမှု ဖြစ်သည်။

### Autocorrelation

Autocorrelation သည် အချိန် t ၏ တန်ဖိုးသည် အတိတ် k ဆင့် (lag k) ၏ တန်ဖိုးနှင့် မည်မျှ correlate ဖြစ်ကြောင်း တိုင်းတာသည်။ Autocorrelation function (ACF) သည် lag k တိုင်းအတွက် ဤ correlation ကို ဖော်ပြသည်။ ACF သည် series က မည်မျှနောက်ပြန် မှတ်မိကြောင်း၊ seasonality ရှိမရှိ (ဥပမာ monthly data တွင် lag 12 ၌ spike ဖြစ်လျှင် yearly seasonality)၊ lag feature မည်မျှ ဖန်တီးသင့်ကြောင်း ပြောပြသည်။ PACF (Partial Autocorrelation Function) သည် သွယ်ဝိုက် correlation ကို ဖယ်ရှားသည်။ ယနေ့သည် ၃ ရက်အကြာက တန်ဖိုးနှင့် correlate ဖြစ်ခြင်းမှာ နှစ်ခုစလုံး မနေ့နှင့် correlate ဖြစ်သောကြောင့်သာ ဖြစ်လျှင် lag 3 ၏ PACF သည် သုည ဖြစ်မည်။

Autocorrelation တွက်ချက်ပုံ (SOURCE အတိုင်း) —

```math
\text{acf}[k] = \frac{\text{mean}((\text{series}[:n-k] - \text{mean}) \times (\text{series}[k:] - \text{mean}))}{\text{var}}
```

ဤတွင် `n` သည် series အရှည်၊ `mean` နှင့် `var` သည် series တစ်ခုလုံး၏ mean နှင့် variance၊ `k` သည် lag ဖြစ်သည်။

### Lag Features — Supervised Learning အဖြစ် ပြောင်းခြင်း

သာမန် ML model သည် feature matrix X နှင့် target y လိုအပ်သည်။ Time series သည် တန်ဖိုး column တစ်ခုသာ ပေးသည်။ တံတားမှာ lag feature ဖြစ်သည်။ Series `[10, 12, 14, 13, 15]` မှ lag-1 နှင့် lag-2 feature ဖန်တီးလျှင် —

| lag_2 | lag_1 | target |
|-------|-------|--------|
| 10    | 12    | 14     |
| 12    | 14    | 13     |
| 14    | 13    | 15     |

ယခု standard regression ပြဿနာ ဖြစ်သွားပြီ။ မည်သည့် ML model (linear regression, random forest, gradient boosting) မဆို lag များမှ target ကို ခန့်မှန်းနိုင်သည်။ ထပ်မံ ဖန်တီးနိုင်သော feature များမှာ rolling statistics (mean, std, min, max)၊ calendar features (day of week, month, is_weekend)၊ differenced values၊ expanding statistics၊ ratio features နှင့် interaction features တို့ ဖြစ်သည်။

**Target alignment trap.** Lag feature ဖန်တီးရာတွင် target သည် အချိန် t ၏ တန်ဖိုး ဖြစ်ရမည်ဖြစ်ပြီး feature အားလုံးသည် အချိန် t-1 သို့မဟုတ် ယင်းမတိုင်မီ တန်ဖိုးများသာ သုံးရမည်။ အမှတ်တမဲ့ အချိန် t ၏ တန်ဖိုးကို feature အဖြစ် ထည့်မိလျှင် perfect predictor ရမည် ဖြစ်သော်လည်း model သည် လုံးဝ အသုံးမဝင်တော့။ ဤအချက်သည် time series feature engineering တွင် အဖြစ်အများဆုံး bug ဖြစ်သည်။

### Walk-Forward Validation

ဤသည်မှာ ဤသင်ခန်းစာ၏ အရေးအကြီးဆုံး အယူအဆ ဖြစ်သည်။ Standard k-fold cross-validation သည် sample များကို ကျပန်း train/test ခွဲသည်။ Time series အတွက် ယင်းသည် အနာဂတ် အချက်အလက်ကို leak လုပ်စေသည်။

**Figure 2 — Random Split နှင့် Walk-Forward Validation**

```mermaid
flowchart TD
    subgraph WRONG["Random Split (WRONG)"]
        direction LR
        W1[Jan] --> W2[Mar]
        W2 --> W3[Feb]
        W3 --> W4[May]
    end
    subgraph RIGHT["Walk-Forward (CORRECT)"]
        direction LR
        R1["Train: Jan-Mar"] --> R2["Test: Apr"]
        R3["Train: Jan-Apr"] --> R4["Test: May"]
        R5["Train: Jan-May"] --> R6["Test: Jun"]
    end
```

**ပုံရှင်းလင်းချက် (Figure 2):** Random split တွင် အနာဂတ်လများ (Mar, May) သည် အတိတ်လများ (Feb, Apr) ထက် training ထဲသို့ ရောက်နေသဖြင့် leakage ဖြစ်သည်။ Walk-forward တွင်မူ train window သည် အမြဲ test ထက် အရင်ဖြစ်ပြီး တစ်ဆင့်ချင်း ရှေ့တိုးသည်။ Expanding window သည် historical data အားလုံးကို သုံး၍ window ကြီးထွားစေသည်။ Sliding window သည် ပုံသေအရွယ် window ကို ရွှေ့သည်။ အဟောင်း data သည် ဆက်လက် အသုံးဝင်လျှင် expanding၊ ကမ္ဘာပြောင်းလဲ၍ အဟောင်းက ထိခိုက်လျှင် sliding ကို သုံးရမည်။

### ARIMA Intuition

ARIMA သည် classical time series model ဖြစ်ပြီး အစိတ်အပိုင်း သုံးခု ရှိသည်။

- **AR (Autoregressive)** — အတိတ်တန်ဖိုးများမှ ခန့်မှန်းသည်။ AR(p) သည် နောက်ဆုံး p တန်ဖိုးကို သုံးသည်။
- **I (Integrated)** — stationarity ရရန် differencing။ I(d) သည် d ကြိမ် differencing လုပ်သည်။
- **MA (Moving Average)** — အတိတ် forecast error များမှ ခန့်မှန်းသည်။ MA(q) သည် နောက်ဆုံး q error ကို သုံးသည်။

ARIMA(p, d, q) သည် သုံးခုလုံး ပေါင်းစပ်သည်။ p, d, q ကို ACF/PACF analysis သို့မဟုတ် auto-ARIMA search ဖြင့် ရွေးသည်။ ARIMA ကို သုညမှ implement မလုပ်ပါ (numerical optimization လိုအပ်သောကြောင့်)။ အဓိကမှာ အစိတ်အပိုင်းတိုင်း၏ အလုပ်ကို နားလည်ရန် ဖြစ်သည်။

### Forecasting Horizons နှင့် Strategies

Single-step forecasting သည် တစ်ဆင့်ရှေ့ကို ခန့်မှန်းသည်။ Multi-step သည် အဆင့်များစွာ ခန့်မှန်းသည်။ Strategy သုံးမျိုး ရှိသည်။

- **Recursive (iterated)** — တစ်ဆင့်ခန့်မှန်းပြီး ယင်း prediction ကို နောက်တစ်ဆင့်၏ input အဖြစ် သုံးသည်။ ရိုးရှင်းသော်လည်း error စုပုံလာသည်။
- **Direct** — horizon တိုင်းအတွက် သီးခြား model train လုပ်သည်။ Error မစုပုံသော်လည်း training sample နည်းပြီး အချင်းချင်း မမျှဝေ။
- **Multi-output** — horizon အားလုံးကို တစ်ပြိုင်နက် ထုတ်သည့် model တစ်ခု။ အချက်အလက် မျှဝေနိုင်သော်လည်း multi-output support လိုအပ်သည်။

လက်တွေ့တွင် horizon တို (၁–၅ ဆင့်) အတွက် recursive၊ ရှည်လျှင် direct ဖြင့် စတင်သင့်သည်။

### Use It — sklearn TimeSeriesSplit

sklearn သည် walk-forward validation ကို `TimeSeriesSplit` အဖြစ် ပေးထားသည်။ ဤ lab တွင် သုညမှ ရေးထားသော `walk_forward_split` နှင့် အဓိပ္ပာယ် တူညီပြီး sklearn ၏ cross-validation framework ထဲ တိုက်ရိုက် သုံးနိုင်သည် —

```python
from sklearn.model_selection import TimeSeriesSplit, cross_val_score

tscv = TimeSeriesSplit(n_splits=5)
for train_index, test_index in tscv.split(X):
    X_train, X_test = X[train_index], X[test_index]
    y_train, y_test = y[train_index], y[test_index]
    model.fit(X_train, y_train)
    score = model.score(X_test, y_test)

scores = cross_val_score(model, X, y, cv=TimeSeriesSplit(n_splits=5))
print(f"Mean score: {scores.mean():.4f} +/- {scores.std():.4f}")
```

ဤတွင် `n_splits=5` သည် fold ငါးခု၊ `train_index`/`test_index` သည် fold တိုင်း၏ အချိန်အလိုက် index များ၊ `scores` သည် fold တိုင်း၏ score ဖြစ်သည်။ Lag feature များကို Ridge (`alpha=1.0`) သို့မဟုတ် GradientBoostingRegressor ကဲ့သို့သော regressor နှင့် တွဲသုံးနိုင်သည်။ ARIMA အတွက် statsmodels ၏ `ARIMA(train_series, order=(5, 1, 2))` ကို သုံးပြီး `fitted.forecast(steps=30)` ဖြင့် အဆင့် ၃၀ ခန့်မှန်းသည်။ (ဤ lab သည် standard library သာ သုံးသဖြင့် sklearn/statsmodels code ကို ရည်ညွှန်းအဖြစ်သာ ဖော်ပြသည်။)

### Evaluation Metrics

Time series forecasting သည် regression metric များကို အချိန်သတိပြုသော context ဖြင့် သုံးသည်။

- **MAE (Mean Absolute Error)** — `|y_true - y_pred|` များ၏ ပျမ်းမျှ။ မူရင်း unit ဖြင့် နားလည်လွယ်သည် ("ပျမ်းမျှအားဖြင့် ခန့်မှန်းချက်သည် 3.2 degrees လွဲသည်")။
- **RMSE (Root Mean Squared Error)** — mean squared error ၏ square root။ Error ကြီးများကို MAE ထက် ပိုပြစ်ဒဏ်ပေးသည်။ Error ကြီးတစ်ခုသည် error ငယ်များစွာထက် ပိုဆိုးလျှင် သုံးရမည်။
- **MAPE (Mean Absolute Percentage Error)** — `|error / true_value| * 100` ၏ ပျမ်းမျှ။ Scale မှီခိုမှု မရှိသဖြင့် series မတူညီသောအချင်းချင်း နှိုင်းယှဉ်ရာတွင် အသုံးဝင်သည်။ True value သုညဖြစ်လျှင် undefined ဖြစ်သည်။
- **Naive baseline comparison** — ရိုးရှင်းသော baseline နှင့် အမြဲ နှိုင်းယှဉ်ရမည်။ Seasonal naive baseline သည် period တစ်ခုအကြာက တန်ဖိုး (မနေ့၊ ယမန်နှစ်အပတ်) ကို ခန့်မှန်းချက်အဖြစ် သုံးသည်။ Model သည် naive ကို မနိုင်လျှင် တစ်ခုခု မှားနေသည်။

ဤတွင် `y_true` သည် အမှန်တကယ်တန်ဖိုး၊ `y_pred` သည် ခန့်မှန်းတန်ဖိုး၊ `error = y_true - y_pred` ဖြစ်သည်။

### Rolling Features

Lag feature များအပြင် rolling statistics (window 7 နှင့် 14 ရက်အတွင်း mean, std, min, max) ကို ထည့်နိုင်သည်။ ယင်းတို့သည် lag feature တစ်ခုတည်းက မဖမ်းယူနိုင်သော recent trend နှင့် volatility အချက်အလက်ကို model အား ပေးသည်။ Rolling mean တက်နေလျှင် upward trend၊ rolling std ကြီးလာလျှင် volatility တိုးလာကြောင်း ညွှန်ပြသည်။ ဤ pattern များကို tree-based model များက သင်ယူနိုင်သော်လည်း linear model များက မသင်ယူနိုင်။ Lab ၏ exercise_2 တွင် moving average နှင့် exponential smoothing ဖြင့် noise လျှော့ချပုံကို တွက်ပြထားသည်။

### Build It — သုညမှ တည်ဆောက်ခြင်း

SOURCE ၏ Build It အပိုင်းသည် component ငါးခုကို သုညမှ တည်ဆောက်သည် — (1) **Lag Feature Creator** (`make_lag_features(series, n_lags)` — lag column များနှင့် target ဖန်တီးခြင်း)၊ (2) **Walk-Forward Cross-Validation** (`walk_forward_split` — expanding/sliding window)၊ (3) **Simple Autoregressive Model** (AR(1) ကို least squares ဖြင့် fit)၊ (4) **Stationarity Check** (`check_stationarity(series, window=50)` — rolling mean/std တွက်ပြီး drift စစ်ခြင်း)၊ (5) **Autocorrelation** (ACF ကို lag 0–20 အထိ တွက်ခြင်း)။ ဤ module ၏ lab သည် ယင်းတို့အနက် baselines, smoothing, chronological split နှင့် seasonal decomposition ကို standard library ဖြင့် implement လုပ်ထားသည်။

### Ship It — Baselines You Must Beat

Model မတည်ဆောက်မီ baseline သုံးခုကို ဦးစွာ သတ်မှတ်ရမည်။

1. **Last value (persistence)** — မနက်ဖြန်သည် ယနေ့နှင့် တူမည်ဟု ခန့်မှန်းခြင်း။ Series များစွာအတွက် ဤ baseline ကို အနိုင်ရရန် အံ့ဩဖွယ် ခက်ခဲသည်။
2. **Seasonal naive** — ယနေ့သည် ယမန်နှစ်အပတ် (သို့မဟုတ် ယမန်နှစ်) ၏ တူညီသောနေ့နှင့် တူမည်ဟု ခန့်မှန်းခြင်း။ Model သည် ဤ baseline ကို မနိုင်လျှင် seasonality ထက်ပိုသော pattern ကို မသင်ယူရသေး။
3. **Moving average** — နောက်ဆုံး k တန်ဖိုး၏ ပျမ်းမျှကို ခန့်မှန်းခြင်း။ Noise ချောမွေ့စေသော်လည်း ရုတ်တရက် အပြောင်းအလဲကို မဖမ်းနိုင်။

Fancy ML model သည် seasonal naive baseline ကို ရှုံးလျှင် bug ရှိသည် — အများအားဖြင့် feature ထဲ future leakage၊ evaluation method မှားယွင်းခြင်း၊ သို့မဟုတ် series သည် အမှန်တကယ် random ဖြစ်၍ မခန့်မှန်းနိုင်ခြင်း ဖြစ်သည်။

### Practical Tips

1. **Plot ဖြင့် စတင်ပါ** — modeling မတိုင်မီ raw series ကို plot လုပ်ပြီး trend, seasonality, outlier, structural break ရှာပါ။ စက္ကန့် ၃၀ visual inspection သည် တစ်နာရီ automated analysis ထက် ပိုပြောပြတတ်သည်။
2. **Difference first, model second** — trend ရှင်းလျှင် lag feature မဖန်တီးမီ differencing လုပ်ပါ။ Series stationary ဖြစ်သွားလျှင် ရပ်ပါ — differencing ထပ်တိုင်း noise တိုးပြီး level information ဆုံးရှုံးသည်။
3. **Seasonal cycle အပြည့်တစ်ခု ချန်ပါ** — weekly seasonality ဆိုလျှင် test set တွင် အနည်းဆုံး တစ်ပတ်အပြည့်၊ monthly ဆိုလျှင် တစ်လအပြည့် ပါရမည်။ မဟုတ်လျှင် seasonal pattern ဖမ်းမိခြင်း ရှိမရှိ မစစ်နိုင်။
4. **Production တွင် monitor လုပ်ပါ** — time series model များသည် ကမ္ဘာပြောင်းလဲသည်နှင့်အမျှ degrade ဖြစ်သည်။ Prediction error ကို rolling basis ဖြင့် track လုပ်ပြီး error တက်လာလျှင် recent data ဖြင့် retrain လုပ်ပါ။
5. **Regime change ကို သတိထားပါ** — pre-pandemic data ဖြင့် train ထားသော model သည် post-pandemic အပြုအမူကို မခန့်မှန်းနိုင်။ Regime indicator feature ထည့်ပါ သို့မဟုတ် အဟောင်း data မေ့သော sliding window သုံးပါ။
6. **Skewed series ကို log-transform လုပ်ပါ** — revenue, price, count များသည် right-skewed ဖြစ်တတ်သည်။ Log ယူခြင်းက variance တည်ငြိမ်စေပြီး multiplicative pattern ကို additive ဖြစ်စေသဖြင့် linear model ကိုင်တွယ်နိုင်သည်။ Log space တွင် ခန့်မှန်းပြီး exponentiate ဖြင့် မူရင်း unit သို့ ပြန်ပါ။

## နည်းလမ်း နှိုင်းယှဉ်ချက်

| နည်းလမ်း | အသုံးချမှု | အားသာချက် | အားနည်းချက် |
|---|---|---|---|
| Lag features + ML (gradient boosting) | External feature များသော tabular series | Stationarity မလို၊ debug လွယ်၊ external feature သဘာဝကျကျ ကိုင်တွယ် | Lag ရွေးချယ်မှု အရေးကြီး၊ overfitting ဖြစ်နိုင် |
| ARIMA / SARIMA | Univariate series တစ်ခု၊ ရေတို | သီအိုရီ ခိုင်မာ၊ interpretable | Stationarity လို၊ external feature ကန့်သတ် |
| Exponential smoothing (Holt-Winters) | ရိုးရှင်း trend + seasonality | မြန်၊ နားလည်လွယ် | External feature မကိုင်တွယ်နိုင် |
| Neural networks (LSTM, Transformer) | Series များစွာ၊ sequence ရှည် | Pattern ရှုပ်ထွေးမှု သင်ယူနိုင် | Data များစွာ လို၊ tuning ခက် |

လက်တွေ့ပြဿနာ အများစုအတွက် lag features + gradient boosting သည် အားအကောင်းဆုံး အစမှတ် ဖြစ်သည်။

## AI နှင့် ဆက်စပ်မှု (AI Connection)

ယနေ့ ML system များတွင် time series အယူအဆသည် နေရာတိုင်း၌ ရှိသည်။ Feature store များသည် point-in-time join ဖြင့် အတိတ် feature ကိုသာ ထုတ်ပေးခြင်းဖြင့် ဤ module ၏ target alignment စည်းမျဉ်းကို လိုက်နာသည်။ Model monitoring system များသည် prediction error ကို rolling window ဖြင့် tracking လုပ်ကာ drift ဖြစ်လျှင် retrain လုပ်ရန် signal ပေးသည် — ယင်းသည် walk-forward evaluation ၏ သဘောတရားပင် ဖြစ်သည်။ LLM evaluation တွင်လည်း အချိန်အလိုက် ပြောင်းလဲလာသော benchmark ရလဒ်များကို stationary မဟုတ်သော series အဖြစ် သတိထား ကိုင်တွယ်ရသည်။ Agent tool calling တွင် အတိတ် observation များကို lag feature ကဲ့သို့ context အဖြစ် ထည့်သွင်းစဉ်းစားခြင်းသည် ဤအယူအဆနှင့် တိုက်ရိုက် ဆက်စပ်သည်။

## လက်တွေ့ဥပမာ

အောက်ပါ snippet သည် lag feature ဖန်တီးခြင်းနှင့် AR(1) model ကို least squares ဖြင့် fit ပြီး naive baseline နှင့် နှိုင်းယှဉ်ခြင်း ဖြစ်သည်။ Mean-reverting series (ယခင်တန်ဖိုးမှ ပျမ်းမျှသို့ ပြန်ဆွဲသည့် series) ပေါ်တွင် AR(1) သည် naive ထက်သာကြောင်း ပြသည်။

```python
import random


def make_lag_features(series, n_lags):
    X, y = [], []
    for t in range(n_lags, len(series)):
        X.append([series[t - k] for k in range(1, n_lags + 1)])
        y.append(series[t])
    return X, y


def fit_ar1(series):
    # least squares for y[t] = b + phi * y[t-1]
    X, y = make_lag_features(series, 1)
    n = len(y)
    mx = sum(r[0] for r in X) / n
    my = sum(y) / n
    phi = sum((r[0] - mx) * (v - my) for r, v in zip(X, y)) / sum((r[0] - mx) ** 2 for r in X)
    b = my - phi * mx
    return b, phi


series = [10, 12, 14, 13, 15]
X, y = make_lag_features(series, 2)
print("lag-2 / lag-1 / target rows:")
for row, target in zip(X, y):
    print(f"  lag_2={row[1]:>2}  lag_1={row[0]:>2}  target={target}")

# Mean-reverting series: y[t] = 15 + 0.6 * (y[t-1] - 15) + noise
rng = random.Random(42)
vals = [15.0]
for _ in range(39):
    vals.append(15.0 + 0.6 * (vals[-1] - 15.0) + rng.gauss(0.0, 1.0))
train, test = vals[:30], vals[30:]
b, phi = fit_ar1(train)
print(f"\nAR(1) fitted on 30 points: b={b:.4f}, phi={phi:.4f}")
errs_ar, errs_naive = [], []
for i in range(len(test)):
    prev = train[-1] if i == 0 else test[i - 1]
    pred = b + phi * prev
    errs_ar.append(abs(test[i] - pred))
    errs_naive.append(abs(test[i] - prev))
print(f"one-step MAE on 10 held-out points: AR(1)={sum(errs_ar)/len(errs_ar):.4f}, naive={sum(errs_naive)/len(errs_naive):.4f}")
```

တကယ် run ရလဒ် —

```text
lag-2 / lag-1 / target rows:
  lag_2=10  lag_1=12  target=14
  lag_2=12  lag_1=14  target=13
  lag_2=14  lag_1=13  target=15

AR(1) fitted on 30 points: b=7.9633, phi=0.4738
one-step MAE on 10 held-out points: AR(1)=1.1220, naive=1.2335
```

AR(1) ၏ MAE ၁.၁၂၂၀ သည် naive ၏ ၁.၂၃၃၅ ထက် ငယ်သဖြင့် model သည် baseline ကို အနိုင်ရသည်။ Trend ရှိသော series တွင်မူ naive persistence သည် အလွန်အားကောင်းသဖြင့် model က ယင်းကို မနိုင်လျှင် bug ရှိနိုင်ကြောင်း သတိပြုရမည်။

## သတိထားရမည့်အချက်များ

- **Random train/test split** — သာမန် ML အလေ့အကျင့်ကြောင့် ဖြစ်တတ်သည်။ Walk-forward သို့မဟုတ် temporal split ကို သုံးရမည်။
- **Future feature အသုံးပြုခြင်း** — အချိန် t ၏ feature ကို မတော်တဆ ထည့်မိခြင်း။ Feature တိုင်း၏ temporal alignment ကို စစ်ရမည်။
- **Seasonality ကို overfitting** — model က calendar pattern ကို အလွတ်ကျက်ခြင်း။ Test set တွင် seasonal cycle အပြည့်အဝ တစ်ခု ချန်ထားရမည်။
- **Scale change ကို လျစ်လျူရှုခြင်း** — ဝင်ငွေ နှစ်ဆတိုးသော်လည်း pattern တူနေခြင်း။ Absolute အစား percentage change ကို model လုပ်ရမည်။
- **Lag feature များလွန်းခြင်း** — ACF ဖြင့် သက်ဆိုင်သော lag ကိုသာ ရွေးရမည်။
- **Differencing မလုပ်ခြင်း** — tree model များသည် trend ကိုင်တွယ်နိုင်သော်လည်း linear model များသည် stationarity လိုအပ်သည်။
- **Metric ရွေးမှားခြင်း** — MAPE သည် true value သုညဖြစ်လျှင် undefined ဖြစ်သည်။ Error ကြီးများကို ပိုပြစ်ဒဏ်ပေးလိုလျှင် RMSE၊ မူရင်း unit ဖြင့် နားလည်လွယ်လိုလျှင် MAE ကို သုံးရမည်။
- **Regime change** — pandemic မတိုင်မီ data ဖြင့် train လုပ်ထားသော model သည် ပြောင်းလဲပြီးနောက် အပြုအမူကို မခန့်မှန်းနိုင်။ Sliding window သို့မဟုတ် regime indicator feature ကို သုံးရမည်။

## မိမိကိုယ်ကို စစ်ဆေးခြင်း

၁။ Time series တွင် random split သည် ဘာကြောင့် မှားယွင်းသနည်း။
အဖြေ — အနာဂတ် sample များ training ထဲ ရောက်သွားပြီး model က အဖြေကို ကြိုမြင်ထားသကဲ့သို့ ဖြစ်ကာ performance ကို လွန်ကဲစွာ ခန့်မှန်းမိသောကြောင့် ဖြစ်သည်။

၂။ Lag feature ဖန်တီးရာတွင် target alignment trap ဆိုသည်မှာ အဘယ်နည်း။
အဖြေ — အချိန် t ၏ တန်ဖိုးကို feature အဖြစ် ထည့်မိခြင်း ဖြစ်သည်။ Feature အားလုံးသည် t-1 သို့မဟုတ် ယင်းမတိုင်မီ ဖြစ်ရမည်။

၃။ Stationarity ကို မည်သို့ စစ်ဆေးပြီး မည်သို့ ပြင်ဆင်သနည်း။
အဖြေ — Rolling mean နှင့် rolling std drift ဖြစ်မဖြစ် စစ်သည်။ Drift ဖြစ်လျှင် differencing (`value[t] - value[t-1]`) ကို အများဆုံး နှစ်ကြိမ်အထိ လုပ်သည်။

၄။ Expanding window နှင့် sliding window မည်သည့်အခါ သုံးသနည်း။
အဖြေ — အဟောင်း data ဆက်လက် အသုံးဝင်လျှင် expanding (window ကြီးထွား)၊ ကမ္ဘာပြောင်းလဲ၍ အဟောင်းက ထိခိုက်လျှင် sliding (ပုံသေအရွယ်) ကို သုံးသည်။

## Technical review notes

- **စစ်ဆေးခဲ့သည့်အချက်များ** — Differencing ဥပမာ `[100, 102, 106, 112, 120]` → `[2, 4, 6, 8]` → `[2, 2, 2]` ကို ကိုယ်တိုင် တွက်စစ်ပြီး မှန်ကန်ကြောင်း အတည်ပြုသည်။ Lag feature ဇယား (`[10, 12, 14, 13, 15]` မှ lag-1/lag-2) ကိုလည်း SOURCE အတိုင်း စစ်ဆေးသည်။ လက်တွေ့ဥပမာ snippet နှင့် lab ၏ exercise ၄ ခုလုံးကို ကိုယ်တိုင် run ပြီး ရလဒ်များကို ကူးထည့်ထားသည်။
- **သမိုင်းအချက်များ** — Yule (1927), Walker (1931), Holt (1957), Winters (1960), Box & Jenkins (1970), Dickey & Fuller (1979) တို့သည် အသိအမှတ်ပြုထားသည့် အချက်များ ဖြစ်သည်။ SOURCE တွင် သမိုင်းအပိုင်း သီးခြား မပါသဖြင့် ဤအချက်များကို ဖြည့်စွက်ထားပြီး M5 Competition (2022) ကို SOURCE ၏ Further Reading မှ ကိုးကားသည်။
- **ပြင်ဆင်ထားပုံ** — SOURCE ၏ `make_lag_features` သည် numpy ကို သုံးသည်။ Lab စည်းမျဉ်းအရ standard library သာ သုံးရသဖြင့် ယင်းကို pure Python list version အဖြစ် ပြောင်းရေးထားသည်။ သင်္ချာ semantics (lag ordering, target alignment) သည် မူရင်းအတိုင်း တူညီသည်။ AR(1) fit ကို SOURCE ၏ normal-equation `lstsq` အစား closed-form least squares ဖြင့် ရေးထားသည်။ ရလဒ် semantics တူညီသည်။
- **မသေချာသေးသည့်နေရာ** — ARIMA ၏ p, d, q အလိုအလျောက် ရွေးချယ်မှု (auto-ARIMA) ၏ အသေးစိတ် optimization ကို ဤ module တွင် မဖော်ပြထားပါ။ ADF test ၏ asymptotic critical value များကိုလည်း implement မလုပ်ထားပါ။ လက်တွေ့တွင် statsmodels ၏ official documentation ကို ကိုးကားရမည်။
