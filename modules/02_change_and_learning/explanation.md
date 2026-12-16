# Module 02 — Change & Learning: ပြောင်းလဲမှုနှင့် သင်ယူမှု

![descent path](../../images/ch02_descent_path.svg)

*Figure — gradient descent သည် gradient ၏ ဆန့်ကျင်ဘက် ဦးတည်ချက်သို့ အဆင့်ဆင့် ရွှေ့၍ minimum သို့ ရောက်ပုံ။*

## ဇာတ်လမ်းအစ

တောင်ပေါ်တွင် မြူထူထူ ဖုံးနေသည်။ ခရီးသည်တစ်ဦးသည် မျက်စိမမြင်ရသော်လည်း ခြေထောက်အောက်မှ တောင်စောင်း၏
အနိမ့်အမြင့်ကို ခံစားနိုင်သည်။ သူ့ထံတွင် ကိရိယာတစ်ခုတည်းရှိသည် — မိမိရပ်နေသည့်နေရာ၏ စောင်းမှုအနိမ့်အမြင့်
(slope) ကို တိုင်းတာနိုင်ခြင်း။ သူသည် "ဘယ်ဘက်က ပိုနိမ့်သည်ဟု ခံစားရသည့်ဘက်" ကို ရွှေ့သည်။ နည်းနည်းရွှေ့၊
ထပ်တိုင်း၊ ထပ်ရွှေ့ — နောက်ဆုံးတွင် တောင်ကြားအောက်ဆုံးသို့ ရောက်သည်။

Machine learning ၏ သင်ယူမှုသည်လည်း ထိုနည်းတူဖြစ်သည်။ Model တွင် parameter (weight) များစွာရှိသည်။
ထို parameter များ၏ တန်ဖိုးကို အနည်းငယ်ပြောင်းလျှင် loss (အမှား) မည်မျှ ပြောင်းသွားသည်ကို တိုင်းတာနိုင်လျှင်
"အမှား လျော့သွားသည့်ဘက်" သို့ parameter များကို အဆင့်ဆင့် ရွှေ့နိုင်သည်။ ထို "စောင်းမှု" ကို **derivative** ဟု ခေါ်ပြီး
"အမှား လျော့သွားသည့်ဘက်" ကို **gradient** က ညွှန်ပြသည်။ ဤ module တွင် ထို အကြံကို derivative မှစ၍
autodiff နှင့် optimizer များအထိ တည်ဆောက်သည်။

## သမိုင်းနောက်ခံ

**Isaac Newton (1665–1666) နှင့် Gottfried Wilhelm Leibniz (1684)** — နှစ်ဦးလုံးသည် calculus ကို သီးခြားစီ
ရှာဖွေတွေ့ရှိခဲ့သည်။ Newton သည် "method of fluxions" ဟု ခေါ်ဆိုပြီး ၁၆၆၀ နှစ်များတွင် တွေးထွေ့ခဲ့သည်။
Leibniz သည် 1684 ခုနှစ်တွင် "Nova methodus pro maximis et minimis" စာတမ်းဖြင့် differential calculus ကို
ပုံနှိပ်ထုတ်ဝေခဲ့ပြီး ယနေ့သုံးသည့် `dy/dx` နှင့် `∫` သင်္ကေတများကို ပေးခဲ့သည်။ မည်သူက အရင်စတင်ခဲ့သည်ကို
ငြင်းခုံမှုကြီးတစ်ခု နှစ်ပေါင်းများစွာ ဖြစ်ခဲ့သည်။ ဤ course အတွက် အရေးကြီးသည့်အချက်မှာ — **derivative သည်
ပြောင်းလဲမှုကို တိုင်းတာသည့် ဘာသာစကား** ဖြစ်လာခြင်းပင် ဖြစ်သည်။

**Joseph-Louis Lagrange (1770s–1780s)** — analytical mechanics တွင် `f'(x)` ဟူသော notation ကို သုံးခဲ့ပြီး
function ၏ derivative ကို function တစ်ခုအဖြစ် ရှုမြင်ခြင်းကို ခိုင်မာစေခဲ့သည်။

