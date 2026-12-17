# Module 12 — Model Evaluation (Model Evaluation — Metrics များကိုမှန်ကန်စွာဖတ်ခြင်း)

> Source lesson — [model-evaluation](https://aiengineeringfromscratch.com/learn/ml-fundamentals/model-evaluation)။ မူရင်း English lesson ကို [`SOURCE.md`](SOURCE.md) တွင် ထားရှိသည်။
> Type — Build။ Lab — exercise ၄ ခု (standard library သာ)။

## ရည်ရွယ်ချက်

Model တစ်ခု၏ တန်ဖိုးသည် ၎င်းကို တိုင်းတာသည့် နည်းလမ်းပေါ်တွင် မူတည်သည်။ Accuracy 95% ရသော model သည် အမှန်တကယ် ကောင်းနိုင်သလို လုံးဝ အသုံးမဝင်နိုင်သည်။ ဤ module ၏ ရည်ရွယ်ချက်မှာ cross-validation၊ confusion matrix၊ classification metrics (precision, recall, F1, AUC-ROC)၊ regression metrics (MSE, RMSE, MAE, R-squared)၊ learning curve တို့ကို သုညမှ implement လုပ်နိုင်ရန်နှင့် metric တစ်ခုချင်းစီ၏ အဓိပ္ပာယ်၊ ကန့်သတ်ချက်၊ မှားယွင်းဖတ်လွယ်သည့် အခြေအနေများကို နားလည်ရန် ဖြစ်သည်။ Data leakage, wrong metric, test set contamination ကဲ့သို့ evaluation အမှားများကို ရှောင်တတ်ရမည်။

## လိုအပ်ချက်

- Module 03 — [Logistic Regression](../03_logistic_regression/explanation.md) (classification, probability score)
- Module 02 — [Linear Regression](../02_linear_regression/explanation.md) (regression error အခြေခံ)
- Module 11 — [Feature Selection](../11_feature_selection/explanation.md) (cross-validation scorer)
- Module 10 — [Feature Engineering](../10_feature_engineering/explanation.md) (leakage အခြေခံ)
- အခြေခံ probability (joint/marginal)၊ Python function နှင့် list comprehension

## ပါဝင်သည့် အကြောင်းအရာ

| Source heading | အကျဉ်းချုပ် |
|---|---|
| The Problem | Accuracy 95% သည် လှည့်စားနိုင်ပုံ |
| Train, Validation, Test | Split သုံးခု၏ တာဝန် ခွဲခြားခြင်း |
| K-Fold Cross-Validation | Data အားလုံးကို လှည့်လည် validate လုပ်ခြင်း၊ stratified K-fold |
| Classification Metrics | Confusion matrix, accuracy, precision, recall, F1, AUC-ROC |
| Regression Metrics | MSE, RMSE, MAE, R-squared |
| Learning Curves | High bias / high variance ရောဂါရှာဖွေခြင်း |
| Validation Curves | Hyperparameter အလိုက် score ပြောင်းလဲမှု |
| Common Evaluation Mistakes | Leakage, imbalance, wrong metric, testing too often |
| Build It (Steps 1–6) | Split, CV, metrics, learning curve ကို သုညမှ တည်ဆောက်ခြင်း |
| Use It / Ship It | scikit-learn integration နှင့် deliverable |
| Exercises / Key Terms / Further Reading | PR curve, nested CV, permutation test၊ ဝေါဟာရ၊ ဆက်ဖတ်ရန် |

## Lab exercise များ

| # | Exercise | တစ်လိုင်း ရည်ရွယ်ချက် |
|---|---|---|
| 1 | `confusion_metrics_full` | TP/FP/FN/TN မှ accuracy/precision/recall/F1 တွက်ပြီး လက်တွက်တန်ဖိုးနှင့် တိုက်စစ်ခြင်း |
| 2 | `roc_auc_from_scratch` | Rank-based AUC တွက်ပြီး perfect=1.0, random≈0.5, inverted=0.0 စစ်ခြင်း |
| 3 | `kfold_cv` | Stratified K-fold split ၏ fold size, class ratio, overlap မရှိမှု စစ်ခြင်း |
| 4 | `pr_vs_roc_imbalance` | Imbalanced data တွင် ROC-AUC မြင့်သော်လည်း PR-AUC နိမ့်ကြောင်း ပြခြင်း |

## ဖိုင်စာရင်း

| ဖိုင် | အလုပ်တာဝန် |
|---|---|
| `README.md` | ဤဖိုင် |
| `explanation.md` | အဓိက သင်ခန်းစာ |
| `exercise.md` | Exercise ၄ ခု၏ လိုအပ်ချက်များ |
| `solution.md` | အဖြေ code နှင့် တကယ် run ရလဒ် |
| `lab.py` | Offline lab (stdlib only) |
| `vocabulary.md` | ဝေါဟာရဇယား |
| `quiz.md` | ရွေးချယ်ဖြေ မေးခွန်း ၆ ခု |
| `SOURCE.md` | မူရင်း English lesson (ပြင်ခွင့်မရှိ) |

## Lab ကို run ခြင်း

Course root (`courses/ml`) မှ run ရမည် —

```bash
python3 modules/12_model_evaluation/lab.py
```

Exercise တိုင်းအောင်မြင်လျှင် `[OK] exercise_N — ...` လိုင်း ထွက်ပြီး၊ နောက်ဆုံးလိုင်းမှာ အောက်ပါအတိုင်း ဖြစ်ရမည် —

```text
[PASS] All 4/4 exercises passed successfully.
```

ဤ course ၏ သမိုင်းအချက်များနှင့် သင်္ချာဖော်မြူလာများကို စစ်ဆေးထားသည်။ သို့သော် library version နှင့် API များသည် ပြောင်းလဲနိုင်သဖြင့် run မီ မိမိ version ၏ official documentation ကို စစ်ပါ။

Source URL — https://aiengineeringfromscratch.com/learn/ml-fundamentals/model-evaluation (မူရင်း provenance ကို `SOURCE.md` တွင် sha256 pin ဖြင့် ထိန်းသိမ်းထားသည်)။