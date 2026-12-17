# Module 02 — Linear Regression (Linear Regression — ပထမဆုံး Regression Model)

> Source lesson — Linear Regression (Build, ~90 minutes)။ Lab — ၄ exercise။

## ရည်ရွယ်ချက်

ဤ module သည် Machine Learning ၏ "hello world" ဖြစ်သော linear regression ကို သုညမှ တည်ဆောက်စေရန် ဖြစ်သည်။
Model သတ်မှတ်ခြင်း → cost function သတ်မှတ်ခြင်း → parameter optimize လုပ်ခြင်း ဟူသော ML training loop အပြည့်ကို
အရိုးရှင်းဆုံး case ဖြင့် ကျင့်သုံးရမည်။ Mean Squared Error (MSE) ၏ gradient များကို derive လုပ်ပြီး gradient descent
update rule ကို implement လုပ်နိုင်ရမည်။ Normal equation (closed-form solution) နှင့် gradient descent ကို
computational complexity အရ နှိုင်းယှဉ်နိုင်ရမည်။ Multiple linear regression၊ polynomial regression၊
R-squared score၊ Ridge regression (L2 regularization) တို့၏ အခြေခံကို နားလည်ရမည်။

## လိုအပ်ချက်

- Phase 1 — Linear Algebra (matrix transpose, dot product), Calculus (partial derivative), Optimization
- Module 01 — [What Is Machine Learning](../01_what_is_ml/explanation.md) ၏ training loop၊ train/test split အယူအဆ
- Python function၊ list comprehension၊ loop

## ပါဝင်သည့် အကြောင်းအရာ

| အပိုင်း | Source heading | အကျဉ်းချုပ် |
|---|---|---|
| 1 | Learning Objectives / The Problem | အိမ်ဈေး ခန့်မှန်းခြင်းဖြင့် regression ၏ လိုအပ်ချက် |
| 2 | The Model | `y = wx + b`၊ multiple feature form၊ vector form |
| 3 | The Cost Function (Mean Squared Error) | MSE ဖော်မြူလာ၊ squared ဖြစ်ရသည့် အကြောင်းရင်း၊ bowl surface |
| 4 | Gradient Descent | Analytic gradient၊ update rule၊ learning rate |
| 5 | The Normal Equation (Closed-Form Solution) | `w = (X^T X)^{-1} X^T y`၊ complexity နှိုင်းယှဉ်ချက် |
| 6 | Multiple Linear Regression | Hyperplane fit၊ feature standardization |
| 7 | Polynomial Regression | Polynomial feature၊ linear in the weights |
| 8 | R-Squared Score | SS_res / SS_tot၊ scale-independent metric |
| 9 | Regularization Preview (Ridge Regression) | L2 penalty `λ Σ w_i²` |
| 10 | Build It (Steps 1–6) | Data generation မှ Ridge အထိ code အဆင့်ဆင့် |
| 11 | Use It / Ship It / Key Terms / Exercises / Further Reading | sklearn အသုံး၊ regression approach skill၊ ဝေါဟာရ၊ လေ့ကျင့်ခန်း |

## Lab exercise များ

| # | Exercise | တစ်လိုင်း ရည်ရွယ်ချက် |
|---|---|---|
| 1 | `mse_and_gradients` | MSE ၏ analytic gradient ကို numerical central difference နှင့် 1e-6 အတွင်း တိုက်စစ်သည် |
| 2 | `gradient_descent_line` | `y = 2x + 1 + noise` data ကို gradient descent ဖြင့် fit ပြီး w, b ပြန်ရကြောင်း စစ်သည် |
| 3 | `learning_rate_experiment` | lr 0.001 / 0.05 / 0.5 ၏ convergence နှုန်းနှင့် divergence ကို နှိုင်းယှဉ်သည် |
| 4 | `normal_equation_tiny` | 3×3 normal system ကို ကိုယ်ပိုင် Gaussian elimination ဖြင့် ဖြေပြီး GD ရလဒ်နှင့် တိုက်သည် |

## ဖိုင်စာရင်း

| ဖိုင် | အလုပ်တာဝန် |
|---|---|
| `README.md` | ဤဖိုင် |
| `explanation.md` | အဓိက သင်ခန်းစာ |
| `exercise.md` | Exercise ၄ ခု၏ လိုအပ်ချက် |
| `solution.md` | အဖြေ ၄ ခု (တကယ် run ရလဒ်နှင့်တကွ) |
| `lab.py` | Standard library သာသုံးသော offline lab |
| `vocabulary.md` | ဝေါဟာရဇယား |
| `quiz.md` | ရွေးချယ်ဖြေ မေးခွန်း ၆ ခု |
| `SOURCE.md` | မူရင်း English lesson (ပြင်ဆင်ခွင့်မရှိ) |

## Lab ကို run ခြင်း

Course root (`courses/ml`) မှ run ရမည် —

```bash
python3 modules/02_linear_regression/lab.py
```

မျှော်မှန်းရလဒ် — `[OK]` လိုင်း ၄ ကြောင်း ပြီးလျှင် —

```text
[PASS] All 4/4 exercises passed successfully.
```

## Source

မူရင်း သင်ခန်းစာ — [Linear Regression](https://aiengineeringfromscratch.com/learn/ml-fundamentals/linear-regression)။
ပြင်ဆင်ခွင့်မရှိသော မူရင်းစာသားကို [`SOURCE.md`](SOURCE.md) တွင် သိမ်းထားသည်။

## အရေးကြီး

ဤ course ၏ သမိုင်းအချက်များနှင့် သင်္ချာဖော်မြူလာများကို စစ်ဆေးထားသည်။ သို့သော် library version နှင့် API များသည် ပြောင်းလဲနိုင်သဖြင့် run မီ မိမိ version ၏ official documentation ကို စစ်ပါ။
