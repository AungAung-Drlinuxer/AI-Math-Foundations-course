# Module 02 — Change & Learning: ပြောင်းလဲမှုနှင့် သင်ယူမှု

![descent path](../../images/ch02_descent_path.svg)

*Figure — gradient descent သည် gradient ၏ ဆန့်ကျင်ဘက် ဦးတည်ချက်သို့ အဆင့်ဆင့် ရွှေ့၍ minimum သို့ ရောက်ပုံ။*

## ဇာတ်လမ်းအစ

တောင်ပေါ်တွင် မြူထူထူ ဖုံးနေသည်။ ခရီးသည်တစ်ဦးသည် မျက်စိမမြင်ရသော်လည်း ခြေထောက်အောက်မှ တောင်စောင်း၏
အနိမ့်အမြင့်ကို ခံစားနိုင်သည်။ သူ့ထံတွင် ကိရိယာတစ်ခုတည်းရှိသည် — မိမိရပ်နေသည့်နေရာ၏ စောင်းမှုအနိမ့်အမြင့်
(slope) ကို တိုင်းတာနိုင်ခြင်း။ သူသည် "ဘယ်ဘက်က ပိုနိမ့်သည်ဟု ခံစားရသည့်ဘက်" ကို ရွှေ့သည်။ နည်းနည်းရွှေ့၊
ထပ်တိုင်း၊ ထပ်ရွှေ့ — နောက်ဆုံးတွင် တောင်ကြားအောက်ဆုံးသို့ ရောက်သည်။

Machine learning ၏ သင်ယူမှုသည်လည်း ထိုနည်းတူဖြစ်သည်။ Model တွင် parameter (weight) များစွာရှိသည်။
ထို parameter များ၏ တန်ဖိုးကို အနည်းငယ်ပြောင်းလျှင် loss (ဆုံးရှုံးမှု) မည်မျှ ပြောင်းသွားသည်ကို တိုင်းတာနိုင်လျှင်
"အမှား လျော့သွားသည့်ဘက်" သို့ parameter များကို အဆင့်ဆင့် ရွှေ့နိုင်သည်။ ထို "စောင်းမှု" ကို **derivative** ဟု ခေါ်ပြီး
"အမှား လျော့သွားသည့်ဘက်" ကို **gradient** က ညွှန်ပြသည်။ ဤ module တွင် ထို အကြံကို derivative မှစ၍
autodiff နှင့် optimizer များအထိ တည်ဆောက်သည်။

သင်ခန်းစာကို အောက်ပါအစဉ်အတိုင်း ဖတ်ရမည် —

1. **Introduction** — သင်ဘာကို လေ့လာမည်ကို သိရမည် (ဤအပိုင်း)။
2. **Intuitive Explanation** — နေ့စဉ်ဘဝ ဥပမာဖြင့် အရင် နားလည်ရမည်။
3. **Visual Explanation** — ပုံနှင့် diagram ဖြင့် မြင်ရမည်။
4. **Mathematical Foundation** — formula နှင့် သင်္ချာအခြေခံကို တိကျစွာ လေ့လာရမည်။
5. **Step-by-Step Examples** — တွက်ချက်ပုံကို အဆင့်ဆင့် လိုက်ရမည်။
6. **AI Connection** — Neural Network သင်ယူမှုတွင် မည်သို့သုံးသည်ကို ချိတ်ဆက်ရမည်။
7. **Python Implementation** — code ဖြင့် လက်တွေ့ စမ်းရမည်။
8. **Knowledge Check** — မိမိကိုယ်တိုင် ပြန်ဖြေရမည်။

## သမိုင်းနောက်ခံ

**Isaac Newton (1665–1666) နှင့် Gottfried Wilhelm Leibniz (1684)** — နှစ်ဦးလုံးသည် calculus ကို သီးခြားစီ
ရှာဖွေတွေ့ရှိခဲ့သည်။ Newton သည် "method of fluxions" ဟု ခေါ်ဆိုပြီး ၁၆၆၀ နှစ်များတွင် တွေးထွေ့ခဲ့သည်။
Leibniz သည် 1684 ခုနှစ်တွင် "Nova methodus pro maximis et minimis" စာတမ်းဖြင့် differential calculus ကို
ပုံနှိပ်ထုတ်ဝေခဲ့ပြီး ယနေ့သုံးသည့် `dy/dx` နှင့် $\int$ သင်္ကေတများကို ပေးခဲ့သည်။ မည်သူက အရင်စတင်ခဲ့သည်ကို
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

### Intuitive Explanation — တောင်စောင်းဆင်းခြင်းဖြင့် နားလည်ခြင်း

ဇာတ်လမ်းအစ၏ မြူထဲမှ ခရီးသည်ကို ပြန်ကြည့်ပါ။ သူသည် တောင်တစ်ခုလုံး၏ ပုံသဏ္ဌာန်ကို မမြင်ရပါ။ သိနိုင်သည်မှာ
မိမိခြေထောက်အောက်ရှိ စောင်းမှု တစ်ခုတည်း ဖြစ်သည်။ ထို စောင်းမှုသည် **derivative** ဖြစ်သည် — "ယခုနေရာမှ
အနည်းငယ် ရွှေ့လျှင် အနိမ့်အမြင့် မည်မျှ ပြောင်းမည်" ကို ပြောသည့် ကိန်း ဖြစ်သည်။ စောင်းမှု မတ်လျှင် ရွှေ့ခြင်း၏
အကျိုးသက်ရောက်မှု ကြီးသည်။ ပြားလျှင် နည်းသည်။ ပြားကပ်နေလျှင် (derivative သုည) ထိုနေရာသည် အနိမ့်ဆုံး
(သို့မဟုတ် အမြင့်ဆုံး) ဖြစ်နိုင်သည်။