**Augustin-Louis Cauchy (1847)** — နံပါတ်များစွာပါသော function များ၏ အနိမ့်ဆုံးကို ရှာရန် "steepest descent"
နည်းလမ်းကို ဖော်ပြခဲ့သည်။ ယနေ့ gradient descent ဟု ခေါ်သည့် နည်း၏ အခြေခံအကြံ ဖြစ်သည်။

**Seppo Linnainmaa (1970)** — မဟာဘွဲ့ စာတမ်းတွင် "reverse-mode automatic differentiation" ကို ဖော်ပြခဲ့သည်။
computational graph တစ်ခုလုံး၏ derivative ကို output မှ input သို့ ပြန်စုစည်းသည့် နည်း ဖြစ်သည်။

**Paul Werbos (1974)** — PhD စာတမ်း "Beyond Regression" တွင် ထို နည်းကို neural network သင်ယူမှုတွင် သုံးနည်းကို
ဖော်ပြခဲ့သည်။ သို့သော် ထို စာတမ်းသည် ကျယ်ပြန့်စွာ မသိရသေးခဲ့ပါ။

**David Rumelhart, Geoffrey Hinton နှင့် Ronald Williams (1986)** — "Learning representations by back-propagating
errors" ဟူသော Nature စာတမ်းသည် backpropagation ကို ကျယ်ပြန့်စွာ သိသွားစေခဲ့သည်။ ၂၀၁၀ နောက်ပိုင်း deep learning
ခေတ်တွင် ဤနည်းသည် model အားလုံး၏ အခြေခံ ဖြစ်လာသည်။

**1951 — Herbert Robbins နှင့် Sutton Monro** — stochastic approximation နည်းကို ဖော်ပြခဲ့သည်။ ဒေတာတစ်စိတ်တစ်ပိုင်း
(တစ်ခု သို့မဟုတ် mini-batch) ဖြင့် gradient ကို ခန့်မှန်းပြီး အဆင့်တိုးသည့် SGD ၏ အခြေခံ ဖြစ်သည်။

**Boris Polyak (1964)** — "heavy ball" momentum နည်းကို ဖော်ပြခဲ့သည်။ **Diederik Kingma နှင့် Jimmy Ba (2014)**
— "Adam: A Method for Stochastic Optimization" စာတမ်းတွင် adaptive moment estimation ကို မိတ်ဆက်ခဲ့သည်။
ယနေ့ LLM များစွာကို Adam (သို့မဟုတ် ၎င်း၏ မူကွဲများ) ဖြင့် သင်ယူသည်။

![Isaac Newton](../../images/newton.jpg)

*ပုံ — Isaac Newton (Godfrey Kneller), public domain, Wikimedia Commons*

![Gottfried Wilhelm Leibniz](../../images/leibniz.jpg)

*ပုံ — Gottfried Wilhelm Leibniz, public domain, Wikimedia Commons*

**Figure 1 — ပြောင်းလဲမှုမှ သင်ယူမှုသို့**

```mermaid
flowchart LR
  A["Newton & Leibniz<br/>1680s"] --> B["Cauchy 1847<br/>steepest descent"]
  B --> C["Linnainmaa 1970<br/>reverse-mode AD"]
  C --> D["Werbos 1974 · Rumelhart 1986<br/>backpropagation"]
  D --> E["Robbins–Monro 1951<br/>SGD"]
  E --> F["Polyak 1964<br/>momentum"]
  F --> G["Kingma & Ba 2014<br/>Adam"]
```

