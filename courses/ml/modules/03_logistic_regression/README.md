# Module 03 — Logistic Regression (Logistic Regression — Classification ၏အခြေခံ)

> Source lesson — [logistic-regression](https://aiengineeringfromscratch.com/learn/ml-fundamentals/logistic-regression)။ Type — Build။ Lab — exercise ၄ ခု။

## ရည်ရွယ်ချက်

ဤ module သည် classification (အတန်းအစား ခွဲခြားခြင်း) ၏ အခြေခံ algorithm ဖြစ်သော logistic regression ကို သုညမှ တည်ဆောက်တတ်စေရန် ဖြစ်သည်။ Linear regression ၏ output သည် အကန့်အသတ်မရှိသော ကိန်းဖြစ်သဖြင့် yes/no မေးခွန်းများအတွက် မသင့်တော်ပုံ၊ sigmoid function က ထိုကိန်းကို (0, 1) အတွင်း probability အဖြစ် ပြောင်းလဲပုံ၊ binary cross-entropy Loss (ဆုံးရှုံးမှု) ကို gradient descent ဖြင့် လျှော့ချပုံတို့ကို နားလည်ရမည်။ ထို့ပြင် confusion matrix မှ precision, recall, F1 ကို တွက်တတ်ခြင်း၊ softmax ဖြင့် multi-class classification ပြုလုပ်ခြင်း၊ threshold ပြောင်း၍ precision/recall tradeoff ကို လေ့လာခြင်းတို့သည် ဤ module ၏ ရည်မှန်းချက်များ ဖြစ်သည်။

ဤ course ၏ သမိုင်းအချက်များနှင့် သင်္ချာဖော်မြူလာများကို စစ်ဆေးထားသည်။ သို့သော် library version နှင့် API များသည် ပြောင်းလဲနိုင်သဖြင့် run မီ မိမိ version ၏ official documentation ကို စစ်ပါ။

## လိုအပ်ချက်

- [Module 01 — What Is Machine Learning](../01_what_is_ml/explanation.md) — supervised learning, train/test split, accuracy
- [Module 02 — Linear Regression](../02_linear_regression/explanation.md) — `wx + b`, gradient descent, learning rate
- Python function, list comprehension နှင့် အခြေခံ exponent/logarithm သဘောတရား

## ပါဝင်သည့် အကြောင်းအရာ

| အပိုင်း | Source heading | အကျဉ်းချုပ် |
|---|---|---|
| 1 | The Problem | Tumor malignant/benign ခန့်မှန်းရာတွင် linear regression ၏ unbounded output ပြဿနာ |
| 2 | Why Linear Regression Fails for Classification | Probability အဖြစ် မဖတ်နိုင်သော တန်ဖိုးများ၊ outlier ၏ သက်ရောက်မှု |
| 3 | The Sigmoid Function | `σ(z) = 1/(1+e^-z)` နှင့် ၎င်း၏ ဂုဏ်သတ္တိများ၊ derivative |
| 4 | Logistic Regression = Linear Model + Sigmoid | `z = wx + b` ကို sigmoid ဖြတ်၍ `P(y=1|x)` ထုတ်ခြင်း |
| 5 | Binary Cross-Entropy Loss | Log loss ဖော်မြူလာ၊ convex ဖြစ်ပုံ၊ MSE မသင့်တော်ပုံ |
| 6 | Gradient Descent for Logistic Regression | `dw = (1/n)Σ(p−y)x`, `db = (1/n)Σ(p−y)` |
| 7 | The Decision Boundary | `w1x1 + w2x2 + b = 0` မျဉ်း၊ linear boundary ၏ ကန့်သတ်ချက် |
| 8 | Multi-Class Classification with Softmax | Softmax ဖော်မြူလာ၊ categorical cross-entropy, one-hot encoding |
| 9 | Evaluation Metrics | Confusion matrix, precision, recall, F1, Imbalanced Data ပြဿနာ |
| 10 | Build It (Step 1–6) | Sigmoid, data generation, from-scratch training, metrics, boundary, softmax, threshold tuning |
| 11 | Use It / Ship It | Scikit-learn နှင့် နှိုင်းယှဉ်ချက်၊ ထုတ်ကုန်ဖိုင်များ |
| 12 | Exercises / Key Terms | တိုးချဲ့လေ့ကျင့်ခန်းများ၊ ဝေါဟာရဇယား |

## Lab exercise များ

| # | Exercise | တစ်လိုင်း ရည်ရွယ်ချက် |
|---|---|---|
| 1 | `sigmoid_and_logloss` | Stable sigmoid နှင့် log loss ကို implement လုပ်ပြီး bounds, `p=0.5` တွင် `ln 2` စစ်ခြင်း |
| 2 | `logistic_gradient_step` | Tiny dataset ပေါ်တွင် gradient descent တစ်ဆင့်တည်းဖြင့် loss ကျဆင်းကြောင်း စစ်ခြင်း |
| 3 | `train_logistic_separable` | Linearly separable 2D data ကို step ၅၀၀ ဖြင့် သင်ပြီး accuracy ≥ 0.9 စစ်ခြင်း |
| 4 | `decision_boundary_threshold` | Boundary ၏ တစ်ဖက်တစ်ချက် prediction နှင့် threshold 0.3/0.5/0.7 ၏ precision/recall tradeoff စစ်ခြင်း |

## ဖိုင်စာရင်း

| ဖိုင် | အလုပ်တာဝန် |
|---|---|
| `README.md` | ဤဖိုင် — module အကျဉ်းချုပ် |
| `explanation.md` | အဓိက သင်ခန်းစာ — ဇာတ်လမ်း၊ သမိုင်း၊ သီအိုရီ၊ ဥပမာ၊ သတိပေးချက်များ |
| `exercise.md` | Exercise ၄ ခု၏ လိုအပ်ချက်နှင့် အောင်မြင်မှု စစ်ဆေးနည်း |
| `solution.md` | အဖြေ code နှင့် တကယ် run ရလဒ်များ |
| `lab.py` | Standard library သာသုံးသော offline lab |
| `vocabulary.md` | ဝေါဟာရဇယား |
| `quiz.md` | ရွေးချယ်ဖြေ မေးခွန်း ၆ ခု |
| `SOURCE.md` | မူရင်း English lesson (ပြင်ခွင့်မရှိသော provenance ဖိုင်) |

## Lab ကို run ခြင်း

Course root (`courses/ml`) မှ အောက်ပါ command ကို run ရမည် —

```bash
python3 modules/03_logistic_regression/lab.py
```

Exercise ၄ ခုလုံး အောင်မြင်ပါက နောက်ဆုံးလိုင်းသည် အောက်ပါအတိုင်း ဖြစ်ရမည် —

```text
[PASS] All 4/4 exercises passed successfully.
```

## Source lesson

မူရင်း သင်ခန်းစာ — [aiengineeringfromscratch.com/learn/ml-fundamentals/logistic-regression](https://aiengineeringfromscratch.com/learn/ml-fundamentals/logistic-regression)။ ၎င်း၏ အပြည့်အစုံကို ဤ folder အတွင်းရှိ [SOURCE.md](SOURCE.md) တွင် သိမ်းဆည်းထားသည် (sha256 pinned, read-only)။