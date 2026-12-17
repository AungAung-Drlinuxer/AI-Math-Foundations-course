# Module 17 — Vocabulary

| Term | မြန်မာ ရှင်းလင်းချက် | တွေ့ရသည့်နေရာ |
|---|---|---|
| **Time Series** | အချိန်အစဉ်လိုက် မှတ်တမ်းတင်ထားသော တန်ဖိုးများ၏ sequence။ အစဉ်သည် signal ၏ အစိတ်အပိုင်း ဖြစ်သည်။ | explanation — အခြေခံသဘောတရား |
| **i.i.d.** | Independent and identically distributed — sample တိုင်း လွတ်လပ်ပြီး distribution တူညီခြင်း။ Time series က ဤယူဆချက်ကို ချိုးဖောက်သည်။ | explanation — What Makes Time Series Different |
| **Trend** | Series ၏ ရေရှည် ဦးတည်ချက် — တက်ခြင်း၊ ကျခြင်း၊ ပြားခြင်း။ | explanation — Components; lab exercise_4 |
| **Seasonality** | ပုံသေ အချိန်အခြား (နေ့၊ အပတ်၊ နှစ်) တွင် ထပ်ခါထပ်ခါ ဖြစ်ပေါ်သော pattern။ | explanation — Components; lab exercise_1, exercise_4 |
| **Residual** | Trend နှင့် seasonality ဖယ်ပြီးနောက် ကျန်သည့် ကျပန်းအတက်အကျ။ | explanation — Components; lab exercise_4 |
| **Stationarity** | Mean, variance, autocorrelation တို့ အချိန်နှင့်အမျှ မပြောင်းလဲခြင်း။ Forecasting နည်းလမ်း အများစု၏ ယူဆချက်။ | explanation — Stationarity |
| **Differencing** | `value[t] - value[t-1]` တွက်၍ trend ဖယ်ရှားကာ stationarity ရယူခြင်း။ | explanation — Stationarity |
| **Autocorrelation (ACF)** | Series တစ်ခုသည် ၎င်း၏ lagged copy နှင့် မည်မျှ correlate ဖြစ်ကြောင်း lag အလိုက် တိုင်းတာခြင်း။ | explanation — Autocorrelation |
| **PACF** | Partial autocorrelation — ကြားခံ lag များ၏ သွယ်ဝိုက်သက်ရောက်မှု ဖယ်ပြီး တိုက်ရိုက် correlation ကိုသာ တိုင်းခြင်း။ | explanation — Autocorrelation |
| **Lag Features** | `y[t-1], y[t-2], …` ကဲ့သို့ အတိတ်တန်ဖိုးများကို feature အဖြစ် သုံး၍ `y[t]` ကို ခန့်မှန်းခြင်း။ | explanation — Lag Features; လက်တွေ့ဥပမာ |
| **Walk-Forward Validation** | Training data သည် အမြဲ test data ထက် အချိန်အရ အရင်ဖြစ်သော evaluation နည်းလမ်း။ Future leakage ကို တားဆီးသည်။ | explanation — Walk-Forward Validation |
| **Expanding Window** | Fold တိုင်းတွင် training set ကြီးထွားလာသော walk-forward ပုံစံ — history အားလုံး သုံးသည်။ | explanation — Walk-Forward Validation |
| **Sliding Window** | ပုံသေအရွယ် training window ကို ရှေ့ရွှေ့သော walk-forward ပုံစံ — အဟောင်း data ကို မေ့သည်။ | explanation — Walk-Forward Validation |
| **ARIMA** | AutoRegressive Integrated Moving Average — အတိတ်တန်ဖိုး (AR)၊ differencing (I)၊ အတိတ် error (MA) ပေါင်းစပ် model။ | explanation — ARIMA Intuition |
| **Persistence (Naive Baseline)** | နောက်တန်ဖိုးသည် လက်ရှိတန်ဖိုးနှင့် တူသည်ဟု ခန့်မှန်းသော အရိုးရှင်းဆုံး baseline။ | explanation — သတိထားရမည့်အချက်များ; lab exercise_1 |
| **Seasonal Naive** | ယနေ့တန်ဖိုးသည် ပြီးခဲ့သည့် cycle ၏ တူညီနေ့နှင့် တူသည်ဟု ခန့်မှန်းသော baseline။ | lab exercise_1 |
| **Simple Exponential Smoothing (SES)** | `s_t = alpha*y_t + (1-alpha)*s_{t-1}` ဖြင့် အတိတ်ကို exponentially လျော့ကျသော Weight ဖြင့် ပေါင်းစပ်ခြင်း။ | lab exercise_2 |
| **MAE** | Mean Absolute Error — absolute error များ၏ ပျမ်းမျှ။ မူရင်း unit ဖြင့် နားလည်လွယ်သည်။ | explanation — Evaluation; lab exercise_1–3 |
| **RMSE** | Root Mean Squared Error — error ကြီးများကို ပိုပြစ်ဒဏ်ပေးသော metric။ | explanation — သတိထားရမည့်အချက်များ |
| **MAPE** | Mean Absolute Percentage Error — scale-independent ဖြစ်သော်လည်း true value သုညတွင် undefined ဖြစ်သည်။ | explanation — သတိထားရမည့်အချက်များ |
| **Data Leakage** | Test set သို့မဟုတ် အနာဂတ် data ၏ အချက်အလက် training ထဲ ရောက်သွားခြင်း — performance ကို လွန်ကဲစွာ ပြသည်။ | explanation — Walk-Forward; lab exercise_3 |
| **Regime Change** | Series ၏ အပြုအမူ ရုတ်တရက် ပြောင်းလဲခြင်း (ဥပမာ pandemic ကြောင့်)။ အဟောင်း data ဖြင့် train လုပ်ထားသော model ကို ထိခိုက်စေသည်။ | explanation — သတိထားရမည့်အချက်များ; lab exercise_3 |
