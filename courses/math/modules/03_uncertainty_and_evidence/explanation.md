# Module 03 — Uncertainty & Evidence (မသေချာမှုနှင့် သက်သေခံချက်)

![bayes tree](../../images/ch03_bayes_tree.svg)

*Figure — ရောဂါဖြစ်နိုင်ခြေ 1%၊ sensitivity 95%၊ specificity 95% ဖြစ်သည်ဟု ယူဆသည့် Bayes tree — စမ်းသပ်မှု positive ဖြစ်ခြင်းက ရောဂါအမှန်တကယ်ရှိခြင်းကို မည်မျှ ညွှန်ပြသည်ကို ပြသည်။ Posterior သည် $0.0095 / (0.0095 + 0.0495) \approx  0.161$ ဖြစ်သည်။*

## ဇာတ်လမ်းအစ

၁၉၄၆ ခုနှစ်တွင် လော့စ်အလာမို့စ် (Los Alamos) ဓာတ်ခွဲခန်းမှ ရူပဗေဒပညာရှင် Stanislaw Ulam သည် ဖျားနာ၍ အနားယူနေစဉ်
ကတ်ဖဲချပ်ဖြင့် ကစားသည့် ဆိုလီတဲ (solitaire) ကစားနည်းတစ်မျိုး၏ အောင်နိုင်ခြေကို စဉ်းစားနေသည်။ ထို ကစားနည်းတွင်
ရွှေ့နိုင်သည့် ကတ်များ၏ အစဉ်အလာများစွာ ရှိသဖြင့် အောင်နိုင်ခြေကို သင်္ချာနည်းဖြင့် တိုက်ရိုက်တွက်ရန်
မဖြစ်နိုင်သလောက် ဖြစ်သည်။ ထိုအခါ သူသည် နည်းလမ်းတစ်ခုကို စဉ်းစားမိသည် — ကစားနည်းကို အကြိမ်ရာဂဏန်းများစွာ
ကစားကြည့်ပြီး အောင်နိုင်သည့်အကြိမ်ကို ရေတွက်လိုက်ခြင်း ဖြစ်သည်။

ထို အကြံကို သူ၏ လုပ်ဖော်ကိုင်ဖက် John von Neumann နှင့် တိုင်ပင်ပြီး ဗုံးတည်ဆောက်ပုံ တွက်ချက်ရာတွင် တွင်ကျယ်စွာ
သုံးခဲ့သည်။ ထို နည်းကို "Monte Carlo" ဟု အမည်ပေးသူမှာ Nick Metropolis ဖြစ်ပြီး မိုနာကိုနှင့် လာ့စ်ဗေးဂတ်စ်ရှိ
ဖဲချပ်ခန်းများကို အစွဲပြု၍ အမည်ပေးခဲ့သည်။ ယနေ့တွင် ထို အကြံသည် ရုပ်ရှင်မှ ဆေးပညာအထိ — အတိအကျ မတွက်နိုင်သော
အရာတိုင်းကို နမူနာယူ၍ ခန့်မှန်းသည့် နည်းလမ်း ဖြစ်လာသည်။

ဤ module တွင် "မသေချာမှုကို မည်သို့ တိုင်းတာမည်" နှင့် "မသေချာမှုထဲမှ သက်သေအသစ်ကို ရသည့်အခါ ယုံကြည်မှုကို
မည်သို့ ပြန်ချိန်ညှိမည်" ကို လေ့လာမည်။ ရောဂါစမ်းသပ်မှုတစ်ခုတွင် ရလဒ် positive ဖြစ်သော်လည်း ရောဂါအမှန်တကယ်ရှိရန်
၁၆% ခန့်သာ ဖြစ်နိုင်ကြောင်း သိလာမည် — ထို ကိန်းကို Bayes theorem က ပေးသည်။ နောက်ဆုံးတွင် ဖြန့်ဖြူးမှုများမှ
နမူနာယူသည့် နည်းလမ်းများကို code ဖြင့် တည်ဆောက်မည်။

သင်ခန်းစာကို အောက်ပါအစဉ်အတိုင်း ဖတ်ရမည် —

1. **Introduction** — သင်ဘာကို လေ့လာမည်ကို သိရမည် (ဤအပိုင်း)။
2. **Intuitive Explanation** — နေ့စဉ်ဘဝ ဥပမာဖြင့် အရင် နားလည်ရမည်။
3. **Visual Explanation** — plate ပုံနှင့် diagram ဖြင့် မြင်ရမည်။
4. **Mathematical Foundation** — formula နှင့် သင်္ချာအခြေခံကို တိကျစွာ လေ့လာရမည်။
5. **Step-by-Step Examples** — တွက်ချက်ပုံကို ကိန်းများဖြင့် အဆင့်ဆင့် လိုက်ရမည်။
6. **AI Connection** — Neural Network နှင့် Transformer တွင် မည်သို့သုံးသည်ကို ချိတ်ဆက်ရမည်။
7. **Python Implementation** — code ဖြင့် လက်တွေ့ စမ်းရမည်။
8. **Knowledge Check** — မိမိကိုယ်တိုင် ပြန်ဖြေရမည်။

## သမိုင်းနောက်ခံ

**Gerolamo Cardano (1560s)** — အန်စာတုံး ကစားနည်းများကို လေ့လာရာမှ probability ၏ အစောဆုံး တွက်ချက်မှုများကို
"Liber de Ludo Aleae" တွင် ရေးခဲ့သည် (၁၆၆၃ တွင် ပုံနှိပ်)။

**Blaise Pascal နှင့် Pierre de Fermat (1654)** — "problem of points" ဟူသော ဆုငွေခွဲဝေမှု ပြဿနာကို
စာဖြင့် ဆွေးနွေးရာမှ probability theory ၏ အခြေခံ စည်းမျဉ်းများ ပေါ်လာသည်။

**Jacob Bernoulli (1713)** — "Ars Conjectandi" တွင် နမူနာအရေအတွက် ကြီးလာလျှင် ဖြစ်နိုင်ခြေ တည်ငြိမ်လာကြောင်း
(law of large numbers) သက်သေပြခဲ့သည်။

**Abraham de Moivre (1733)** — Binomial distribution ကို Normal distribution ဖြင့် ခန့်မှန်းနိုင်ကြောင်း
(central limit theorem ၏ အစောဆုံးပုံစံ) ပြခဲ့သည်။

**Thomas Bayes (1763)** — "An Essay towards solving a Problem in the Doctrine of Chances" ကို သူကွယ်လွန်ပြီးနောက်
Richard Price က Royal Society တွင် ဖတ်ပြခဲ့သည်။ ယနေ့ Bayes theorem ဟု ခေါ်သည့် ဆက်စပ်မှုကို ပထမဆုံး ဖော်ပြခဲ့သည်။

