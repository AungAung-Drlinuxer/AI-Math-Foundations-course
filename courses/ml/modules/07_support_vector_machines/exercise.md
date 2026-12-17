# Module 07 — Exercises

Exercise တိုင်းကို ကိုယ်တိုင်ရေးပြီး အောက်ပါ command ဖြင့် စစ်ပါ —

```bash
python3 modules/07_support_vector_machines/lab.py
```

Exercise တိုင်း အောင်မြင်လျှင် `[OK] exercise_N — ...` လိုင်း ထွက်မည်။ လေးခုလုံး အောင်မြင်လျှင် နောက်ဆုံးလိုင်းတွင် `[PASS] All 4/4 exercises passed successfully.` ထွက်မည်။ ဖော်မြူလာများနှင့် variable အဓိပ္ပာယ်များကို `explanation.md` တွင် ပြန်ကြည့်နိုင်သည်။ Standard library သာ သုံးရမည်၊ `random.Random(42)` ဖြင့် deterministic ဖြစ်ရမည်။

## Exercise 1 — margin_and_hinge

**ရည်ရွယ်ချက်** — Geometric margin နှင့် hinge loss ၏ ဂုဏ်သတ္တိများကို သုညမှ implement လုပ်ခြင်း။

**ပေးထားသော data** — `w = [3.0, 4.0]`၊ `b = -10.0`၊ အမှတ် `x = [2.0, 2.0]`။ Hinge loss စစ်ရန် `(y, f(x))` စုံတွဲများ — `(1, 1.5)`, `(1, 1.0)`, `(1, 0.5)`, `(1, 0.0)`, `(1, -1.0)`။

**implement လုပ်ရမည့်အရာ**
1. `dot(a, b)` နှင့် `norm(a)` — dot product နှင့် Euclidean norm။
2. Geometric distance `|w^T x + b| / ‖w‖` ကို တွက်ခြင်း။ `w·x + b = 4`၊ `‖w‖ = 5` ဖြစ်သဖြင့် ရလဒ် 0.8 ဖြစ်ရမည်။
3. Hinge loss `max(0, 1 - y f(x))` — အထက်ပါ စုံတွဲများအတွက် 0, 0, 0.5, 1.0, 2.0 ဖြစ်ရမည်။
4. `y f(x) ≥ 1` ဖြစ်သည့် မည်သည့်တန်ဖိုးအတွက်မဆို loss = 0 ဖြစ်ကြောင်း စစ်ခြင်း။

**အောင်မြင်မှုကို စစ်သည့် နည်းလမ်း** — Distance သည် 0.8 (tolerance 1e-12)၊ hinge loss တန်ဖိုးများ လက်တွက်နှင့် ကိုက်ညီ၊ margin ≥ 1 တွင် loss သုညဖြစ်ကြောင်း `assert` များ ဖြတ်ပြီး `[OK] exercise_1` ထွက်သည်။

## Exercise 2 — svm_subgradient_step

**ရည်ရွယ်ချက်** — Linear SVM ကို primal subgradient descent ဖြင့် သင်ယူခြင်း။

**ပေးထားသော data** — `random.Random(42)` ဖြင့် ထုတ်သော separable data — class +1 သည် `[2, 2]` ဝန်းကျင်၊ class −1 သည် `[−2, −2]` ဝန်းကျင်၊ Gaussian noise σ = 0.5၊ class တစ်ခုလျှင် အမှတ် ၂၀ (စုစုပေါင်း ၄၀)။

**implement လုပ်ရမည့်အရာ**
1. Objective `L(w,b) = (λ/2)‖w‖² + (1/n) Σ max(0, 1 − y_i(w·x_i + b))`။
2. Per-sample update — `y_i f(x_i) ≥ 1` လျှင် `w ← w − lr·λ·w` သာ၊ မဟုတ်လျှင် `w ← w − lr(λw − y_i x_i)` နှင့် `b ← b + lr·y_i`။
3. `lr = 0.01`၊ `λ = 0.01`၊ epoch 500 ဖြင့် သင်ယူခြင်း။
4. Margin width `2/‖w‖`၊ accuracy နှင့် minimum functional margin `min_i y_i f(x_i)` တွက်ခြင်း။

**အောင်မြင်မှုကို စစ်သည့် နည်းလမ်း** — Objective သည် training မတိုင်မီတန်ဖိုးထက် ငယ်ရမည်၊ separable data တွင် accuracy = 1.0၊ functional margin > 0 ဖြစ်ရမည်။ `[OK] exercise_2` ထွက်သည်။

## Exercise 3 — svm_vs_logistic_boundary

**ရည်ရွယ်ချက်** — Data တစ်ခုတည်းပေါ်တွင် SVM နှင့် logistic regression ၏ decision boundary များကို နှိုင်းယှဉ်ခြင်း။

**ပေးထားသော data** — Exercise 2 ၏ separable data အတိုင်း။

**implement လုပ်ရမည့်အရာ**
1. Exercise 2 ၏ SVM ကို ပြန်သင်ခြင်း။
2. Logistic regression — loss `log(1 + exp(−y f(x)))` ၏ gradient `−y·sigmoid(−y f)·x` ဖြင့် full-batch gradient descent (`lr = 0.1`၊ epoch 500)။ Numerically stable sigmoid သုံးရမည်။
3. Model နှစ်ခုလုံး၏ accuracy နှင့် weight vector များ၏ cosine similarity တွက်ခြင်း။
4. မှန်ကန်စွာ ခွဲခြားထားသော အမှတ်တစ်ခုတွင် logistic loss > 0 ဖြစ်ကြောင်း (hinge loss = 0 နှင့် ဆန့်ကျင်ဘက်) ပြခြင်း။

**အောင်မြင်မှုကို စစ်သည့် နည်းလမ်း** — Accuracy နှစ်ခုလုံး ≥ 0.9၊ cosine similarity > 0.9 (boundary ဦးတည်ချက် တူညီ)၊ logistic loss > 0။ `[OK] exercise_3` ထွက်သည်။

## Exercise 4 — soft_margin_c_effect

**ရည်ရွယ်ချက်** — C parameter ၏ margin width နှင့် misclassification trade-off ကို လက်တွေ့ပြခြင်း။

**ပေးထားသော data** — Exercise 2 ၏ data ပေါ်တွင် boundary အနီးရှိ outlier တစ်ခု `[-1.0, 0.5]` (label +1) ထပ်ထည့်ထားသော noisy data (n = 41)။

**implement လုပ်ရမည့်အရာ**
1. Averaged objective ၏ `λ = 1/(C·n)` ဆက်ွယ်ချက်ကို သုံး၍ C = 0.1 နှင့် C = 10 အတွက် SVM နှစ်ခု သင်ယူခြင်း (epoch 3000)။
2. Model တစ်ခုချင်း၏ margin width `2/‖w‖` နှင့် training misclassification count တွက်ခြင်း။
3. C ငယ်သော model ၏ margin ပိုကျယ်ပြီး error ပိုများကြောင်း၊ C ကြီးသော model ၏ margin ကျဉ်းပြီး error နည်းကြောင်း ပြခြင်း။

**အောင်မြင်မှုကို စစ်သည့် နည်းလမ်း** — `width(C=0.1) > width(C=10)` နှင့် `errors(C=0.1) > errors(C=10)` ဖြစ်ရမည်။ `[OK] exercise_4` နှင့် `[PASS] All 4/4 exercises passed successfully.` ထွက်သည်။
