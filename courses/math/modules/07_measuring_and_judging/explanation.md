# Module 07 — Measuring & Judging (တိုင်းတာခြင်းနှင့် အကဲဖြတ်ခြင်း)

![convex valley](../../images/ch07_convex_valley.svg)

*Figure — convex function (ဘယ်) တွင် တောင်ကြားတစ်ခုသာ၊ non-convex function (ညာ) တွင် local minimum များစွာ။*

## ဇာတ်လမ်းအစ

ဂရိဘာသာဖြင့် "geometry" သည် "မြေကို တိုင်းတာခြင်း" ဟု အဓိပ္ပာယ်ရသည်။ လွန်ခဲ့သော နှစ်ပေါင်း ၂,၃၀၀ ခန့်က
Euclid သည် "Elements" တွင် အမှတ်၊ မျဉ်း၊ စက်နှင့် မျက်နှာပြင်ကို axioms ဖြင့် သတ်မှတ်ပြီး "နှစ်ခု ဘယ်လောက် ကွာသလဲ"
ဟူသော မေးခွန်းမှ ညီမျှခြင်းများကို စနစ်တကျ တည်ဆောက်ခဲ့သည်။ သူ၏ Elements သည် နှစ်ပေါင်း ၂,၀၀၀ ကျော်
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
optimization ကို ယုံကြည်ခြင်း။ Model တစ်ခု "ကောင်းသည်" ဟု ပြောရန်လည်း တိုင်းတာမှု လိုသည် —
prediction နှင့် အမှန်တကယ်တန်ဖိုး မည်မျှ ဝေးသည်ကို အကွာအဝေးဖြင့် တိုင်းပြီး၊ ထို အကွာအဝေးကို လျော့ချရန်
function ၏ ပုံသဏ္ဍာန်က မည်သည့် အာမခံချက် ပေးနိုင်သည်ကို convexity က ဆုံးဖြတ်သည်။

သင်ခန်းစာကို အောက်ပါအစဉ်အတိုင်း ဖတ်ရမည် —

1. **Introduction** — သင်ဘာကို လေ့လာမည်ကို သိရမည် (ဤအပိုင်း)။
2. **Intuitive Explanation** — နေ့စဉ်ဘဝ ဥပမာဖြင့် အရင် နားလည်ရမည်။
3. **Visual Explanation** — ပုံနှင့် diagram ဖြင့် မြင်ရမည်။
4. **Mathematical Foundation** — formula နှင့် သင်္ချာအခြေခံကို တိကျစွာ လေ့လာရမည်။
5. **Step-by-Step Examples** — တွက်ချက်ပုံကို အဆင့်ဆင့် လိုက်ရမည်။
6. **AI Connection** — Neural Network နှင့် Transformer တွင် မည်သို့သုံးသည်ကို ချိတ်ဆက်ရမည်။
7. **Python Implementation** — code ဖြင့် လက်တွေ့ စမ်းရမည်။
8. **Knowledge Check** — မိမိကိုယ်တိုင် ပြန်ဖြေရမည်။

## သမိုင်းနောက်ခံ

