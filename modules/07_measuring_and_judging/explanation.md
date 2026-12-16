# Module 07 — Measuring & Judging (တိုင်းတာခြင်းနှင့် အကဲဖြတ်ခြင်း)

![convex valley](../../images/ch07_convex_valley.svg)

*Figure — convex function (ဘယ်) တွင် တောင်ကြားတစ်ခုသာ၊ non-convex function (ညာ) တွင် local minimum များစွာ။*

## ဇာတ်လမ်းအစ

ဂရိဘာသာဖြင့် "geometry" သည် "မြေကို တိုင်းတာခြင်း" ဟု အဓိပ္ပာယ်ရသည်။ လွန်ခဲ့သော နှစ်ပေါင်း ၂,၃၀၀ ခန့်က
Euclid သည် "Elements" တွင် အမှတ်၊ မျဉ်း၊ စက်နှင့် မျက်နှာပြင်ကို axioms ဖြင့် သတ်မှတ်ပြီး "နှစ်ခု ဘယ်လောက် ကွာသလဲ"
ဟူသော မေးခွန်းမှ ညီမျှခြင်းများကို စနစ်တကျ တည်ဆောက်ခဲ့သည်။ သူ၏ Elements သည် သည်နှစ်ပေါင်း ၂,၀၀၀ ကျော်
သင်္ချာ၏ အခြေခံ ကျမ်း ဖြစ်ခဲ့သည်။

ထိုမှ ရာစုနှစ်များစွာကြာသော် ၁၈၀၉ တွင် Carl Friedrich Gauss သည် နက္ခတ်ဗေဒ တိုင်းတာမှုများ၏ error များကို
"စတုရန်းမြှောက်ချက် အနည်းဆုံး" ဖြင့် ချိန်ညှိသည့် least squares နည်းကို ထုတ်ဝေခဲ့သည်။ ၁၈၉၅ တွင်
Karl Pearson သည် "regression၊ heredity နှင့် panmixia" စာတမ်းတွင် correlation coefficient ကို
လူသုံးနာမည်ဖြစ်လာစေခဲ့သည်။ ထို ကိန်းသည် ယနေ့တိုင်း data နှစ်ခု "ဆက်စပ်နေသလား" ကို ဖြေသည့်
ပထမမေးခွန်း ဖြစ်နေဆဲ ဖြစ်သည်။

၁၉၃၆ တွင် Prasanta Chandra Mahalanobis သည် အိန္ဒိယလူဦးရေ၏ တိုင်းတာမှုအချက်အလက်များကို ခွဲခြားရာတွင်
"generalized distance" — feature များ၏ correlation ကို ထည့်တွက်သည့် အကွာအဝေး — ကို တင်ပြခဲ့သည်။
ထို အကြံသည် ယနေ့ anomaly detection နှင့် clustering တွင် Mahalanobis distance အဖြစ် ကျန်ရှိနေသည်။

ဤ module တွင် "တိုင်းတာ" ခြင်း၏ နည်းလမ်းသုံးမျိုးကို သင်သည် — vector နှစ်ခုကြား အကွာအဝေး၊ data ၏
ဖြန့်ကျဲမှုနှင့် ဆက်စပ်မှု၊ နှင့် function တစ်ခု၏ ပုံသဏ္ဍာန် (convex ဟုတ်မဟုတ်)။ သုံးမျိုးလုံးသည်
ML ၏ နေ့စဉ်တွက်ချက်မှုများတွင် ပါဝင်သည် — loss function ရွေးချယ်ခြင်း၊ overfitting ကို ကြည့်ခြင်း၊
optimization ကို ယုံကြည်ခြင်း။

## သမိုင်းနောက်ခံ

