# Module 11 — Exercises

Exercise တိုင်းကို ကိုယ်တိုင်ရေးပြီး အောက်ပါ command ဖြင့် စစ်ပါ —

```bash
python3 modules/11_feature_selection/lab.py
```

Exercise တိုင်း အောင်မြင်လျှင် `[OK] exercise_N — ...` လိုင်း ထွက်မည်။ လေးခုလုံး အောင်မြင်လျှင် နောက်ဆုံးလိုင်းတွင် `[PASS] All 4/4 exercises passed successfully.` ထွက်မည်။ ဖော်မြူလာများနှင့် variable အဓိပ္ပာယ်များကို `explanation.md` တွင် ပြန်ကြည့်နိုင်သည်။ Lab ၏ synthetic data တွင် column ၆ ခု ပါသည် — `signal_a`, `signal_b`, `duplicate_a` (signal_a ၏ near-copy), `constant_col` (near-constant), `noise_a`, `noise_b`။ Label သည် `2*a − 1.5*b + noise > 0` ဖြစ်သည်။

## Exercise 1 — variance_filter

**ရည်ရွယ်ချက်** — Near-constant feature များကို variance threshold ဖြင့် ဖယ်ထုတ်သော filter method ကို သုညမှ implement လုပ်ရန်။

**ပေးထားသော data** — `make_data()` မှ row ၁၂၀၊ column ၆ ခု။ `constant_col` သည် sample ၁% ခန့်တွင်သာ 0.05 ဖြစ်ပြီး ကျန်တွင် 0.0 ဖြစ်သည်။

**implement လုပ်ရမည့်အရာ**
1. `variance(xs)` — population variance `mean((x − mean(x))²)` ကို တွက်ပါ။
2. `variance_filter(X, threshold=0.01)` — column တိုင်း၏ variance တွက်ပြီး threshold ထက်ကြီးသော column ကို kept၊ ကျန်ကို dropped စာရင်းထဲ ထည့်ပါ။

**အောင်မြင်မှုကို စစ်သည့် နည်းလမ်း** — `lab.py` ၏ `exercise_1` တွင် `dropped == [3]` (constant_col သာ)၊ `kept == [0, 1, 2, 4, 5]` ဖြစ်ကြောင်း assert ဖြင့် စစ်သည်။ Variance တန်ဖိုးတိုင်းကို print လုပ်ပြီး `[OK] exercise_1` ထွက်ရမည်။

## Exercise 2 — correlation_filter

**ရည်ရွယ်ချက်** — Pearson correlation matrix တည်ဆောက်ပြီး redundant pair မှ feature တစ်ခုကို ဖယ်သော filter ကို implement လုပ်ရန်။

**ပေးထားသော data** — Exercise 1 ၏ data ပင်။ `duplicate_a = signal_a + N(0, 0.05)` ဖြစ်သဖြင့် correlation 0.99 ကျော် ရှိသည်။

**implement လုပ်ရမည့်အရာ**
1. `pearson(x, y)` — covariance ကို standard deviation နှစ်ခု၏ မြှောက်လဒ်ဖြင့် စားပါ။ Variance သုည column အတွက် 0.0 ပြန်ပါ။
2. `correlation_filter(X, threshold=0.9)` — pair တိုင်း၏ |r| ကို စစ်ပြီး threshold ကျော်လျှင် နောက်ကျသော column ကို ဖယ်ပါ။ ဖယ်ပြီးသား column နှင့် ထပ်မနှိုင်းပါနှင့်။

**အောင်မြင်မှုကို စစ်သည့် နည်းလမ်း** — `exercise_2` တွင် `pearson(signal_a, duplicate_a) >= 0.9`၊ `dropped == [2]`၊ signal column နှစ်ခု ကျန်ကြောင်း၊ ကျန် pair အားလုံး |r| < 0.9 ဖြစ်ကြောင်း စစ်သည်။ Threshold ကို 0.999999 တိုးလိုက်လျှင် duplicate ပြန်ပါလာကြောင်း (threshold behavior) လည်း စစ်သည်။

## Exercise 3 — forward_selection

**ရည်ရွယ်ချက်** — Cross-validation score ကို အများဆုံး တိုးစေသော feature ကို တစ်ဆင့်ချင်း ထည့်သော greedy wrapper method ကို implement လုပ်ရန်။

**ပေးထားသော data** — Exercise 1 ၏ data ပင်။ Scorer အဖြစ် nearest centroid classifier ၏ 3-fold CV accuracy ကို သုံးသည် (`cv_accuracy` ကို lab တွင် ပေးထားသည်)။

**implement လုပ်ရမည့်အရာ**
1. Selected set အလွတ်မှ စပါ။ Empty set ၏ score သည် majority-class baseline ဖြစ်သည်။
2. အဆင့်တိုင်းတွင် မပါသေးသော feature တစ်ခုချင်းစီကို ထည့်ကြည့်ပြီး CV score အမြင့်ဆုံးကို ရွေးပါ။
3. Score တိုးမှု `min_gain = 0.01` အောက် ရောက်လျှင် ရပ်ပါ။

**အောင်မြင်မှုကို စစ်သည့် နည်းလမ်း** — `exercise_3` တွင် selected set သည် feature ၂ ခုသာ ရှိရမည်၊ `signal_b` ပါရမည်၊ `signal_a` နှင့် `duplicate_a` ထဲမှ တစ်ခုတည်း ပါရမည် (redundant copy နှစ်ခုလုံး မပါရ)၊ noise/constant column မပါရ။ Selected subset ၏ CV score ≥ 0.8 ဖြစ်ပြီး full-feature score ထက် 0.05 ထက်ပို၍ မဆိုးရ။

## Exercise 4 — permutation_importance

**ရည်ရွယ်ချက်** — Feature column ကို shuffle လုပ်၍ score drop မှ importance တွက်သော model-agnostic နည်းကို implement လုပ်ရန်။ Correlated masking ကို ရှောင်ရန် exercise 2 ၏ filter ဖြင့် duplicate ကို အရင် ဖယ်ရမည်။

**ပေးထားသော data** — Exercise 2 ၏ kept column များ (duplicate_a ဖယ်ပြီး)။ Train/validation split 80/20 ကို `random.Random(42)` ဖြင့် လုပ်သည်။

**implement လုပ်ရမည့်အရာ**
1. Train ပေါ်တွင် nearest centroid fit လုပ်ပြီး validation accuracy baseline မှတ်ပါ။
2. Feature တစ်ခုချင်းစီအတွက် validation column ကို ၁၀ ကြိမ် shuffle ပြီး accuracy drop ၏ ပျမ်းမျှကို importance အဖြစ် သတ်မှတ်ပါ။
3. Shuffle သည် column တစ်ခုတည်းကိုသာ လုပ်ရမည် — row အစဉ် မပြောင်းရ။

**အောင်မြင်မှုကို စစ်သည့် နည်းလမ်း** — `exercise_4` တွင် baseline ≥ 0.75၊ `signal_a` ၏ importance > 0.1 ဖြစ်ပြီး noise feature နှစ်ခုထက် ကြီးရမည်၊ `signal_b` သည်လည်း noise ထက် ကြီးရမည်၊ noise importance ၏ အမြင့်ဆုံး < 0.05 ဖြစ်ရမည်။ `[OK] exercise_4` နှင့် `[PASS] All 4/4 exercises passed successfully.` ထွက်လျှင် ပြီးဆုံးသည်။