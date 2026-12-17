# Module 14 — Hyperparameter Tuning (Hyperparameter Tuning — Grid, Random, Bayesian)

> Source lesson — [hyperparameter-tuning](https://aiengineeringfromscratch.com/learn/ml-fundamentals/hyperparameter-tuning)။ Type — Build။ Lab — exercise ၄ ခု။

## ရည်ရွယ်ချက်

Hyperparameter (training မစမီ ကိုယ်တိုင် သတ်မှတ်ရသော knob များ) ကို မည်သို့ ရှာဖွေရမည်ကို နားလည်စေရန် ဖြစ်သည်။ Grid search၊ random search နှင့် Bayesian optimization တို့ကို သုညမှ implement လုပ်နိုင်ပြီး ၎င်းတို့၏ sample efficiency ကို နှိုင်းယှဉ်တတ်ရမည်။ Low effective dimensionality ရှိသော ပြဿနာများတွင် random search က grid search ထက် အဘယ်ကြောင့် သာသည်ကို ရှင်းပြနိုင်ရမည်။ Early stopping၊ learning rate scheduler နှင့် hyperparameter importance တို့ကို သိရှိပြီး nested cross-validation ဖြင့် validation set overfitting ကို ရှောင်ရှားသော tuning strategy ရေးဆွဲနိုင်ရမည်။

## လိုအပ်ချက်

- Module 11 — feature selection နှင့် model complexity အခြေခံ ([explanation](../11_feature_selection/explanation.md))
- Module 12 — cross-validation နှင့် train/validation/test ခွဲခြားမှု ([explanation](../12_model_evaluation/explanation.md))
- Module 13 — bias-variance tradeoff ([explanation](../13_bias_variance/explanation.md))
- Module 04 — k-Nearest Neighbors နှင့် distance metric ([explanation](../04_knn_and_distances/explanation.md))

## ပါဝင်သည့် အကြောင်းအရာ

| အပိုင်း | Source heading | အကျဉ်းချုပ် |
|---|---|---|
| 1 | The Problem / Learning Objectives | Hyperparameter ၆ ခု၏ $5^6 = 15{,}625$ combination ပြဿနာ |
| 2 | Parameters vs Hyperparameters | Training မှ သင်ယူသော parameter နှင့် ကိုယ်တိုင် သတ်မှတ်သော hyperparameter |
| 3 | Grid Search | Exhaustive search၊ exponential cost၊ wasted evaluations |
| 4 | Random Search | Distribution မှ sample ယူခြင်း၊ Bergstra & Bengio (2012) |
| 5 | Bayesian Optimization | Surrogate model၊ acquisition function (EI, UCB, PI) |
| 6 | Early Stopping | Patience-based, median pruning, Hyperband |
| 7 | Learning Rate Schedulers | Step decay, cosine annealing, warmup, one-cycle, reduce on plateau |
| 8 | Hyperparameter Importance | အရေးကြီးဆုံး knob များကို အရင် tune လုပ်ခြင်း |
| 9 | Practical Strategy / Practical Tips | Coarse-to-fine workflow၊ log-uniform distribution၊ budget allocation |
| 10 | Cross-Validation Integration | Nested CV — outer loop နှင့် inner loop |
| 11 | Build It (Step 1–4) | Grid/random/Bayesian ကို scratch မှ ရေးပြီး နှိုင်းယှဉ်ခြင်း |
| 12 | Use It | Optuna, pruning, sklearn tuners, common mistakes |
| 13 | Exercises / Key Terms / Further Reading | လေ့ကျင့်ခန်းများ၊ ဝေါဟာရ၊ ဆက်ဖတ်ရန် |

## Lab exercise များ

| # | Exercise | တစ်လိုင်း ရည်ရွယ်ချက် |
|---|---|---|
| 1 | `grid_search_tiny` | k × metric grid ကို 3-fold CV ဖြင့် exhaustive ရှာပြီး အကောင်းဆုံး combination စစ်ခြင်း |
| 2 | `random_search_budget` | Seed 42 ဖြင့် budget တူ random search run ပြီး coverage နှင့် မဆိုးကြောင်း စစ်ခြင်း |
| 3 | `early_stopping_sim` | Patience-based early stopping ကို hand-trace loss sequence ဖြင့် simulate လုပ်ပြီး stop epoch စစ်ခြင်း |
| 4 | `nested_cv_leakage` | Test ပေါ်တွင် tune လုပ်ခြင်း၏ optimistic bias ကို nested CV နှင့် နှိုင်းယှဉ်ပြခြင်း |

## ဖိုင်စာရင်း

| ဖိုင် | အလုပ်တာဝန် |
|---|---|
| `README.md` | ဤဖိုင် |
| `explanation.md` | အဓိက သင်ခန်းစာ — grid/random/Bayesian၊ early stopping၊ scheduler၊ nested CV |
| `exercise.md` | Exercise ၄ ခု၏ လိုအပ်ချက်များ |
| `solution.md` | အဖြေ ၄ ခု (တကယ် run ရလဒ်နှင့်တကွ) |
| `lab.py` | Standard library သာသုံးသော offline lab |
| `vocabulary.md` | ဝေါဟာရဇယား |
| `quiz.md` | ရွေးချယ်ဖြေ မေးခွန်း ၆ ခု |
| `SOURCE.md` | မူရင်း English lesson (ဖတ်ရုံသာ) |

## Lab ကို run ခြင်း

Course root (`courses/ml`) မှ အောက်ပါအတိုင်း run ရမည် —

```bash
python3 modules/14_hyperparameter_tuning/lab.py
```

အောင်မြင်လျှင် `[OK]` လိုင်း ၄ လိုင်းနှင့် နောက်ဆုံးတွင် အောက်ပါလိုင်း ပေါ်ရမည် —

```text
[PASS] All 4/4 exercises passed successfully.
```

## အရေးကြီး

ဤ course ၏ သမိုင်းအချက်များနှင့် သင်္ချာဖော်မြူလာများကို စစ်ဆေးထားသည်။ သို့သော် library version နှင့် API များသည် ပြောင်းလဲနိုင်သဖြင့် run မီ မိမိ version ၏ official documentation ကို စစ်ပါ။

Source lesson — [SOURCE.md](SOURCE.md) · မူရင်း URL — <https://aiengineeringfromscratch.com/learn/ml-fundamentals/hyperparameter-tuning>
