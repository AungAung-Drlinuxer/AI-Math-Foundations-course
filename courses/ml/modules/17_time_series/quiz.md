# Module 17 — Quiz

ရွေးချယ်ဖြေ မေးခွန်း ၆ ခု။ အဖြေမှန် တစ်ခုသာ ရှိသည်။

**မေးခွန်း 1။** Time series data အတွက် random train/test split သည် ဘာကြောင့် မသင့်တော်သနည်း။

- A. Sample အရေအတွက် နည်းသွားသောကြောင့်
- B. အနာဂတ် sample များ training ထဲ ရောက်သွားပြီး future leakage ဖြစ်သောကြောင့်
- C. Random split သည် တွက်ချက်မှု ကြာမြင့်သောကြောင့်
- D. Test set တွင် seasonality မပါဝင်တော့သောကြောင့်

**အဖြေ — B။** Time series တွင် sample များသည် အချိန်အလိုက် ဆက်စပ်နေသည်။ Random split က အနာဂတ် data ကို training ထဲ ထည့်လိုက်သဖြင့် model သည် အဖြေကို ကြိုမြင်ထားသကဲ့သို့ ဖြစ်ကာ performance ကို လွန်ကဲစွာ ခန့်မှန်းမိသည်။

**မေးခွန်း 2။** Lag feature ဖန်တီးရာတွင် target alignment ၏ စည်းမျဉ်း မှန်ကန်သည့်အချက်မှာ အဘယ်နည်း။

- A. Target သည် အချိန် t ဖြစ်ပြီး feature အားလုံးသည် t-1 သို့မဟုတ် ယင်းမတိုင်မီ ဖြစ်ရမည်
- B. Target နှင့် feature နှစ်ခုစလုံး အချိန် t ၏ တန်ဖိုး ဖြစ်ရမည်
- C. Feature သည် အနာဂတ် t+1 တန်ဖိုးကို သုံးရမည်
- D. Target သည် series တစ်ခုလုံး၏ ပျမ်းမျှ ဖြစ်ရမည်

**အဖြေ — A။** အချိန် t ၏ တန်ဖိုးကို feature အဖြစ် ထည့်မိလျှင် perfect predictor ရသော်လည်း model သည် လုံးဝ အသုံးမဝင်တော့။ ဤ target alignment trap သည် time series feature engineering တွင် အဖြစ်အများဆုံး bug ဖြစ်သည်။

**မေးခွန်း 3။** Series `[100, 102, 106, 112, 120]` ကို differencing နှစ်ကြိမ် လုပ်လျှင် ရလဒ်မှာ အဘယ်နည်း။

- A. `[2, 4, 6, 8]`
- B. `[2, 2, 2]`
- C. `[100, 102, 106]`
- D. `[0, 0, 0, 0]`

**အဖြေ — B။** ပထမ differencing က `[2, 4, 6, 8]` ရသည် (linear trend ကျန်ဆဲ)။ ဒုတိယ differencing က `[2, 2, 2]` ရပြီး ကိန်းသေ ဖြစ်သွားသဖြင့် stationary ဖြစ်သည်။ မူရင်း series တွင် quadratic trend ရှိသောကြောင့် နှစ်ကြိမ် လိုအပ်ခြင်း ဖြစ်သည်။

**မေးခွန်း 4။** Simple Exponential Smoothing `s_t = alpha*y_t + (1-alpha)*s_{t-1}` တွင် alpha ကို ငယ်စေလျှင် မည်သို့ ဖြစ်သနည်း။

- A. Smoothing ပိုအားနည်းပြီး raw series နှင့် ပိုနီးကပ်လာသည်
- B. အတိတ်တန်ဖိုးများကို ပိုမို အလေးထားသဖြင့် smoothing ပိုအားကောင်းလာသည်
- C. Forecast error အမြဲတမ်း သုည ဖြစ်သွားသည်
- D. Seasonality ကို အလိုအလျောက် ဖယ်ရှားပေးသည်

**အဖြေ — B။** Alpha ငယ်လျှင် `(1-alpha)` ကြီးသဖြင့် အဟောင်း smoothed value ၏ Weight ပိုကြီးလာသည်။ Noise ပိုဖယ်ရှားနိုင်သော်လည်း အပြောင်းအလဲအသစ်ကို တုံ့ပြန်မှု နှေးသွားသည်။ Lab exercise_2 တွင် alpha 0.1 ၏ std သည် alpha 0.9 ထက် များစွာ ငယ်ကြောင်း တွေ့ရသည်။

**မေးခွန်း 5။** Series `[10, 12, 11, 13]` အတွက် persistence baseline (ယခင်တန်ဖိုးကို ခန့်မှန်းချက်အဖြစ် သုံးခြင်း) ၏ MAE မှာ အဘယ်နည်း။

- A. 1.0
- B. 1.5
- C. 1.67 (5/3)
- D. 2.0

**အဖြေ — C။** ခန့်မှန်းချက်များမှာ `[10, 12, 11]` ဖြစ်ပြီး true value များမှာ `[12, 11, 13]` ဖြစ်သည်။ Absolute error များမှာ 2, 1, 2 ဖြစ်၍ ပေါင်းလဒ် 5 ကို 3 ဖြင့် စားလျှင် 5/3 ≈ 1.67 ရသည်။

**မေးခွန်း 6။** Expanding window နှင့် sliding window walk-forward validation ၏ ကွာခြားချက် မှန်ကန်သည့်အချက်မှာ အဘယ်နည်း။

- A. Expanding window သည် test data ကိုပါ training တွင် သုံးသည်
- B. Sliding window တွင် training set ကြီးထွားလာပြီး expanding တွင် ပုံသေအရွယ် ဖြစ်သည်
- C. Expanding window တွင် training set ကြီးထွားလာပြီး sliding window တွင် ပုံသေအရွယ် window ရွှေ့သည်
- D. နှစ်ခုစလုံးသည် random split ၏ ပုံစံကွဲများ ဖြစ်သည်

**အဖြေ — C။** Expanding window သည် history အားလုံးကို သုံး၍ fold တိုင်းတွင် training set ကြီးထွားစေသည်။ Sliding window သည် ပုံသေအရွယ် window ကို ရှေ့ရွှေ့ကာ အဟောင်း data ကို ဖယ်သည်။ အဟောင်း data ဆက်လက် အသုံးဝင်လျှင် expanding၊ regime ပြောင်းလဲလျှင် sliding ကို ရွေးရမည်။ နှစ်ခုစလုံးတွင် train သည် အမြဲ test ထက် အရင် ဖြစ်သည်။
