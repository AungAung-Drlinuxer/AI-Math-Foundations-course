# Module 04 — Exercises

ဤ exercise ၄ ခုသည် [lab.py](lab.py) ၏ `exercise_1` … `exercise_4` function များနှင့် တစ်ခုချင်း ကိုက်ညီသည်။ Standard library သာ သုံးရမည်။ အဖြေများကို [solution.md](solution.md) တွင် ကြည့်နိုင်သည်။

## Exercise 1 — distance_metrics

**ရည်ရွယ်ချက်** — Euclidean (L2), Manhattan (L1), cosine distance တို့ကို သုညမှ implement လုပ်ပြီး လက်ဖြင့်တွက်ထားသော တန်ဖိုးများနှင့် စစ်ဆေးရန်။

**ပေးထားသည့် data** — Vector အတွဲများ — `(3,4)` နှင့် `(0,0)`၊ `(1,0)` နှင့် `(0,1)`၊ `(1,2)` နှင့် `(2,4)` (parallel)၊ zero vector `(0,0)` နှင့် `(2,4)`။

**implement လုပ်ရမည့်အရာ**

1. `l2_distance(a, b)` — `√Σ(ai−bi)²`။
2. `l1_distance(a, b)` — `Σ|ai−bi|`။
3. `cosine_distance(a, b)` — `1 − (a·b)/(‖a‖‖b‖)`၊ norm သုညဖြစ်လျှင် 1.0 ပြန်ပေးသည်။

**အောင်မြင်မှုကို စစ်သည့် နည်းလမ်း** — `L2((3,4),(0,0)) = 5`၊ `L1 = 7`၊ `L2((1,0),(0,1)) = √2`၊ orthogonal vector ၏ cosine distance = 1၊ parallel vector ၏ cosine distance = 0၊ zero vector guard = 1 ဖြစ်ရမည်။ အားလုံး `1e-12` tolerance ဖြင့် စစ်သည်။

## Exercise 2 — knn_predict

**ရည်ရွယ်ချက်** — k=3 majority vote၊ tie handling နှင့် KNN regression ၏ average ကို tiny 2D set ပေါ်တွင် စစ်ဆေးရန်။

**ပေးထားသည့် data** — Class 0 point `(0,0), (1,0), (0,1)`၊ class 1 point `(5,5), (6,5), (5,6)`။ Query `(0.4, 0.2)` နှင့် `(5.2, 5.4)`။ Tie အတွက် point `(0,0)` class 0 နှင့် `(2,0)` class 1၊ query `(0.9, 0)`၊ k=2။ Regression target `[10, 20, 30, 100, 110, 120]`။

**implement လုပ်ရမည့်အရာ**

1. Query မှ point တိုင်းသို့ distance တွက်ပြီး sort လုပ်ကာ အနီးဆုံး k ခု၏ index ပြန်ပေးသော function။
2. Majority vote classifier — မဲတူလျှင် အနီးဆုံး tied neighbor ၏ class ကို ရွေးသည်။
3. KNN regressor — neighbor တန်ဖိုးများ၏ ပျမ်းမျှ။

**အောင်မြင်မှုကို စစ်သည့် နည်းလမ်း** — `(0.4,0.2)` ၏ အနီးဆုံး ၃ ခုသည် index `[0,1,2]` ဖြစ်ရမည်၊ vote သည် class 0။ `(5.2,5.4)` သည် class 1။ k=2 tie တွင် class 0 (အနီးဆုံး neighbor ၏ class) ရရမည်။ Regression ပျမ်းမျှသည် 20.0 ဖြစ်ရမည်။

## Exercise 3 — k_sweep

**ရည်ရွယ်ချက်** — Noisy data ပေါ်တွင် k=1 မှ 7 အထိ sweep လုပ်ပြီး overfitting နှင့် generalization ကို မြင်သာစေရန်။

**ပေးထားသည့် data** — `random.Random(42)` ဖြင့် class 0 center (0,0)၊ class 1 center (2,2)၊ standard deviation 1.2 ရှိ sample ၁၂၀ ခု (class တစ်ခုလျှင် ၆၀)၊ 80/20 train/test split။ Center နီး၍ noise များသဖြင့် class များ ထပ်နေသည်။

**implement လုပ်ရမည့်အရာ**

1. k တစ်ခုချင်းအတွက် train prediction နှင့် test prediction ထုတ်သည်။
2. Train accuracy နှင့် test accuracy ကို ဇယားအဖြစ် print လုပ်သည်။

**အောင်မြင်မှုကို စစ်သည့် နည်းလမ်း** — k=1 ၏ train accuracy သည် အတိအကျ 1.0 ဖြစ်ရမည် (memorization)။ Test accuracy အကောင်းဆုံးသည် k=1 ၏ test accuracy ထက် မငယ်ရ။ k ≥ 2 ၏ train accuracy အနည်းဆုံးတစ်ခုသည် k=1 ထက် မကြီးရ။

## Exercise 4 — standardize_effect

**ရည်ရွယ်ချက်** — Feature scale ကွာခြားမှုက KNN ၏ neighbor ရွေးချယ်မှုကို မည်သို့ လွှမ်းမိုးကြောင်းနှင့် standardization က မည်သို့ ပြင်ဆင်ပေးကြောင်း ပြသရန်။

**ပေးထားသည့် data** — Feature နှစ်ခု — income (scale 20–82) နှင့် score (scale 0.05–0.95)။ Class 1 point `(20,0.90), (21,0.85), (22,0.95)`၊ class 0 point `(80,0.10), (81,0.15), (82,0.05)`။ Query `(79, 0.92)` — score အရ class 1 ဖြစ်သင့်သည်။

**implement လုပ်ရမည့်အရာ**

1. `standardize(X)` — feature တစ်ခုချင်း၏ mean နှင့် population standard deviation တွက်ပြီး z-score ပြောင်းသည်။
2. Query ကို train ၏ mean/std ဖြင့်သာ ပြောင်းသည် (leakage မရှိစေရန်)။
3. Unscaled နှင့် scaled KNN (k=3) ၏ neighbor index စာရင်းနှင့် prediction ကို နှိုင်းယှဉ်သည်။

**အောင်မြင်မှုကို စစ်သည့် နည်းလမ်း** — Unscaled neighbor သည် `[3,4,5]` (income နီးသော class 0 များ) ဖြစ်ရမည်၊ prediction 0 (မှား)။ Scaled neighbor စာရင်းသည် unscaled နှင့် မတူရ၊ prediction 1 (မှန်) ဖြစ်ရမည်။