**Euclid (~300 BCE)** — "Elements" တွင် အကွာအဝေးနှင့် ဂျီဩမေတြီ၏ axioms များကို စုစည်းခဲ့သည်။
**René Descartes (1637)** — "La Géométrie" တွင် ကိုဩဒိနိတ် (coordinates) ဖြင့် ဂျီဩမေတြီကို အက္ခရာသင်္ချာ
ပြောင်းလဲခဲ့သဖြင့် `$d = \sqrt{(x_2-x_1)^2 + (y_2-y_1)^2}$ ဟူသော အကွာအဝေး ဖော်မြူလာ ပေါ်လာသည်။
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

## အခြေခံသဘောတရား

### Intuitive Explanation — နေ့စဉ်ဘဝ ဥပမာများဖြင့်

**အကွာအဝေး (distance)** ကို မြို့တစ်မြို့ထဲတွင် ခရီးသွားခြင်းဖြင့် စဉ်းစားပါ။ လမ်းများသည် စတုရန်းကွက်များ
(grid) အဖြစ် ဖောက်ထားသော မြို့တွင် အမှတ် A မှ အမှတ် B သို့ ကားမောင်းလျှင် အရှေ့-အနောက် လမ်းကြားများနှင့်
တောင်-မြောက် လမ်းကြားများကို ပေါင်း၍ သွားရသည်။ ထို မောင်းရသည့် အကွာအဝေးသည် **L1 (Manhattan)** ဖြစ်သည်။
ငှက်တစ်ကောင်ကဲ့သို့ တိုက်ရိုက် ပျံသွားလျှင် ရသည့် မျဉ်းဖြောင့် အကွာအဝေးသည် **L2 (Euclidean)** ဖြစ်သည်။
ဦးတည်ချက် တစ်ခုချင်းစီတွင် အကြီးဆုံး ကွာဟချက် တစ်ခုတည်းကိုသာ ကြည့်လျှင် **L∞** ဖြစ်သည် —
"အဆိုးဆုံး ဝင်ရိုးတစ်ခုတွင် ဘယ်လောက် လွဲသလဲ" ဟု ဖတ်နိုင်သည်။ ထို့ကြောင့် အကွာအဝေး တစ်မျိုးတည်း မဟုတ်ဘဲ
မေးခွန်းပေါ် မူတည်၍ တိုင်းတာမှု ရွေးရသည်။

**Cosine similarity** ကို သံလိုက်အိမ်မြှောင် နှစ်ခုဖြင့် မြင်ပါ။ အိမ်မြှောင်နှစ်ခုသည် ဦးတည်ချက် တူလျှင်
တစ်ခုက တိုပြီး တစ်ခုက ရှည်သော်လည်း "တူညီသည်" ဟု ဆိုနိုင်သည်။ Cosine သည် vector ၏ အလျားကို လုံးဝ
မကြည့်ဘဲ ဦးတည်ချက် (angle) ကိုသာ တိုင်းသည်။ စာရွက်စာတမ်း တိုတစ်ခုနှင့် ရှည်တစ်ခုတွင် အကြောင်းအရာ
တူညီစွာ ပါလျှင် word-count vector ၏ အလျား မတူသော်လည်း cosine သည် မြင့်နေမည် ဖြစ်သည်။

**Jaccard similarity** ကို ဈေးခြင်းတောင်း နှစ်ခုဖြင့် မြင်ပါ။ ခြင်းတောင်းနှစ်ခုတွင် တူညီစွာ ပါသည့်
ပစ္စည်းအရေအတွက်ကို ပစ္စည်းအမျိုးအစား စုစုပေါင်းဖြင့် စားခြင်း ဖြစ်သည် — "ဘယ်လောက် ထပ်တူကျသလဲ" ကို
ရာခိုင်နှုန်းဖြင့် ဖြေသည်။ Tag များ၊ နှစ်သက်ရာ စာရင်းများ နှိုင်းယှဉ်ရာတွင် သဘာဝကျသည်။
**Edit distance** မှာ စာလုံးပေါင်း မှားနေသည့် စကားလုံးတစ်လုံးကို ပြင်ရန် အနည်းဆုံး လက်နှိပ်ရမည့်
အကြိမ်အရေအတွက် ဖြစ်သည် — ဖျက်ခြင်း၊ ထည့်ခြင်း၊ အစားထိုးခြင်း တစ်ကြိမ်စီကို တစ်ဆင့်ဟု ရေတွက်သည်။

**ဖြန့်ကျဲမှု (spread)** ကို စာသင်ခန်းတစ်ခု၏ စာမေးပွဲအမှတ်များဖြင့် မြင်ပါ။ အမှတ်အားလုံး ၇၀ ဝန်းကျင်
စုနေလျှင် ပျမ်းမျှတစ်ခုတည်းက အတန်းတစ်ခုလုံးကို ကိုယ်စားပြုနိုင်သည်။ တစ်ဝက်က ၄၀၊ ကျန်တစ်ဝက်က ၉၅
ဖြစ်နေလျှင် ပျမ်းမျှတူသော်လည်း အတန်း၏ အခြေအနေ လုံးဝ မတူပါ။ Variance နှင့် standard deviation သည်
ထို "ကွဲပြားမှု" ကို ကိန်းတစ်ခုဖြင့် ဖော်ပြသည်။ Outlier ဥပမာ — လူဆယ်ဦး၏ ဝင်ငွေထဲသို့
ဘီလီယံနာတစ်ဦး ရောက်လာလျှင် mean သည် ခုန်တက်သွားသော်လည်း median သည် နဂိုအတိုင်း နီးပါး ရှိနေသည်။
ထို့ကြောင့် mean နှင့် median ကို တွဲကြည့်ရသည်။

**Correlation** ကို "နှစ်ခု တပြိုင်နက် ရွှေ့သလား" ဟု မှတ်ပါ။ အရပ်ရှည်သူသည် ကိုယ်အလေးချိန်လည်း
များလေ့ရှိလျှင် အရပ်နှင့် ကိုယ်အလေးချိန်သည် အပေါင်း ဆက်စပ်မှု ရှိသည်။ သို့သော် ဆက်စပ်မှုသည်
အကြောင်းရင်း မဟုတ်ပါ — ရေခဲမုန့် ရောင်းအားနှင့် ရေနစ်မှု နှစ်ခုလုံး နွေရာသီတွင် တက်ခြင်းသည်
တစ်ခုက တစ်ခုကို ဖြစ်စေခြင်း မဟုတ်ပါ။ Pearson သည် မျဉ်းဖြောင့် ဆက်စပ်မှုကိုသာ တိုင်းသဖြင့်
ကွေးနေသော ဆက်စပ်မှုကို လွတ်နိုင်သည် — ထိုအခါ rank အစဉ်ကို ကြည့်သည့် Spearman က ပိုစိတ်ချရသည်။

**Convexity** ကို ခွက်တစ်လုံးနှင့် တောင်တန်းတစ်ခုဖြင့် မြင်ပါ။ Convex function သည် ခွက်ကဲ့သို့
အောက်ခြေ တစ်ခုတည်းသာ ရှိသည် — မည်သည့်နေရာမှ စ၍ ဆင်းဆင်း တူညီသော အောက်ခြေသို့ ရောက်သည်။
Non-convex function သည် တောင်ကြားများစွာပါသော တောင်တန်းကဲ့သို့ ဖြစ်သည် — စမှတ်ပေါ် မူတည်၍
မည်သည့် တောင်ကြားတွင် ရပ်သွားမည်ကို မသိရ။ Neural network ၏ loss surface သည် တောင်တန်းပုံစံ
ဖြစ်သဖြင့် training တွင် မည်သည့် အာမခံချက် ရနိုင်သည်ကို နားလည်ရန် convexity သည် အခြေခံ ဖြစ်သည်။

### Visual Explanation — ပုံများဖြင့် ကြည့်ခြင်း

အထက်ပါ plate ပုံတွင် ဘယ်ဘက်သည် convex function `$f(x) = x^2$ ဖြစ်သည် — တောင်ကြား (valley) တစ်ခုတည်းသာ
ရှိပြီး မည်သည့်နေရာမှ gradient descent စသည်ဖြစ်စေ global minimum တစ်ခုတည်းသို့ ရောက်သည်။ ညာဘက်သည်
non-convex function ဖြစ်သည် — အမြင့်အနိမ့် များစွာကြားတွင် local minimum များစွာ ရှိသဖြင့်
စမှတ်က မည်သည့်နေရာတွင် ရပ်သွားမည်ကို ဆုံးဖြတ်သည်။ ပုံအောက်ခြေ၏ စည်းမျဉ်းသည် convexity ၏
လက်တွေ့စစ်နည်း ဖြစ်သည် — ဦးတည်ချက်တိုင်းတွင် second derivative `$\ge 0$ (Hessian positive semi-definite)
ဖြစ်လျှင် convex ဖြစ်သည်။ ဤ module ၏ အဓိကမေးခွန်းကို ပုံက တိုက်ရိုက်ပြသည် — loss ၏ ပုံသဏ္ဍာန်က
training ၏ အာမခံချက်ကို ဆုံးဖြတ်သည်။

အကွာအဝေး ရွေးချယ်ပုံကို အောက်ပါ decision diagram ဖြင့် ကြည့်ပါ —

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

Convex ဟုတ်မဟုတ် စစ်ဆေးသည့် လမ်းကြောင်းကိုမူ အောက်ရှိ Mathematical Foundation အပိုင်း၏
**Figure 2** တွင် ပြထားသည် — derivative ရလျှင် Hessian ၏ eigenvalue များကို စစ်သည့်လမ်း၊
မရလျှင် Jensen ၏ inequality ကို နမူနာအမှတ်များဖြင့် စစ်သည့်လမ်း ဟူ၍ လမ်းနှစ်သွယ် ရှိသည်ကို
ထိုပုံတွင် တွေ့ရမည်။

### Mathematical Foundation — သင်္ချာအခြေခံ

#### Norms နှင့် distances

Vector `$x \in \mathbb{R}^n$ အတွက် norm တစ်ခုသည် "အရွယ်အစား" ကို တိုင်းသည်။