**ပုံရှင်းလင်းချက် (Figure 1):** Calculus သည် ပြောင်းလဲမှုကို တိုင်းတာသည့် ဘာသာစကားကို ပေးခဲ့သည်။ Cauchy သည်
ထို ဘာသာစကားဖြင့် "အနိမ့်ဆုံးသို့ လျှောက်ခြင်း" နည်းကို ချမှတ်ခဲ့သည်။ ၂၀ ရာစုတွင် Linnainmaa နှင့် Werbos တို့က
function ပေါင်းစပ်မှုများစွာ၏ derivative ကို အလိုအလျောက် တွက်သည့် reverse-mode autodiff ကို တည်ဆောက်ခဲ့ပြီး
Rumelhart တို့က neural network သင်ယူမှုတွင် ကျယ်ပြန့်စွာ သုံးပြခဲ့သည်။ တစ်ဖက်တွင် SGD နှင့် momentum စသည့်
optimizer များက ထို gradient ကို အဆင့်ဆင့် အသုံးချပုံကို မြန်ဆန်စေခဲ့သည်။ ယနေ့ Adam သည် ထို လမ်းကြောင်း
နှစ်ခုလုံး၏ ပေါင်းစပ်သက်ရောက်မှု ဖြစ်သည်။

## အခြေခံသဘောတရား

### Derivative — ပြောင်းလဲမှုနှုန်း

Function `f(x)` ၏ `x` နေရာတွင် derivative ကို `f'(x)` သို့မဟုတ် `df/dx` ဟု ရေးသည်။ အဓိပ္ပာယ်မှာ —

`f'(x) = lim_{h→0} (f(x + h) − f(x)) / h`

ဆိုသည်မှာ `x` ကို အလွန်ငယ်သော `h` ဖြင့် တိုးလျှင် `f(x)` မည်မျှ တိုးသွားသည်ဟု ဆိုသည်။ ၎င်းသည် graph ပေါ်ရှိ
ထို point တွင် မျဉ်းကွေး၏ slope ဖြစ်သည်။ ဥပမာ `f(x) = x²` အတွက် `f'(x) = 2x` ဖြစ်သည်။ `x = 3` တွင် derivative သည် 6 ဖြစ်သည် —
x ကို 3 မှ 3.01 သို့ တိုးလျှင် `x²` သည် 9 မှ 9.0601 သို့ (6 × 0.01 ≈ 0.06) တိုးသည်။

Computer တွင် limit ကို တိုက်ရိုက်မတွက်နိုင်သဖြင့် `h = 10⁻⁵` ကဲ့သို့ ငယ်သော တန်ဖိုးကို သုံးပြီး
central difference ဖြင့် ခန့်မှန်းသည်။

`f'(x) ≈ (f(x + h) − f(x − h)) / (2h)`

`x + h` နှင့် `x − h` နှစ်ဘက်ကို သုံးသဖြင့် error သည် `O(h²)` ဖြစ်ပြီး တစ်ဘက်တည်း difference ထက် ပိုတိကျသည်။

### Partial derivative နှင့် gradient

Variable များစွာရှိသော function `L(w₁, w₂)` တွင် variable တစ်ခုကိုသာ ပြောင်းပြီး ကျန်ကို ကိုင်ထားသည့်အခါ
ရသည့် ပြောင်းလဲမှုနှုန်းကို **partial derivative** `∂L/∂w₁` ဟု ရေးသည်။ အားလုံးသော partial derivative များကို
vector အဖြစ် စုစည်းထားသည်ကို **gradient** ဟု ခေါ်သည်။

`∇L = [∂L/∂w₁, ∂L/∂w₂, …, ∂L/∂wₙ]`

Gradient ၏ ဦးတည်ချက်သည် function တန်ဖိုး **အမြန်ဆုံးတိုးသွားသည့်ဘက်** ဖြစ်သည်။ ထို့ကြောင့် အနိမ့်ဆုံးကို
ရှာလိုလျှင် gradient ၏ **ဆန့်ကျင်ဘက်သို့** ရွှေ့သည်။ ဤသည်မှာ gradient descent ၏ အဓိကအကြံ ဖြစ်သည်။

**Gradient descent update**

`θ ← θ − η ∇L(θ)`

