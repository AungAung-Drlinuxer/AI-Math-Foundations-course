# Module 11 — Feature Selection (Feature Selection — အရေးကြီးသော Feature များရွေးခြင်း)

> Source lesson — [feature-selection](https://aiengineeringfromscratch.com/learn/ml-fundamentals/feature-selection)။ မူရင်း English lesson ကို [`SOURCE.md`](SOURCE.md) တွင် ထားရှိသည်။
> Type — Build။ Lab — exercise ၄ ခု (standard library သာ)။

## ရည်ရွယ်ချက်

Feature အရေအတွက် များလာလျှင် model သည် နှေးကွေးလာပြီး Overfitting (training data ၏ noise ကိုပါ မှတ်သား၍ data အသစ်တွင် မမှန်ခြင်း) ဖြစ်လွယ်သည်။ ဤ module ၏ ရည်ရွယ်ချက်မှာ အချက်အလက် အမှန်တကယ် သယ်ဆောင်သော feature များကို ရွေးချယ်နည်းများ — filter, wrapper, embedded — ကို သုညမှ implement လုပ်နိုင်ရန် ဖြစ်သည်။ Variance threshold, mutual information, correlation filtering, forward selection နှင့် permutation importance တို့ကို ကိုယ်တိုင်ရေးပြီး ၎င်းတို့၏ အားသာချက်၊ အားနည်းချက်၊ ကုန်ကျစရိတ်ကို နှိုင်းယှဉ်တတ်ရမည်။

## လိုအပ်ချက်

- Module 10 — [Feature Engineering](../10_feature_engineering/explanation.md) (scaling, encoding, leakage)
- Module 06 — [Decision Trees](../06_decision_trees/explanation.md) (Gini impurity, split gain)
- Module 02 — [Linear Regression](../02_linear_regression/explanation.md) (gradient descent အခြေခံ)
- Python function, list comprehension, အခြေခံ probability (joint/marginal distribution)

## ပါဝင်သည့် အကြောင်းအရာ

| Source heading | အကျဉ်းချုပ် |
|---|---|
| The Problem | Curse of dimensionality — feature များလေ data sparse ဖြစ်လေ |
| Three Categories of Feature Selection | Filter, wrapper, embedded သုံးမျိုး ခွဲခြားခြင်း |
| Variance Threshold | Near-constant feature ဖယ်ထုတ်ခြင်း |
| Mutual Information | Nonlinear ဆက်နွယ်မှုကို ဖမ်းယူသော information measure |
| Recursive Feature Elimination (RFE) | Train, rank, prune, repeat wrapper loop |
| L1 (Lasso) Regularization | Soft-thresholding ဖြင့် weight ကို သုညချခြင်း |
| Tree-Based Feature Importance | Impurity reduction ပေါင်းစည်း၍ importance တွက်ခြင်း |
| Permutation Importance | Shuffle လုပ်ပြီး performance drop တိုင်းခြင်း |
| Comparison Table / Decision Flowchart | နည်းလမ်းရွေးချယ်မှု လမ်းညွှန် |
| Build It (Steps 1–7) | Synthetic data ပေါ်တွင် နည်းလမ်းအားလုံး run ခြင်း |
| Use It / Ship It | scikit-learn pipeline integration နှင့် deliverable |
| Exercises / Key Terms / Further Reading | လေ့ကျင့်ခန်း၊ ဝေါဟာရ၊ ဆက်ဖတ်ရန် |

## Lab exercise များ

| # | Exercise | တစ်လိုင်း ရည်ရွယ်ချက် |
|---|---|---|
| 1 | `variance_filter` | Near-constant feature ကို threshold ဖြင့် ဖယ်ပြီး kept/dropped set စစ်ခြင်း |
| 2 | `correlation_filter` | Pearson matrix တည်ဆောက်၍ redundant pair မှ တစ်ခုကို ဖယ်ခြင်း |
| 3 | `forward_selection` | CV score အကောင်းဆုံးတိုးစေသော feature ကို greedy ထည့်ခြင်း |
| 4 | `permutation_importance` | Column shuffle ၏ score drop မှ importance တွက်ပြီး signal > noise စစ်ခြင်း |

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
python3 modules/11_feature_selection/lab.py
```

Exercise တိုင်းအောင်မြင်လျှင် `[OK] exercise_N — ...` လိုင်း ထွက်ပြီး၊ နောက်ဆုံးလိုင်းမှာ အောက်ပါအတိုင်း ဖြစ်ရမည် —

```text
[PASS] All 4/4 exercises passed successfully.
```

ဤ course ၏ သမိုင်းအချက်များနှင့် သင်္ချာဖော်မြူလာများကို စစ်ဆေးထားသည်။ သို့သော် library version နှင့် API များသည် ပြောင်းလဲနိုင်သဖြင့် run မီ မိမိ version ၏ official documentation ကို စစ်ပါ။

Source URL — https://aiengineeringfromscratch.com/learn/ml-fundamentals/feature-selection (မူရင်း provenance ကို `SOURCE.md` တွင် sha256 pin ဖြင့် ထိန်းသိမ်းထားသည်)။