**Pierre-Simon Laplace (1774, 1812)** — "Mémoire sur la probabilité des causes par les événements" နှင့်
"Théorie analytique des probabilités" တွင် Bayes ၏ အကြံကို ယေဘုယျပုံစံသို့ တင်ခဲ့သည်။

**Carl Friedrich Gauss (1809)** — တိုင်းတာမှု error များကို Normal distribution ဖြင့် ဖော်ပြခြင်းကို စနစ်တကျ သုံးခဲ့သည်။

**Pafnuty Chebyshev (1867) နှင့် Aleksandr Lyapunov (1901)** — central limit theorem ကို တင်းကျပ်စွာ
သက်သေပြခဲ့သည်။

**Stanislaw Ulam နှင့် John von Neumann (1946)** — Monte Carlo နည်းလမ်းကို စတင်တီထွင်ခဲ့သည်။
**Nicholas Metropolis နှင့် Arianna Rosenbluth (1953)** — "Equations of state calculations by fast computing
machines" စာတမ်းတွင် Metropolis algorithm ကို ဖော်ပြခဲ့သည်။ ၎င်းသည် ယနေ့ Markov chain Monte Carlo (MCMC)
၏ အစ ဖြစ်ပြီး diffusion model များ၏ သမိုင်းမြစ်ဖျားလည်း ဖြစ်သည်။

![Thomas Bayes](../../images/bayes.png)

*ပုံ — Thomas Bayes (Benjamin Wilson attribution), public domain, Wikimedia Commons*

![Jacob Bernoulli](../../images/bernoulli.jpg)

*ပုံ — Jacob Bernoulli, public domain, Wikimedia Commons*

![Pierre-Simon Laplace](../../images/laplace.jpg)

*ပုံ — Pierre-Simon Laplace, public domain, Wikimedia Commons*

## အခြေခံသဘောတရား

### Intuitive Explanation — နေ့စဉ်ဘဝ ဥပမာများဖြင့်

**Probability** ကို "ရေရှည်တွင် မည်မျှ မကြာခဏ ဖြစ်သနည်း" ဟု မှတ်ပါ။ အန်စာတုံးတစ်လုံးကို အကြိမ် ၁၀ လှဲလျှင်
မျက်နှာပြင် ၆ ခု၏ အကြိမ်အရေအတွက်သည် မညီမျှနိုင်သည်။ သို့သော် အကြိမ် ၁၀၀၀၀ လှဲလျှင် မျက်နှာပြင်တစ်ခုစီသည်
အကြိမ်ရေ၏ ၁/၆ ခန့်စီ ဖြစ်လာသည်။ ဤသို့ နမူနာများလာလေလေ အချိုးတည်ငြိမ်လာလေလေ ဖြစ်ခြင်းသည်
probability ၏ လက်တွေ့ အဓိပ္ပာယ် ဖြစ်သည်။

**Expectation** သည် "ရေရှည် ပျမ်းမျှ" ဖြစ်သည်။ အန်စာတုံး၏ မျက်နှာပြင်တန်ဖိုးများ 1 မှ 6 အတွက်
ပျမ်းမျှသည် 3.5 ဖြစ်သည် — 3.5 ဟူသော မျက်နှာပြင် မရှိသော်လည်း ရေရှည် ပျမ်းမျှသည် ထိုတန်ဖိုး ဖြစ်သည်။
**Variance** သည် ထို ပျမ်းမျှမှ မည်မျှ ကွဲပြားဖြန့်ကျဲနေသည်ကို တိုင်းသည်။

**Conditional probability** ကို "အချက်အလက်အသစ် ရသည့်အခါ ကမ္ဘာကို ကျဉ်းပေးခြင်း" ဟု မြင်ပါ။
မိုးရွာခြင်းနှင့် မြက်စိုခြင်းသည် သီးခြားစီ မဟုတ် — မိုးရွာသည်ဟု သိလိုက်လျှင် မြက်စိုနိုင်ခြေ မြင့်လာသည်။
ထိုသို့ အခြေအနေတစ်ခုကို သိပြီးနောက် ဖြစ်နိုင်ခြေကို ပြန်တွက်ခြင်း ဖြစ်သည်။

**Bayes theorem** ကို ဆေးခန်းဥပမာဖြင့် မြင်ပါ။ လူ ၁၀၀၀၀ တွင် ရောဂါရှိသူ ၁၀၀ ဦး (၁%) ရှိသည်ဟု ဆိုပါစို့။
စမ်းသပ်မှုသည် ရောဂါရှိသူ ၁၀၀ ဦးထဲမှ ၉၅ ဦးကို positive ပြသည် (sensitivity 95%)။ ရောဂါမရှိသူ ၉၉၀၀ ဦးထဲမှ
၅% ဖြစ်သော ၄၉၅ ဦးကိုလည်း positive မှားပြသည် (false positive 5%)။ ထို့ကြောင့် positive ရလဒ် စုစုပေါင်း
၉၅ + ၄၉၅ = ၅၉၀ ခု ရှိပြီး ထိုအထဲမှ ရောဂါအမှန်ရှိသူမှာ ၉၅ ဦးသာ ဖြစ်သည် — ၉၅/၅၉၀ ≈ ၁၆.၁%။
စမ်းသပ်မှု ၉၅% တိကျသော်လည်း ရောဂါရှားပါးသဖြင့် positive အများစုသည် false positive ဖြစ်နေသည်။
ဤသည်ကို **base-rate fallacy** ဟု ခေါ်ပြီး Bayes theorem ၏ အသုံးအဝင်ဆုံး သင်ခန်းစာ ဖြစ်သည်။

**Sampling** ကို "ဟင်းရည်အိုးကို ဇွန်းတစ်ဇွန်းဖြင့် အရသာစမ်းခြင်း" ဟု မြင်ပါ။ အိုးတစ်ခုလုံးကို မသောက်ဘဲ
ဇွန်းတစ်ဇွန်းက အိုး၏ အရသာကို ကိုယ်စားပြုနိုင်သည် — ဇွန်းထဲမှ အရည်သည် အိုးထဲမှ ကျပန်းနမူနာ ဖြစ်သောကြောင့် ဖြစ်သည်။
Monte Carlo နည်းသည် ထို အကြံကို သင်္ချာတွင် သုံးခြင်း ဖြစ်သည် — တွက်၍ မရသော ပမာဏကို နမူနာများ၏
ပျမ်းမျှဖြင့် ခန့်မှန်းသည်။

### Visual Explanation — ပုံများဖြင့် ကြည့်ခြင်း