| Norm | Formula | အမည် | ဂုဏ်သတ္တိ |
|---|---|---|---|
| L1 | `$\|x\|_1 = \sum |x_i|$ | Manhattan | sparse ဖြစ်စေနိုင် (Lasso) |
| L2 | `$\|x\|_2 = \sqrt{\sum x_i^2}$ | Euclidean | smooth၊ rotation-invariant |
| L∞ | `$\|x\|_\infty = \max |x_i|$ | Chebyshev | အကြီးဆုံး component ကိုသာ ကြည့် |

Distance သည် norm မှ `$d(x, y) = \|x - y\|$ ဖြင့် ရသည်။ Euclidean distance သည် L2၊ Manhattan
distance သည် L1 ဖြစ်သည်။ `$x = (1, 2)$, `$y = (4, 6)$ အတွက် ကွာခြားချက် `(3, 4)` ဖြစ်သဖြင့်
L1 = `$3 + 4 = 7$၊ L2 = `$\sqrt{9 + 16} = 5$၊ L∞ = `4` ဖြစ်သည်။ ဤအကွာအဝေး သုံးမျိုးအတွက်
`$L_\infty \le L_2 \le L_1$ ဖြစ်သည်။ L1 နှင့် L2 သည် **homogeneous** ဖြစ်သည် — `$d(2x, 2y) = 2\, d(x, y)$။

**Cosine similarity** — `$\cos(\theta) = (x \cdot y) / (\|x\|_2\, \|y\|_2)$။ တန်ဖိုးသည် −1 မှ 1 အထိ ရှိသည်။
Vector တစ်ခုလုံးကို ကိန်းတစ်ခုဖြင့် မြှောက်လျှင် cosine မပြောင်းလဲပါ (scale-invariant)။
`$x = (1, 2)$, `$y = (4, 6)$ အတွက် `$16 / (\sqrt{5} \cdot \sqrt{52}) = 16 / 16.1245 = 0.992278$ ဖြစ်သည်။

**Mahalanobis distance** — feature များ တစ်ခုနှင့်တစ်ခု ဆက်စပ်နေလျှင် L2 သည် မှားယွင်းသည့်
အာရုံခံစားမှုကို ပေးနိုင်သည် (ဆက်စပ်နေသော feature နှစ်ခုကို နှစ်ကြိမ်ရေတွက်သကဲ့သို့)။
Covariance matrix `$\Sigma$ ကို သုံး၍ `$d(x, y) = \sqrt{(x - y)^{T}\, \Sigma^{-1}\, (x - y)}$ ဖြင့် တွက်သည်။
`$\Sigma = I$ ဖြစ်လျှင် L2 နှင့် တူသည်။

**Jaccard similarity** — set `A`, `B` အတွက် `$J(A, B) = |A \cap B| / |A \cup B|$။ `0` မှ `1` အထိ။
Tag များ၊ word set များ၊ recommendation တွင် သုံးသည်။ Distance လိုလျှင် `$1 - J$ ကို ယူသည်။
ဥပမာ — `$A = \{\text{python}, \text{ml}, \text{math}\}$, `$B = \{\text{ml}, \text{math}, \text{stats}\}$ ဖြစ်လျှင် intersection တွင် ၂ ခု၊
union တွင် ၄ ခု ရှိသဖြင့် `$J = 2/4 = 0.5$ ဖြစ်သည်။

