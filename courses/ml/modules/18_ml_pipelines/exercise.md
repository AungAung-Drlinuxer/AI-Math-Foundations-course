# Module 18 — Exercises

ဤ exercise ၄ ခုသည် `lab.py` ထဲရှိ `exercise_1()` … `exercise_4()` function များနှင့် တိုက်ရိုက် ကိုက်ညီသည်။ Course root (`courses/ml`) မှ `python3 modules/18_ml_pipelines/lab.py` ဖြင့် run ရမည်။ Standard library သာ သုံးရမည်ဖြစ်ပြီး random လိုအပ်လျှင် `random.Random(42)` ကဲ့သို့သော seeded instance ကိုသာ သုံးရမည်။

## Exercise 1 — pipeline_fit_transform

**ရည်ရွယ်ချက်** — fit/transform/predict contract ရှိသော Pipeline ကို သုညမှ တည်ဆောက်ပြီး fit သည် train ပေါ်တွင်သာ ဖြစ်ကြောင်း သက်သေပြရန်။

**ပေးထားသော data** — `make_dataset(seed=42)` — numeric feature နှစ်ခု (scale ကွာခြားကြီး: 0–10 နှင့် 1000–5000)၊ row ၁၆၀၊ target `y = 3*a + 0.002*b + noise(σ=0.5)`။ Train ၁၂၀ row၊ test ၄၀ row။

**Implement လုပ်ရမည့်အချက်** —

1. `StandardScaler` — `fit(X)` က column mean/std တွက် (std သုညလျှင် 1.0)၊ `transform(X)` က `(v - mean) / std`။
2. `RidgeModel` — gradient descent ဖြင့် L2-penalized linear regression (`fit(X, y)`, `predict(X)`)။
3. `Pipeline` — steps list ၏ နောက်ဆုံးမှလွဲ၍ transformer အားလုံးကို fit တွင် `fit_transform`၊ predict တွင် `transform` သာ ခေါ်သည်။

**အောင်မြင်မှုကို စစ်သည့် နည်းလမ်း** — Scaler ၏ fitted mean သည် train row များ၏ mean နှင့် 1e-12 အတွင်း တူရမည်။ Full-data mean နှင့် ကွာရမည် (col 2 တွင် ကွာခြားချက် 1.0 ထက်ကြီး)။ `predict` ခေါ်ပြီးနောက် fitted mean မပြောင်းရ (refit မရှိ)။ Test RMSE သည် 2.0 အောက် ဖြစ်ရမည်။ `lab.py` ၏ `exercise_1()` တွင် စစ်သည်။

## Exercise 2 — column_transformer_sim

**ရည်ရွယ်ချက်** — Numeric နှင့် categorical column များကို branch ခွဲ preprocessing လုပ်ပြီး feature matrix တစ်ခုအဖြစ် ပေါင်းစပ်တတ်ရန်။

**ပေးထားသော data** — Row ၄ ခု — `[age, income, city, plan]`။ City တန်ဖိုးများမှာ yangon, mandalay, bago။ Plan မှာ basic/pro။

**Implement လုပ်ရမည့်အချက်** —

1. `ColumnTransformerSim(numeric_idx, categorical_idx)` — numeric branch တွင် StandardScaler၊ categorical branch တွင် one-hot encoding။
2. `fit` တွင် train row မှ category list ကိုသာ မှတ်သည်။
3. `transform` တွင် scaled numeric + one-hot block များကို ဘေးချင်းယှဉ် ပေါင်းစပ်သည်။
4. Unknown category အတွက် zero vector ထုတ်သည် (`handle_unknown="ignore"` ၏ သဘော)။

**အောင်မြင်မှုကို စစ်သည့် နည်းလမ်း** — Combined matrix သည် 4 row × 7 col (scaled numeric 2 + city 3 + plan 2) ဖြစ်ရမည်။ One-hot group တိုင်း၏ ပေါင်းလဒ် 1.0 ဖြစ်ရမည်။ Scaled column များ၏ mean သုည ဖြစ်ရမည်။ မမြင်ဖူးသော city "taunggyi" အတွက် one-hot block သည် `[0, 0, 0]` ဖြစ်ပြီး crash မဖြစ်ရ။ `exercise_2()` တွင် စစ်သည်။

## Exercise 3 — leakage_free_preprocessing

**ရည်ရွယ်ချက်** — Preprocessing ကို data အားလုံးပေါ် fit လုပ်ခြင်း (leaky) နှင့် fold တိုင်း၏ train ပေါ်သာ fit လုပ်ခြင်း (clean) ၏ CV score ကွာခြားချက်ကို ပြရန်။

**ပေးထားသော data** — Group ၂၀ ခု × row ၅ ခု။ `y = group_effect + noise(σ=3)`၊ group effect ကို `random.Random(42)` ဖြင့် uniform(-10, 10) မှ ထုတ်သည်။ Preprocessing မှာ target (mean) encoding — group တိုင်း၏ y ပျမ်းမျှကို feature အဖြစ် သုံးခြင်း။

**Implement လုပ်ရမည့်အချက်** —

1. 5-fold CV (`random.Random(7)` ဖြင့် shuffle)။
2. Leaky path — encoding mapping ကို row အားလုံး (test အပါအဝင်) မှ တွက်သည်။ Test row တစ်ခုစီ၏ y ကိုယ်တိုင် ၎င်း၏ feature value ထဲ ပါဝင်နေသည်။
3. Clean path — mapping ကို fold ၏ train row မှသာ တွက်သည်။
4. RidgeModel ဖြင့် fit/predict လုပ်ပြီး fold တိုင်း၏ RMSE ပျမ်းမျှကို နှိုင်းယှဉ်သည်။

**အောင်မြင်မှုကို စစ်သည့် နည်းလမ်း** — Leaky CV RMSE သည် clean ထက် ငယ်ရမည် (optimistic)။ ကွာခြားချက်သည် 0.3 ထက် ကြီးရမည် — leakage ၏ သက်ရောက်မှု material ဖြစ်ကြောင်း သက်သေ။ `exercise_3()` တွင် စစ်သည်။

## Exercise 4 — pipeline_reproducibility

**ရည်ရွယ်ချက်** — Seed တူညီသော pipeline run နှစ်ခုသည် byte-wise တူညီသော prediction ထုတ်ကြောင်းနှင့် run fingerprint ဖြင့် reproducibility ကို စစ်တတ်ရန်။

**ပေးထားသော data** — Exercise 1 ၏ dataset (seed=42)။ Split shuffle အတွက် run seed (42 သို့မဟုတ် 7)။

**Implement လုပ်ရမည့်အချက်** —

1. `run_seeded_pipeline(seed)` — dataset တည်ဆောက်၊ seeded shuffle ဖြင့် 120/40 split၊ Pipeline fit/predict။
2. Run fingerprint — seed, weights, bias, scaler means, predictions အားလုံးပါသော dict ကို `json.dumps(sort_keys=True)` ဖြင့် serialize ပြီး `hashlib.sha256` တွက်သည်။
3. Seed 42 ဖြင့် နှစ်ကြိမ်၊ seed 7 ဖြင့် တစ်ကြိမ် run သည်။

**အောင်မြင်မှုကို စစ်သည့် နည်းလမ်း** — Run A နှင့် B ၏ prediction JSON string တူရမည် (byte-wise identical)။ SHA-256 fingerprint တူရမည်။ Seed 7 ၏ run C fingerprint သည် ကွဲပြားရမည် (split ပြောင်းသောကြောင့်)။ `exercise_4()` တွင် စစ်သည်။