အထက်ပါ plate ပုံ `images/ch03_bayes_tree.svg` သည် rare-disease စမ်းသပ်မှုကို သစ်ပင်ပုံစံဖြင့် ဖြန့်ပြထားသည်။
အမြစ်မှ ပထမ အကိုင်းနှစ်ခုသည် လူတစ်ဦး၏ အခြေအနေ ဖြစ်သည် — **Disease 1%** နှင့် **No disease 99%**။
ထို အကိုင်းတစ်ခုချင်းစီမှ စမ်းသပ်မှုရလဒ် အကိုင်းနှစ်ခု ထပ်ထွက်သည် — ရောဂါရှိလျှင် test + ဖြစ်ရန် 0.95၊
test − ဖြစ်ရန် 0.05၊ ရောဂါမရှိလျှင် test + ဖြစ်ရန် 0.05၊ test − ဖြစ်ရန် 0.95။ အမြစ်မှ အရွက်အထိ
လမ်းကြောင်းတစ်ခု၏ probability များကို မြှောက်လျှင် **joint weight** လေးခု ရသည် —
D and + = 0.0095၊ D and − = 0.0005၊ H and + = 0.0495၊ H and − = 0.9405။ လေးခုပေါင်းလျှင် 1 ဖြစ်သည်။

Positive ဖြစ်နိုင်ခြေ (evidence) ကို လိုချင်လျှင် test + ပါသော လမ်းကြောင်းနှစ်ခုကို ပေါင်းရသည် —
0.0095 + 0.0495 = 0.0590။ ရောဂါရှိပြီး positive ဖြစ်သည့် အလေးချိန် 0.0095 ကို ထို evidence ဖြင့် စားလျှင်
posterior $0.0095 / 0.0590 \approx  0.161$ ရသည်။ ပုံ၏ ဆိုရိုးစကားမှာ "probability is what we expect;
Bayes is what we learn" — probability သည် မျှော်လင့်ချက်ကို ဖော်ပြပြီး Bayes သည် သက်သေမှ သင်ယူခြင်းကို
ဖော်ပြသည်။

**Figure 1 — Bayes update လုပ်ငန်းစဉ်**

```mermaid
flowchart LR
  P["prior P(H)<br/>ရောဂါရှိရန် 1%"] --> L["likelihood P(E | H)<br/>ရောဂါရှိလျှင် + ပြရန် 99%"]
  P --> NL["P(E | ¬H)<br/>မရှိလျှင် + ပြရန် 5%"]
  L --> EV["evidence P(E)<br/>0.99×0.01 + 0.05×0.99 = 0.0594"]
  NL --> EV
  L --> POST["posterior P(H | E)<br/>0.0099 / 0.0594 ≈ 0.167"]
  EV --> POST
```

**ပုံရှင်းလင်းချက် (Figure 1):** Bayes update သည် "ယုံကြည်မှု (prior)" မှ စသည်။ သက်သေ $E$ ပေါ်လာနိုင်ခြေကို
ရောဂါရှိသည့်အခြေနှင့် မရှိသည့်အခြေ နှစ်ခုလုံးအတွက် တွက်သည် (likelihood နှစ်ခု)။ ထို နှစ်ခုကို prior ဖြင့်
အလေးချိန်တင်ပြီး ပေါင်းလျှင် evidence $P(E)$ ရသည်။ နောက်ဆုံးတွင် "ရောဂါရှိသည့်အခြေနှင့် သက်သေ
ပေါ်လာခြင်း" ၏ အလေးချိန်ကို evidence ဖြင့် စားလျှင် posterior ရသည်။ ဤလမ်းကြောင်းတွင် prior ငယ်လျှင်
posterior သည်လည်း ငယ်နိုင်ကြောင်း တွေ့ရသည် — ထို့ကြောင့် base rate ကို မမေ့ရ။

မှတ်ချက် — Figure 1 သည် sensitivity 99% (false positive 5%) ကို သုံးသည့် ကွဲပြားသော ဥပမာတစ်ခု ဖြစ်ပြီး
posterior ≈ 0.167 ရသည်။ Plate ပုံနှင့် lab တွင်မူ sensitivity 95%၊ specificity 95% ကို သုံးသဖြင့်
posterior ≈ 0.1610 ရသည်။ နှစ်ခုလုံးတွင် သဘောတရား တူညီသည် — prior ငယ်လျှင် တိကျသော စမ်းသပ်မှုဖြင့်ပင်
posterior ငယ်နေနိုင်သည်။

**Figure 2 — Sampling နည်းလမ်းများ၏ သစ်ပင်**

```mermaid
flowchart TD
  S["target distribution မှ နမူနာယူခြင်း"] --> A{"F⁻¹ ကို တွက်နိုင်သလား ?"}
  A -- "ရ" --> ICDF["inverse CDF<br/>X = F⁻¹(U)"]
  A -- "မရ" --> B{"proposal g ကို နမူနာယူနိုင်သလား ?"}
  B -- "ရ" --> C{"f ≤ M g ဖြစ်သလား ?"}
  C -- "ဟုတ်" --> REJ["rejection sampling<br/>လက်ခံ/ငြင်းပယ်"]
  C -- "weighted estimate လိုသလား" --> IMP["importance sampling<br/>w = p / q"]
  B -- "မရ" --> MCMC["MCMC — Metropolis-Hastings<br/>Markov chain ဖြင့် လျှောက်ခြင်း"]
  S --> MC["Monte Carlo<br/>E[f] ≈ (1/n) Σ f(xᵢ)"]
```

**ပုံရှင်းလင်းချက် (Figure 2):** Sampling နည်းလမ်းကို ရွေးသည့်အခါ ပထမမေးခွန်းမှာ "CDF ၏ Inverse $F^{-1}$ ကို
တွက်နိုင်သလား" ဖြစ်သည်။ ရလျှင် inverse CDF နည်းကို သုံးသည် — အမြန်ဆုံးနှင့် တိကျဆုံး ဖြစ်သည်။ မရလျှင်
နမူနာယူရလွယ်သော proposal distribution ရှိမရှိ ကြည့်သည်။ ရပြီး target ကို $M g$ ဖြင့် လွှမ်းနိုင်လျှင်
rejection sampling ကို သုံးနိုင်သည်။ Weighted estimate လိုလျှင် importance sampling ကို သုံးသည်။
ထိုနည်းများ မသင့်လျှင် Markov chain တစ်ခုကို အသုံးပြု၍ target distribution ကို limit distribution
အဖြစ်ရသည့် MCMC ကို သုံးသည်။ နည်းလမ်းတိုင်းသည် နောက်ဆုံးတွင် Monte Carlo ပျမ်းမျှဖြင့် တန်ဖိုးကို
ခန့်မှန်းသည်။

### Mathematical Foundation — သင်္ချာအခြေခံ

#### Random variable၊ event နှင့် distribution

**Sample space** $\Omega$ — ဖြစ်နိုင်သည့် ရလဒ်အားလုံး။ **Event** $A$ — ထို ရလဒ်များထဲမှ အစုအဝေး။
**Random variable** $X$ — ရလဒ်တစ်ခုစီကို ကိန်းတစ်ခုသို့ ပေးပို့သည့် function။

Probability distribution တွင် ဂုဏ်သတ္တိ နှစ်ခု ရှိသည်။