Parameter တစ်ခုတည်း မဟုတ်ဘဲ ထောင်ပေါင်းများစွာ ရှိသည့်အခါ ဦးတည်ချက်တိုင်း၏ စောင်းမှုကို တစ်ပြိုင်နက် သိရမည်။
ထို စောင်းမှုအားလုံးကို စုစည်းထားသည့် vector သည် **gradient** ဖြစ်သည်။ Gradient သည် "အမြန်ဆုံး တက်ရာ
ဦးတည်ချက်" ကို ညွှန်သဖြင့် ဆင်းလိုသူသည် ထို ဦးတည်ချက်၏ ဆန့်ကျင်ဘက်သို့ လှည့်ရမည်။ တစ်လှမ်း မည်မျှ ကျယ်ကျယ်
ရွှေ့မည်ကို ဆုံးဖြတ်သည့် ကိန်းသည် **learning rate** ဖြစ်သည် — လှမ်းကျယ်လွန်းလျှင် တောင်ကြားကို ကျော်သွားနိုင်ပြီး
လှမ်းကျဉ်းလွန်းလျှင် ညမိုးချုပ်မည့်အထိ မရောက်နိုင်ပါ။

**Chain rule** ကို စက်ဘီး၏ ဂီယာသွားများဖြင့် မြင်ယောင်နိုင်သည်။ ပထမ ဂီယာ တစ်ပတ်လည်လျှင် ဒုတိယ ဂီယာက
နှစ်ပတ် လည်သည်။ ဒုတိယ ဂီယာ တစ်ပတ်လည်လျှင် ဘီးက သုံးပတ် လည်သည်။ ထိုအခါ ပထမ ဂီယာ တစ်ပတ်သည် ဘီးကို
နှစ်ပတ် × သုံးပတ် = ခြောက်ပတ် လည်စေသည်။ အဆင့်တိုင်း၏ ပြောင်းလဲမှုနှုန်းကို မြှောက်လိုက်ခြင်းဖြင့်
အစမှ အဆုံးအထိ ပြောင်းလဲမှုနှုန်းကို ရသည် — ဤသည်မှာ chain rule ၏ အနှစ်သာရ ဖြစ်သည်။

Neural network တစ်ခုသည် ထို ဂီယာကွင်းဆက်ပင် ဖြစ်သည်။ Layer တစ်ခုချင်းစီသည် ဂီယာတစ်ခု ဖြစ်သည်။
အမှား (loss) သည် နောက်ဆုံး ဘီး၏ လည်ပတ်မှု ဖြစ်သည်။ "ပထမ ဂီယာကို အနည်းငယ် ပြင်လျှင် အမှား မည်မျှ
ပြောင်းမည်" ကို သိရန် ဂီယာကွင်းဆက်ကို ပြန်လိုက်၍ နှုန်းများကို မြှောက်ရသည် — ထို ပြန်လိုက်ခြင်းသည်
**backpropagation** ဖြစ်သည်။ ဤ module ၏ သင်္ချာအားလုံးသည် ထို အကြံတစ်ခုကို တိကျအောင် တည်ဆောက်ခြင်း ဖြစ်သည်။

### Visual Explanation — ပုံများဖြင့် ကြည့်ခြင်း

အထက်ပါ plate ပုံတွင် အပိုင်း နှစ်ပိုင်း ပါသည်။ လက်ဝဲဘက်အပိုင်းသည် ခွက်ပုံ မျက်နှာပြင်
$f(\theta_{1}, \theta_{2}) = \theta_{1}^{2} + 3\theta_{2}^{2}$ ပေါ်တွင် gradient descent လျှောက်ပုံ ဖြစ်သည်။ အနီရောင်အမှတ်သည် အစ $\theta_{0}$ ဖြစ်ပြီး
ခွက်၏ အမြင့်ပိုင်းတွင် ရှိသည်။ ခရမ်းရောင်အမှတ်တစ်ခုချင်းစီသည် update တစ်ဆင့် $\theta \leftarrow \theta - \eta \nabla f(\theta)$ ($\eta = 0.19$)
ပြီးနောက် ရောက်သည့်နေရာ ဖြစ်သည်။ အမှတ်များသည် minimum ဆီသို့ တဖြည်းဖြည်း နီးကပ်သွားပြီး နောက်ဆုံးအမှတ်များ
စုပြုံသွားသည်ကို တွေ့ရသည် — minimum အနီးတွင် gradient ငယ်သွားသဖြင့် လှမ်းအရွယ် အလိုအလျောက် ကျဉ်းသွားခြင်း
ဖြစ်သည်။ ဥပမာ $(\theta_{1}, \theta_{2}) = (1, 1)$ တွင် $\nabla f = (2, 6)$ ဖြစ်သဖြင့် တစ်ဆင့်ရွှေ့လျှင် $(1 - 0.19 \times 2, 1 - 0.19 \times 6) = (0.62, -0.14)$
သို့ ရောက်သည်။ $\theta_{2}$ ဦးတည်ချက်၏ စောင်းမှု ပိုမတ်သဖြင့် ထိုဘက်တွင် ပိုမြန်မြန် ဆင်းသည်ကို သတိပြုပါ။

