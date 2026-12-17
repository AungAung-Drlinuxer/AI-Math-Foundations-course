# Module 13 — Bias-Variance Tradeoff (Bias-Variance Tradeoff — Overfitting နှင့် Underfitting)

> Source lesson — [bias-variance](https://aiengineeringfromscratch.com/learn/ml-fundamentals/bias-variance)။ Type — Learn။ Lab — exercise ၄ ခု။

## ရည်ရွယ်ချက်

Model တစ်ခု၏ test error သည် မည်သည့်အရင်းအမြစ်မှ လာသည်ကို ခွဲခြမ်းစိတ်ဖြာတတ်စေရန် ဖြစ်သည်။ Error ကို bias (စနစ်တကျ လွဲမှားမှု)၊ variance (training data ပြောင်းလဲမှုအပေါ် အာရုံခံနိုင်မှု) နှင့် irreducible noise (မဖယ်ရှားနိုင်သော ဆူညံသံ) ဟူ၍ သုံးပိုင်း ခွဲခြားနိုင်သည်။ ဤ module တွင် squared loss အောက်ရှိ bias-variance decomposition ကို သင်္ချာအရ နားလည်ပြီး၊ polynomial degree sweep၊ Ridge regularization path နှင့် learning curve များဖြင့် high bias (underfitting — pattern ကို မမိခြင်း) နှင့် high variance (overfitting — training data ရှိ noise ကို အလွတ်ကျက်ခြင်း) ကို ရောဂါရှာဖွေသကဲ့သို့ ခွဲခြားတတ်ရမည်။ ထို့ပြင် double descent ဟုခေါ်သော ခေတ်သစ်တွေ့ရှိချက်က classical tradeoff ကို မည်သို့ ဖြည့်စွက်သည်ကိုပါ သိရှိစေရန် ဖြစ်သည်။

## လိုအပ်ချက်

- Module 02 — linear regression နှင့် squared loss ([explanation](../02_linear_regression/explanation.md))
- Module 12 — train/test split နှင့် cross-validation အခြေခံ ([explanation](../12_model_evaluation/explanation.md))
- Python function၊ list comprehension နှင့် အခြေခံ သင်္ချာ (mean၊ square)

## ပါဝင်သည့် အကြောင်းအရာ

| အပိုင်း | Source heading | အကျဉ်းချုပ် |
|---|---|---|
| 1 | The Problem / Learning Objectives | Error ၏ အရင်းအမြစ် သုံးခု၊ ရောဂါရှာဖွေရေး ကျွမ်းကျင်မှု |
| 2 | Bias: Systematic Error | ပျမ်းမျှ prediction နှင့် အမှန်တကယ်တန်ဖိုး ကွာဟမှု၊ underfitting |
| 3 | Variance: Sensitivity to Training Data | Training set ပြောင်းလျှင် prediction ပြောင်းလဲမှု၊ overfitting |
| 4 | The Decomposition | Expected Error = Bias² + Variance + Noise ဖော်မြူလာ |
| 5 | Model Complexity vs Error | U-shaped curve၊ sweet spot |
| 6 | Regularization as Bias-Variance Control | L1/L2 (Ridge/Lasso)၊ dropout၊ early stopping |
| 7 | Double Descent: The Modern Perspective | Interpolation threshold၊ overparameterized regime |
| 8 | Diagnosing Your Model / Practical Strategies | Train/test error pattern ဖြင့် ရောဂါရှာဖွေခြင်း၊ ပြင်ဆင်နည်းများ |
| 9 | Ensemble Methods and Variance Reduction | Bagging၊ boosting၊ variance σ²/N |
| 10 | Learning Curves / How to Generate Learning Curves | Training size sweep၊ validation curve |
| 11 | Build It (Step 1–5) | Synthetic data၊ bootstrap fit၊ decomposition၊ regularization sweep |
| 12 | Use It / Ship It | sklearn diagnostics၊ complete diagnostic workflow |
| 13 | Exercises / Key Terms / Further Reading | လေ့ကျင့်ခန်းများ၊ ဝေါဟာရ၊ ဆက်ဖတ်ရန် |

## Lab exercise များ

| # | Exercise | တစ်လိုင်း ရည်ရွယ်ချက် |
|---|---|---|
| 1 | `bias_variance_decomposition` | Fresh training set ၂၀၀ ဖြင့် fit ပြီး error ကို bias² + variance အဖြစ် ခွဲခြားကာ identity စစ်ခြင်း |
| 2 | `polynomial_degree_sweep` | Degree 1/3/15 ၏ train/test error ကို နှိုင်းယှဉ်ပြီး U-shape စစ်ခြင်း |
| 3 | `regularization_path` | Ridge lambda တိုးလျှင် weight norm ကျုံ့ကြောင်းနှင့် test error U-shape စစ်ခြင်း |
| 4 | `learning_curve_sizes` | Training size တိုးလျှင် high-bias plateau နှင့် high-variance gap ကျုံ့ပုံ ခွဲခြားပြခြင်း |

## ဖိုင်စာရင်း

| ဖိုင် | အလုပ်တာဝန် |
|---|---|
| `README.md` | ဤဖိုင် |
| `explanation.md` | အဓိက သင်ခန်းစာ — decomposition၊ complexity curve၊ regularization၊ double descent၊ learning curves |
| `exercise.md` | Exercise ၄ ခု၏ လိုအပ်ချက်များ |
| `solution.md` | အဖြေ ၄ ခု (တကယ် run ရလဒ်နှင့်တကွ) |
| `lab.py` | Standard library သာသုံးသော offline lab |
| `vocabulary.md` | ဝေါဟာရဇယား |
| `quiz.md` | ရွေးချယ်ဖြေ မေးခွန်း ၆ ခု |
| `SOURCE.md` | မူရင်း English lesson (ဖတ်ရုံသာ) |

## Lab ကို run ခြင်း

Course root (`courses/ml`) မှ အောက်ပါအတိုင်း run ရမည် —

```bash
python3 modules/13_bias_variance/lab.py
```

အောင်မြင်လျှင် `[OK]` လိုင်း ၄ လိုင်းနှင့် နောက်ဆုံးတွင် အောက်ပါလိုင်း ပေါ်ရမည် —

```text
[PASS] All 4/4 exercises passed successfully.
```

## အရေးကြီး

ဤ course ၏ သမိုင်းအချက်များနှင့် သင်္ချာဖော်မြူလာများကို စစ်ဆေးထားသည်။ သို့သော် library version နှင့် API များသည် ပြောင်းလဲနိုင်သဖြင့် run မီ မိမိ version ၏ official documentation ကို စစ်ပါ။

Source lesson — [SOURCE.md](SOURCE.md) · မူရင်း URL — <https://aiengineeringfromscratch.com/learn/ml-fundamentals/bias-variance>