1. **Non-negative** — $P(X = x) \ge  0$ (သို့မဟုတ် $f(x) \ge  0$)
2. **Sums/integrates to 1** — $\sum _x P(X = x) = 1$ (discrete) သို့မဟုတ် $\int  f(x) dx = 1$ (continuous)

Discrete ဖြစ်လျှင် **PMF** $P(X = x)$၊ continuous ဖြစ်လျှင် **PDF** $f(x)$ ဟု ခေါ်သည်။
Continuous တွင် $P(X = x) = 0$ ဖြစ်ပြီး probability သည် interval တစ်ခုအပေါ်တွင် $\int _a^b f(x) dx$ ဖြင့် တွက်သည်။

#### Distribution များ

| Distribution | Formula (PMF/PDF) | Mean | Variance | ဥပမာ |
|---|---|---|---|---|
| Bernoulli(p) | $P(1) = p, P(0) = 1 - p$ | $p$ | $p(1 - p)$ | သင်္ချာပုစ္ဆာတစ်ပုဒ် မှန်/မှား |
| Categorical(p₁…pₖ) | $P(X = i) = p_i$ | $\sum  i p_i$ | $\sum  i^{2} p_i - \mu^{2}$ | အန်စာတုံး၊ class label |
| Uniform(a, b) | $f(x) = 1/(b - a)$ | $(a + b)/2$ | $(b - a)^{2}/12$ | `random.random()` ၏ အထွက် |
| Normal(μ, σ²) | $f(x) = (1/(\sigma\sqrt{2\pi})) \exp(-(x-\mu)^{2}/(2\sigma^{2}))$ | $\mu$ | $\sigma^{2}$ | တိုင်းတာမှု error၊ weight init |
| Poisson(λ) | $P(X = k) = e^{-\lambda} \lambda^{k} / k!$ | $\lambda$ | $\lambda$ | တစ်နာရီအတွင်း ဝင်လာသော message အရေအတွက် |

Bernoulli ၏ အထွက်သည် 0 သို့မဟုတ် 1 သာ ဖြစ်သည်။ Binary classification တွင် label များသည် ထို ပုံစံ ဖြစ်သည်။
Poisson တွင် mean နှင့် variance နှစ်ခုလုံးသည် $\lambda$ ဖြစ်သည် — ထို ဂုဏ်သတ္တိကြောင့် count data များတွင်
စစ်ဆေးရန် လွယ်ကူသည်။

#### Expectation၊ variance၊ law of large numbers နှင့် central limit theorem

- **Expectation** — $E[X] = \sum  x P(X = x)$။ ဖြန့်ဖြူးမှု၏ "အလယ်ဗဟို" ဖြစ်သည်။
- **Variance** — $\operatorname{Var}(X) = E[(X - E[X])^{2}] = E[X^{2}] - (E[X])^{2}$။ ဖြန့်ကျဲမှုကို တိုင်းသည်။
- **Standard deviation** — $\sigma = \sqrt{\operatorname{Var}(X)}$; variance နှင့် မတူဘဲ unit သည် မူလ data ၏ unit နှင့် တူသည်။

ဥပမာ categorical PMF $p = [0.2, 0.5, 0.3]$ (values 0, 1, 2) အတွက် —

$E[X] = 0\times 0.2 + 1\times 0.5 + 2\times 0.3 = 1.1$
$E[X^{2}] = 0\times 0.2 + 1\times 0.5 + 4\times 0.3 = 1.7$
$\operatorname{Var}(X) = 1.7 - 1.1^{2} = 1.7 - 1.21 = 0.49$

**Law of large numbers (LLN)** — နမူနာ အရေအတွက် $n$ ကြီးလာလျှင် နမူနာ ပျမ်းမျှသည် $E[X]$ နှင့် နီးလာသည်။
အန်စာတုံးကို အကြိမ် ၁၀ လှဲလျှင် ပျမ်းမျှသည် 3.5 နှင့် ဝေးနိုင်သော်လည်း အကြိမ် ၁၀၀၀၀ လှဲလျှင် 3.5 နှင့်
အလွန်နီးသည်။ ထို့ကြောင့် Monte Carlo နည်းဖြင့် ခန့်မှန်းသည့်အခါ နမူနာအရေအတွက် များလေလေ တိကျလေလေ ဖြစ်သည်။

**Central limit theorem (CLT)** — မူလ distribution ၏ ပုံစံ မည်သို့ပင်ရှိစေ နမူနာပျမ်းမျှ၏ ဖြန့်ဖြူးမှုသည်
$n$ ကြီးလာလျှင် $\operatorname{Normal}(\mu, \sigma^{2}/n)$ သို့ ချဉ်းကပ်သည်။ ဆိုလိုသည်မှာ နမူနာပျမ်းမျှ၏ ဖြန့်ကျဲမှုသည်
$\sigma/\sqrt{n}$ ဖြင့် ကျဉ်းလာသည်။ de Moivre (1733) ၏ Binomial ခန့်မှန်းချက်မှ Chebyshev (1867) နှင့်
Lyapunov (1901) ၏ တင်းကျပ်သော သက်သေပြချက်အထိ ဤရလဒ်သည် သမိုင်းတစ်လျှောက် တည်ဆောက်ခဲ့ခြင်း ဖြစ်သည်။
Mini-batch gradient ၏ noise ကို နားလည်ရန် ဤ CLT အကြံသည် အခြေခံ ဖြစ်သည်။

#### Conditional probability၊ independence နှင့် Bayes theorem

$P(A \mid  B) = P(A \cap  B) / P(B)$   (P(B) > 0)

Event နှစ်ခုကို **independent** ဟု ခေါ်သည်မှာ $P(A \cap  B) = P(A) P(B)$ သို့မဟုတ် $P(A \mid  B) = P(A)$
ဖြစ်သည့်အခါ ဖြစ်သည်။ မိုးရွာခြင်းနှင့် မြက်စိုခြင်းသည် independent မဟုတ် — မိုးရွာလျှင် မြက်စိုနိုင်ခြေ
မြင့်သည်။

**Bayes theorem**

$P(H \mid  E) = P(E \mid  H) P(H) / P(E)$၊  $P(E) = P(E \mid  H) P(H) + P(E \mid  \lnot H) P(\lnot H)$

- $P(H)$ — **prior**; သက်သေမတိုင်မီ ယုံကြည်မှု
- $P(E \mid  H)$ — **likelihood**; H ဖြစ်လျှင် သက်သေ E ပေါ်နိုင်ခြေ
- $P(E)$ — **evidence**; သက်သေ E ၏ စုစုပေါင်း ဖြစ်နိုင်ခြေ
- $P(H \mid  E)$ — **posterior**; သက်သေကို မြင်ပြီးနောက် ယုံကြည်မှု

**Rare-disease ဥပမာ** — ရောဂါဖြစ်နိုင်ခြေ $P(H) = 0.01$ (လူ ၁၀၀ တွင် ၁ ဦး)၊ စမ်းသပ်မှု sensitivity
$P(E \mid  H) = 0.95$၊ specificity $P(\lnot E \mid  \lnot H) = 0.95$ ဖြစ်သဖြင့် false positive $P(E \mid  \lnot H) = 0.05$ ဖြစ်သည်။