ညာဘက်အပိုင်းသည် chain rule ကို computational graph အဖြစ် ပြထားသည် — $x \to u = Wx \to v = u + b \to L = \text{loss}(v)$။
Node တစ်ခုချင်းစီ၏ ဘေးတွင် $\partial$ သင်္ကေတနှင့် local derivative (`d1`, `d2`, `d3`) ကို ရေးထားသည်။ Forward pass တွင်
တန်ဖိုးများသည် အောက်မှ အပေါ်သို့ တက်သည်။ Backward pass တွင် gradient များသည် အပေါ်မှ အောက်သို့ ဆင်းသည်။
အောက်ဆုံးစာကြောင်းက ထို အကြံကို ဖော်မြူလာဖြင့် အတည်ပြုသည် —
$\partial L/\partial x = (\partial L/\partial v)(\partial v/\partial u)(\partial u/\partial x)$ သည် local derivative များ၏ မြှောက်လဒ် ဖြစ်သည်။

**Figure 2 — Forward pass နှင့် backward pass**

```mermaid
flowchart TB
  X["x = 3"] -->|"× 2"| U["u = 2x + 1 = 7"]
  U -->|"square"| L["L = u² = 49"]
  L -->|"dL/dL = 1"| G0["grad = 1"]
  G0 -->|"× 2u = 14"| G1["dL/du = 14"]
  G1 -->|"× 2"| G2["dL/dx = 28"]
```

**ပုံရှင်းလင်းချက် (Figure 2):** Forward pass တွင် $x = 3$ မှစ၍ $u = 2x + 1 = 7$၊ $L = u^{2} = 49$ ကို တွက်သည်။
Backward pass တွင် `L` ၏ ကိုယ့်ကိုယ်ကို derivative သည် 1 မှ စသည်။ $L = u^{2}$ ဖြစ်သဖြင့် $dL/du = 2u = 14$ ဖြစ်သည်။
$u = 2x + 1$ ဖြစ်သဖြင့် $du/dx = 2$ ဖြစ်သည်။ Chain rule အရ $dL/dx = dL/du \times du/dx = 14 \times 2 = 28$ ဖြစ်သည်။
Node တိုင်းက မိမိ၏ local derivative ကိုသာ သိထားပြီး ထို local derivative များကို မြှောက်စုခြင်းဖြင့်
gradient တစ်ခုလုံးကို ရသည်။ Lab ၏ `Value` class သည် ဤအလုပ်ကို အလိုအလျောက် လုပ်ပေးသည်။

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

### Mathematical Foundation — သင်္ချာအခြေခံ

#### Derivative — ပြောင်းလဲမှုနှုန်း

Function `f(x)` ၏ `x` နေရာတွင် derivative ကို `f'(x)` သို့မဟုတ် `df/dx` ဟု ရေးသည်။ အဓိပ္ပာယ်မှာ —

$$f'(x) = \lim_{h\to 0} (f(x + h) - f(x)) / h$$

ဆိုသည်မှာ `x` ကို အလွန်ငယ်သော `h` ဖြင့် တိုးလျှင် `f(x)` မည်မျှ တိုးသွားသည်ဟု ဆိုသည်။ ၎င်းသည် graph ပေါ်ရှိ
ထို point တွင် မျဉ်းကွေး၏ slope ဖြစ်သည်။ ဥပမာ $f(x) = x^{2}$ အတွက် $f'(x) = 2x$ ဖြစ်သည်။ $x = 3$ တွင် derivative သည် 6 ဖြစ်သည် —
x ကို 3 မှ 3.01 သို့ တိုးလျှင် $x^{2}$ သည် 9 မှ 9.0601 သို့ (6 × 0.01 ≈ 0.06) တိုးသည်။

Computer တွင် limit ကို တိုက်ရိုက်မတွက်နိုင်သဖြင့် $h = 10^{-5}$ ကဲ့သို့ ငယ်သော တန်ဖိုးကို သုံးပြီး
central difference ဖြင့် ခန့်မှန်းသည်။

$$f'(x) \approx (f(x + h) - f(x - h)) / (2h)$$

$x + h$ နှင့် $x - h$ နှစ်ဘက်ကို သုံးသဖြင့် error သည် $O(h^{2})$ ဖြစ်ပြီး တစ်ဘက်တည်း difference ထက် ပိုတိကျသည်။

#### Partial derivative နှင့် gradient

Variable များစွာရှိသော function $L(w_{1}, w_{2})$ တွင် variable တစ်ခုကိုသာ ပြောင်းပြီး ကျန်ကို ကိုင်ထားသည့်အခါ
ရသည့် ပြောင်းလဲမှုနှုန်းကို **partial derivative** $\partial L/\partial w_{1}$ ဟု ရေးသည်။ အားလုံးသော partial derivative များကို
vector အဖြစ် စုစည်းထားသည်ကို **gradient** ဟု ခေါ်သည်။

$$\nabla L = [\partial L/\partial w_{1}, \partial L/\partial w_{2}, \dots, \partial L/\partial w_{n}]$$

Gradient ၏ ဦးတည်ချက်သည် function တန်ဖိုး **အမြန်ဆုံးတိုးသွားသည့်ဘက်** ဖြစ်သည်။ ထို့ကြောင့် အနိမ့်ဆုံးကို
ရှာလိုလျှင် gradient ၏ **ဆန့်ကျင်ဘက်သို့** ရွှေ့သည်။ ဤသည်မှာ gradient descent ၏ အဓိကအကြံ ဖြစ်သည်။

**Gradient descent update**

$$\theta \leftarrow \theta - \eta \nabla L(\theta)$$

- $\theta$ — parameter များ (weight များ)
- $\eta$ (eta) — **learning rate**; တစ်ဆင့်လျှင် မည်မျှ ရွှေ့မည်ကို ဆုံးဖြတ်သည်
- $\nabla L(\theta)$ — ထို နေရာရှိ gradient

