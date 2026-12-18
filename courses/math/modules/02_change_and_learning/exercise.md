# Module 02 — Exercises

Exercise တိုင်းကို ကိုယ်တိုင်ရေးပြီး `python3 modules/02_change_and_learning/lab.py` ဖြင့် စစ်ပါ။

## Exercise 1 — numeric_derivative

**လိုအပ်ချက်** — Central difference ဖြင့် $x^{2}$ နှင့် sigmoid ၏ derivative ကို ခန့်မှန်းပါ။

**အဆင့်များ**
1. `central(f, x, h=1e-5)` function တစ်ခု ရေးပါ — $(f(x + h) - f(x - h)) / (2h)$။
2. $x^{2}$ ကို $x = 3$ တွင် စစ်ပါ — 6.0 နှင့် tolerance `1e-6` အတွင်း တူရမည်။
3. $\operatorname{sigmoid}(x) = 1 / (1 + \exp(-x))$ ကို $x = 0$ တွင် စစ်ပါ — 0.25 နှင့် tolerance `1e-6` အတွင်း တူရမည်။
4. ရလဒ်နှစ်ခုကို print ပါ။

**အောင်မြင်မှု စစ်နည်း** — output တွင် `numeric d(x²)/dx at 3 = 6.00000000` နှင့် `numeric sigmoid'(0) = 0.25000000` ပါသည်။

## Exercise 2 — chain_rule_graph

**လိုအပ်ချက်** — `Value` class ဖြင့် $u = 2x + 1$, $L = u^{2}$ ၏ gradient ကို autodiff ဖြင့် တွက်ပါ။

**အဆင့်များ**
1. `Value` class တွင် `data`, `grad`, `_prev`, `_back` ထည့်ပါ။
2. `__add__` — `out.grad` ကို parent နှစ်ခုလုံးသို့ ပေါင်းပေးသည့် backward function ရေးပါ။
3. `__mul__` — `self.grad += other.data × out.grad`, `other.grad += self.data × out.grad`။
4. `backward()` — graph ကို topological အစဉ်ဖြင့် လျှောက်ပြီး `grad = 1.0` မှ စ၍ ပြန်စုစည်းပါ။
5. `x = Value(3)`, `u = x * 2 + 1`, `L = u * u` အတွက် `x.grad == 28` ဖြစ်ကြောင်း စစ်ပါ။

**အောင်မြင်မှု စစ်နည်း** — output တွင် `dL/dx = 28.0 (= 4u)` ပါသည်။

## Exercise 3 — descent_to_minimum

**လိုအပ်ချက်** — $f(x) = (x - 3)^{2}$ ကို gradient descent ဖြင့် minimize လုပ်ပါ။

**အဆင့်များ**
1. $grad(x) = 2(x - 3)$ ကို သတ်မှတ်ပါ။
2. $x = 0$, `lr = 0.1` မှစ၍ အဆင့် ၆၀ လုပ်ပါ — `x -= lr * grad(x)`။
3. အဆင့် 1, 5, 10, 20, 40, 60 တို့တွင် `(step, x, f(x))` ကို မှတ်ပါ။
4. `|x − 3| < 1e-3` ဖြစ်ကြောင်း စစ်ပါ။

**အောင်မြင်မှု စစ်နည်း** — output တွင် `after 60 steps x = 2.9999954025` ပါသည်။

## Exercise 4 — momentum_step

**လိုအပ်ချက်** — Momentum update ၏ နှစ်ဆင့်ကို တွက်ပါ။

**အဆင့်များ**
1. $\beta = 0.9$, `lr = 0.1`, `grad = 2.0`, $\theta = 0$, `v = 0` မှ စပါ။
2. အဆင့်တိုင်းတွင် `v = β * v + grad`, `θ -= lr * v`။
3. နှစ်ဆင့်ပြီးနောက် `(step, v, θ)` ကို print ပါ။
4. ရလဒ်သည် $[(1, 2.0, -0.2), (2, 3.8, -0.58)]$ ဖြစ်ကြောင်း စစ်ပါ။

**အောင်မြင်မှု စစ်နည်း** — output တွင် `(step, velocity, theta): [(1, 2.0, -0.2), (2, 3.8, -0.58)]` ပါသည်။