$$P(E) = 0.95 \times  0.01 + 0.05 \times  0.99 = 0.0095 + 0.0495 = 0.0590$$

$$P(H \mid  E) = 0.0095 / 0.0590 \approx  0.1610$$

ထို့ကြောင့် positive ရလဒ်ရပြီးနောက်တွင်လည်း ရောဂါရှိရန် ၁၆.၁% သာ ဖြစ်နိုင်သည်။ ထို ဖြစ်ရပ်ကို
**base-rate fallacy** ဟု ခေါ်သည် — တိကျသော စမ်းသပ်မှုဖြစ်သော်လည်း ရောဂါရှားပါးသဖြင့် positive ရလဒ်
အများစုသည် false positive များ ဖြစ်နေသည်။

**Naive Bayes classifier** — $P(\text{class} \mid \text{words}) \propto P(\text{class}) \times \prod P(\text{word}_i \mid \text{class})$ ဟု Bayes theorem ကို
သုံးသည်။ "စကားလုံးများ class ပေးထားသည့်အခြေအနေတွင် independent ဖြစ်သည်" ဟု ရိုးရှင်းစွာ ယူဆသည်။
ထို ယူဆချက်သည် မမှန်သော်လည်း spam filter ကဲ့သို့သော စာရွက်စာတမ်း အမျိုးအစားခွဲခြင်းတွင် ကောင်းစွာ
အလုပ်လုပ်သည်။ Model ၏ probability များသည် အလွန်အမင်း 0 သို့မဟုတ် 1 နီးနိုင်သဖြင့် ranking အတွက်သာ
ယုံကြည်စွာ သုံး၍ probability အဖြစ် တိကျစွာ မယူဆသင့်ပါ။

#### Sampling နည်းလမ်းများ

Distribution တစ်ခုမှ နမူနာယူခြင်းသည် simulation၊ Monte Carlo integration၊ MCMC၊ generative model များ၏
အခြေခံ ဖြစ်သည်။ အဓိက နည်းလမ်းများမှာ —

**1. Inverse CDF sampling** — $U \sim  \operatorname{Uniform}(0, 1)$ ကို ယူပြီး $X = F^{-1}(U)$ ကို တွက်သည်။ ထို $X$
သည် CDF `F` ရှိသော distribution မှ နမူနာဖြစ်သည်။ ဥပမာ exponential(λ) ၏ CDF သည် $F(x) = 1 - e^{-\lambda x}$
ဖြစ်သဖြင့် $X = -\ln(1 - U)/\lambda$ ရသည်။ ဤနည်းသည် $F^{-1}$ ကို တွက်နိုင်သည့် distribution များအတွက်သာ
သုံးနိုင်သည်။

**2. Rejection sampling** — target $f(x)$ မှ တိုက်ရိုက်နမူနာမယူနိုင်လျှင် နမူနာယူရလွယ်သော proposal $g(x)$
ကို သုံးသည်။ $f(x) \le  M g(x)$ ဖြစ်သည့် $M$ ကို ရွေးပြီး $Y \sim  g$ ကို ယူ၍ $U \sim  \operatorname{Uniform}(0, 1)$ နှင့်
$U \le  f(Y) / (M g(Y))$ ဖြစ်လျှင် $Y$ ကို လက်ခံသည်။ ပျက်လျှင် ထပ်ယူသည်။ လက်ခံနှုန်းသည် area အချိုး
$1/M$ ဖြစ်သဖြင့် $g$ နှင့် $f$ နီးလေလေ မြန်လေလေ ဖြစ်သည်။

**3. Importance sampling** — $E_p[f(x)]$ ကို တွက်ရန် $p$ မှ တိုက်ရိုက်နမူနာမယူနိုင်လျှင် $q$ မှ နမူနာယူပြီး —

$E_p[f(x)] \approx  (1/n) \sum _{i=1}^{n} f(x_i) w(x_i)$၊  $w(x) = p(x) / q(x)$

ဟု ခန့်မှန်းသည်။ $q$ သည် $p$ ၏ support ကို လွှမ်းရမည်။ Reinforcement learning တွင် policy gradient
နှင့် off-policy estimation များတွင် သုံးသည်။

**4. Monte Carlo integration** — integral ကို expectation အဖြစ် ရေးပြီး နမူနာများ၏ ပျမ်းမျှဖြင့် ခန့်မှန်းသည်။
error သည် $O(1/\sqrt{n})$ နှင့် လျော့သည် — dimension မည်မျှပင်ရှိစေ error နှုန်းသည် မပြောင်းဘဲ နေသဖြင့်
dimension များသော integral များတွင် grid method ထက် အများကြီး ပိုထိရောက်သည်။

### Step-by-Step Examples — ကိန်းများဖြင့် လက်တွေ့တွက်ခြင်း

အောက်ပါ ကိန်းများအားလုံးကို `python3` ဖြင့် run ၍ စစ်ဆေးထားသည်။ Lab ၏ exercise များနှင့် တိုက်ဆိုင်သည်။

**ဥပမာ ၁ — Categorical PMF ၏ expectation နှင့် variance (lab exercise 1)**

$p = [0.2, 0.5, 0.3]$၊ values 0, 1, 2 အတွက် —

1. PMF စစ်ဆေးခြင်း — $0.2 + 0.5 + 0.3 = 1.0$ ဖြစ်ပြီး element အားလုံး ≥ 0 ဖြစ်သည်။
2. $E[X] = 0\times 0.2 + 1\times 0.5 + 2\times 0.3 = 0 + 0.5 + 0.6 = 1.1$
3. $E[X^{2}] = 0^{2}\times 0.2 + 1^{2}\times 0.5 + 2^{2}\times 0.3 = 0 + 0.5 + 1.2 = 1.7$
4. $\operatorname{Var}(X) = E[X^{2}] - (E[X])^{2} = 1.7 - 1.1^{2} = 1.7 - 1.21 = 0.49$
5. $\sigma = \sqrt{0.49} = 0.7$

Floating-point တွက်ချက်မှုတွင် $\operatorname{Var}$ သည် `0.48999999999999977` ဟု ထွက်နိုင်သည် — သင်္ချာတန်ဖိုး 0.49 နှင့်
အလွန်နီးသဖြင့် tolerance ဖြင့် စစ်ရမည်။

**ဥပမာ ၂ — Rare-disease Bayes posterior (lab exercise 2)**

prior 0.01၊ sensitivity 0.95၊ specificity 0.95 အတွက် —

