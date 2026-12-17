# Module 10 — Feature Engineering & Selection (Feature Engineering — Data ကို Model နားလည်အောင်ပြင်ခြင်း)

> Source lesson — [feature-engineering](https://aiengineeringfromscratch.com/learn/ml-fundamentals/feature-engineering) (မူရင်း English lesson ကို [SOURCE.md](SOURCE.md) တွင် သိမ်းထားသည်)။
> Type — Build။ Lab — exercise ၄ ခု။

## ရည်ရွယ်ချက်

Raw data ကို model နားလည်နိုင်သော representation အဖြစ် ပြောင်းလဲသည့် Feature Engineering နှင့် noise ထည့်ပေးသော feature များကို ဖယ်ထုတ်သည့် Feature Selection ကို နားလည်စေရန် ဖြစ်သည်။ Numerical transform (standardization, min-max, log, binning)၊ categorical encoding (one-hot, label, target)၊ text feature (count, TF-IDF)၊ missing value imputation၊ feature interaction နှင့် filter-based selection တို့ကို သုညမှ implement လုပ်နိုင်ရမည်။ Target encoding ၏ data leakage အန္တရာယ်ကို လက်တွေ့ သက်သေပြနိုင်ရမည်။

ဤ course ၏ သမိုင်းအချက်များနှင့် သင်္ချာဖော်မြူလာများကို စစ်ဆေးထားသည်။ သို့သော် library version နှင့် API များသည် ပြောင်းလဲနိုင်သဖြင့် run မီ မိမိ version ၏ official documentation ကို စစ်ပါ။

## လိုအပ်ချက်

- Mean, variance, standard deviation, correlation အခြေခံ (Phase 1 statistics)
- Linear regression နှင့် logistic regression ([Module 02](../02_linear_regression/explanation.md), [Module 03](../03_logistic_regression/explanation.md))
- Train/test split နှင့် leakage အယူအဆ ([Module 01](../01_what_is_ml/explanation.md))

## ပါဝင်သည့် အကြောင်းအရာ

| Source heading | အကျဉ်းချုပ် |
|---|---|
| Learning Objectives | Numerical transforms, encoding, TF-IDF, filter selection |
| The Problem | Algorithm ထက် representation က ပိုအရေးကြီးပုံ |
| The Feature Pipeline | Missing → transforms/encoding/text → interactions → selection |
| Numerical Features | Scaling, log transform, binning, polynomial features |
| Categorical Features | One-hot, label, target encoding နှင့် leakage risk |
| Text Features | Count vectorizer, TF-IDF formula |
| Missing Values | Drop, mean/median, mode, indicator column, forward/backward fill |
| Feature Interaction | BMI = weight / height² ဥပမာ |
| Feature Selection | Filter (correlation, MI, variance threshold), wrapper (L1, RFE) |
| Build It (Steps 1–6) | Transforms, encoding, text, imputation, selection, housing pipeline |
| Use It | scikit-learn ColumnTransformer/Pipeline |
| Ship It / Exercises / Key Terms | Robust scaling, leave-one-out target encoding, selection pipeline |
| Further Reading | Kuhn & Johnson, scikit-learn preprocessing, Micci-Barreca (2001) |

## Lab exercise များ

| # | Exercise | တစ်လိုင်း ရည်ရွယ်ချက် |
|---|---|---|
| 1 | `onehot_and_scaling` | One-hot encode နှင့် min-max/z-score ကို လက်တွက်တန်ဖိုးနှင့် စစ်ခြင်း |
| 2 | `target_encoding_leakage` | Naive encoding သည် own target leak လုပ်ပြီး leave-fold က မလုပ်ကြောင်း ပြခြင်း |
| 3 | `binning_and_interactions` | Quantile bin balance နှင့် feature cross ၏ dimension စစ်ခြင်း |
| 4 | `missing_value_strategies` | Mean/median/constant imputation ၏ downstream mean effect စစ်ခြင်း |

## ဖိုင်စာရင်း

| ဖိုင် | အလုပ်တာဝန် |
|---|---|
| `README.md` | ဤဖိုင် |
| `explanation.md` | အဓိက သင်ခန်းစာ |
| `exercise.md` | Exercise ၄ ခု၏ လိုအပ်ချက်များ |
| `solution.md` | အဖြေ ၄ ခု (တကယ် run ရလဒ်နှင့်တကွ) |
| `lab.py` | Offline lab — standard library သာ |
| `vocabulary.md` | ဝေါဟာရဇယား |
| `quiz.md` | ရွေးချယ်ဖြေ မေးခွန်း ၆ ခု |
| `SOURCE.md` | မူရင်း English lesson (ပြင်ခွင့်မရှိ) |

## Lab ကို run ခြင်း

Course root (`courses/ml`) မှ run ရမည် —

```bash
python3 modules/10_feature_engineering/lab.py
```

မျှော်မှန်းရလဒ် — exercise ၄ ခု၏ `[OK]` လိုင်းများနှင့် နောက်ဆုံးတွင် —

```text
[PASS] All 4/4 exercises passed successfully.
```

Source URL — <https://aiengineeringfromscratch.com/learn/ml-fundamentals/feature-engineering> ([SOURCE.md](SOURCE.md) provenance)။