$\eta$ ကြီးလွန်းလျှင် minimum ကို ကျော်သွားပြီး တွန်းလှုပ်နိုင်သည်။ $\eta$ ငယ်လွန်းလျှင် နှေးလွန်းသည်။
ထို့ကြောင့် learning rate ကို စမ်းသပ်ရွေးသည် သို့မဟုတ် သင်တန်းအတွင်း တဖြည်းဖြည်း လျှော့သည်။

#### Chain rule နှင့် computational graph

$L = f(g(x))$ ဖြစ်လျှင် $dL/dx = f'(g(x)) \cdot g'(x)$ ဖြစ်သည်။ ဆိုသည်မှာ function ဆက်စပ်မှုတစ်လျှောက်
local derivative များကို မြှောက်ခြင်း ဖြစ်သည်။

Neural network တွင် ထို "ဆက်စပ်မှု" သည် layer များစွာ ဖြစ်နိုင်သည် — $x \to u = Wx + b \to v = \text{activation}(u) \to L = \text{loss}(v)$။
ထို ဆက်စပ်မှုကို **computational graph** အဖြစ် ရေးကြည့်လျှင် node တိုင်းသည် မိမိ၏ local derivative တစ်ခုကို
သိထားသည်။ Forward pass တွင် တန်ဖိုးများကို အပေါ်သို့ တွက်သည်။ Backward pass တွင် output မှ စ၍ gradient ကို
အောက်သို့ ပြန်စုစည်းသည်။ ထို နည်းကို **reverse-mode automatic differentiation** ဟု ခေါ်သည်။
အထက်ပါ Visual Explanation ရှိ Figure 2 သည် ဤ လုပ်ငန်းစဉ်ကို ကိန်းများဖြင့် ပြထားခြင်း ဖြစ်သည်။

#### Reverse-mode autodiff — `Value` class

Lab ၏ `Value` class တွင် `data` (တန်ဖိုး) နှင့် `grad` (gradient) နှစ်ခု ရှိသည်။ နှစ်ခုကို ပေါင်းသည့်အခါ `out = a + b` အတွက်
$\partial out/\partial a = 1$, $\partial out/\partial b = 1$ ဖြစ်သည်။ မြှောက်သည့်အခါ `out = a × b` အတွက် $\partial out/\partial a = b$, $\partial out/\partial b = a$ ဖြစ်သည်။
Operation တိုင်းသည် မိမိ၏ parent နှစ်ခုနှင့် "backward function" ကို မှတ်ထားသည်။ `backward()` ကို ခေါ်သည့်အခါ
graph ကို reverse topological အစဉ်ဖြင့် လျှောက်ပြီး gradient များကို ပေါင်းစုသည်။

#### Optimizer များ — SGD၊ momentum၊ Adam

**SGD (stochastic gradient descent)** — gradient ကို ဒေတာတစ်ခုလုံးအပေါ် တွက်မည့်အစား ဥပမာတစ်ခု
သို့မဟုတ် mini-batch တစ်ခုအပေါ်တွက်ပြီး update လုပ်သည်။ တွက်ချက်မှု မြန်ပြီး gradient တွင် noise ပါသဖြင့်
minimum ကို ကျော်လွန်း၍ ပိုကောင်းသော နေရာကို ရှာနိုင်သည်။

**Momentum** — ယခင်အဆင့်များ၏ gradient ကို အရှိန်အဖြစ် သိမ်းထားသည်။ တောင်စောင်းတွင် ဘောလုံးလိမ့်သကဲ့သို့
ဦးတည်ချက် မပြောင်းဘဲ အရှိန်စုပြီး သွားသည်။

$$\begin{aligned} v \leftarrow \beta v + g \\ \theta \leftarrow \theta - \eta v \end{aligned}$$

$\beta$ (momentum coefficient) သည် 0.9 ကဲ့သို့ တန်ဖိုးဖြစ်ပြီး ယခင် gradient ကို မည်မျှ ထိန်းထားသည်ကို ဆိုသည်။

**Adam (adaptive moment estimation)** — gradient ၏ ပထမ moment (ပျမ်းမျှ) နှင့် ဒုတိယ moment (ပျမ်းမျှ square) ကို
တွက်ထားပြီး parameter တစ်ခုချင်းစီအတွက် update အရွယ်ကို အလိုအလျောက် ချိန်ညှိသည်။

$$\begin{aligned} m_t = \beta_{1} m_{t-1} + (1 - \beta_{1}) g_t \\ v_t = \beta_{2} v_{t-1} + (1 - \beta_{2}) g_t^{2} \end{aligned}$$

$\hat{m}_t = m_t / (1 - \beta_{1}^t)$၊ $\hat{v}_t = v_t / (1 - \beta_{2}^t)$   (bias correction)

$$\theta_t = \theta_{t-1} - \eta \hat{m}_t / (\sqrt{\hat{v}_t} + \epsilon)$$

ပုံမှန် တန်ဖိုးများ — $\beta_{1} = 0.9$, $\beta_{2} = 0.999$, $\epsilon = 10^{-8}$။ $1 - \beta_{1}^t$ နှင့် $1 - \beta_{2}^t$ ကို စတင်သည့်အဆင့်များတွင်
moment များ 0 မှ စသဖြင့် ငယ်နေခြင်းကို ပြန်ချိန်ညှိသည်။

### Step-by-Step Examples — ကိန်းများဖြင့် လက်တွေ့တွက်ခြင်း