- `θ` — parameter များ (weight များ)
- `η` (eta) — **learning rate**; တစ်ဆင့်လျှင် မည်မျှ ရွှေ့မည်ကို ဆုံးဖြတ်သည်
- `∇L(θ)` — ထို နေရာရှိ gradient

`η` ကြီးလွန်းလျှင် minimum ကို ကျော်သွားပြီး တွန်းလှုပ်နိုင်သည်။ `η` ငယ်လွန်းလျှင် နှေးလွန်းသည်။
ထို့ကြောင့် learning rate ကို စမ်းသပ်ရွေးသည် သို့မဟုတ် သင်တန်းအတွင်း တဖြည်းဖြည်း လျှော့သည်။

### Chain rule နှင့် computational graph

`L = f(g(x))` ဖြစ်လျှင် `dL/dx = f'(g(x)) · g'(x)` ဖြစ်သည်။ ဆိုသည်မှာ function ဆက်စပ်မှုတစ်လျှောက်
local derivative များကို မြှောက်ခြင်း ဖြစ်သည်။

Neural network တွင် ထို "ဆက်စပ်မှု" သည် layer များစွာ ဖြစ်နိုင်သည် — `x → u = Wx + b → v = activation(u) → L = loss(v)`။
ထို ဆက်စပ်မှုကို **computational graph** အဖြစ် ရေးကြည့်လျှင် node တိုင်းသည် ကို local derivative တစ်ခုကို
သိထားသည်။ Forward pass တွင် တန်ဖိုးများကို အပေါ်သို့ တွက်သည်။ Backward pass တွင် output မှ စ၍ gradient ကို
အောက်သို့ ပြန်စုစည်းသည်။ ထို နည်းကို **reverse-mode automatic differentiation** ဟု ခေါ်သည်။

**Figure 2 — Forward pass နှင့် backward pass**

```mermaid
flowchart TB
  X["x = 3"] -->|"× 2"| U["u = 2x + 1 = 7"]
  U -->|"square"| L["L = u² = 49"]
  L -->|"dL/dL = 1"| G0["grad = 1"]
  G0 -->|"× 2u = 14"| G1["dL/du = 14"]
  G1 -->|"× 2"| G2["dL/dx = 28"]
```

**ပုံရှင်းလင်းချက် (Figure 2):** Forward pass တွင် `x = 3` မှစ၍ `u = 2x + 1 = 7`၊ `L = u² = 49` ကို တွက်သည်။
Backward pass တွင် `L` ၏ ကိုယ့်ကိုယ်ကို derivative သည် 1 မှ စသည်။ `L = u²` ဖြစ်သဖြင့် `dL/du = 2u = 14` ဖြစ်သည်။
`u = 2x + 1` ဖြစ်သဖြင့် `du/dx = 2` ဖြစ်သည်။ Chain rule အရ `dL/dx = dL/du × du/dx = 14 × 2 = 28` ဖြစ်သည်။
Node တိုင်းက မိမိ၏ local derivative ကိုသာ သိထားပြီး ထို local derivative များကို မြှောက်စုခြင်းဖြင့်
gradient တစ်ခုလုံးကို ရသည်။ Lab ၏ `Value` class သည် ဤအလုပ်ကို အလိုအလျောက် လုပ်ပေးသည်။

### Reverse-mode autodiff — `Value` class

Lab ၏ `Value` class တွင် `data` (တန်ဖိုး) နှင့် `grad` (gradient) နှစ်ခု ရှိသည်။ နှစ်ခုကို ပေါင်းသည့်အခါ `out = a + b` အတွက်
`∂out/∂a = 1`, `∂out/∂b = 1` ဖြစ်သည်။ မြှောက်သည့်အခါ `out = a × b` အတွက် `∂out/∂a = b`, `∂out/∂b = a` ဖြစ်သည်။
Operation တိုင်းသည် မိမိ၏ parent နှစ်ခုနှင့် "backward function" ကို မှတ်ထားသည်။ `backward()` ကို ခေါ်သည့်အခါ
graph ကို reverse topological အစဉ်ဖြင့် လျှောက်ပြီး gradient များကို ပေါင်းစုသည်။