1. False positive rate — $P(E \mid  \lnot H) = 1 - 0.95 = 0.05$
2. ရောဂါရှိပြီး positive ဖြစ်သည့် အလေးချိန် — $0.95 \times  0.01 = 0.0095$
3. ရောဂါမရှိဘဲ positive ဖြစ်သည့် အလေးချိန် — $0.05 \times  0.99 = 0.0495$
4. Evidence — $P(E) = 0.0095 + 0.0495 = 0.0590$
5. Posterior — $P(H \mid  E) = 0.0095 / 0.0590 = 0.161017$ (≈ 0.1610)

လူ ၁၀၀၀၀ ဖြင့် ပြန်စစ်လျှင် — ရောဂါရှိသူ ၁၀၀ ဦးထဲမှ ၉၅ ဦး positive၊ ရောဂါမရှိသူ ၉၉၀၀ ဦးထဲမှ
၄၉၅ ဦး positive ဖြစ်သည်။ Positive စုစုပေါင်း ၅၉၀ ဦးထဲမှ ရောဂါအမှန်ရှိသူ ၉၅ ဦး ဖြစ်သဖြင့်
$95 / 590 = 0.161017$ — formula ၏ အဖြေနှင့် တူသည်။

**ဥပမာ ၃ — Monty Hall ကို (car, choice) တွဲ ၉ ခုဖြင့် ရေတွက်ခြင်း (lab exercise 3)**

တံခါး ၃ ခုတွင် ကား ၁ စီး၊ ဆိတ် ၂ ကောင် ရှိသည်။ Host သည် ရွေးမထားသည့် တံခါးများထဲမှ ဆိတ်တံခါးကို
အမြဲ ဖွင့်ပြသည်။ `(car, choice)` တွဲ ၃ × ၃ = ၉ ခုသည် equally likely ဖြစ်သည် —

1. `choice == car` ဖြစ်သည့် တွဲ ၃ ခု — မူလရွေးချယ်မှု မှန်သဖြင့် **stay** က အနိုင်ရသည်။ Switch လျှင် ရှုံးသည်။
2. `choice != car` ဖြစ်သည့် တွဲ ၆ ခု — host သည် ကျန်ဆိတ်တံခါးကို ဖွင့်ပေးသဖြင့် မဖွင့်သေးသော တံခါးတွင်
   ကား ရှိနေသည်။ **Switch** က အနိုင်ရသည်။
3. Stay အောင်နှုန်း — $3/9 = 1/3$။ Switch အောင်နှုန်း — $6/9 = 2/3 \approx  0.6667$။

သတိပြုရန် — host ၏ ရွေးချယ်မှုကိုပါ ထည့်၍ $3 \times  3 \times  2 = 18$ ဟု အညီအမျှ ရေတွက်လျှင် weighting မပါသဖြင့်
1/2 ဟူသော မှားယွင်းသည့် အဖြေ ရနိုင်သည်။ `(car, choice)` ၉ တွဲကိုသာ equally likely အဖြစ် ယူရမည်။

**ဥပမာ ၄ — Poisson(λ = 3) ၏ PMF နှင့် mean/variance (lab exercise 1 ဒုတိယပိုင်း)**

$P(X = k) = e^{-\lambda} \lambda^{k} / k!$ တွင် $\lambda = 3$ ထည့်၍ —

1. $P(X = 0) = e^{-3} \times  3^{0} / 0! = e^{-3} \approx  0.0498$
2. $P(X = 1) = e^{-3} \times  3^{1} / 1! = 3 e^{-3} \approx  0.1494$
3. $P(X = 2) = e^{-3} \times  3^{2} / 2! = 4.5 e^{-3} \approx  0.2240$
4. $k = 0\dots 29$ အထိ PMF အားလုံးပေါင်းလျှင် `1.0000000000` ရသည်။
5. ထို PMF မှ mean နှင့် variance တွက်လျှင် နှစ်ခုလုံး `3.000000` ရသည် — Poisson ၏ mean = variance = λ
   ဂုဏ်သတ္တိကို အတည်ပြုသည်။

**ဥပမာ ၅ — Inverse CDF ဖြင့် exponential(1) နမူနာယူခြင်း (lab exercise 4)**

`rng = random.Random(42)`၊ `n = 4000` ဖြင့် $X = -\ln(1 - U)$ ကို တွက်သည် —

1. $U$ တစ်ခုချင်းစီသည် $\operatorname{Uniform}(0, 1)$ မှ နမူနာ ဖြစ်သည်။
2. $-\ln(1 - U)$ သည် exponential(1) ၏ inverse CDF ဖြစ်သဖြင့် နမူနာ ၄၀၀၀ သည် exponential(1) မှ ဖြစ်သည်။
3. နမူနာပျမ်းမျှ — `1.0122` (သီအိုရီ mean 1.0)။ နမူနာ variance — `1.0564` (သီအိုရီ variance 1.0)။
4. $P(X > 2)$ ကို ရေတွက်လျှင် `0.1288` ရသည် — သီအိုရီတန်ဖိုး $e^{-2} = 0.1353$ နှင့် နီးသည်။
5. Monte Carlo error ၏ ပမာဏသည် $1/\sqrt{4000} \approx  0.0158$ ဖြစ်သဖြင့် ပျမ်းမျှ၏ ကွာဟချက် 0.0122 သည်
   မျှော်လင့်ထားသော အတိုင်းအတာအတွင်း ဖြစ်သည်။

## နည်းလမ်း နှိုင်းယှဉ်ချက်

| နည်းလမ်း | လိုအပ်ချက် | အားသာချက် | အားနည်းချက် |
|---|---|---|---|
| Inverse CDF | $F^{-1}$ ကို တွက်နိုင်ရမည် | တိကျ၊ နမူနာတိုင်း လက်ခံ | အမျိုးအစား ကန့်သတ် |
| Rejection | $f \le  M g$ ဖြစ်သည့် $g$ | နားလည်ရလွယ်၊ ယေဘုယျ | $M$ ကြီးလျှင် နှေး |
| Importance | $q$ ၏ support က လွှမ်းရမည် | expectation ကို တိုက်ရိုက်ခန့်မှန်း | weight များ ကွဲပြားလွန်းလျှင် variance ကြီး |
| MCMC | Markov chain design | dimension များသော နေရာတွင် သုံးနိုင် | burn-in၊ autocorrelation၊ နှေး |

## AI နှင့် ဆက်စပ်မှု (AI Connection)

**Softmax သည် categorical distribution ဖြစ်သည်** — Neural network ၏ classification head သည်
logit vector $z$ ကို ထုတ်ပြီး softmax ဖြင့် probability အဖြစ် ပြောင်းသည် —
$\operatorname{softmax}(z)_i = e^{z_i} / \sum _j e^{z_j}$။ ဥပမာ $z = [2.0, 1.0, 0.1]$ အတွက်
$e^{2.0} \approx  7.3891$၊ $e^{1.0} \approx  2.7183$၊ $e^{0.1} \approx  1.1052$ ဖြစ်ပြီး ပေါင်းလဒ် ≈ 11.2125 ဖြစ်သည်။
ထို့ကြောင့် probability များမှာ `[0.6590, 0.2424, 0.0986]` ဖြစ်ပြီး ပေါင်းလျှင် 1 ဖြစ်သည် —
ဤ module ၏ categorical PMF အတိုင်း ဖြစ်သည်။ Model သည် class တစ်ခုချင်းစီအပေါ် ယုံကြည်မှုကို
ထို distribution ဖြင့် ဖော်ပြခြင်း ဖြစ်သည်။

