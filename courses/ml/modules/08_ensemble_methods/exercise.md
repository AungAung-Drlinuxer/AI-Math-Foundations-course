# Module 08 — Exercises

Exercise တိုင်းကို ကိုယ်တိုင်ရေးပြီး အောက်ပါ command ဖြင့် စစ်ပါ —

```bash
python3 modules/08_ensemble_methods/lab.py
```

Exercise တိုင်း အောင်မြင်လျှင် `[OK] exercise_N — ...` လိုင်း ထွက်မည်။ လေးခုလုံး အောင်မြင်လျှင် နောက်ဆုံးလိုင်းတွင် `[PASS] All 4/4 exercises passed successfully.` ထွက်မည်။ ဖော်မြူလာများနှင့် variable အဓိပ္ပာယ်များကို `explanation.md` တွင် ပြန်ကြည့်နိုင်သည်။ Standard library သာ သုံးရမည်၊ `random.Random(42)` ဖြင့် deterministic ဖြစ်ရမည်။

## Exercise 1 — bootstrap_sample

**ရည်ရွယ်ချက်** — Bagging ၏ အခြေခဖြစ်သော bootstrap resampling ကို သုညမှ implement လုပ်ခြင်း။

**ပေးထားသော data** — `list(range(100))` (အမှတ် ၁၀၀ ပါသော dataset)။

**implement လုပ်ရမည့်အရာ**
1. `random.Random(42)` ဖြင့် with replacement ဆွဲထုတ်ခြင်း — `rng.randrange(n)` ကို n ကြိမ် ခေါ်ခြင်း။
2. Sample size သည် n နှင့် တူကြောင်း၊ duplicate ရှိကြောင်း (unique < n) စစ်ခြင်း။
3. Unique fraction ကို တွက်ပြီး 0.5–0.8 အတွင်း ရှိကြောင်း (သီအိုရီ 63.2% အနီး) စစ်ခြင်း။
4. Seed တူညီသော run နှစ်ခု၏ sample တူညီကြောင်း (reproducibility) စစ်ခြင်း။

**အောင်မြင်မှုကို စစ်သည့် နည်းလမ်း** — `len(sample) == n`၊ `unique < n`၊ `0.5 ≤ unique/n ≤ 0.8` နှင့် seeded run နှစ်ခု တူညီကြောင်း `assert` များ ဖြတ်ပြီး `[OK] exercise_1` ထွက်သည်။

## Exercise 2 — bagging_variance

**ရည်ရွယ်ချက်** — Noisy predictor များကို average လုပ်ခြင်းက variance လျော့ကြောင်း တွက်ပြခြင်း။

**ပေးထားသော data** — အမှန်တန်ဖိုး 5.0၊ noise σ = 1.0 ရှိသော predictor ၁၀ ခု။ Trial ၄၀၀ ကြိမ် ထပ်ခါစမ်းသပ်ခြင်း (`random.Random(42)`)။

**implement လုပ်ရမည့်အရာ**
1. Trial တိုင်းတွင် `5.0 + rng.gauss(0, 1)` predictor ၁၀ ခု ထုတ်ခြင်း။
2. Single predictor (ပထမတစ်ခု) နှင့် bagged average (၁၀ ခု၏ mean) ကို မှတ်တမ်းတင်ခြင်း။
3. Trial များအပေါ်တွင် variance နှစ်ခု တွက်ခြင်း — `var = Σ(v − mean)² / N`။
4. Bagged variance သည် single variance ၏ တစ်ဝက်အောက် ငယ်ကြောင်းနှင့် သီအိုရီတန်ဖိုး `σ²/N = 0.1` အနီး (±0.05) ရှိကြောင်း စစ်ခြင်း။

**အောင်မြင်မှုကို စစ်သည့် နည်းလမ်း** — `var_bag < var_single / 2` နှင့် `|var_bag − 0.1| < 0.05` ဖြတ်ပြီး `[OK] exercise_2` ထွက်သည်။ Variance reduction factor ကို print လုပ်သည်။

## Exercise 3 — random_forest_tiny

**ရည်ရွယ်ချက်** — Depth-2 tree ၅ ခု၏ majority vote သည် single tree ထက် မနိမ့်ကြောင်း ပြခြင်း။

**ပေးထားသော data** — `random.Random(42)` ဖြင့် ထုတ်သော overlapping class နှစ်ခု — class +1 သည် `[1, 1]` ဝန်းကျင်၊ class −1 သည် `[−1, −1]` ဝန်းကျင်၊ Gaussian noise σ = 1.8၊ class တစ်ခုလျှင် အမှတ် ၄၀ (စုစုပေါင်း ၈၀)။ Class များ ထပ်နေသဖြင့် perfect separation မရှိပါ။

**implement လုပ်ရမည့်အရာ**
1. Gini impurity ဖြင့် best split ရှာသော depth-limited decision tree (depth 2)။
2. Full data ပေါ်တွင် single tree တစ်ခု သင်ပြီး accuracy တွက်ခြင်း။
3. Bootstrap sample ၅ ခု ဆွဲပြီး split တိုင်းတွင် feature `sqrt(n_features)` ခုသာ random ရွေးသော tree ၅ ခု သင်ခြင်း။
4. အမှတ်တိုင်းအတွက် tree ၅ ခု၏ vote ကို `collections.Counter` ဖြင့် ပေါင်းပြီး majority class ရွေးခြင်း။

**အောင်မြင်မှုကို စစ်သည့် နည်းလမ်း** — Forest accuracy ≥ single tree accuracy ဖြစ်ရမည်။ Member accuracy များနှင့် forest accuracy ကို print လုပ်ပြီး `[OK] exercise_3` ထွက်သည်။

## Exercise 4 — adaboost_stumps

**ရည်ရွယ်ချက်** — AdaBoost ၏ sample weight update ကို သုညမှ implement လုပ်ပြီး exponential loss bound ကျဆင်းပုံ စစ်ခြင်း။

**ပေးထားသော data** — Overlapping class data (class တစ်ခုလျှင် ၄၀၊ mean ±1၊ σ = 2.0၊ `random.Random(7)`)။ Stump တစ်ခုတည်းဖြင့် ပြီးပြည့်စုံစွာ ခွဲ၍မရပါ။

**implement လုပ်ရမည့်အရာ**
1. Weighted decision stump — feature တိုင်း၊ threshold တိုင်း၊ polarity ±1 တိုင်းအတွက် weighted error ရှာပြီး အကောင်းဆုံး split ရွေးခြင်း။
2. Weight `w_i = 1/n` မှ စပြီး round ၁၀ ဆင့် run ခြင်း — weighted error `err`၊ `alpha = 0.5·ln((1−err)/err)`၊ weight update `w_i ← w_i·exp(−alpha·y_i·h(x_i))`၊ normalize။
3. Round တိုင်းတွင် exponential loss bound `Π Z_t` (`Z_t = 2√(err(1−err))`) နှင့် ensemble training error မှတ်တမ်းတင်ခြင်း။
4. Bound သည် round တိုင်း တင်းကျပ်စွာ ကျဆင်းကြောင်းနှင့် နောက်ဆုံး training error သည် round 1 ထက် ငယ်ကြောင်း စစ်ခြင်း။

**အောင်မြင်မှုကို စစ်သည့် နည်းလမ်း** — Round တိုင်းအတွက် `bounds[t] < bounds[t−1]`၊ `errors[-1] < errors[0]` ဖြတ်ပြီး `[OK] exercise_4` နှင့် `[PASS] All 4/4 exercises passed successfully.` ထွက်သည်။