အောက်ပါ ကိန်းများအားလုံးကို `python3` ဖြင့် တွက်စစ်ထားသည်။ Lab ၏ exercise များနှင့် တိုက်ဆိုင်စစ်နိုင်သည်။

**ဥပမာ ၁ — Central difference ဖြင့် derivative ကို ခန့်မှန်းခြင်း**

$f(x) = x^{2}$ ၏ $x = 3$ ရှိ derivative ကို $h = 10^{-5}$ ဖြင့် တွက်သည် —

1. $f(3 + h) = f(3.00001) = 9.00006$
2. $f(3 - h) = f(2.99999) = 8.99994$
3. ခြားနားချက် $= 9.00006 - 8.99994 = 0.00012$
4. $2h = 0.00002$ ဖြင့် စားလျှင် $0.00012 / 0.00002 = 6.00000000$ ရသည်

Analytic derivative $f'(3) = 2 \times 3 = 6$ နှင့် ကိုက်ညီသည်။ Sigmoid $\sigma(x) = 1 / (1 + e^{-x})$ အတွက် $x = 0$ တွင်
$\sigma(0 + h) = 0.5000025$၊ $\sigma(0 - h) = 0.4999975$ ဖြစ်သဖြင့် central difference သည် `0.25000000` ရသည် —
$\sigma'(0) = \sigma(0)(1 - \sigma(0)) = 0.5 \times 0.5 = 0.25$ နှင့် ကိုက်ညီသည်။ ဤသည်မှာ lab exercise 1 ၏ တွက်ချက်မှု ဖြစ်သည်။

**ဥပမာ ၂ — Chain rule ဖြင့် $L = (2x + 1)^{2}$ ကို တွက်ခြင်း**

$x = 3$ တွင် —

1. Forward: $u = 2x + 1 = 2 \times 3 + 1 = 7$
2. Forward: $L = u^{2} = 7^{2} = 49$
3. Backward: $dL/du = 2u = 2 \times 7 = 14$
4. Backward: $du/dx = 2$
5. Chain rule: $dL/dx = dL/du \times du/dx = 14 \times 2 = 28$

တိုက်ရိုက် ဖြန့်၍ စစ်နိုင်သည် — $L = (2x + 1)^{2}$ ဖြစ်သဖြင့် $dL/dx = 4(2x + 1)$ ဖြစ်ပြီး $x = 3$ တွင်
$4 \times 7 = 28$ ဖြစ်သည်။ Lab exercise 2 ၏ `Value` graph သည် ဤရလဒ် `28.0` ကို အလိုအလျောက် ထုတ်ပေးသည်။

**ဥပမာ ၃ — Gradient descent ငါးဆင့်၊ $L(w) = (w - 3)^{2}$**

$w_{0} = 0$၊ $\eta = 0.1$။ Gradient သည် $dL/dw = 2(w - 3)$ ဖြစ်သည်။ Update စည်းမျဉ်း $w \leftarrow w - \eta \times 2(w - 3)$ —

| အဆင့် | မရွှေ့မီ gradient | `w` အသစ် | $L(w)$ အသစ် |
|---|---|---|---|
| 1 | $2(0 - 3) = -6$ | $0 - 0.1 \times (-6) = 0.6$ | $(0.6 - 3)^{2} = 5.76$ |
| 2 | $2(0.6 - 3) = -4.8$ | $0.6 + 0.48 = 1.08$ | `3.6864` |
| 3 | `−3.84` | `1.464` | `2.359296` |
| 4 | `−3.072` | `1.7712` | `1.5099494` |
| 5 | `−2.4576` | `2.01696` | `0.9663676` |

အဆင့်တိုင်းတွင် minimum $w = 3$ မှ အကွာအဝေးသည် `0.8` ဆ ဖြစ်သွားသည် ($1 - 2\eta = 0.8$) — အမှားသည်
geometric အစဉ်ဖြင့် လျော့သည်။ Lab exercise 3 တွင် အဆင့် ၆၀ အကြာ $w = 2.9999954025$ ဖြစ်သွားသည်ကို
run ၍ စစ်နိုင်သည်။

Numerical gradient နှင့် analytic gradient ကိုလည်း နှိုင်းယှဉ်နိုင်သည် — $w = 0$ တွင် $h = 10^{-6}$ ဖြင့်
central difference တွက်လျှင် `−6.0000000008` ရပြီး analytic တန်ဖိုး `−6` နှင့် ခြားနားချက် $8.4 \times 10^{-10}$ ခန့်သာ
ရှိသည်။ ဤကဲ့သို့ gradient check လုပ်ခြင်းသည် autodiff implementation မှန်ကန်ကြောင်း စစ်သည့် စံနည်း ဖြစ်သည်။

**ဥပမာ ၄ — Momentum နှစ်ဆင့်**

$\beta = 0.9$၊ $\eta = 0.1$၊ gradient $g = 2.0$ (အဆင့်တိုင်း တူညီသည်ဟု ယူဆ)၊ $\theta_{0} = 0$၊ $v_{0} = 0$ —

1. အဆင့် ၁: $v = 0.9 \times 0 + 2.0 = 2.0$၊ $\theta = 0 - 0.1 \times 2.0 = -0.2$
2. အဆင့် ၂: $v = 0.9 \times 2.0 + 2.0 = 3.8$၊ $\theta = -0.2 - 0.1 \times 3.8 = -0.58$