**Attention သည် expectation တစ်ခု ဖြစ်သည်** — Transformer တွင် $\operatorname{Scores} = Q K^{T} / \sqrt{d_k}$ ကို
softmax ဖြတ်လျှင် row တစ်ခုချင်းစီသည် ပေါင်းလဒ် 1 ရှိသော attention weight များ ဖြစ်လာသည်။
$\operatorname{Attention} = \operatorname{softmax}(\operatorname{Scores}) V$ သည် value vector များကို ထို weight များဖြင့် ပေါင်းစပ်ခြင်း ဖြစ်သဖြင့်
"attention distribution အောက်ရှိ $V$ ၏ expectation" ဟု ဖတ်နိုင်သည်။ ဥပမာ weight `[0.6590, 0.2424, 0.0986]`
နှင့် value row `[1, 0]`, `[0, 1]`, `[1, 1]` အတွက် output သည်
$[0.6590\times 1 + 0.0986\times 1, 0.2424\times 1 + 0.0986\times 1] = [0.7576, 0.3410]$ ဖြစ်သည်။
$\sqrt{d_k}$ ဖြင့် စားခြင်းသည် dot product ၏ variance ကြီးထွားမှုကို ထိန်းညှိပေးသဖြင့် softmax မတည်ငြိမ်ခြင်းကို
ကာကွယ်သည် — variance နှင့် scale ၏ ဆက်စပ်မှုကို ဤ module တွင် လေ့လာခဲ့ပြီး ဖြစ်သည်။

**Weight initialization နှင့် dropout** — Network ၏ Weight (အလေးချိန်တန်ဖိုး) များကို စတင်သတ်မှတ်သည့်အခါ
Normal distribution မှ နမူနာယူလေ့ရှိသည် (ဥပမာ Xavier/He initialization တွင် variance ကို fan-in/fan-out
ဖြင့် ချိန်ညှိသည်)။ Dropout သည် neuron တစ်ခုချင်းစီကို Bernoulli(p) ဖြင့် ဖွင့်/ပိတ်ခြင်း ဖြစ်သည်။
Sampling နည်းလမ်းများကို နားလည်ခြင်းသည် ဤ လုပ်ငန်းစဉ်များ၏ အခြေခံ ဖြစ်သည်။

**Mini-batch gradient သည် Monte Carlo ခန့်မှန်းချက် ဖြစ်သည်** — Training loop သည်
forward → loss → backward → optimizer step ဟူ၍ လည်ပတ်သည်။ Data အားလုံး၏ gradient အစား mini-batch
၏ gradient ကို သုံးခြင်းသည် ပျမ်းမျှကို နမူနာဖြင့် ခန့်မှန်းသည့် Monte Carlo နည်း ဖြစ်သည်။ LLN ကြောင့်
batch ကြီးလေ ခန့်မှန်းချက် တည်ငြိမ်လေ ဖြစ်ပြီး CLT ကြောင့် batch gradient ၏ noise သည် $\sigma/\sqrt{n}$ ပမာဏဖြင့်
လျော့သည်။ Bayes ၏ အမြင်ဖြင့် ကြည့်လျှင် batch တစ်ခုချင်းစီသည် သက်သေအသစ် ဖြစ်ပြီး optimizer step သည်
ယုံကြည်မှု (weight များ) ကို ပြန်ချိန်ညှိခြင်း ဖြစ်သည်။

**Spam filter မှ diffusion model အထိ** — Naive Bayes spam filter သည် Bayes theorem ၏ တိုက်ရိုက်
အသုံးချမှု ဖြစ်သည်။ Generative model များတွင် sampling သည် အသက် ဖြစ်သည် — diffusion model များသည်
noise မှ တဖြည်းဖြည်း နမူနာယူ၍ ပုံဖော်သည့် လုပ်ငန်းစဉ် ဖြစ်ပြီး ၎င်း၏ သမိုင်းမြစ်ဖျားသည် Metropolis (1953)
၏ MCMC အထိ ဆက်စပ်သည်။ ဤ module ၏ ဖြန့်ဖြူးမှုများနှင့် မသေချာမှုကို Module 04 တွင် entropy နှင့်
cross-entropy loss အဖြစ် ဆက်လက် လေ့လာမည်။

## လက်တွေ့ဥပမာ — Python Implementation

အောက်ပါ snippet သည် inverse CDF sampling ဖြင့် exponential(1) မှ နမူနာယူ၍ Monte Carlo ခန့်မှန်းချက်
နှစ်ခုကို တွက်ပြသည်။

```python
import math, random
rng = random.Random(42)
s = [-math.log(1 - rng.random()) for _ in range(4000)]
print("MC mean =", round(sum(s) / len(s), 4))
print("MC P(X > 2) =", round(sum(x > 2 for x in s) / len(s), 4))
print("exact e^-2 =", round(math.exp(-2), 4))
```

Run ရလဒ် —

```
MC mean = 1.0122
MC P(X > 2) = 0.1288
exact e^-2 = 0.1353
```

လိုင်းတိုင်း၏ တာဝန် — `rng.random()` သည် $\operatorname{Uniform}(0, 1)$ မှ နမူနာပေးသည် (သုညပါဝင်၊ တစ် မပါဝင်)။
$-\log(1 - u)$ သည် exponential(1) ၏ inverse CDF ဖြစ်သဖြင့် `s` ထဲက ကိန်း ၄၀၀၀ သည် exponential(1)
distribution မှ နမူနာများ ဖြစ်သည်။ သူတို့၏ ပျမ်းမျှသည် 1.0122 — သီအိုရီတန်ဖိုး 1.0 နှင့် နီးသည်။
`s` ထဲတွင် 2 ထက်ကြီးသူ အချိုးသည် 0.1288 ဖြစ်ပြီး သီအိုရီတန်ဖိုး $e^{-2} = 0.1353$ နှင့် နီးသည်။
ဤနည်းသည် Monte Carlo နည်း၏ အခြေခံ — "နမူနာယူ၍ ရေတွက်ခြင်း" ပင် ဖြစ်သည်။

## သတိထားရမည့်အချက်များ

- **Base rate ကို မမေ့ပါနှင့်** — ရောဂါ သို့မဟုတ် fraud ကဲ့သို့ ရှားပါးဖြစ်ရပ်များတွင် prior ငယ်သဖြင့်
  တိကျသော စမ်းသပ်မှုသည်ပင် false positive များ များနိုင်သည်။ Posterior ကို prior နှင့် တွဲဖက်၍ မဖတ်လျှင် မှားသည်။