### Optimizer များ — SGD၊ momentum၊ Adam

**SGD (stochastic gradient descent)** — gradient ကို ဒေတာတစ်ခုလုံးအပေါ် တွက်မည့်အစား ဥပမာတစ်ခု
သို့မဟုတ် mini-batch တစ်ခုအပေါ်တွက်ပြီး update လုပ်သည်။ တွက်ချက်မှု မြန်ပြီး gradient တွင် noise ပါသဖြင့်
minimum ကို ကျော်လွန်း၍ ပိုကောင်းသော နေရာကို ရှာနိုင်သည်။

**Momentum** — ယခင်အဆင့်များ၏ gradient ကို အရှိန်အဖြစ် သိမ်းထားသည်။ တောင်စောင်းတွင် ဘောလုံးလိမ့်သကဲ့သို့
ဦးတည်ချက် မပြောင်းဘဲ အရှိန်စုပြီး သွားသည်။

`v ← β v + g`
`θ ← θ − η v`

`β` (momentum coefficient) သည် 0.9 ကဲ့သို့ တန်ဖိုးဖြစ်ပြီး ယခင် gradient ကို မည်မျှ ထိန်းထားသည်ကို ဆိုသည်။

**Adam (adaptive moment estimation)** — gradient ၏ ပထမ moment (ပျမ်းမျှ) နှင့် ဒုတိယ moment (ပျမ်းမျှ square) ကို
တွက်ထားပြီး parameter တစ်ခုချင်းစီအတွက် update အရွယ်ကို အလိုအလျောက် ချိန်ညှိသည်။

`m_t = β₁ m_{t−1} + (1 − β₁) g_t`
`v_t = β₂ v_{t−1} + (1 − β₂) g_t²`
`m̂_t = m_t / (1 − β₁^t)`၊ `v̂_t = v_t / (1 − β₂^t)`   (bias correction)
`θ_t = θ_{t−1} − η m̂_t / (√v̂_t + ε)`

ပုံမှန် တန်ဖိုးများ — `β₁ = 0.9`, `β₂ = 0.999`, `ε = 10⁻⁸`။ `1 − β₁^t` နှင့် `1 − β₂^t` ကို စတင်သည့်အဆင့်များတွင်
moment များ 0 မှ စသဖြင့် ငယ်နေခြင်းကို ပြန်ချိန်ညှိသည်။

**Figure 3 — Optimizer များ၏ ဆင့်ကဲပြောင်းလဲမှု**

```mermaid
flowchart LR
  GD["GD<br/>θ ← θ − η g"] --> SGD["SGD<br/>g from one batch"]
  SGD --> MOM["Momentum<br/>v ← βv + g"]
  MOM --> ADAM["Adam<br/>m, v, bias correction"]
  ADAM --> LLM["LLM training<br/>AdamW + schedule"]
```

**ပုံရှင်းလင်းချက် (Figure 3):** Gradient descent သည် ဒေတာတစ်ခုလုံးအပေါ် gradient တွက်သည့် အခြေခံနည်း ဖြစ်သည်။
SGD သည် ထို gradient ကို batch ငယ်များမှ ခန့်မှန်း၍ update ကို မြန်စေသည်။ Momentum သည် ယခင်အဆင့်များ၏
ဦးတည်ချက်ကို သိမ်းထားသဖြင့် တွန်းလှုပ်မှုကို လျော့နည်းစေသည်။ Adam သည် momentum နှင့် parameter တစ်ခုချင်းစီ၏
gradient အရွယ်ကို ချိန်ညှိမှု နှစ်ခုလုံးကို ပေါင်းစပ်သဖြင့် ယနေ့ LLM များစွာ၏ ရွေးချယ်မှု ဖြစ်လာသည်။

## နည်းလမ်း နှိုင်းယှဉ်ချက်