Momentum မပါလျှင် အဆင့်နှစ်ခု၏ ရွှေ့ခြင်းသည် $-0.2 - 0.2 = -0.4$ သာ ဖြစ်မည်။ Momentum ပါသဖြင့် `−0.58`
ရောက်သည် — ယခင်အရှိန် `v` ကြောင့် ရွှေ့ခြင်း ပိုမြန်လာသည်။ ဤသည်မှာ lab exercise 4 ၏ တွက်ချက်မှု ဖြစ်သည်။

**ဥပမာ ၅ — Adam ၏ ပထမဆင့်**

$\beta_{1} = 0.9$၊ $\beta_{2} = 0.999$၊ $\epsilon = 10^{-8}$၊ $\eta = 0.1$၊ $g_{1} = 2.0$၊ $m_{0} = v_{0} = 0$ —

1. $m_{1} = 0.9 \times 0 + (1 - 0.9) \times 2.0 = 0.2$
2. $v_{1} = 0.999 \times 0 + (1 - 0.999) \times 2.0^{2} = 0.004$
3. Bias correction: $\hat{m}_{1} = 0.2 / (1 - 0.9) = 2.0$၊ $\hat{v}_{1} = 0.004 / (1 - 0.999) = 4.0$
4. Update: $\theta_{1} = \theta_{0} - 0.1 \times 2.0 / (\sqrt{4.0} + 10^{-8}) \approx \theta_{0} - 0.1$

Bias correction မပါလျှင် ပထမဆင့်၏ update သည် $0.1 \times 0.2 / \sqrt{0.004} \approx 0.316$ ဖြစ်ပြီး မှန်ကန်သည့် ပမာဏထက်
များစွာ လွဲမည်။ Correction ပါသဖြင့် ပထမဆင့်သည် $\eta$ နှင့် နီးပါးတူသော လှမ်းအရွယ် ဖြစ်လာသည် — gradient ၏
ပမာဏ ကြီးသည်ဖြစ်စေ ငယ်သည်ဖြစ်စေ ပထမဆင့်၏ လှမ်းအရွယ် $\eta$ ကို ကျော်လွန်ခြင်း မရှိသည်ကို တွေ့ရသည်။

## နည်းလမ်း နှိုင်းယှဉ်ချက်

| Optimizer | Update စည်းမျဉ်း | အားသာချက် | အားနည်းချက် |
|---|---|---|---|
| GD (batch) | $\theta \leftarrow \theta - \eta g$ | တည်ငြိမ်၊ ဦးတည်ချက် တိကျ | ဒေတာကြီးလျှင် အဆင့်တစ်ခုလျှင် နှေး |
| SGD | ဥပမာ/Batch တစ်ခုမှ `g` | အဆင့်မြန်၊ noise က minimum မှ လွတ်စေနိုင် | တုန်ခါမှုများ၊ learning rate ချိန်ရခက် |
| Momentum | $v \leftarrow \beta v + g; \theta \leftarrow \theta - \eta v$ | တွန်းလှုပ်မှု လျော့၊ ကျဉ်းမြောင်းသော valley တွင် မြန် | $\beta$ နှင့် $\eta$ နှစ်ခုလုံး ချိန်ရ |
| Adam | `m, v` + bias correction | Parameter တစ်ခုချင်း step ချိန်ညှိ၊ hyperparameter နည်း | memory ပိုသုံး (state ၂ ခု)၊ generalization ကွဲနိုင် |

## AI နှင့် ဆက်စပ်မှု (AI Connection)

**Training loop — forward → loss → backward → optimizer step** — Neural network တစ်ခု သင်ယူသည့်
လုပ်ငန်းစဉ်သည် ဤ module ၏ သဘောတရားများကို အစဉ်လိုက် အသုံးချခြင်း ဖြစ်သည် —

1. **Forward pass** — input `x` ကို layer များဖြတ်၍ prediction တွက်သည်။ ဤသည်မှာ computational graph ၏
   တန်ဖိုးများ အပေါ်တက်ခြင်း ဖြစ်သည်။
2. **Loss** — prediction နှင့် အမှန်တကယ် အဖြေ၏ ကွာခြားမှုကို ကိန်းတစ်ခုအဖြစ် တိုင်းသည်။
3. **Backward pass** — loss မှစ၍ chain rule ဖြင့် parameter တစ်ခုချင်းစီ၏ gradient ကို ပြန်တွက်သည်။
   ဤသည်မှာ reverse-mode autodiff (backpropagation) ဖြစ်သည်။
4. **Optimizer step** — $\theta \leftarrow \theta - \eta \nabla L(\theta)$ (သို့မဟုတ် momentum/Adam ၏ မူကွဲ) ဖြင့် weight များကို ပြင်သည်။

အရိုးရှင်းဆုံး ဥပမာဖြင့် ကြည့်ပါ — neuron တစ်ခု $y = wx$၊ $w = 2$၊ $x = 3$၊ အမှန်တကယ် အဖြေမှာ `7`၊
loss $L = (y - 7)^{2}$ ဟု ထားပါ။ Forward တွင် $y = 2 \times 3 = 6$၊ $L = (6 - 7)^{2} = 1$ ဖြစ်သည်။ Backward တွင်
$dL/dy = 2(6 - 7) = -2$၊ chain rule အရ $dL/dw = x \times dL/dy = 3 \times (-2) = -6$ ဖြစ်သည်။ Optimizer step တွင်
$\eta = 0.1$ ဖြင့် $w \leftarrow 2 - 0.1 \times (-6) = 2.6$ ဖြစ်သည်။ နောက်တစ်ကြိမ် forward တွင် $y = 2.6 \times 3 = 7.8$၊
$L = (7.8 - 7)^{2} = 0.64$ ဖြစ်သဖြင့် loss သည် `1` မှ `0.64` သို့ လျော့သွားသည် — သင်ယူမှု တစ်ဆင့် ဖြစ်ပေါ်သွားသည်။