**Euclid (~300 BCE)** — "Elements" တွင် အကွာအဝေးနှင့် ဂျီဩမေတြီ၏ axioms များကို စုစည်းခဲ့သည်။
**René Descartes (1637)** — "La Géométrie" တွင် ကိုဩဒိနိတ် (coordinates) ဖြင့် ဂျီဩမေတြီကို အက္ခရာသင်္ချာ
ပြောင်းလဲခဲ့သဖြင့် `d = √((x₂−x₁)² + (y₂−y₁)²)` ဟူသော အကွာအဝေး ဖော်မြူလာ ပေါ်လာသည်။
**Gauss (1809)** — "Theoria motus corporum coelestium" တွင် least squares နည်းကို ဖော်ပြခဲ့သည်။
**Karl Pearson (1895)** — correlation coefficient ကို ဖော်ပြခဲ့သည် ("Notes on regression and inheritance
in the case of two parents", Proc. R. Soc. Lond. 58)။
**Paul Jaccard (1901)** — တိုက်ရိုက်ဖော်ပြချက်အရ "Étude comparative de la distribution florale dans une
portion des Alpes et des Jura" တွင် Jaccard index ကို သုံးခဲ့သည်။
**Charles Spearman (1904)** — "The proof and measurement of association between two things" တွင်
rank correlation ကို ဖော်ပြခဲ့သည်။
**Johan Jensen (1906)** — "Sur les fonctions convexes et les inégalités entre les valeurs moyennes"
တွင် Jensen's inequality ကို ဖော်ပြခဲ့သည်။
**Prasanta Chandra Mahalanobis (1936)** — "On the generalized distance in statistics" တွင်
covariance matrix ကို သုံးသည့် distance ကို တင်ပြခဲ့သည်။
**Vladimir Levenshtein (1965)** — "Binary codes capable of correcting deletions, insertions, and reversals"
တွင် edit distance ကို ဖော်ပြခဲ့သည်။ (လွတ်လပ်စွာ တူညီသည့် နည်းကို ၁၉၆၄ တွင် Abram Cherkassky
က ဖော်ပြထားကြောင်းလည်း သိရသည်။)
**Convex optimization** — ဤနယ်ပယ်ကို ၂၀ ရာစုအလယ်တွင် စနစ်တကျ တည်ဆောက်ခဲ့သည်။
အဓိက ကိရိယာများမှာ support hyperplanes (Hahn–Banach) နှင့် duality (Farkas 1902၊ von Neumann 1928
minimax) များ ဖြစ်သည်။ ယနေ့ conjugate gradient၊ interior point၊ ADMM စသည့် နည်းများသည် ထို အခြေခံ
ပေါ်တွင် တည်သည်။

![Karl Pearson](../../images/pearson.jpg)

*ပုံ — Karl Pearson, public domain, Wikimedia Commons*

![Carl Friedrich Gauss](../../images/gauss.jpg)

*ပုံ — Carl Friedrich Gauss (Christian Albrecht Jensen ပန်းချီ), public domain, Wikimedia Commons*

**Figure 1 — Data အမျိုးအစားအလိုက် အကွာအဝေး ရွေးချယ်ခြင်း**

```mermaid
flowchart TD
  Q{"data သည် မည်သည့်ပုံစံနည်း ?"} -->|"vector / ကိန်းတန်း"| V{"အရွယ်အစား (magnitude) အရေးကြီးသလား ?"}
  V -->|"စိတ်ဝင်စားသည်"| D["L1 / L2 / L∞<br/>Euclidean · Manhattan"]
  V -->|"မစိတ်ဝင်စားပါ"| C["cosine similarity<br/>angle · scale-invariant"]
  V -->|"feature များ ဆက်စပ်နေသည်"| M["Mahalanobis distance<br/>(x−y)ᵀ Σ⁻¹ (x−y)"]
  Q -->|"set / tag များ"| J["Jaccard similarity<br/>|A ∩ B| / |A ∪ B|"]
  Q -->|"string / စာသား"| L["edit distance<br/>Levenshtein"]
  Q -->|"probability distribution"| K["KL divergence<br/>cross-entropy"]
```

**ပုံရှင်းလင်းချက် (Figure 1):** "အကွာအဝေး" ကို ရွေးသည့်အခါ ပထမမေးခွန်းသည် data ပုံစံ ဖြစ်သည်။
Vector ဖြစ်လျှင် "vector ၏ အရွယ်အစား အရေးကြီးသလား" ဟု ဆက်မေးသည်။ အရွယ်အစား အရေးကြီးလျှင်
L1/L2/L∞ ကို သုံးသည်။ ဦးတည်ချက်သာ အရေးကြီးလျှင် (စာရွက်စာတမ်း သို့မဟုတ် embedding နှိုင်းယှဉ်ခြင်း)
cosine ကို သုံးသည်။ Feature များ တစ်ခုနှင့်တစ်ခု ဆက်စပ်နေလျှင် Mahalanobis က correlation ကို
ချိန်ညှိပေးသည်။ Set များအတွက် Jaccard၊ string များအတွက် edit distance၊ probability distribution များအတွက်
KL divergence ကို သုံးသည်။ ရွေးချယ်မှား (ဥပမာ scale မတူသော feature များကို L2 ဖြင့် တိုက်ရိုက်
နှိုင်းယှဉ်ခြင်း) လျှင် ရလဒ်သည် မှားယွင်းနိုင်သည်။

## အခြေခံသဘောတရား

### Norms နှင့် distances

Vector `x ∈ ℝⁿ` အတွက် norm တစ်ခုသည် "အရွယ်အစား" ကို တိုင်းသည်။

| Norm | Formula | အမည် | ဂုဏ်သတ္တိ |
|---|---|---|---|
| L1 | `‖x‖₁ = Σ |x_i|` | Manhattan | sparse ဖြစ်စေနိုင် (Lasso) |
| L2 | `‖x‖₂ = √(Σ x_i²)` | Euclidean | smooth၊ rotation-invariant |
| L∞ | `‖x‖∞ = max |x_i|` | Chebyshev | အကြီးဆုံး component ကိုသာ ကြည့် |

Distance သည် norm မှ `d(x, y) = ‖x − y‖` ဖြင့် ရသည်။ Euclidean distance သည် L2၊ Manhattan
distance သည် L1 ဖြစ်သည်။ `x = (1, 2)`, `y = (4, 6)` အတွက် ကွာခြားချက် `(3, 4)` ဖြစ်သဖြင့်
L1 = `3 + 4 = 7`၊ L2 = `√(9 + 16) = 5`၊ L∞ = `4` ဖြစ်သည်။ ဤအကွာအဝေး သုံးမျိုးအတွက်
`L∞ ≤ L2 ≤ L1` ဖြစ်သည်။ L1 နှင့် L2 သည် **homogeneous** ဖြစ်သည် — `d(2x, 2y) = 2 d(x, y)`။

**Cosine similarity** — `cos(θ) = (x · y) / (‖x‖₂ ‖y‖₂)`။ သည် −1 မှ 1 အထိ ဖြစ်သည်။
Vector တစ်ခုလုံးကို ကိန်းတစ်ခုဖြင့် မြှောက်လျှင် cosine မပြောင်းလဲပါ (scale-invariant)။
`x = (1, 2)`, `y = (4, 6)` အတွက် `16 / (√5 · √52) = 16 / 16.1245 = 0.992278` ဖြစ်သည်။

**Mahalanobis distance** — feature များ တစ်ခုနှင့်တစ်ခု ဆက်စပ်နေလျှင် L2 သည် မှားယွင်းသည့်
အာရုံခံစားမှုကို ပေးနိုင်သည် (ဆက်စပ်နေသော feature နှစ်ခုကို နှစ်ကြိမ်ရေတွက်သကဲ့သို့)။
Covariance matrix `Σ` ကို သုံး၍ `d(x, y) = √((x − y)ᵀ Σ⁻¹ (x − y))` ဖြင့် တွက်သည်။
`Σ = I` ဖြစ်လျှင် L2 နှင့် တူသည်။

**Jaccard similarity** — set `A`, `B` အတွက် `J(A, B) = |A ∩ B| / |A ∪ B|`။ `0` မှ `1` အထိ။
Tag များ၊ word set များ၊ recommendation တွင် သုံးသည်။ Distance လိုလျှင် `1 − J` ကို ယူသည်။

**Edit distance (Levenshtein)** — string `a` ကို `b` သို့ ပြောင်းရန် လိုအပ်သည့် insert၊ delete၊ substitute
အနည်းဆုံး အရေအတွက်။ Dynamic programming ဖြင့် `O(mn)` တွက်သည်။ Spell checking၊ DNA alignment၊
fuzzy matching တွင် သုံးသည်။

### Descriptive statistics

| တိုင်းတာမှု | Formula | အဓိပ္ပာယ် |
|---|---|---|
| Mean | `x̄ = (1/n) Σ x_i` | အလယ်ဗဟို (outlier ကို ခံနိုင်ရည်နည်း) |
| Median | စီထားသော data ၏ အလယ်ကိန်း | outlier ကို ခံနိုင်ရည်ရှိ |
| Population variance | `σ² = (1/n) Σ (x_i − x̄)²` | data တစ်ခုလုံး သိလျှင် |
| Sample variance | `s² = (1/(n−1)) Σ (x_i − x̄)²` | နမူနာမှ ခန့်မှန်းလျှင် (Bessel's correction) |
| Standard deviation | `σ = √σ²` | variance ၏ unit ကို data ၏ unit သို့ ပြန်ပြောင် |
| z-score | `z = (x − x̄) / σ` | ပျမ်းမျှမှ သွေဖည်မှုကို sd unit ဖြင့် |

`[2, 4, 4, 4, 5, 5, 7, 9]` အတွက် mean = 5၊ median = 4.5၊ population variance = 4 (sd = 2)၊
sample variance = `32/7 = 4.571429`။ z-scores များသည် `[−1.5, −0.5, −0.5, −0.5, 0, 0, 1, 2]` ဖြစ်ပြီး
ပေါင်းလဒ်သည် 0 ဖြစ်သည်၊ mean(z²) = 1 ဖြစ်သည်။

### Correlation

**Pearson correlation** — `r = cov(X, Y) / (σ_X σ_Y)`။ — `−1` မှ `1` အထိ။ သည် **linear**
ဆက်စပ်မှုကိုသာ တိုင်းသည်။ `y = 2x + 1` အတွက် `r = 1.0`။ သို့သော် `y = x³` (x = 1…5)
သည် တင်းတင်းကြပ်ကြပ် ဆက်စပ်နေသော်လည်း linear မဟုတ်သဖြင့် `r = 0.943118` သာ ရသည်။

**Spearman correlation** — data များကို **rank** ပြောင်းပြီး Pearson ကို တွက်ခြင်း။
ဆက်စပ်မှု တိုးလျှင် သို့မဟုတ် လျော့လျှင် (monotonic) ကို ဖမ်းသည်။ `y = x³` အတွက်
Spearman = 1.0 ရသည်။ Outlier ကိုလည်း ခံနိုင်ရည်ရှိသည်။

**Covariance နှင့် correlation** — covariance သည် `X`, `Y` ၏ unit နှစ်ခုကို ကိုင်ထားသဖြင့်
အရွယ်အစားပေါ် မူတည်၍ ကြီးငယ်ပြောင်းသည်။ correlation သည် unit မဲ့ပြီး −1…1 အတွင်းသာ ရှိသည်။
Correlation သည် linear ဆက်စပ်မှုကိုသာ တိုင်းသည် — `Y = X²` ကဲ့သို့သော ဆက်စပ်မှုကို လွတ်နိုင်သည်။

### Convexity နှင့် Jensen

**Convex set** — set `C` အတွင်းရှိ အမှတ်နှစ်ခုကို ဆက်သောမျဉ်းပေါ်ရှိ အမှတ်တိုင်းသည် `C` အတွင်း ရှိသည်။

**Convex function** — domain တစ်ခုလုံးတွင် `t ∈ [0, 1]` အတွက် —

`f(t x + (1 − t) y) ≤ t f(x) + (1 − t) f(y)`

ဟု ဖြစ်သည်။ ဂရပ်ဖစ်အရ "မျဉ်းကြိုးသည် ဂရပ်၏ အပေါ်ဘက်တွင် ရှိသည်" ဟု ဆိုနိုင်သည်။

**စစ်ဆေးနည်းများ**

1. **First-order** — `f(y) ≥ f(x) + ∇f(x)ᵀ (y − x)` (differentiable ဖြစ်လျှင်)
2. **Second-order (1D)** — `f''(x) ≥ 0` domain တစ်ခုလုံးတွင်။ Discrete တွင် second difference
   `f(x+h) − 2f(x) + f(x−h) > 0`။
3. **Second-order (multi)** — Hessian `∇²f(x)` သည် **positive semi-definite (PSD)** ဖြစ်ရမည် —
   eigenvalue အားလုံး `≥ 0`။
4. **Jensen's inequality** — convex `f` နှင့် random variable `X` အတွက်
   `f(E[X]) ≤ E[f(X)]`။

**ဥပမာ** — `f(x) = x²` သည် convex ဖြစ်သည် (`f'' = 2 > 0`)။ `g(x) = x³` သည် convex မဟုတ်ပါ —
`g'' = 6x` ဖြစ်သဖြင့် `x < 0` တွင် အနုတ်ဖြစ်သည်။ Second difference ဖြင့် ကြည့်လျှင်
`g(0) − 2g(−1) + g(−2) = 0 + 2 − 8 = −6 < 0` ဖြစ်သည်။

**Optimization တွင် convexity အဘယ်ကြောင့် အရေးကြီးသနည်း**

- Convex function ၏ **local minimum တိုင်းသည် global minimum** ဖြစ်သည်။ ထို့ကြောင့် gradient descent
  သည် မည်သည့်နေရာမှစစေ တူညီသော တောင်ကြားသို့ ရောက်သည်။
- Non-convex function တွင် local minimum များစွာ ရှိပြီး စမှတ်ပေါ် မူတည်၍ ရလဒ် ကွဲပြားသည်။
  Neural network ၏ loss surface သည် non-convex ဖြစ်သော်လည်း SGD သည် လက်တွေ့တွင် ကောင်းသော
  minima ကို ရှာနိုင်သည်ဟု လက်တွေ့ပြထားသည်။
- **Regularized linear models** (linear regression, logistic regression + L2) ၏ loss သည် convex ဖြစ်သဖြင့်
  ဖြေရှင်းချက်သည် ထူးခြားပြီး တွက်ချက်မှု တည်ငြိမ်သည်။

**Figure 2 — Function တစ်ခု convex ဟုတ်မဟုတ် စစ်ဆေးခြင်း**

```mermaid
flowchart TD
  S["f(x) ပေးထားသည်"] --> D{"differentiable လား ?"}
  D -->|"ရ"| H["Hessian ∇²f(x) ကို တွက်ပါ"]
  H --> P{"eigenvalue အားလုံး ≥ 0 ?"}
  P -->|"ဟုတ် (domain တစ်ခုလုံး)"| C["convex ✓<br/>local min = global min"]
  P -->|"မဟုတ်"| N["convex မဟုတ် ✗<br/>local min များစွာ ဖြစ်နိုင်"]
  D -->|"မရ"| J["Jensen စစ်ဆေးခြင်း<br/>f(tx+(1−t)y) ≤ t f(x)+(1−t) f(y)"]
  J -->|"အားလုံး t အတွက် ဟုတ်"| C
  J -->|"တစ်ခုခုတွင် မဟုတ်"| N
  C --> O["gradient descent သည် global optimum သို့ ရောက်သည်"]
```

**ပုံရှင်းလင်းချက် (Figure 2):** Function တစ်ခု convex ဟုတ်မဟုတ်ကို စစ်သည့်အခါ derivative ရလျှင်
Hessian ကို တွက်၍ eigenvalue အားလုံး အပေါင်းကိန်းဖြစ်ကြောင်း စစ်သည်။ domain တစ်ခုလုံးတွင်
ထိုသို့ဖြစ်လျှင် convex ဖြစ်ပြီး gradient descent သည် မည်သည့်နေရာမှစစေ global minimum ကို
ရောက်သည်။ Derivative မရလျှင် (သို့မဟုတ် လက်တွေ့စစ်လိုလျှင်) Jensen ၏ inequality ကို
နမူနာအမှတ်များဖြင့် စစ်နိုင်သည်။ မည်သည့်နေရာတွင်မဆို မဟုတ်လျှင် non-convex ဖြစ်ပြီး
local minimum များစွာ ဖြစ်နိုင်သည်။

## နည်းလမ်း နှိုင်းယှဉ်ချက်

| Metric | Data ပုံစံ | Scale ကို ခံနိုင်ရည် | သတိ |
|---|---|---|---|
| L1 / Manhattan | vector | မခံ (scale နှင့်အညီ တိုး) | sparse ကို အားပေး |
| L2 / Euclidean | vector | မခံ | rotation-invariant |
| Cosine | vector | ခံ (scale-invariant) | magnitude ကို လုံးဝ မကြည့် |
| Mahalanobis | vector + covariance | ခံ (correlation ကို ချိန်ညှိ) | `Σ` ကို ခန့်မှန်းရန် data လိုသည် |
| Jaccard | set | — | set အရွယ်အစား ကွဲပြားမှုကို ချိန်ညှိ |
| Levenshtein | string | — | `O(mn)` |
| Pearson | ကိန်းတန်း ၂ ခု | ခံ | linear ကိုသာ ကြည့် |
| Spearman | ကိန်းတန်း ၂ ခု | ခံ | monotonic ကို ကြည့် |

## လက်တွေ့ဥပမာ

```python
import math
xs = [1, 2, 3, 4, 5]
ys = [x ** 3 for x in xs]
def pearson(a, b):
    ma, mb = sum(a) / len(a), sum(b) / len(b)
    num = sum((x - ma) * (y - mb) for x, y in zip(a, b))
    den = math.sqrt(sum((x - ma) ** 2 for x in a) * sum((y - mb) ** 2 for y in b))
    return num / den
print("Pearson(x, x^3) =", round(pearson(xs, ys), 6))
print("Jensen x^2: f(mean) =", (sum(xs)/len(xs))**2, "<= mean f =", round(sum(x**2 for x in xs)/len(xs), 2))
```

Run ရလဒ် —

```
Pearson(x, x^3) = 0.943118
Jensen x^2: f(mean) = 9.0 <= mean f = 11.0
```

လိုင်းတိုင်း၏ တာဝန် — `pearson` သည် mean နှစ်ခုကို နုတ်ပြီး covariance ကို sd နှစ်ခု၏ မြှောက်လဒ်ဖြင့်
စားသည်။ `y = x³` သည် မျဉ်းမဟုတ်သော်လည်း တင်းတင်းကြပ်ကြပ် တိုးနေသဖြင့် Pearson သည် `0.943118` သာ
ရသည် (Spearman ဆိုလျှင် `1.0`)။ ဒုတိယလိုင်းသည် Jensen's inequality ကို `x²` အတွက် စစ်သည် —
`x` ၏ ပျမ်းမျှ `3` ဖြစ်သဖြင့် `f(3) = 9`၊ mean of squares သည် `(1+4+9+16+25)/5 = 11` ဖြစ်သဖြင့်
`9 ≤ 11` ဖြစ်သည်။

## သတိထားရမည့်အချက်များ

- **Scale ကို မချိန်ညှ်ဘဲ distance တွက်လျှင်** — feature တစ်ခုက ကိန်းကြီး (ဥပမာ ဝင်ငွေ)
  ဖြစ်ပြီး အခြားတစ်ခုက ကိန်းငယ် (ဥပမာ အသက်) ဖြစ်လျှင် L2 သည် ကိန်းကြီး feature ကိုသာ
  ကြည့်သည်။ Standardize (z-score) လုပ်ပါ။
- **Cosine သည် magnitude ကို လုံးဝ မကြည့်ပါ** — "0" vector နှင့် cosine မတွက်ရ။
- **Pearson သည် linear ကိုသာ ကြည့်သည်** — ဂရပ်ကို မမြင်ဘဲ `r` ကို မယုံရ။ Anscombe's quartet
  သည် `r` တူသော်လည်း data ပုံစံ လုံးဝကွဲသော set ၄ ခု ဖြစ်သည်။
- **Population vs sample variance** — `n` နှင့် `n − 1` ကို မရောရ။ Library အများစုသည် sample
  (`ddof=1`) ကို default သုံးသည်။
- **Outlier နှင့် mean** — mean သည် outlier ကို ခံနိုင်ရည်နည်းသည်။ Median နှင့် IQR ကို တွဲကြည့်ပါ။
- **Correlation ≠ causation** — `r` ကြီးခြင်းသည် အကြောင်းရင်း ဆက်နွယ်မှုကို မဆိုသည်။
- **Convexity ကို local point တစ်ခုတည်းတွင် မစစ်ရ** — domain တစ်ခုလုံးတွင် စစ်ရသည်။
  Hessian PSD ကို အမှတ်တိုင်းတွင် စစ်ရမည်။
- **`f'' > 0` နှင့် `f'' ≥ 0`** — strict convexity လိုလျှင် `>`၊ convex အတွက် `≥` သုံးသည်။
- **Jensen ၏ ဦးတည်ချက်** — convex အတွက် `f(E[X]) ≤ E[f(X)]`။ Concave (ဥပမာ `log`) အတွက်
  ပြောင်းပြန် `f(E[X]) ≥ E[f(X)]` ဖြစ်သည်။
- **Norms ၏ ဂုဏ်သတ္တိ** — distance တစ်ခုဖြစ်ရန် non-negative၊ symmetric၊ triangle inequality နှင့်
  `d(x, y) = 0 ⇔ x = y` လိုသည်။ Cosine သည် triangle inequality မလိုက်နာသဖြင့် metric မဟုတ်ပါ။

## မိမိကိုယ်ကို စစ်ဆေးခြင်း

**မေးခွန်း ၁။** `x = (1, 2)`, `y = (4, 6)` အတွက် L1၊ L2၊ L∞ နှင့် cosine ကို ရှာပါ။
**အဖြေ။** L1 = 7၊ L2 = 5၊ L∞ = 4၊ cosine = `16/√(5·52) = 16/16.1245 = 0.992278`။

**မေးခွန်း ၂။** `[2, 4, 4, 4, 5, 5, 7, 9]` ၏ mean၊ population variance၊ sample variance ကို ရှာပါ။
**အဖြေ။** mean 5၊ population variance 4၊ sample variance `32/7 = 4.571429`။

**မေးခွန်း ၃။** `y = x³` (x > 0) အတွက် Pearson နှင့် Spearman မည်သို့ ကွာသနည်း။
**အဖြေ။** x = 1…5 တွင် Pearson = 0.943118 (linear မဟုတ်)၊ Spearman = 1.0 (monotonic)။

**မေးခွန်း ၄။** `f(x) = x²` သည် convex ဖြစ်ကြောင်း Hessian ဖြင့် ပြပါ။ Jensen ကို x = 1, 3
ဖြင့် စစ်ပါ။
**အဖြေ။** `f''(x) = 2 > 0`။ `f(2) = 4 ≤ (1 + 9)/2 = 5`။

## Technical review notes

- သမိုင်းအချက်များ — Euclid (~300 BCE)၊ Descartes 1637၊ Gauss 1809၊ Pearson 1895 (Proc. R. Soc.
  Lond. 58)၊ Jaccard 1901၊ Spearman 1904၊ Jensen 1906၊ Mahalanobis 1936၊ Levenshtein 1965၊
  Farkas 1902 / von Neumann 1928 တို့ကို စစ်ဆေးထားသည်။
- `x=(1,2)`, `y=(4,6)` အတွက် cosine သည် `16/√(5·52) = 0.992278` ဖြစ်သည်။ MODULE_SPEC တွင်
  မူလက `0.9955` ဟု ရေးထားခဲ့သည်မှာ တွက်ချက်မှုအမှား ဖြစ်သဖြင့် `0.99228` (tol `1e-3`) သို့
  ပြင်ဆင်ထားသည်။
- `y = x³` (x = 1…5) ၏ Pearson သည် `0.943118` ဖြစ်သည်။ Spearman သည် rank ပြောင်းပြီး
  Pearson တွက်ခြင်းဖြင့် `1.0` ရသည်။
- Jensen ကို `x²` ပေါ်တွင် `[0, 4]` နှင့် `[1, 3]` အမှတ်များဖြင့် စစ်ထားသည်။ `g(x) = x³` ၏
  second difference သည် x = −1 တွင် `−6 < 0` ဖြစ်သဖြင့် convex မဟုတ်ကြောင်း စစ်ထားသည်။
- Lab output နှင့် demo output များသည် `python3` ဖြင့် run ၍ ရသည့် တကယ် ရလဒ်များ ဖြစ်သည်။
