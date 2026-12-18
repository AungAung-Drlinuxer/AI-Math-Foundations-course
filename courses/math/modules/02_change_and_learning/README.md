# Module 02 — Change & Learning: ပြောင်းလဲမှုနှင့် သင်ယူမှု

> Source lessons recaps — 04 Calculus for ML · 05 Chain Rule & Automatic Differentiation · 08 Optimization။
> Type — Build။ Lab — ၄ exercise။

![descent path](../../images/ch02_descent_path.svg)

*Figure — `f(θ₁, θ₂) = θ₁² + 3θ₂²` ပေါ်တွင် gradient descent လမ်းကြောင်း။*

## ရည်ရွယ်ချက်

Derivative ကို "အနိမ့်ဆုံးသို့ ဦးတည်သည့် အရိပ်အမြွက်" အဖြစ် နားလည်စေရန် ဖြစ်သည်။ Chain rule မှစ၍
computational graph ပေါ်တွင် gradient ကို ပြန်စုစည်းသည့် reverse-mode autodiff ကို ကိုယ်တိုင် တည်ဆောက်စေသည်။
Gradient descent၊ momentum နှင့် Adam ကို နှိုင်းယှဉ်ပြီး learning rate ၏ အခန်းကဏ္ဍကို လက်တွေ့မြင်စေသည်။

## လိုအပ်ချက် (Prerequisites)

- Module 00 — function၊ graph၊ $\sum$
- Module 01 — vector၊ matrix၊ dot product
- Python function၊ list၊ loop

## အကြောင်းအရာ စာရင်း

| အစဉ် | အကြောင်းအရာ | အကျဉ်းချုပ် |
|---|---|---|
| 1 | Derivative | instantaneous rate of change၊ $(f(x+h) - f(x-h)) / 2h$ |
| 2 | Partial derivative နှင့် gradient | variable တစ်ခုချင်းစီအလိုက် ပြောင်းလဲမှု၊ gradient vector |
| 3 | Chain rule | function ဆက်စပ်မှုတွင် derivative များ မြှောက်ခြင်း |
| 4 | Computational graph | forward pass၊ backward pass၊ local derivatives |
| 5 | Reverse-mode autodiff | `Value` class — $+$ နှင့် `*` အတွက် gradient ပြန်စုစည်းခြင်း |
| 6 | Gradient descent | $\theta \leftarrow \theta - \eta \nabla L$၊ learning rate |
| 7 | SGD၊ momentum၊ Adam | stochastic update၊ အရှိန်ထိန်း၊ adaptive step |

## Exercise ၄ ခု

| # | Exercise | တစ်လိုင်း ရည်ရွယ်ချက် |
|---|---|---|
| 1 | `numeric_derivative` | central difference ဖြင့် $x^{2}$ နှင့် sigmoid ၏ derivative ကို စစ်ခြင်း |
| 2 | `chain_rule_graph` | `Value` class ဖြင့် $u = 2x + 1$, $L = u^{2}$ ၏ gradient ကို စစ်ခြင်း |
| 3 | `descent_to_minimum` | $f(x) = (x - 3)^{2}$ ကို GD ဖြင့် minimize လုပ်ခြင်း |
| 4 | `momentum_step` | momentum update နှစ်ဆင့်ကို လက်နှင့်တွက်ထားသည့် ရလဒ်နှင့် နှိုင်းယှဉ်ခြင်း |

## ဖိုင်စာရင်း

| ဖိုင် | အလုပ်တာဝန် |
|---|---|
| `README.md` | ဤဖိုင် |
| `explanation.md` | အဓိက သင်ခန်းစာ |
| `exercise.md` | Exercise ၄ ခု |
| `solution.md` | အဖြေ ၄ ခု (တကယ် run ရလဒ်နှင့်တကွ) |
| `lab.py` | Offline lab |

## Lab ကို run ခြင်း

```bash
python3 modules/02_change_and_learning/lab.py
python3 run_all_labs.py --module 02 --verbose
```

## အရေးကြီး

ဤ course ၏ သမိုင်းအချက်များနှင့် သင်္ချာဖော်ပြချက်များကို စစ်ဆေးထားသည်။ သို့သော် library version နှင့် API များသည်
ပြောင်းလဲနိုင်သဖြင့် run မီ မိမိ version ၏ official documentation ကို စစ်ပါ။
