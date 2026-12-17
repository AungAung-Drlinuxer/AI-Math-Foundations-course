# Module 17 — Exercises

ဤ exercise ၄ ခုသည် `lab.py` ထဲရှိ `exercise_1()` … `exercise_4()` function များနှင့် တိုက်ရိုက် ကိုက်ညီသည်။ Course root (`courses/ml`) မှ `python3 modules/17_time_series/lab.py` ဖြင့် run ရမည်။ Standard library သာ သုံးရမည်ဖြစ်ပြီး random လိုအပ်လျှင် `random.Random(42)` instance ကိုသာ သုံးရမည်။

## Exercise 1 — naive_forecast_baselines

**ရည်ရွယ်ချက်** — Model မတည်ဆောက်မီ baseline နှစ်ခု၏ MAE (Mean Absolute Error) ကို တွက်တတ်ရန်။

**ပေးထားသော data** — Weekly pattern ရှိသော series နှစ်ခု။ ပထမ series သည် noise မပါဘဲ ဒုတိယအပတ်က ပထမအပတ်ကို အတိအကျ ထပ်ကာပြသည်။ ဒုတိယ series သည် အပတ် ၆ ခုစာဖြစ်ပြီး `random.Random(42)` ၏ Gaussian noise (σ = 0.5) ပါဝင်သည်။

**Implement လုပ်ရမည့်အချက်** —

1. MAE function — `sum(|y_true - y_pred|) / n`။
2. Persistence baseline — အချိန် t အတွက် `series[t-1]` ကို ခန့်မှန်းချက်အဖြစ် သုံးသည်။
3. Seasonal-naive baseline — `series[t-7]` (ပြီးခဲ့သည့်အပတ် တူညီသောနေ့) ကို သုံးသည်။
4. Test window — clean series အတွက် index 7–13၊ noisy series အတွက် နောက်ဆုံး အပတ် ၂ ခု (index 28–41)။

**အောင်မြင်မှုကို စစ်သည့် နည်းလမ်း** — Clean series တွင် seasonal-naive MAE သည် အတိအကျ 0.0 ဖြစ်ရမည်။ Persistence MAE သည် 12/7 ≈ 1.714286 နှင့် 1e-12 အတွင်း တူရမည်။ Noisy series တွင် seasonal-naive သည် persistence ထက် MAE ငယ်ရမည်။ `lab.py` ၏ `exercise_1()` တွင် assert များဖြင့် စစ်သည်။

## Exercise 2 — moving_average_and_exp_smoothing

**ရည်ရွယ်ချက်** — Smoothing နည်းလမ်းများက noise ကို လျော့ချကြောင်းနှင့် alpha ၏ အခန်းကဏ္ဍကို နားလည်ရန်။

**ပေးထားသော data** — `random.Random(42)` ဖြင့် ထုတ်သော stationary noisy series — mean 50, noise σ = 3, အမှတ် ၁၂၀။

**Implement လုပ်ရမည့်အချက်** —

1. Moving average (window 5) — နောက်ဆုံး ၅ တန်ဖိုး၏ ပျမ်းမျှ။
2. Simple Exponential Smoothing (SES) — `s_t = alpha * y_t + (1 - alpha) * s_{t-1}`၊ `s_0 = y_0`။
3. Alpha sweep — 0.1, 0.3, 0.6, 0.9 တို့ဖြင့် smoothed series ၏ standard deviation တွက်သည်။
4. One-step forecast — SES(0.3) ၏ `s_{t-1}` ကို y_t ၏ ခန့်မှန်းချက်အဖြစ် သုံး၍ MAE တွက်သည်။

**အောင်မြင်မှုကို စစ်သည့် နည်းလမ်း** — Moving average နှင့် SES alpha အားလုံး၏ std သည် raw std ထက် ငယ်ရမည်။ Alpha ငယ်လေ std ငယ်လေ (smoothing ပိုအားကောင်းလေ) ဖြစ်ရမည် — std(0.1) < std(0.3) < std(0.6) < std(0.9)။ SES(0.3) ၏ one-step MAE သည် naive ထက် ငယ်ရမည်။ `exercise_2()` တွင် စစ်သည်။

## Exercise 3 — train_test_time_split

**ရည်ရွယ်ချက်** — Chronological split တွင် future leakage မရှိကြောင်းနှင့် random split က error ကို မည်မျှ လျှော့ချပြကြောင်း ပြရန်။

**ပေးထားသော data** — Regime change ပါသော series — ပထမ အမှတ် ၈၀ သည် mean 10 (σ = 1)၊ နောက် အမှတ် ၂၀ သည် mean 30 (σ = 1)။ `random.Random(42)` ဖြင့် ထုတ်သည်။

**Implement လုပ်ရမည့်အချက်** —

1. Mean model — training ၏ ပျမ်းမျှကို test အားလုံးအတွက် ခန့်မှန်းချက်အဖြစ် သုံးသည်။
2. Chronological split — train = index 0–79၊ test = index 80–99။
3. Random split — `random.Random(42)` ဖြင့် index များ shuffle ပြီး 80/20 ခွဲသည်။
4. Split နှစ်ခုစီ၏ MAE တွက်သည်။

**အောင်မြင်မှုကို စစ်သည့် နည်းလမ်း** — Chronological split တွင် `max(train) < min(test)` ဖြစ်ရမည် (leakage မရှိ)။ Random split တွင် `max(train) > min(test)` ဖြစ်ရမည် (အတိတ်/အနာဂတ် ရောနေ)။ Chronological MAE သည် random MAE ၏ ၂ ဆထက် ကြီးရမည် — random split က အမှန်တကယ် error ကို လွန်ကဲစွာ လျှော့ပြကြောင်း သက်သေ ဖြစ်သည်။ `exercise_3()` တွင် စစ်သည်။

## Exercise 4 — seasonal_decomposition

**ရည်ရွယ်ချက်** — Trend + seasonality + residual ခွဲခြမ်းနည်းကို သုညမှ implement လုပ်ရန်။

**ပေးထားသော data** — Synthetic series အမှတ် ၅၆ ခု — `100 + 0.5*t + pattern[t % 7] + noise(σ=0.3)`၊ pattern = `[3, -2, -1, 0, 1, 2, -3]` (ပေါင်းလဒ် သုည)။ `random.Random(42)`။

**Implement လုပ်ရမည့်အချက်** —

1. Trend — centered moving average (window 7, odd ဖြစ်၍ အလယ်တည့်တည့်)။
2. Detrended series — `series[i] - trend[i]`။
3. Seasonal — cycle position တိုင်း၏ detrended ပျမ်းမျှများကို ယူပြီး ပျမ်းမျှ ဖယ်၍ center လုပ်သည်။
4. Residual — `series[i] - trend[i] - seasonal[i % 7]`။

**အောင်မြင်မှုကို စစ်သည့် နည်းလမ်း** — Trend ရှိသော index များတွင် `trend + seasonal + residual` သည် မူရင်း series နှင့် 1e-9 အတွင်း တူရမည် (reconstruction)။ Residual mean ၏ absolute value သည် 0.2 အောက် ဖြစ်ရမည်။ Seasonal component ၏ ပေါင်းလဒ် သုည ဖြစ်ရမည်။ ခန့်မှန်းထားသော seasonal pattern သည် true pattern နှင့် အများဆုံး 0.6 အတွင်း ကွာရမည်။ `exercise_4()` တွင် စစ်သည်။
