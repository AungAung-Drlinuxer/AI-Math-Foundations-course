# Module 02 — Exercises

Lab ဖိုင် — [`lab.py`](lab.py)။ Exercise တိုင်းသည် standard library သာ သုံးပြီး `random.Random(42)` ဖြင့် deterministic ဖြစ်သည်။ Course root မှ `python3 modules/02_linear_regression/lab.py` ဖြင့် run ရမည်။ အဖြေများကို [solution.md](solution.md) တွင် ကြည့်ရမည်။

## Exercise 1 — mse_and_gradients

**ရည်ရွယ်ချက်** — MSE cost function နှင့် ၎င်း၏ analytic gradient များကို implement လုပ်ပြီး numerical central difference ဖြင့် မှန်ကန်ကြောင်း သက်သေပြရန်။

**ပေးထားသော data** — `X = [1.0, 2.0, 3.0, 4.0]`, `y = [3.0, 5.0, 7.0, 9.0]` (မျဉ်းဖြောင့် `y = 2x + 1` အတိအကျ)။ စမ်းသပ် parameter အဖြစ် `w = 1.5`, `b = 0.5` (မှားယွင်းသော တန်ဖိုးများ)။

**Implement လုပ်ရမည့်အရာ** —
1. `mse(X, y, w, b)` — prediction error များ၏ squared ပျမ်းမျှ
2. `gradients(X, y, w, b)` — `dw = (2/n) Σ (w*x + b − y) * x`၊ `db = (2/n) Σ (w*x + b − y)`
3. Numerical central difference `(f(t+h) − f(t−h)) / (2h)` (`h = 1e-6`) ဖြင့် analytic gradient ကို တိုက်စစ်ခြင်း

**အောင်မြင်မှုကို စစ်သည့် နည်းလမ်း** — MSE(w=1.5, b=0.5) သည် လက်တွက်အရ 3.375 ဖြစ်ရမည် (errors −1, −1.5, −2, −2.5)။ Analytic နှင့် numeric gradient နှစ်မျိုးလုံး 1e-6 အတွင်း ကိုက်ရမည်။ True parameter (w=2, b=1) တွင် gradient နှစ်ခုလုံး သုည ဖြစ်ရမည်။ `[OK] exercise_1` print ရမည်။

## Exercise 2 — gradient_descent_line

**ရည်ရွယ်ချက်** — Noise ပါသော data မှ `y = 2x + 1` ၏ parameter များကို gradient descent ဖြင့် ပြန်လည် ရှာဖွေရန်။

**ပေးထားသော data** — `random.Random(42)` ဖြင့် ဖန်တီးသော point ၁၀၀ — `X = rng.uniform(0, 4)`၊ `y = 2*x + 1 + rng.gauss(0, 0.5)`။ Learning rate 0.01၊ epochs 3000၊ w = b = 0 မှ စတင်သည်။

**Implement လုပ်ရမည့်အရာ** —
1. `gd_fit(X, y, lr, epochs)` — epoch တိုင်းတွင် gradient တွက်ပြီး parameter update လုပ်ခြင်း၊ cost history မှတ်တမ်းတင်ခြင်း
2. Divergence guard — cost finite မဟုတ်လျှင် သို့မဟုတ် clip 1e6 ကျော်လျှင် ရပ်ပြီး flag ပေးခြင်း
3. Loss curve နှင့် learned parameter များ print လုပ်ခြင်း

**အောင်မြင်မှုကို စစ်သည့် နည်းလမ်း** — Diverge မဖြစ်ရ။ Final cost သည် start cost ၏ ၁၀ ပုံ ၁ ပုံအောက် ရောက်ရမည်။ Loss သည် monotonic ကျဆင်းရမည်။ Learned `w` သည် 2 မှ 0.15 အတွင်း၊ `b` သည် 1 မှ 0.15 အတွင်း ရှိရမည်။ `[OK] exercise_2` print ရမည်။

## Exercise 3 — learning_rate_experiment

**ရည်ရွယ်ချက်** — Learning rate သေး၊ အလယ်၊ ကြီး သုံးမျိုး၏ convergence နှုန်းနှင့် divergence ကို တူညီသော data ပေါ်တွင် နှိုင်းယှဉ်ပြရန်။

**ပေးထားသော data** — Exercise 2 ၏ data အတိုင်း (`Random(42)`, n=100, `y = 2x + 1 + noise`)။ Learning rate 0.001 / 0.05 / 0.5၊ epochs 300 တူညီစွာ။

**Implement လုပ်ရမည့်အရာ** —
1. Learning rate တစ်ခုချင်းအတွက် `gd_fit` ခေါ်ပြီး cost history သိမ်းခြင်း
2. Divergence ဖြစ်သည့် run ကို flag ဖြင့် ခွဲခြားသတ်မှတ်ခြင်း
3. Run တစ်ခုချင်း၏ steps အရေအတွက်နှင့် final cost (သို့မဟုတ် DIVERGED status) print လုပ်ခြင်း

**အောင်မြင်မှုကို စစ်သည့် နည်းလမ်း** — lr 0.001 နှင့် 0.05 သည် diverge မဖြစ်ရ။ lr 0.5 သည် diverge ဖြစ်ရမည်။ Epoch တူညီချိန်တွင် lr 0.001 ၏ final cost သည် lr 0.05 ထက် 0.01 ထက်ပို၍ မြင့်နေရမည် (နှေးသောကြောင့်)။ lr 0.05 ၏ final cost သည် noise floor (~0.25) အနီး 0.3 အောက် ရောက်ရမည်။ `[OK] exercise_3` print ရမည်။

## Exercise 4 — normal_equation_tiny

**ရည်ရွယ်ချက်** — Normal equation ကို ကိုယ်ပိုင် Gaussian elimination ဖြင့် ဖြေရှင်းပြီး gradient descent ရလဒ်နှင့် တိုက်စစ်ရန်။

**ပေးထားသော data** — Point ၃ ခု၊ feature ၂ ခု — `X = [[1.0, 2.0], [2.0, 1.0], [3.0, 4.0]]`၊ `y = [8.0, 9.0, 18.0]` (`y = 3*x1 + 2*x2 + 1` မှ အတိအကျ ထုတ်ထားသည်)။

**Implement လုပ်ရမည့်အရာ** —
1. Design matrix (bias အတွက် ones column ထည့်ခြင်း)၊ `X^T X` နှင့် `X^T y` တည်ဆောက်ခြင်း
2. `solve_linear` — partial pivoting ပါသော Gaussian elimination ကို သုညမှ ရေးခြင်း (matrix inverse မတွက်ရ)
3. တူညီသော ပြဿနာကို gradient descent (lr 0.01, 20000 epochs) ဖြင့် ဖြေပြီး ရလဒ်နှစ်ခု နှိုင်းယှဉ်ခြင်း

**အောင်မြင်မှုကို စစ်သည့် နည်းလမ်း** — Closed form သည် b=1, w1=3, w2=2 ကို 1e-8 အတွင်း ပြန်ရရမည်။ Prediction သုံးခုလုံး target နှင့် 1e-8 အတွင်း ကိုက်ရမည်။ Gradient descent ရလဒ်သည် normal equation ရလဒ်နှင့် parameter တစ်ခုချင်း 1e-3 အတွင်း တူရမည်။ `[OK] exercise_4` print ရမည်။

လေးခုလုံးအောင်မြင်လျှင် `[PASS] All 4/4 exercises passed successfully.` print ရမည်။
