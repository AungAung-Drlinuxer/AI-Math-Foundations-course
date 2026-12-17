# Module 17 — Time Series Fundamentals (Time Series — အချိန်အလိုက် Data ကို Model လုပ်ခြင်း)

> Source lesson — [time-series](https://aiengineeringfromscratch.com/learn/ml-fundamentals/time-series)။ မူရင်း English lesson ကို [SOURCE.md](SOURCE.md) တွင် သိမ်းထားသည်။
> Type — Build။ Lab — exercise ၄ ခု (standard library သာ)။

## ရည်ရွယ်ချက်

အချိန်အစဉ်လိုက် မှတ်တမ်းတင်ထားသော data (time series — အချိန်အလိုက် တန်ဖိုးများ) ကို သာမန် Machine Learning (စက်သင်ယူမှု) နည်းလမ်းများဖြင့် တိုက်ရိုက် မကိုင်တွယ်ရသည့် အကြောင်းရင်းကို နားလည်စေရန် ဖြစ်သည်။ ဤ module ပြီးလျှင် —

- Time series တစ်ခုကို trend, seasonality, residual အဖြစ် ခွဲခြမ်းနိုင်ရမည်။
- Lag feature နှင့် rolling statistic များဖြင့် time series ကို supervised learning ပြဿနာအဖြစ် ပြောင်းနိုင်ရမည်။
- Walk-forward validation ဖြင့် future leakage မရှိသော evaluation ကို တည်ဆောက်နိုင်ရမည်။
- Random split နှင့် temporal split ၏ ရလဒ်ကွာခြားချက်ကို လက်တွေ့ ပြနိုင်ရမည်။

ဤ course ၏ သမိုင်းအချက်များနှင့် သင်္ချာဖော်မြူလာများကို စစ်ဆေးထားသည်။ သို့သော် library version နှင့် API များသည် ပြောင်းလဲနိုင်သဖြင့် run မီ မိမိ version ၏ official documentation ကို စစ်ပါ။

## လိုအပ်ချက်

- Module 02 — linear regression နှင့် least squares အခြေခံ ([explanation](../02_linear_regression/explanation.md))
- Module 12 — cross-validation နှင့် evaluation metrics ([explanation](../12_model_evaluation/explanation.md))
- Python list, loop, function ရေးနိုင်ခြင်း

## ပါဝင်သည့် အကြောင်းအရာ

| အပိုင်း | Source heading | အကျဉ်းချုပ် |
|---|---|---|
| 1 | The Problem / What Makes Time Series Different | i.i.d. assumption ချိုးဖောက်မှု၊ အစဉ်လိုက်ဖြစ်မှု၏ အရေးပါပုံ |
| 2 | Components of a Time Series | Trend, seasonality, residual သုံးမျိုး |
| 3 | Stationarity | Rolling statistics စစ်နည်း၊ differencing၊ ADF test အကြောင်း |
| 4 | Autocorrelation | ACF, PACF နှင့် lag ရွေးချယ်ခြင်း |
| 5 | Lag Features | Time series ကို feature matrix အဖြစ် ပြောင်းခြင်း၊ target alignment trap |
| 6 | Walk-Forward Validation | Expanding window, sliding window၊ random split ၏ အန္တရာယ် |
| 7 | ARIMA Intuition | AR(p), I(d), MA(q) အစိတ်အပိုင်းများ၏ အဓိပ္ပာယ် |
| 8 | When to Use What / Forecasting Horizons | နည်းလမ်းရွေးချယ်ခြင်း၊ recursive/direct/multi-output strategy |
| 9 | Common Mistakes / Evaluation Metrics | MAE, RMSE, MAPE၊ baselines၊ အမှားများ |
| 10 | Build It / Use It / Ship It | From-scratch implementation၊ sklearn TimeSeriesSplit၊ rolling features၊ practical tips |

## Lab exercise များ

| # | Exercise | တစ်လိုင်း ရည်ရွယ်ချက် |
|---|---|---|
| 1 | `naive_forecast_baselines` | Last-value နှင့် seasonal-naive baseline ၏ MAE ကို တွက်၍ စစ်ခြင်း |
| 2 | `moving_average_and_exp_smoothing` | Moving average နှင့် SES alpha sweep ဖြင့် noise လျော့ကြောင်း စစ်ခြင်း |
| 3 | `train_test_time_split` | Chronological split တွင် future leakage မရှိကြောင်းနှင့် random split ၏ optimism ကို ပြခြင်း |
| 4 | `seasonal_decomposition` | Trend + seasonal + residual ခွဲခြမ်းပြီး ပြန်ပေါင်းလျှင် မူရင်းနှင့် တူကြောင်း စစ်ခြင်း |

## ဖိုင်စာရင်း

| ဖိုင် | အလုပ်တာဝန် |
|---|---|
| `README.md` | ဤဖိုင် |
| `explanation.md` | အဓိက သင်ခန်းစာ |
| `exercise.md` | Exercise ၄ ခု၏ လိုအပ်ချက်များ |
| `solution.md` | အဖြေ ၄ ခု (တကယ် run ရလဒ်နှင့်တကွ) |
| `lab.py` | Offline lab — standard library သာ |
| `vocabulary.md` | ဝေါဟာရဇယား |
| `quiz.md` | ရွေးချယ်ဖြေ မေးခွန်း ၆ ခု |
| `SOURCE.md` | မူရင်း English lesson (ဖတ်ရုံသာ) |

## Lab ကို run ခြင်း

Course root (`courses/ml`) မှ —

```bash
python3 modules/17_time_series/lab.py
```

မျှော်မှန်းရလဒ် — exercise တိုင်းအတွက် `[OK]` လိုင်း ၄ လိုင်းနှင့် နောက်ဆုံးတွင် —

```text
[PASS] All 4/4 exercises passed successfully.
```

## မူရင်းရင်းမြစ်

- Source lesson — https://aiengineeringfromscratch.com/learn/ml-fundamentals/time-series ([SOURCE.md](SOURCE.md) တွင် cache လုပ်ထားသည်)
- Hyndman & Athanasopoulos, *Forecasting: Principles and Practice* (3rd ed.) — https://otexts.com/fpp3/
- Makridakis et al., The M5 Competition (2022) — statistical နှင့် ML forecasting နည်းလမ်းများ၏ နှိုင်းယှဉ်ပြိုင်ပွဲ
