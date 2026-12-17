# Module 12 — Exercises

Lab ကို course root (`courses/ml`) မှ run ရမည် —

```bash
python3 modules/12_model_evaluation/lab.py
```

Exercise တိုင်းအောင်မြင်လျှင် `[OK] exercise_N — ...` လိုင်း ထွက်ပြီး နောက်ဆုံးလိုင်းမှာ `[PASS] All 4/4 exercises passed successfully.` ဖြစ်ရမည်။ Standard library သာ သုံးရမည်။ Randomness အားလုံး `random.Random(42)` ဖြင့် deterministic ဖြစ်ရမည်။

## Exercise 1 — confusion_metrics_full

**ရည်ရွယ်ချက်** — Confusion matrix မှ classification metric လေးခုကို သုညမှ တွက်တတ်ရန်။

**ပေးထားသော data** — Sample ၁၀ ခု။ `y_true = [1,1,1,1,1,1,0,0,0,0]`၊ `y_pred = [1,1,1,1,0,0,1,0,0,0]`။ ထို့ပြင် imbalance စမ်းသပ်ရန် `[0]*99 + [1]` နှင့် always-negative prediction `[0]*100`။

**implement လုပ်ရမည့်အရာ** —
1. `confusion_counts(y_true, y_pred)` → `(tp, tn, fp, fn)`။
2. `accuracy` = (TP+TN)/total၊ `precision` = TP/(TP+FP)၊ `recall` = TP/(TP+FN)၊ `f1_score` = 2PR/(P+R)။ Denominator သုည ဖြစ်လျှင် 0.0 ပြန်ရမည်။
3. လက်တွက်တန်ဖိုးများဖြင့် assert စစ်ရမည် — TP=4, TN=3, FP=1, FN=2၊ accuracy=0.7၊ precision=0.8၊ recall=2/3၊ F1=8/11။
4. Always-negative classifier ၏ accuracy=0.99 နှင့် recall=0.0 ကို ပြရမည်။

**အောင်မြင်မှုစစ်နည်း** — `[OK] exercise_1 — confusion_metrics_full: accuracy/precision/recall/F1 match hand values` ထွက်ရမည်။ Formula အဓိပ္ပာယ်များကို `explanation.md` ၏ Classification Metrics အပိုင်းတွင် ကြည့်ပါ။

## Exercise 2 — roc_auc_from_scratch

**ရည်ရွယ်ချက်** — Rank-based AUC (Mann–Whitney U) ကို သုညမှ တွက်တတ်ရန်နှင့် threshold sweep နည်းဖြင့် cross-check လုပ်တတ်ရန်။

**ပေးထားသော data** — `y = [1,1,0,0]` နှင့် score သုံးမျိုး — perfect `[0.9,0.8,0.4,0.1]`၊ inverted `[0.1,0.2,0.7,0.9]`၊ tied `[0.5,0.5,0.5,0.5]`။ ထို့ပြင် `random.Random(42)` ဖြင့် score ထုတ်သော sample ၄၀၀ (positive ၂၀၀၊ negative ၂၀၀)။

**implement လုပ်ရမည့်အရာ** —
1. `roc_auc_rank(y_true, y_scores)` — score ငယ်စဉ်ကြီးလိုက် စီပြီး tied score များကို average rank ပေးပါ။ Positive များ၏ rank ပေါင်းလဒ်မှ `n_pos(n_pos+1)/2` နုတ်ပြီး `n_pos · n_neg` ဖြင့် စားပါ။
2. `roc_curve_sweep(y_true, y_scores)` — threshold တစ်ခုချင်းစီတွင် TPR/FPR တွက်ပြီး trapezoidal ဧရိယာ ပေါင်းပါ။
3. Assert — perfect=1.0၊ inverted=0.0၊ tied=0.5၊ random AUC သည် 0.4–0.6 အတွင်း၊ rank နည်းနှင့် sweep နည်း ကွာခြားမှု < 1e-9။

**အောင်မြင်မှုစစ်နည်း** — `[OK] exercise_2 — roc_auc_from_scratch: perfect=1.0, random~0.5, inverted=0.0` ထွက်ရမည်။

## Exercise 3 — kfold_cv

**ရည်ရွယ်ချက်** — Stratified K-fold split ၏ ဂုဏ်သတ္တိများကို တည်ဆောက်၍ စစ်ဆေးတတ်ရန်။

**ပေးထားသော data** — Class-0 sample ၉၀၊ class-1 sample ၁၀။ `random.Random(42)` ဖြင့် shuffle ပြီးသား label list။ `k = 5`။

**implement လုပ်ရမည့်အရာ** —
1. `stratified_kfold(y, k=5, seed=42)` — class တစ်ခုချင်းစီ၏ index များကို သီးခြား shuffle ပြီး round-robin (`t % k`) ဖြင့် fold များသို့ ဝေပါ။
2. Fold တိုင်းအတွက် `(train_idx, val_idx)` pair ထုတ်ပါ။ Train သည် ကျန် fold အားလုံး ဖြစ်ရမည်။
3. Assert — fold ၅ ခု၊ fold size ၂၀ စီ၊ train/val overlap မရှိ၊ fold တိုင်း၌ positive ၂ ခုစီ၊ sample တိုင်း validation အဖြစ် တစ်ကြိမ်တိတိကျကျ ပါဝင်။
4. Naive random split ၏ fold အလိုက် positive အရေအတွက်ကို print ပြပြီး stratification ၏ အားသာချက်ကို နှိုင်းယှဉ်ပါ။

**အောင်မြင်မှုစစ်နည်း** — `[OK] exercise_3 — kfold_cv: stratified folds equal-sized, balanced, no overlap` ထွက်ရမည်။

## Exercise 4 — pr_vs_roc_imbalance

**ရည်ရွယ်ချက်** — Imbalanced data တွင် ROC-AUC နှင့် PR-AUC ၏ ကွာခြားချက်ကို တကယ် run ဖြင့် သက်သေပြတတ်ရန်။

**ပေးထားသော data** — Negative ၉၉၀ (score ~ N(0,1))၊ positive ၁၀ (score ~ N(1,1))။ `random.Random(42)`။ Positive prevalence 1%။

**implement လုပ်ရမည့်အရာ** —
1. `pr_auc(y_true, y_scores)` — score မြင့်စဉ်ငယ်လိုက် စီပြီး sample တစ်ခုချင်း ဖြတ်သန်းကာ average precision `Σ (R_n − R_{n−1}) · P_n` တွက်ပါ။
2. Exercise 2 ၏ `roc_auc_rank` ကို ပြန်သုံးပါ။
3. Assert — ROC-AUC > 0.75၊ PR-AUC < 0.3၊ ကွာခြားချက် > 0.4၊ PR-AUC > random baseline (0.01)။
4. Perfect separation case တွင် metric နှစ်ခုလုံး 1.0 ဖြစ်ကြောင်း စစ်ပါ။

**အောင်မြင်မှုစစ်နည်း** — `[OK] exercise_4 — pr_vs_roc_imbalance: ROC-AUC high while PR-AUC stays low` ထွက်ရမည်။ ဤ exercise ၏ သင်ခန်းစာမှာ — metric တစ်ခုတည်းကို မယုံရ၊ data ၏ class ratio နှင့် ကိုက်ညီသော metric ကို ရွေးရမည် ဟူ၍ ဖြစ်သည်။