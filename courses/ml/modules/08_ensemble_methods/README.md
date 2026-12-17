# Module 08 — Ensemble Methods (Ensemble Methods — Bagging, Boosting, Stacking)

> Source lesson — [ensemble-methods](https://aiengineeringfromscratch.com/learn/ml-fundamentals/ensemble-methods)။ မူရင်း English lesson အပြည့်အစုံကို [`SOURCE.md`](SOURCE.md) တွင် သိမ်းထားသည်။
> Type — Build။ Lab — exercise ၄ ခု။

## ရည်ရွယ်ချက်

အားနည်းသော model များစွာကို မှန်ကန်စွာ ပေါင်းစပ်လျှင် model တစ်ခုတည်းထက် ပိုကောင်းသော predictor ရနိုင်ကြောင်း နားလည်စေရန် ဖြစ်သည်။ Bagging က variance လျော့ပုံ၊ boosting က bias လျော့ပုံ၊ stacking က model များ၏ အားသာချက်ကို သင်ယူပုံတို့ကို ခွဲခြားနားလည်ရမည်။ Decision stump၊ AdaBoost နှင့် random forest အသေးစားကို standard library ဖြင့် သုညမှ implement လုပ်နိုင်ရမည်။ ဤ course ၏ သမိုင်းအချက်များနှင့် သင်္ချာဖော်မြူလာများကို စစ်ဆေးထားသည်။ သို့သော် library version နှင့် API များသည် ပြောင်းလဲနိုင်သဖြင့် run မီ မိမိ version ၏ official documentation ကို စစ်ပါ။

## လိုအပ်ချက်

- Module 06 — `../06_decision_trees/explanation.md` (Gini impurity၊ decision tree၊ split ရွေးခြင်း)
- Module 03 — `../03_logistic_regression/explanation.md` (classification အခြေခံ)
- Bias-variance tradeoff ၏ အခြေခံအယူအဆ (variance = data ပြောင်းလျှင် model ပြောင်းလဲမှု)
- Python class၊ list comprehension၊ `collections.Counter`

## ပါဝင်သည့် အကြောင်းအရာ

| အပိုင်း | Source heading | အကျဉ်းချုပ် |
|---|---|---|
| 1 | Learning Objectives | AdaBoost/gradient boosting သုညမှရေးခြင်း၊ bagging variance demonstration၊ diversity |
| 2 | The Problem | Single tree overfitting၊ single linear model underfitting၊ ပေါင်းစပ်ခြင်း၏ အားသာချက် |
| 3 | Why Ensembles Work | Majority vote ၏ binomial formula၊ diversity လိုအပ်ချက် |
| 4 | Bagging (Bootstrap Aggregating) | Bootstrap sample၊ 63.2% unique၊ out-of-bag validation၊ random forest |
| 5 | Boosting (Sequential Error Correction) | အမှားများကို အစဉ်လိုက် ပြင်ခြင်း၊ weighted sum |
| 6 | AdaBoost | Sample weight update၊ `alpha_t = 0.5 ln((1−err)/err)` |
| 7 | Gradient Boosting | Residual fitting၊ learning rate (shrinkage) |
| 8 | XGBoost: Why It Dominates Tabular Data | Regularization၊ second-order approximation၊ sparsity-aware split |
| 9 | Stacking (Meta-Learning) | Base prediction များကို meta-learner ၏ feature အဖြစ်သုံးခြင်း၊ leakage ရှောင်ရန် cross-validation |
| 10 | Voting | Hard voting နှင့် soft voting |
| 11 | Build It (Steps 1–4) | Decision stump၊ AdaBoost from scratch၊ gradient boosting from scratch |
| 12 | Use It / Production Stack | Method ရွေးချယ်မှုဇယား၊ tabular data အတွက် အစဉ်လိုက် နည်းဗျူဟာ |
| 13 | Ship It / Exercises / Key Terms / Further Reading | Ensemble selector prompt၊ လေ့ကျင့်ခန်း၊ ဝေါဟာရ၊ Schapire & Freund အပါအဝင် ကျမ်းကိုးများ |

## Lab exercise များ

| # | Exercise | တစ်လိုင်း ရည်ရွယ်ချက် |
|---|---|---|
| 1 | `bootstrap_sample` | Seeded resampling ၏ size၊ duplicate နှင့် unique fraction (~63.2%) စစ်ခြင်း |
| 2 | `bagging_variance` | Noisy predictor ၁၀ ခု၏ average variance သည် single predictor ထက် ငယ်ကြောင်း တွက်ပြခြင်း |
| 3 | `random_forest_tiny` | Depth-2 tree ၅ ခု + majority vote ၏ accuracy သည် single tree ထက် မနိမ့်ကြောင်း စစ်ခြင်း |
| 4 | `adaboost_stumps` | Weighted stump ၁၀ ဆင့်တွင် exponential loss bound တိုင်း ကျဆင်းပြီး training error လျော့ကြောင်း စစ်ခြင်း |

## ဖိုင်စာရင်း

| ဖိုင် | အလုပ်တာဝန် |
|---|---|
| `README.md` | ဤဖိုင် |
| `explanation.md` | အဓိက သင်ခန်းစာ — bagging၊ boosting၊ stacking၊ voting |
| `exercise.md` | Exercise ၄ ခု၏ လိုအပ်ချက်နှင့် စစ်နည်း |
| `solution.md` | အဖြေ ၄ ခု (တကယ် run ရလဒ်နှင့်တကွ) |
| `lab.py` | Standard library သာသုံးသော offline lab |
| `vocabulary.md` | ဝေါဟာရဇယား |
| `quiz.md` | ရွေးချယ်ဖြေ မေးခွန်း ၆ ခု |
| `SOURCE.md` | မူရင်း English lesson (ပြင်ခွင့်မရှိ) |

## Lab ကို run ခြင်း

Course root (`courses/ml`) မှ run ရမည် —

```bash
python3 modules/08_ensemble_methods/lab.py
```

Exercise တိုင်းအောင်မြင်လျှင် `[OK] exercise_N — ...` လိုင်း ထွက်မည်။ လေးခုလုံးအောင်မြင်လျှင် နောက်ဆုံးလိုင်းသည် အောက်ပါအတိုင်း ဖြစ်ရမည် —

```text
[PASS] All 4/4 exercises passed successfully.
```

Third-party library မလိုပါ။ Network မလိုပါ။ `random.Random(42)` ဖြင့် deterministic ဖြစ်သည်။

## Source

မူရင်း lesson — https://aiengineeringfromscratch.com/learn/ml-fundamentals/ensemble-methods (MIT license, rohitg00/ai-engineering-from-scratch)။ Provenance အပြည့်အစုံ — [`SOURCE.md`](SOURCE.md)။