**Layer များစွာနှင့် $y = Wx + b$** — Module 01 ၏ linear layer $y = Wx + b$ တွင် weight matrix `W` ၏
element တစ်ခုချင်းစီသည် parameter ဖြစ်သည်။ Backpropagation သည် $\partial L/\partial W$ ကို chain rule ဖြင့် တွက်ပေးသည် —
loss ၏ gradient သည် output မှ input ဘက်သို့ layer တစ်ခုချင်း ပြန်စီးဆင်းပြီး လမ်းတစ်လျှောက်ရှိ local derivative
များနှင့် မြှောက်သည်။ Weight သန်းပေါင်းများစွာ ရှိသော LLM တစ်ခုအတွက် ထို gradient အားလုံးကို forward pass
တစ်ကြိမ်၊ backward pass တစ်ကြိမ်ဖြင့် ရနိုင်ခြင်းသည် reverse-mode autodiff ၏ အဓိက အားသာချက် ဖြစ်သည်။

**Embedding** — စာလုံးတစ်လုံးကို ကိုယ်စားပြုသည့် embedding vector သည်လည်း သင်ယူရသော parameter ဖြစ်သည်။
Backward pass တွင် ထို vector ၏ coordinate တစ်ခုချင်းစီသည် gradient ရရှိပြီး Adam ကဲ့သို့ optimizer ဖြင့်
အဆင့်ဆင့် ပြင်သည်။ စာလုံးနှစ်လုံး၏ အဓိပ္ပာယ် နီးစပ်လာခြင်းသည် ထို gradient update များ၏ စုပေါင်းရလဒ် ဖြစ်သည်။

**Transformer attention** — Attention တွင် $\text{Scores} = Q K^{T} / \sqrt{d_k}$ ကို softmax ဖြတ်၍ weight များ ရသည်။
ထို တွက်ချက်မှုအားလုံးသည် computational graph ပေါ်ရှိ operation များ ဖြစ်သဖြင့် gradient များသည်
softmax မှတစ်ဆင့် score များသို့၊ ထိုမှတစ်ဆင့် `Q`, `K`, `V` ၏ weight matrix များသို့ chain rule ဖြင့်
ပြန်စီးဆင်းသည်။ $\sqrt{d_k}$ ဖြင့် စားခြင်းသည် score များ၏ ပမာဏကို ထိန်းထားပေးသဖြင့် softmax ၏ gradient
အလွန်ငယ်သွားခြင်း (vanishing gradient) ကို လျော့ပါးစေသည် — ဤ module ၏ သတိထားရမည့်အချက်များတွင်
ဖော်ပြထားသည့် ပြဿနာ၏ လက်တွေ့ ဖြေရှင်းချက် တစ်ခု ဖြစ်သည်။

**Optimizer ရွေးချယ်မှု** — ယနေ့ LLM များစွာကို AdamW (Adam ၏ weight decay မူကွဲ) နှင့် learning rate
schedule ဖြင့် သင်ယူသည်။ Momentum ၏ အရှိန်စုခြင်းနှင့် parameter တစ်ခုချင်းစီ၏ လှမ်းအရွယ် ချိန်ညှိခြင်း
နှစ်ခုလုံး ပါဝင်သဖြင့် gradient ၏ ပမာဏ မညီမျှသော network ကြီးများတွင် တည်ငြိမ်စွာ သင်ယူနိုင်သည်။

## လက်တွေ့ဥပမာ — Python Implementation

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

လိုင်းတိုင်း၏ တာဝန် — $f(x) = (x - 3)^{2}$ ၏ gradient သည် $2(x - 3)$ ဖြစ်သည်ကို အသုံးချထားသည်။ Loop တစ်ခုလျှင်
`x -= 0.1 * 2 * (x - 3)` — learning rate 0.1 ဖြင့် gradient ၏ ဆန့်ကျင်ဘက်သို့ ရွှေ့သည်။ `0.8` ဆဖြင့် error လျော့သွားသဖြင့်
အဆင့် ၃၀ အကြာတွင် `x` သည် 3 နှင့် နီးပြီး loss သည် 0 နှင့် နီးသည်။ နောက်ဆုံးလိုင်းသည် $x^{2}$ ၏ derivative ကို
central difference ဖြင့် စစ်သည် — $x = 3$ တွင် 6 ရသည်။

## သတိထားရမည့်အချက်များ

- **Learning rate ကြီးလွန်းလျှင် တွန်းလှုပ်သည်** — $\eta$ ကို ကြီးလွန်းစွာ ထားလျှင် $\theta$ သည် minimum ကို ကျော်ပြီး
  ပိုဆိုးသွားနိုင်သည်။ Loss မကျဘဲ တက်လာလျှင် $\eta$ ကို အရင်လျှော့ပါ။
- **Numerical derivative ၏ `h`** — $h = 10^{-5}$ ကဲ့သို့ ငယ်သော တန်ဖိုးသည် သင့်သည်။ ငယ်လွန်းလျှင်
  floating-point error ကြောင့် မတိကျတော့ပါ။
- **Gradient ၏ တန်ဖိုးကြီးလွန်းခြင်း (exploding gradient)** — gradient ၏ norm ကို သတ်မှတ်ထားသည့် တန်ဖိုးသို့
  ဖြတ်တောက်ခြင်း (gradient clipping) ကို သုံးသည်။
