# Module 15 — Handling Imbalanced Data (Imbalanced Data — ရှားပါးသော Class ကိုကိုင်တွယ်ခြင်း)

> Source lesson — [imbalanced-data](https://aiengineeringfromscratch.com/learn/ml-fundamentals/imbalanced-data)။ Type — Build။ Lab — exercise ၄ ခု။

## ရည်ရွယ်ချက်

ဤ module သည် Imbalanced Data (class အချိုးအစား မညီမျှသော ဒေတာ) ပြဿနာကို ကိုင်တွယ်နည်းများဖြင့် ဖြေရှင်းတတ်စေရန် ဖြစ်သည်။ သင်္ချာနှင့် algorithm အားလုံးကို standard library ဖြင့် သုညမှ ရေးသားရမည်။ ဤ module ပြီးလျှင် —

- Accuracy သည် imbalanced ပြဿနာတွင် အဘယ်ကြောင့် လိမ်လည်သော metric ဖြစ်သည်ကို ရှင်းပြနိုင်ရမည်။
- Precision, recall, F1, AUPRC နှင့် Matthews Correlation Coefficient (MCC) ကို တွက်ချက်နိုင်ရမည်။
- SMOTE (Synthetic Minority Oversampling Technique) ကို သုညမှ implement လုပ်နိုင်ရမည်။
- Class weights, threshold tuning နှင့် cost-sensitive learning တို့၏ ကွာခြားချက်ကို နှိုင်းယှဉ်ရွေးချယ်နိုင်ရမည်။
- Stratified sampling ဖြင့် class ratio ကို ထိန်းသိမ်းသော train/test split ပြုလုပ်နိုင်ရမည်။

ဤ course ၏ သမိုင်းအချက်များနှင့် သင်္ချာဖော်မြူလာများကို စစ်ဆေးထားသည်။ သို့သော် library version နှင့် API များသည် ပြောင်းလဲနိုင်သဖြင့် run မီ မိမိ version ၏ official documentation ကို စစ်ပါ။

## လိုအပ်ချက်

- [Module 03 — Logistic Regression](../03_logistic_regression/explanation.md) — sigmoid, cross-entropy loss, gradient descent
- [Module 04 — KNN and Distances](../04_knn_and_distances/explanation.md) — Euclidean distance နှင့် k-nearest neighbors (SMOTE ၏ အခြေခံ)
- [Module 12 — Model Evaluation](../12_model_evaluation/explanation.md) — confusion matrix, precision, recall, F1, ROC/AUC
- Python — list, dict, function, `random.Random(seed)` အသုံးပြုတတ်ခြင်း

## ပါဝင်သည့် အကြောင်းအရာ

Source lesson ၏ ခေါင်းစဉ်များကို အောက်ပါအတိုင်း ဖုံးအုပ်ထားသည် —

| Source ခေါင်းစဉ် | ဤ module တွင် တွေ့ရသည့်နေရာ |
|---|---|
| Learning Objectives | ဤ README ၏ ရည်ရွယ်ချက် |
| The Problem | explanation — ဇာတ်လမ်းအစ |
| Why Accuracy Fails | explanation — အခြေခံသဘောတရား |
| Better Metrics (F1, F-beta, AUPRC, MCC) | explanation — အခြေခံသဘောတရား |
| The Imbalanced Data Pipeline | explanation — Figure 1 |
| SMOTE | explanation — အခြေခံသဘောတရား၊ Figure 2၊ Lab exercise 2 |
| Sampling Strategies Compared | explanation — နည်းလမ်း နှိုင်းယှဉ်ချက် |
| Class Weights | explanation — အခြေခံသဘောတရား၊ Lab exercise 1 |
| Threshold Tuning | explanation — အခြေခံသဘောတရား၊ Lab exercise 3 |
| Cost-Sensitive Learning | explanation — အခြေခံသဘောတရား၊ Lab exercise 3 |
| Decision Flowchart | explanation — Figure 1 |
| Build It (Step 1–7) | explanation — လက်တွေ့ဥပမာ၊ lab.py |
| Use It (sklearn / imbalanced-learn) | explanation — လက်တွေ့ဥပမာ |
| Ship It (decision checklist) | explanation — သတိထားရမည့်အချက်များ |
| Exercises (Borderline-SMOTE, cost matrix, Platt scaling, balanced bagging, ratio experiment) | explanation — လက်တွေ့ဥပမာ၊ exercise.md |
| Key Terms | vocabulary.md |
| Further Reading | explanation — နောက်ဆုံးအပိုင်း |

## Lab exercise များ

| # | Exercise | တစ်လိုင်း ရည်ရွယ်ချက် |
|---|---|---|
| 1 | `class_weights_loss` | Weighted loss ဖြင့် minority class ၏ influence ကို မြှင့်ပြီး recall တိုးကြောင်း စစ်ခြင်း |
| 2 | `smote_from_scratch` | k=3 interpolation ဖြင့် synthetic point များ ဖန်တီးပြီး segment ပေါ်ရှိကြောင်း စစ်ခြင်း |
| 3 | `threshold_moving_cost` | Cost matrix (C_FN=100, C_FP=1) ဖြင့် threshold sweep လုပ်ပြီး လက်တွက် optimum နှင့် တိုက်ခြင်း |
| 4 | `stratified_sampling` | Stratified split က class ratio 90:10 ကို train/test နှစ်ဖက်လုံးတွင် ထိန်းကြောင်း စစ်ခြင်း |

## ဖိုင်စာရင်း

- `README.md` — ဤဖိုင်
- `explanation.md` — သီအိုရီ၊ ပုံများ၊ လက်တွေ့ဥပမာ
- `exercise.md` — exercise ၄ ခု၏ လိုအပ်ချက်များ
- `solution.md` — အဖြေ code နှင့် တကယ် run ရလဒ်
- `lab.py` — standard library သာ သုံးသော lab
- `vocabulary.md` — ဝေါဟာရဇယား
- `quiz.md` — ရွေးချယ်ဖြေ မေးခွန်း ၆ ခု
- `SOURCE.md` — မူရင်း English lesson (ပြင်ခွင့်မရှိသော provenance ဖိုင်)

## Lab ကို run ခြင်း

Course root (`courses/ml`) မှ —

```bash
python3 modules/15_imbalanced_data/lab.py
```

မျှော်မှန်းရလဒ် — exercise တိုင်း၏ `[OK]` လိုင်း ၄ ကြောင်း၊ ထို့နောက် —

```text
[PASS] All 4/4 exercises passed successfully.
```

## Source

မူရင်း lesson — [Handling Imbalanced Data](https://aiengineeringfromscratch.com/learn/ml-fundamentals/imbalanced-data) (aiengineeringfromscratch.com)။ အပြည့်အစုံကို [`SOURCE.md`](SOURCE.md) တွင် ဖတ်နိုင်သည်။