| Optimizer | Update စည်းမျဉ်း | အားသာချက် | အားနည်းချက် |
|---|---|---|---|
| GD (batch) | `θ ← θ − η g` | တည်ငြိမ်၊ ဦးတည်ချက် တိကျ | ဒေတာကြီးလျှင် အဆင့်တစ်ခုလျှင် နှေး |
| SGD | ဥပမာ/Batch တစ်ခုမှ `g` | အဆင့်မြန်၊ noise က minimum မှ လွတ်စေနိုင် | တုန်ခါမှုများ၊ learning rate ချိန်ရခက် |
| Momentum | `v ← βv + g; θ ← θ − ηv` | တွန်းလှုပ်မှု လျော့၊ ကျဉ်းမြောင်းသော valley တွင် မြန် | `β` နှင့် `η` နှစ်ခုလုံး ချိန်ရ |
| Adam | `m, v` + bias correction | Parameter တစ်ခုချင်း step ချိန်ညှိ၊ hyperparameter နည်း | memory ပိုသုံး (state ၂ ခု)၊ generalization ကွဲနိုင် |

## လက်တွေ့ဥပမာ

```python
def f(x):
    return (x - 3) ** 2

x = 0.0
for step in range(30):
    x -= 0.1 * 2 * (x - 3)
print("x after 30 steps =", round(x, 4))
print("loss =", round(f(x), 6))
h = 1e-5
print("numeric d(x^2)/dx at 3 =", round(((3 + h) ** 2 - (3 - h) ** 2) / (2 * h), 6))
```

Run ရလဒ် —

```
x after 30 steps = 2.9963
loss = 1.4e-05
numeric d(x^2)/dx at 3 = 6.0
```

လိုင်းတိုင်း၏ တာဝန် — `f(x) = (x − 3)²` ၏ gradient သည် `2(x − 3)` ဖြစ်သည်ကို အသုံးချထားသည်။ Loop တစ်ခုလျှင်
`x -= 0.1 * 2 * (x - 3)` — learning rate 0.1 ဖြင့် gradient ၏ ဆန့်ကျင်ဘက်သို့ ရွှေ့သည်။ `0.8` ဆဖြင့် error လျော့သွားသဖြင့်
အဆင့် ၃၀ အကြာတွင် `x` သည် 3 နှင့် နီးပြီး loss သည် 0 နှင့် နီးသည်။ နောက်ဆုံးလိုင်းသည် `x²` ၏ derivative ကို
central difference ဖြင့် စစ်သည် — `x = 3` တွင် 6 ရသည်။

## သတိထားရမည့်အချက်များ

- **Learning rate ကြီးလွန်းလျှင် တွန်းလှုပ်သည်** — `η` ကို ကြီးလွန်းစွာ ထားလျှင် `θ` သည် minimum ကို ကျော်ပြီး
  ပိုဆိုးသွားနိုင်သည်။ Loss မကျဘဲ တက်လာလျှင် `η` ကို အရင်လျှော့ပါ။
- **Numerical derivative ၏ `h`** — `h = 10⁻⁵` ကဲ့သို့ ငယ်သော တန်ဖိုးသည် သင့်သည်။ ငယ်လွန်းလျှင်
  floating-point error ကြောင့် မတိကျတော့ပါ။
- **Gradient ၏ တန်ဖိုးကြီးလွန်းခြင်း (exploding gradient)** — gradient ၏ norm ကို သတ်မှတ်ထားသည့် တန်ဖိုးသို့
  ဖြတ်တောက်ခြင်း (gradient clipping) ကို သုံးသည်။
- **Vanishing gradient** — layer များစွာ ဆက်ထားလျှင် derivative များ မြှောက်ပေါင်းရာ 0 နှင့် နီးသွားနိုင်သည်။
  ထို ပြဿနာကို Module 06 တွင် numerical ရှုထောင့်မှ ထပ်မံတွေ့ရမည်။