- **Vanishing gradient** — layer များစွာ ဆက်ထားလျှင် derivative များ မြှောက်ပေါင်းရာ 0 နှင့် နီးသွားနိုင်သည်။
  ထို ပြဿနာကို Module 06 တွင် numerical ရှုထောင့်မှ ထပ်မံတွေ့ရမည်။
- **`Value` class ၏ `grad` ကို 0 ပြန်မထားရ** — Mini-batch များအလိုက် gradient များကို ပေါင်းစုသည့်အခါ
  ယခင် gradient များ ကျန်မနေရန် `grad = 0` ပြန်လုပ်ရသည်။
- **Partial derivative နှင့် total derivative ကို မရောထွေးရ** — $\partial L/\partial w$ သည် အခြား variable များကို ကိုင်ထားသည့်အခါ
  ရသည့် ပြောင်းလဲမှုဖြစ်သည်။ Chain rule ဖြင့် ပေါင်းစပ်သည့်အခါ အားလုံးကို ထည့်တွက်ရမည်။
- **Gradient check ဖြင့် စစ်ပါ** — analytic gradient ကို central difference ($h = 10^{-6}$ ကဲ့သို့) ဖြင့်
  နှိုင်းယှဉ်စစ်သင့်သည်။ ခြားနားချက် $10^{-6}$ အောက် ငယ်လျှင် implementation မှန်ကန်သည်ဟု ယူဆနိုင်သည်။

## မိမိကိုယ်ကို စစ်ဆေးခြင်း — Knowledge Check

**မေးခွန်း ၁။** $f(x) = 3x^{2}$ ၏ $x = 2$ ရှိ derivative သည် မည်မျှနည်း။
**အဖြေ။** $f'(x) = 6x$ ဖြစ်သဖြင့် $f'(2) = 12$ ဖြစ်သည်။

**မေးခွန်း ၂။** $L = (2x + 1)^{2}$ အတွက် $dL/dx$ ကို chain rule ဖြင့် ရှာပါ။
**အဖြေ။** $u = 2x + 1$ ဟု ထားလျှင် $L = u^{2}$ ဖြစ်သည်။ $dL/du = 2u$၊ $du/dx = 2$ ဖြစ်သဖြင့်
$dL/dx = 2u \times 2 = 4(2x + 1)$ ဖြစ်သည်။ $x = 3$ တွင် $4 \times 7 = 28$ ဖြစ်သည်။

**မေးခွန်း ၃။** Gradient descent တွင် gradient ၏ ဦးတည်ချက်သို့ မရွှေ့ဘဲ ဆန့်ကျင်ဘက်သို့ အဘယ်ကြောင့် ရွှေ့သနည်း။
**အဖြေ။** Gradient သည် function တန်ဖိုး အမြန်ဆုံးတိုးသွားသည့်ဘက်ကို ညွှန်သဖြင့် အနိမ့်ဆုံးကို ရှာလိုလျှင်
ဆန့်ကျင်ဘက်သို့ ရွှေ့ရသည်။

**မေးခွန်း ၄။** Momentum တွင် $\beta = 0.9$ ၏ အဓိပ္ပာယ်မှာ ဘာနည်း။
**အဖြေ။** ယခင်အဆင့်များ၏ gradient ကို 90% ထိန်းထားပြီး ယခု gradient ၏ 10% ကို အသစ်ထည့်သည်ဟု ဆိုသည်။
ထို့ကြောင့် ဦးတည်ချက် မပြောင်းဘဲ အရှိန်စုပုံသွားသည်။

## Technical review notes

- သမိုင်းအချက်များ — Newton ၏ fluxions ၁၆၆၀ နှစ်များ၊ Leibniz ၏ "Nova methodus" 1684၊ Cauchy ၏ steepest descent 1847၊
  Robbins–Monro 1951၊ Polyak 1964၊ Linnainmaa 1970၊ Werbos 1974၊ Rumelhart–Hinton–Williams 1986၊ Kingma & Ba 2014
  (ICLR 2015) တို့ကို စစ်ဆေးထားသည်။ Lagrange ၏ `f'(x)` notation အသုံးပြုမှုကို "1770s–1780s" အဖြစ် ဖော်ပြထားသည်။
- Adam ဖော်မြူလာတွင် $\beta_{1}$, $\beta_{2}$, $\epsilon$ တန်ဖိုးများသည် မူရင်းစာတမ်း၏ အကြံပြုချက်များ ဖြစ်သည်။
- `Value` class သည် micrograd ပုံစံ၏ ရိုးရှင်းသော မူကွဲ ဖြစ်ပြီး $+$ နှင့် `*` ကိုသာ ပံ့ပိုးသည်။
- Demo output နှင့် lab output များသည် `python3` ဖြင့် run ၍ ရသည့် တကယ် ရလဒ်များ ဖြစ်သည်။
- ဤ revision တွင် သင်ခန်းစာကို 8-part standard (Intuitive Explanation → Visual Explanation → Mathematical
  Foundation → Step-by-Step Examples → AI Connection → Python Implementation → Knowledge Check) ဖြင့်
  ပြန်လည်ဖွဲ့စည်းထားသည်။ Step-by-Step ဥပမာ ၅ ခုနှင့် AI Connection အပိုင်းကို အသစ်ထည့်ထားပြီး ကိန်းများအားလုံးကို
  `python3` ဖြင့် run ၍ ပြန်လည်စစ်ဆေးထားသည်။ Formula၊ variable၊ code block၊ Run ရလဒ်၊ Figure နှင့်
  သမိုင်းအချက်များကို မပြောင်းလဲထားပါ။