- **Conditional ၏ ဦးတည်ချက်ကို မလွဲရ** — $P(A \mid  B)$ နှင့် $P(B \mid  A)$ သည် အလွန်ကွာခြားနိုင်သည်။
- **Independent ဟု မယူဆဘဲ စစ်ပါ** — $P(A \cap  B) = P(A) P(B)$ ဖြစ်ကြောင်း စစ်ခြင်းသည် $P(A \mid  B) = P(A)$
  စစ်ခြင်းနှင့် တူသည်။
- **Sample variance တွင် $n - 1$** — နမူနာမှ variance ကို ခန့်မှန်းသည့်အခါ $1/(n-1)$ ကို သုံးသည်
  (Bessel's correction)။ Population variance တွင် $1/n$ ကို သုံးသည်။
- **Rejection sampling ၏ လက်ခံနှုန်း** — $M$ ကြီးလျှင် အကြိမ်များစွာ ပယ်ရမည်။ $f$ နှင့် $g$ ကို
  နီးစေအောင် ရွေးခြင်းသည် အဓိက စွမ်းဆောင်ရည် အချက် ဖြစ်သည်။
- **Importance sampling ၏ weight များ** — weight များ ကွဲပြားလွန်းလျှင် (တစ်ခုတည်းက အလွန်ကြီးလျှင်)
  variance ကြီးလာပြီး ခန့်မှန်းချက် မတည်ငြိမ်ပါ။
- **Monte Carlo error** — error သည် $O(1/\sqrt{n})$ ဖြင့် လျော့သည်။ တိကျမှု နှစ်ဆတိုးလိုလျှင် နမူနာ ၄ ဆ
  လိုသည်။
- **Random seed** — ရလဒ်များကို ပြန်ထုတ်နိုင်ရန် `random.Random(seed)` ကို သုံးပါ။

## မိမိကိုယ်ကို စစ်ဆေးခြင်း — Knowledge Check

**မေးခွန်း ၁။** $p = [0.2, 0.5, 0.3]$ (values 0, 1, 2) ၏ $E[X]$ နှင့် $\operatorname{Var}(X)$ ကို ရှာပါ။
**အဖြေ။** $E[X] = 1.1$၊ $E[X^{2}] = 1.7$၊ $\operatorname{Var} = 1.7 - 1.21 = 0.49$ ဖြစ်သည်။

**မေးခွန်း ၂။** prior 0.01၊ sensitivity 0.95၊ specificity 0.95 ဖြစ်လျှင် $P(H \mid  E)$ သည် မည်မျှနည်း။
**အဖြေ။** $P(E) = 0.0095 + 0.0495 = 0.0590$ ဖြစ်သဖြင့် $0.0095 / 0.0590 \approx  0.1610$ ဖြစ်သည်။

**မေးခွန်း ၃။** Bernoulli(p) နှင့် Poisson(λ) ၏ mean နှင့် variance ကို ရေးပါ။
**အဖြေ။** Bernoulli — mean $p$၊ variance $p(1 - p)$။ Poisson — mean နှင့် variance နှစ်ခုလုံး $\lambda$။

**မေးခွန်း ၄။** $U \sim  \operatorname{Uniform}(0, 1)$ မှ exponential(λ = 2) နမူနာယူရန် ဖော်မြူလာကို ရေးပါ။
**အဖြေ။** $F(x) = 1 - e^{-2x}$ ဖြစ်သဖြင့် $X = -\ln(1 - U)/2$ ဖြစ်သည်။

## Technical review notes

- သမိုင်းအချက်များ — Cardano (ရေးသား 1560s၊ ပုံနှိပ် 1663)၊ Pascal–Fermat 1654၊ Bernoulli "Ars Conjectandi" 1713၊
  de Moivre 1733၊ Bayes 1763 (Price မှ ဖတ်ပြ)၊ Laplace 1774 နှင့် 1812၊ Gauss 1809၊ Chebyshev 1867၊
  Ulam & von Neumann 1946 (Monte Carlo)၊ Metropolis et al. 1953 တို့ကို စစ်ဆေးထားသည်။
- Rare-disease ဥပမာကို MODULE_SPEC သတ်မှတ်သည့်အတိုင်း prior 0.01၊ sensitivity 0.95၊ specificity 0.95
  ဖြင့် တွက်ထားသည် — $P(+) = 0.0590$၊ posterior $= 0.161017$။ Plate ပုံ `images/ch03_bayes_tree.svg`
  ကိုယ်တိုင်တွင်လည်း ထို 0.95/0.95 ကိန်းများနှင့် posterior 0.161 ကို ပြထားသဖြင့် lab နှင့် ကိုက်ညီသည်။
  Figure 1 ၏ Mermaid တွင်မူ sensitivity 0.99/fpr 0.05 ကွဲပြားချက်ကို သုံးထားပြီး posterior ≈ 0.167 ဖြစ်သည် —
  သဘောတရားတူသဖြင့် မူရင်း block အတိုင်း ထားထားသည်။ Plate ၏ caption ကို ပုံပါ အမှန်တကယ် ကိန်းများနှင့်
  ကိုက်ညီအောင် ပြင်ထားသည်။
- Monty Hall — 9 equally likely `(car, choice)` pairs ကို enumerate ၍ host သည် ဆိတ်တံခါးကို အမြဲဖွင့်သည့်
  စံစည်းမျဉ်းအရ switch 6/9 = 2/3 ဖြစ်သည်။ $3 \times  3 \times  2 = 18$ ဟု အညီအမျှ ရေတွက်ခြင်းသည် host ၏
  ရွေးချယ်မှုကို weighting မလုပ်သဖြင့် 1/2 ကို မှားယွင်းစွာ ပေးနိုင်သည် — ထို့ကြောင့် MODULE_SPEC ကို
  ပြင်ဆင်ထားသည်။
- Lab output နှင့် demo output များသည် `python3` ဖြင့် run ၍ ရသည့် တကယ် ရလဒ်များ ဖြစ်သည်။
- ဤ revision တွင် သင်ခန်းစာကို 8-part standard (Intuitive → Visual → Mathematical → Step-by-Step →
  AI Connection → Python → Knowledge Check) အတိုင်း ပြန်ဖွဲ့ထားသည်။ Step-by-Step ဥပမာ ၅ ခု၊
  AI Connection ၏ softmax `[0.6590, 0.2424, 0.0986]`၊ attention output `[0.7576, 0.3410]`၊
  Poisson PMF $0.0498/0.1494/0.2240$၊ Monte Carlo $1.0122/1.0564/0.1288$၊ $1/\sqrt{4000} \approx  0.0158$
  အပါအဝင် ကိန်းအားလုံးကို `python3` ဖြင့် run ၍ ပြန်လည်စစ်ဆေးထားသည်။ Formula၊ variable၊ code block၊
  Run ရလဒ်၊ Mermaid block နှင့် Figure caption များကို မူရင်းအတိုင်း ထိန်းထားသည်။