**Edit distance (Levenshtein)** — string `a` ကို `b` သို့ ပြောင်းရန် လိုအပ်သည့် insert၊ delete၊ substitute
အနည်းဆုံး အရေအတွက်။ Dynamic programming ဖြင့် `$O(mn)$ တွက်သည်။ Spell checking၊ DNA alignment၊
fuzzy matching တွင် သုံးသည်။ ဥပမာ — "kitten" ကို "sitting" သို့ ပြောင်းရန် အနည်းဆုံး ၃ ဆင့် လိုသည်
(k→s အစားထိုး၊ e→i အစားထိုး၊ အဆုံးတွင် g ထည့်)။

#### Descriptive statistics

| တိုင်းတာမှု | Formula | အဓိပ္ပာယ် |
|---|---|---|
| Mean | `$\bar{x} = (1/n) \sum x_i$ | အလယ်ဗဟို (outlier ကို ခံနိုင်ရည်နည်း) |
| Median | စီထားသော data ၏ အလယ်ကိန်း | outlier ကို ခံနိုင်ရည်ရှိ |
| Population variance | `$\sigma^2 = (1/n) \sum (x_i - \bar{x})^2$ | data တစ်ခုလုံး သိလျှင် |
| Sample variance | `$s^2 = (1/(n-1)) \sum (x_i - \bar{x})^2$ | နမူနာမှ ခန့်မှန်းလျှင် (Bessel's correction) |
| Standard deviation | `$\sigma = \sqrt{\sigma^2}$ | variance ၏ unit ကို data ၏ unit သို့ ပြန်ပြောင်း |
| z-score | `$z = (x - \bar{x}) / \sigma$ | ပျမ်းမျှမှ သွေဖည်မှုကို sd unit ဖြင့် |

`[2, 4, 4, 4, 5, 5, 7, 9]` အတွက် mean = 5၊ median = 4.5၊ population variance = 4 (sd = 2)၊
sample variance = `$32/7 = 4.571429$။ z-scores များသည် `$[-1.5, -0.5, -0.5, -0.5, 0, 0, 1, 2]$ ဖြစ်ပြီး
ပေါင်းလဒ်သည် 0 ဖြစ်သည်၊ mean(z²) = 1 ဖြစ်သည်။

#### Correlation

**Pearson correlation** — `$r = \operatorname{cov}(X, Y) / (\sigma_X\, \sigma_Y)$။ တန်ဖိုးသည် `$-1$ မှ `1` အထိ ရှိသည်။
**linear** ဆက်စပ်မှုကိုသာ တိုင်းသည်။ `$y = 2x + 1$ အတွက် `$r = 1.0$။ သို့သော် `$y = x^3$ (x = 1…5)
သည် တင်းတင်းကြပ်ကြပ် ဆက်စပ်နေသော်လည်း linear မဟုတ်သဖြင့် `$r = 0.943118$ သာ ရသည်။

**Spearman correlation** — data များကို **rank** ပြောင်းပြီး Pearson ကို တွက်ခြင်း။
ဆက်စပ်မှု တိုးလျှင် သို့မဟုတ် လျော့လျှင် (monotonic) ကို ဖမ်းသည်။ `$y = x^3$ အတွက်
Spearman = 1.0 ရသည်။ Outlier ကိုလည်း ခံနိုင်ရည်ရှိသည်။

**Covariance နှင့် correlation** — covariance သည် `X`, `Y` ၏ unit နှစ်ခုကို ကိုင်ထားသဖြင့်
အရွယ်အစားပေါ် မူတည်၍ ကြီးငယ်ပြောင်းသည်။ correlation သည် unit မဲ့ပြီး −1…1 အတွင်းသာ ရှိသည်။
Correlation သည် linear ဆက်စပ်မှုကိုသာ တိုင်းသည် — `$Y = X^2$ ကဲ့သို့သော ဆက်စပ်မှုကို လွတ်နိုင်သည်။

#### Convexity နှင့် Jensen

**Convex set** — set `C` အတွင်းရှိ အမှတ်နှစ်ခုကို ဆက်သောမျဉ်းပေါ်ရှိ အမှတ်တိုင်းသည် `C` အတွင်း ရှိသည်။

**Convex function** — domain တစ်ခုလုံးတွင် `$t \in [0, 1]$ အတွက် —

$$f(t x + (1 - t) y) \le t\, f(x) + (1 - t)\, f(y)$$

ဟု ဖြစ်သည်။ ဂရပ်ဖစ်အရ "မျဉ်းကြိုးသည် ဂရပ်၏ အပေါ်ဘက်တွင် ရှိသည်" ဟု ဆိုနိုင်သည်။

**စစ်ဆေးနည်းများ**

1. **First-order** — `$f(y) \ge f(x) + \nabla f(x)^{T}\, (y - x)$ (differentiable ဖြစ်လျှင်)
2. **Second-order (1D)** — `$f''(x) \ge 0$ domain တစ်ခုလုံးတွင်။ Discrete တွင် second difference
   `$f(x+h) - 2f(x) + f(x-h) > 0$။
3. **Second-order (multi)** — Hessian `$\nabla^2 f(x)$ သည် **positive semi-definite (PSD)** ဖြစ်ရမည် —
   eigenvalue အားလုံး `$\ge 0$။
4. **Jensen's inequality** — convex `f` နှင့် random variable `X` အတွက်
   `$f(E[X]) \le E[f(X)]$။

**ဥပမာ** — `$f(x) = x^2$ သည် convex ဖြစ်သည် (`$f'' = 2 > 0$)။ `$g(x) = x^3$ သည် convex မဟုတ်ပါ —
`$g'' = 6x$ ဖြစ်သဖြင့် `$x < 0$ တွင် အနုတ်ဖြစ်သည်။ Second difference ဖြင့် ကြည့်လျှင်
`$g(0) - 2g(-1) + g(-2) = 0 + 2 - 8 = -6 < 0$ ဖြစ်သည်။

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

### Step-by-Step Examples — ကိန်းများဖြင့် လက်တွေ့တွက်ခြင်း

**ဥပမာ ၁ — L1, L2, L∞ နှင့် cosine ကို အဆင့်ဆင့် တွက်ခြင်း**

`$x = (1, 2)$, `$y = (4, 6)$ အတွက် —

1. ကွာခြားချက် vector — `$y - x = (4-1, 6-2) = (3, 4)$
2. L1 — `$|3| + |4| = 3 + 4 = 7$
3. L2 — `$\sqrt{3^2 + 4^2} = \sqrt{9 + 16} = \sqrt{25} = 5$
4. L∞ — `$\max(3, 4) = 4$
5. စစ်ကြည့်ပါ — `$L_\infty \le L_2 \le L_1$ ဆိုသည့်အတိုင်း `$4 \le 5 \le 7$ ဖြစ်သည်။
6. Cosine — `$x \cdot y = 1\cdot 4 + 2\cdot 6 = 4 + 12 = 16$၊ `$\|x\|_2 = \sqrt{1 + 4} = \sqrt{5}$၊
   `$\|y\|_2 = \sqrt{16 + 36} = \sqrt{52}$ ဖြစ်သဖြင့် `$\cos \theta = 16 / (\sqrt{5} \cdot \sqrt{52}) = 16 / 16.1245 = 0.992278$။

Vector နှစ်ခုလုံးကို ၂ ဆ ချဲ့ကြည့်ပါ — `$2x = (2, 4)$, `$2y = (8, 12)$ ဖြစ်လျှင် ကွာခြားချက်သည်
`(6, 8)` ဖြစ်သဖြင့် L1 = `$6 + 8 = 14$ (မူလ၏ ၂ ဆ)၊ L2 = `$\sqrt{36 + 64} = 10$ (မူလ၏ ၂ ဆ) ဖြစ်သည်။
Cosine မှာ `0.992278` အတိုင်း မပြောင်းပါ — homogeneity နှင့် scale-invariance ကို ကိန်းများဖြင့်
တွေ့ရသည်။ ဤသည်မှာ lab ၏ exercise 1 စစ်ဆေးချက်များ ဖြစ်သည်။

**ဥပမာ ၂ — Mean, variance နှင့် z-score ကို အဆင့်ဆင့် တွက်ခြင်း**

Data `[2, 4, 4, 4, 5, 5, 7, 9]` (n = 8) အတွက် —

1. Mean — ပေါင်းလဒ် `$2+4+4+4+5+5+7+9 = 40$ ဖြစ်သဖြင့် `$\bar{x} = 40/8 = 5$။
2. Median — စီထားပြီးဖြစ်သဖြင့် အလယ်ကိန်းနှစ်ခု `4` နှင့် `5` ၏ ပျမ်းမျှ `$(4+5)/2 = 4.5$။
3. သွေဖည်မှုများ — `$x_i - \bar{x} = [-3, -1, -1, -1, 0, 0, 2, 4]$။
4. စတုရန်းပေါင်းလဒ် — `$9 + 1 + 1 + 1 + 0 + 0 + 4 + 16 = 32$။
5. Population variance — `$\sigma^2 = 32/8 = 4$ ဖြစ်သဖြင့် `$\sigma = \sqrt{4} = 2$။
6. Sample variance — `$s^2 = 32/(8-1) = 32/7 = 4.571429$ (Bessel's correction ကြောင့်
   population ထက် အနည်းငယ် ကြီးသည်)။
7. z-scores — သွေဖည်မှုတိုင်းကို `$\sigma = 2$ ဖြင့် စားသည် —
   `$[-3/2, -1/2, -1/2, -1/2, 0/2, 0/2, 2/2, 4/2] = [-1.5, -0.5, -0.5, -0.5, 0, 0, 1, 2]$။
8. စစ်ကြည့်ပါ — z များ၏ ပေါင်းလဒ်သည် `0` ဖြစ်ပြီး mean(z²) = `$(2.25 + 0.25\cdot 3 + 0 + 0 + 1 + 4)/8 = 8/8 = 1$
   ဖြစ်သည်။ z-score ပြောင်းပြီးလျှင် mean 0, variance 1 ဖြစ်သည်ဟူသော ဂုဏ်သတ္တိကို တွေ့ရသည်။

**ဥပမာ ၃ — Pearson နှင့် Spearman ကို y = x³ ပေါ်တွင် တွက်ခြင်း**

`$x = [1, 2, 3, 4, 5]$, `$y = x^3 = [1, 8, 27, 64, 125]$ အတွက် —

1. Mean နှစ်ခု — `$\bar{x} = 15/5 = 3$၊ `$\bar{y} = 225/5 = 45$။
2. Covariance ၏ ပိုင်းဝေ — `$\sum (x_i - 3)(y_i - 45) = (-2)(-44) + (-1)(-37) + 0\cdot(-18) + 1\cdot 19 + 2\cdot 80$
   `$= 88 + 37 + 0 + 19 + 160 = 304$။
3. ပိုင်းခြေ — `$\sum (x_i - 3)^2 = 4 + 1 + 0 + 1 + 4 = 10$၊
   `$\sum (y_i - 45)^2 = 1936 + 1369 + 324 + 361 + 6400 = 10390$ ဖြစ်သဖြင့်
   `$\sqrt{10 \cdot 10390} = \sqrt{103900} = 322.335229$။
4. Pearson — `$r = 304 / 322.335229 = 0.943118$။ ဆက်စပ်မှု အလွန်ခိုင်မာသော်လည်း မျဉ်းဖြောင့်
   မဟုတ်သဖြင့် `1.0` မရောက်ပါ။
5. Spearman — rank ပြောင်းသည် — x ၏ rank `[1, 2, 3, 4, 5]`၊ y ၏ rank `[1, 2, 3, 4, 5]`
   (x³ သည် တင်းတင်းကြပ်ကြပ် တိုးသဖြင့် အစဉ် မပြောင်း)။ Rank နှစ်ခု တူညီသဖြင့်
   Spearman = `1.0` ဖြစ်သည်။
6. နှိုင်းယှဉ်ချက် — `$y = 2x + 1$ (linear) အတွက် Pearson = `1.0` ဖြစ်သော်လည်း `$y = x^3$ အတွက်
   `0.943118` သာ ရသည်။ Monotonic ဆက်စပ်မှုကို အပြည့်အဝ ဖမ်းလိုလျှင် Spearman ကို သုံးရသည်။

**ဥပမာ ၄ — Convexity နှင့် Jensen ကို ကိန်းများဖြင့် စစ်ခြင်း**

`$f(x) = x^2$ နှင့် `$g(x) = x^3$ အတွက် —

1. f ၏ second difference (x = 0, h = 1) — `$f(1) - 2f(0) + f(-1) = 1 - 0 + 1 = 2 > 0$
   ဖြစ်သဖြင့် convex လက္ခဏာ ပြသည် (`$f'' = 2 > 0$ နှင့် ကိုက်ညီသည်)။
2. g ၏ second difference (x = −1, h = 1) — `$g(0) - 2g(-1) + g(-2) = 0 - 2(-1) + (-8) = 0 + 2 - 8 = -6 < 0$
   ဖြစ်သဖြင့် g သည် convex မဟုတ်ပါ။
3. Convexity inequality ကို `$[0, 4]$ ပေါ်တွင် စစ်သည် — `$t = 0.5$ အတွက်
   `$f(0.5\cdot 0 + 0.5\cdot 4) = f(2) = 4$ ဖြစ်ပြီး `$0.5\, f(0) + 0.5\, f(4) = 0 + 8 = 8$ ဖြစ်သဖြင့်
   `$4 \le 8$ မှန်ကန်သည်။ `$t = 0.25$ အတွက် `$f(3) = 9 \le 0.25\cdot 0 + 0.75\cdot 16 = 12$၊
   `$t = 0.75$ အတွက် `$f(1) = 1 \le 0.75\cdot 0 + 0.25\cdot 16 = 4$ ဖြစ်သည်။
4. Jensen ကို `$[1, 3]$ ပေါ်တွင် စစ်သည် — mean = `$(1+3)/2 = 2$ ဖြစ်သဖြင့်
   `$f(\text{mean}) = f(2) = 4$၊ mean of f = `$(1 + 9)/2 = 5$ ဖြစ်သဖြင့် `$4 \le 5$ မှန်ကန်သည်။
5. Jensen ကို `$x = 1\ldots 5$ ပေါ်တွင် ထပ်စစ်သည် — `$f(3) = 9 \le (1+4+9+16+25)/5 = 55/5 = 11$။
   ဤသည်မှာ အောက်ရှိ Python implementation ၏ ဒုတိယ output ဖြစ်သည်။

## နည်းလမ်း နှိုင်းယှဉ်ချက်

| Metric | Data ပုံစံ | Scale ကို ခံနိုင်ရည် | သတိ |
|---|---|---|---|
| L1 / Manhattan | vector | မခံ (scale နှင့်အညီ တိုး) | sparse ကို အားပေး |
| L2 / Euclidean | vector | မခံ | rotation-invariant |
| Cosine | vector | ခံ (scale-invariant) | magnitude ကို လုံးဝ မကြည့် |
| Mahalanobis | vector + covariance | ခံ (correlation ကို ချိန်ညှိ) | `$\Sigma$ ကို ခန့်မှန်းရန် data လိုသည် |
| Jaccard | set | — | set အရွယ်အစား ကွဲပြားမှုကို ချိန်ညှိ |
| Levenshtein | string | — | `$O(mn)$ |
| Pearson | ကိန်းတန်း ၂ ခု | ခံ | linear ကိုသာ ကြည့် |
| Spearman | ကိန်းတန်း ၂ ခု | ခံ | monotonic ကို ကြည့် |

## AI နှင့် ဆက်စပ်မှု (AI Connection)

**Loss သည် အကွာအဝေး ဖြစ်သည်** — Neural network ၏ layer တစ်ခုသည် `$y = Wx + b$ ဖြင့် prediction
ထုတ်သည်။ Training loop သည် forward pass (prediction ထုတ်ခြင်း) → loss တွက်ခြင်း → backward pass
(gradient တွက်ခြင်း) → optimizer step (weight ပြင်ခြင်း) ဟူ၍ လည်ပတ်သည်။ ထို loop ၏ အလယ်ဗဟိုရှိ
loss သည် prediction vector နှင့် label vector ကြား အကွာအဝေးပင် ဖြစ်သည် — Mean Squared Error သည်
residual `$y - \hat{y}$ ၏ L2 norm စတုရန်းကို ပျမ်းမျှယူခြင်း `$\|y - \hat{y}\|_2^2 / n$ ဖြစ်ပြီး၊ Mean Absolute Error သည်
L1 norm ၏ ပျမ်းမျှ `$\|y - \hat{y}\|_1 / n$ ဖြစ်သည်။ ဤ module ၏ norm ရွေးချယ်မှုသည် loss function ရွေးချယ်မှု
တိုက်ရိုက် ဖြစ်သည် — L2 သည် error ကြီးကို စတုရန်းဖြင့် ပိုပြစ်ဒဏ်ပေးသဖြင့် outlier ကို အာရုံခံပြီး၊
L1 သည် median ကဲ့သို့ outlier ကို ခံနိုင်ရည်ရှိသည်။ L1 regularization (Lasso) က weight များကို
သုညသို့ တွန်းပို့၍ sparse ဖြစ်စေသည်ဟူသော ဂုဏ်သတ္တိသည်လည်း L1 norm ၏ ဂုဏ်သတ္တိပင် ဖြစ်သည်။

**Embedding နှင့် cosine** — စာလုံးတစ်လုံးကို vector `$e \in \mathbb{R}^d$ အဖြစ် ဖော်ပြသည့် embedding တွင်
အဓိပ္ပာယ် နီးစပ်မှုကို cosine similarity ဖြင့် တိုင်းသည်။ စာရွက်စာတမ်း အတိုအရှည် မတူသော်လည်း
အကြောင်းအရာ တူလျှင် cosine မြင့်နေမည်ဖြစ်သဖြင့် retrieval-augmented generation (RAG) တွင် query
vector နှင့် document vector များကို cosine ဖြင့် နှိုင်းယှဉ်၍ အနီးဆုံး document များကို ရွေးသည်။
Transformer ၏ attention တွင်မူ `$\text{Scores} = Q K^{T} / \sqrt{d_k}$ ၏ element တစ်ခုချင်းစီသည် query နှင့် key ၏
dot product ဖြစ်သည် — cosine ၏ ပိုင်းဝေ (normalize မလုပ်ရသေးသော similarity) ပင် ဖြစ်သည်။
`$\sqrt{d_k}$ ဖြင့် စားရခြင်းသည် ဤ module ၏ spread သဘောတရားနှင့် ဆက်စပ်သည် — component တစ်ခုချင်းစီ
လွတ်လပ်စွာ ကျပန်းဖြစ်လျှင် dot product ၏ variance သည် `$d_k$ နှင့်အညီ ကြီးထွားသဖြင့် standard deviation
သည် `$\sqrt{d_k}$ ဖြစ်သည်။ ဥပမာ `$d_k = 64$ ဖြစ်လျှင် `$\sqrt{64} = 8$ ဖြင့် စား၍ score များ၏ ဖြန့်ကျဲမှုကို
ထိန်းချုပ်သည် — မထိန်းလျှင် softmax သည် ပြည့်ဝ (saturated) ဖြစ်ပြီး gradient ပျောက်နိုင်သည်။
Softmax သည် ထို score များကို ပေါင်းလျှင် 1 ဖြစ်သော weight များအဖြစ် ပြောင်းပြီး `V` ကို ပေါင်းစပ်သည်။

**Normalization သည် z-score ဖြစ်သည်** — Feature များ၏ scale မတူလျှင် (ဝင်ငွေနှင့် အသက်ကဲ့သို့)
distance-based algorithm များ မှားယွင်းနိုင်သဖြင့် z-score ဖြင့် standardize လုပ်ရသည်။ Neural network
အတွင်း၌လည်း ထိုအလုပ်ကိုပင် လုပ်သည် — LayerNorm နှင့် BatchNorm သည် activation များ၏ mean ကို နုတ်ပြီး
standard deviation ဖြင့် စားခြင်း `$z = (x - \bar{x}) / \sigma$ ဖြစ်သည်။ ဤ module ၏ mean, variance, z-score
formula များသည် normalization layer တစ်ခု၏ အတိအကျ တွက်ချက်မှု ဖြစ်သည်။ Feature များအချင်းချင်း
ဆက်စပ်နေမှု (correlation) ကို ဖယ်ရှားလိုလျှင် covariance matrix `$\Sigma$ ကို သုံးသည့် whitening သည်
Mahalanobis distance ၏ အကြံပင် ဖြစ်သည် — correlation ကို ချိန်ညှိပြီးမှ အကွာအဝေး တိုင်းခြင်း ဖြစ်သည်။

**Convexity နှင့် training ၏ အာမခံချက်** — Linear regression နှင့် L2-regularized logistic regression ၏
loss သည် convex ဖြစ်သဖြင့် gradient descent သည် မည်သည့် initialization မှစစေ တူညီသော global
minimum သို့ ရောက်သည် — ဖြေရှင်းချက် ထူးခြားပြီး ပြန်လည်ထုတ်ယူ၍ရသည် (reproducible)။ Neural network ၏
loss surface မှာမူ plate ပုံ၏ ညာဘက်ကဲ့သို့ non-convex ဖြစ်သည် — local minimum များစွာ ရှိသဖြင့်
စမှတ် (initialization)၊ learning rate နှင့် optimizer ရွေးချယ်မှုတို့က ရလဒ်ကို သက်ရောက်သည်။
ထို့ကြောင့်ပင် deep learning တွင် random seed ထိန်းချုပ်ခြင်း၊ learning rate schedule နှင့်
multiple run ဖြင့် စစ်ဆေးခြင်းတို့ လိုအပ်သည်။ Jensen's inequality သည်လည်း loss analysis တွင်
တိုက်ရိုက် ပါဝင်သည် — convex loss အတွက် `$f(E[X]) \le E[f(X)]$ ဖြစ်သဖြင့် ပျမ်းမျှ input ၏ loss သည်
loss များ၏ ပျမ်းမျှထက် မကြီးနိုင်ကြောင်း အာမခံနိုင်သည်။

## လက်တွေ့ဥပမာ — Python Implementation

အောက်ပါ snippet သည် Pearson correlation နှင့် Jensen's inequality ကို Python standard library ဖြင့်
တွက်ပြသည်။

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
စားသည်။ `$y = x^3$ သည် မျဉ်းမဟုတ်သော်လည်း တင်းတင်းကြပ်ကြပ် တိုးနေသဖြင့် Pearson သည် `0.943118` သာ
ရသည် (Spearman ဆိုလျှင် `1.0`)။ ဒုတိယလိုင်းသည် Jensen's inequality ကို `$x^2$ အတွက် စစ်သည် —
`x` ၏ ပျမ်းမျှ `3` ဖြစ်သဖြင့် `$f(3) = 9$၊ mean of squares သည် `$(1+4+9+16+25)/5 = 11$ ဖြစ်သဖြင့်
`$9 \le 11$ ဖြစ်သည်။

## သတိထားရမည့်အချက်များ

- **Scale ကို မချိန်ညှိဘဲ distance တွက်လျှင်** — feature တစ်ခုက ကိန်းကြီး (ဥပမာ ဝင်ငွေ)
  ဖြစ်ပြီး အခြားတစ်ခုက ကိန်းငယ် (ဥပမာ အသက်) ဖြစ်လျှင် L2 သည် ကိန်းကြီး feature ကိုသာ
  ကြည့်သည်။ Standardize (z-score) လုပ်ပါ။
- **Cosine သည် magnitude ကို လုံးဝ မကြည့်ပါ** — "0" vector နှင့် cosine မတွက်ရ။
- **Pearson သည် linear ကိုသာ ကြည့်သည်** — ဂရပ်ကို မမြင်ဘဲ `r` ကို မယုံရ။ Anscombe's quartet
  သည် `r` တူသော်လည်း data ပုံစံ လုံးဝကွဲသော set ၄ ခု ဖြစ်သည်။
- **Population vs sample variance** — `n` နှင့် `$n - 1$ ကို မရောရ။ Library အများစုသည် sample
  (`ddof=1`) ကို default သုံးသည်။
- **Outlier နှင့် mean** — mean သည် outlier ကို ခံနိုင်ရည်နည်းသည်။ Median နှင့် IQR ကို တွဲကြည့်ပါ။
- **Correlation ≠ causation** — `r` ကြီးခြင်းသည် အကြောင်းရင်း ဆက်နွယ်မှုကို မဆိုသည်။
- **Convexity ကို local point တစ်ခုတည်းတွင် မစစ်ရ** — domain တစ်ခုလုံးတွင် စစ်ရသည်။
  Hessian PSD ကို အမှတ်တိုင်းတွင် စစ်ရမည်။
- **`$f'' > 0$ နှင့် `$f'' \ge 0$** — strict convexity လိုလျှင် `$>$၊ convex အတွက် `$\ge$ သုံးသည်။
- **Jensen ၏ ဦးတည်ချက်** — convex အတွက် `$f(E[X]) \le E[f(X)]$။ Concave (ဥပမာ `log`) အတွက်
  ပြောင်းပြန် `$f(E[X]) \ge E[f(X)]$ ဖြစ်သည်။
- **Norms ၏ ဂုဏ်သတ္တိ** — distance တစ်ခုဖြစ်ရန် non-negative၊ symmetric၊ triangle inequality နှင့်
  `$d(x, y) = 0 \Leftrightarrow x = y$ လိုသည်။ Cosine သည် triangle inequality မလိုက်နာသဖြင့် metric မဟုတ်ပါ။

## မိမိကိုယ်ကို စစ်ဆေးခြင်း — Knowledge Check

**မေးခွန်း ၁။** `$x = (1, 2)$, `$y = (4, 6)$ အတွက် L1၊ L2၊ L∞ နှင့် cosine ကို ရှာပါ။
**အဖြေ။** L1 = 7၊ L2 = 5၊ L∞ = 4၊ cosine = `$16/\sqrt{5\cdot 52} = 16/16.1245 = 0.992278$။

**မေးခွန်း ၂။** `[2, 4, 4, 4, 5, 5, 7, 9]` ၏ mean၊ population variance၊ sample variance ကို ရှာပါ။
**အဖြေ။** mean 5၊ population variance 4၊ sample variance `$32/7 = 4.571429$။

**မေးခွန်း ၃။** `$y = x^3$ (x > 0) အတွက် Pearson နှင့် Spearman မည်သို့ ကွာသနည်း။
**အဖြေ။** x = 1…5 တွင် Pearson = 0.943118 (linear မဟုတ်)၊ Spearman = 1.0 (monotonic)။

**မေးခွန်း ၄။** `$f(x) = x^2$ သည် convex ဖြစ်ကြောင်း Hessian ဖြင့် ပြပါ။ Jensen ကို x = 1, 3
ဖြင့် စစ်ပါ။
**အဖြေ။** `$f''(x) = 2 > 0$။ `$f(2) = 4 \le (1 + 9)/2 = 5$။

## Technical review notes

- သမိုင်းအချက်များ — Euclid (~300 BCE)၊ Descartes 1637၊ Gauss 1809၊ Pearson 1895 (Proc. R. Soc.
  Lond. 58)၊ Jaccard 1901၊ Spearman 1904၊ Jensen 1906၊ Mahalanobis 1936၊ Levenshtein 1965၊
  Farkas 1902 / von Neumann 1928 တို့ကို စစ်ဆေးထားသည်။
- `$x=(1,2)$, `$y=(4,6)$ အတွက် cosine သည် `$16/\sqrt{5\cdot 52} = 0.992278$ ဖြစ်သည်။ MODULE_SPEC တွင်
  မူလက `0.9955` ဟု ရေးထားခဲ့သည်မှာ တွက်ချက်မှုအမှား ဖြစ်သဖြင့် `0.99228` (tol `1e-3`) သို့
  ပြင်ဆင်ထားသည်။
- `$y = x^3$ (x = 1…5) ၏ Pearson သည် `0.943118` ဖြစ်သည်။ Spearman သည် rank ပြောင်းပြီး
  Pearson တွက်ခြင်းဖြင့် `1.0` ရသည်။
- Jensen ကို `$x^2$ ပေါ်တွင် `$[0, 4]$ နှင့် `$[1, 3]$ အမှတ်များဖြင့် စစ်ထားသည်။ `$g(x) = x^3$ ၏
  second difference သည် x = −1 တွင် `$-6 < 0$ ဖြစ်သဖြင့် convex မဟုတ်ကြောင်း စစ်ထားသည်။
- Lab output နှင့် demo output များသည် `python3` ဖြင့် run ၍ ရသည့် တကယ် ရလဒ်များ ဖြစ်သည်။
- ဤ revision တွင် သင်ခန်းစာကို 8-part standard (ဇာတ်လမ်းအစ → သမိုင်းနောက်ခံ → အခြေခံသဘောတရား
  [Intuitive / Visual / Mathematical / Step-by-Step] → နည်းလမ်း နှိုင်းယှဉ်ချက် → AI Connection →
  Python Implementation → Knowledge Check) အစဉ်ဖြင့် ပြန်ဖွဲ့ထားသည်။ Step-by-Step ဥပမာ ၄ ခုနှင့်
  AI Connection အပိုင်းကို ထည့်ထားပြီး ကိန်းအားလုံး (L1 = 7, L2 = 5, L∞ = 4, cosine = 0.992278,
  mean = 5, variance = 4 / 4.571429, Pearson = 0.943118, Spearman = 1.0, Jensen 4 ≤ 5 နှင့် 9 ≤ 11,
  Jaccard = 0.5, edit distance = 3, √64 = 8) ကို `python3` ဖြင့် run ၍ ပြန်လည်စစ်ဆေးထားသည်။
  Formula၊ variable၊ code block နှင့် mermaid ပုံများကို မူရင်းအတိုင်း ထိန်းသိမ်းထားသည်။