- **`Value` class ၏ `grad` ကို 0 ပြန်မထားရ** — Mini-batch များအလိုက် gradient များကို ပေါင်းစုသည့်အခါ
  ယခင် gradient များ ကျန်မနေရန် `grad = 0` ပြန်လုပ်ရသည်။
- **Partial derivative နှင့် total derivative ကို မရောထွေးရ** — `∂L/∂w` သည် အခြား variable များကို ကိုင်ထားသည့်အခါ
  ရသည့် ပြောင်းလဲမှုဖြစ်သည်။ Chain rule ဖြင့် ပေါင်းစပ်သည့်အခါ အားလုံးကို ထည့်တွက်ရမည်။

## မိမိကိုယ်ကို စစ်ဆေးခြင်း

**မေးခွန်း ၁။** `f(x) = 3x²` ၏ `x = 2` ရှိ derivative သည် မည်မျှနည်း။
**အဖြေ။** `f'(x) = 6x` ဖြစ်သဖြင့် `f'(2) = 12` ဖြစ်သည်။

**မေးခွန်း ၂။** `L = (2x + 1)²` အတွက် `dL/dx` ကို chain rule ဖြင့် ရှာပါ။
**အဖြေ။** `u = 2x + 1` ဟု ထားလျှင် `L = u²` ဖြစ်သည်။ `dL/du = 2u`၊ `du/dx = 2` ဖြစ်သဖြင့်
`dL/dx = 2u × 2 = 4(2x + 1)` ဖြစ်သည်။ `x = 3` တွင် `4 × 7 = 28` ဖြစ်သည်။

**မေးခွန်း ၃။** Gradient descent တွင် gradient ၏ ဦးတည်ချက်သို့ မရွှေ့ဘဲ ဆန့်ကျင်ဘက်သို့ အဘယ်ကြောင့် ရွှေ့သနည်း။
**အဖြေ။** Gradient သည် function တန်ဖိုး အမြန်ဆုံးတိုးသွားသည့်ဘက်ကို ညွှန်သဖြင့် အနိမ့်ဆုံးကို ရှာလိုလျှင်
ဆန့်ကျင်ဘက်သို့ ရွှေ့ရသည်။

**မေးခွန်း ၄။** Momentum တွင် `β = 0.9` ၏ အဓိပ္ပာယ်မှာ ဘာနည်း။
**အဖြေ။** ယခင်အဆင့်များ၏ gradient ကို 90% ထိန်းထားပြီး ယခု gradient ၏ 10% ကို အသစ်ထည့်သည်ဟု ဆိုသည်။
ထို့ကြောင့် ဦးတည်ချက် မပြောင်းဘဲ အရှိန်စုပုံသွားသည်။

## Technical review notes

- သမိုင်းအချက်များ — Newton ၏ fluxions ၁၆၆၀ နှစ်များ၊ Leibniz ၏ "Nova methodus" 1684၊ Cauchy ၏ steepest descent 1847၊
  Robbins–Monro 1951၊ Polyak 1964၊ Linnainmaa 1970၊ Werbos 1974၊ Rumelhart–Hinton–Williams 1986၊ Kingma & Ba 2014
  (ICLR 2015) တို့ကို စစ်ဆေးထားသည်။ Lagrange ၏ `f'(x)` notation အသုံးပြုမှုကို "1770s–1780s" အဖြစ် ဖော်ပြထားသည်။
- Adam ဖော်မြူလာတွင် `β₁`, `β₂`, `ε` တန်ဖိုးများသည် မူရင်းစာတမ်း၏ အကြံပြုချက်များ ဖြစ်သည်။
- `Value` class သည် micrograd ပုံစံ၏ ရိုးရှင်းသော မူကွဲ ဖြစ်ပြီး `+` နှင့် `*` ကိုသာ ပံ့ပိုးသည်။
- Demo output နှင့် lab output များသည် `python3` ဖြင့် run ၍ ရသည့် တကယ် ရလဒ်များ ဖြစ်သည်။
