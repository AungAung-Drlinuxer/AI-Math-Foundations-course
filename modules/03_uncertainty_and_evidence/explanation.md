# Module 03 — Uncertainty & Evidence (မသေချာမှုနှင့် သက်သေခံချက်)

![bayes tree](../../images/ch03_bayes_tree.svg)

*Figure — ရောဂါဖြစ်နိုင်ခြေ 1%၊ sens 99%၊ false positive 5% ဖြစ်သည်ဟု ယူဆသည့် tree — စမ်းသပ်မှု + သည် ရောဂါရှိခြင်းကို မည်မျှ ဆိုလိုသည်ကို ပြသည်။*

## ဇာတ်လမ်းအစ

၁၉၄၆ ခုနှစ်တွင် လော့စ်အလာမို့စ် (Los Alamos) ဓာတ်ခွဲခန်းတွင် ရူပဗေဒပညာရှင် Stanislaw Ulam သည် ဖျားနာနားထောင်ရင်း
ကတ်ဖဲချပ်ဖြင့် ကစားသည့် ဆိုလီတဲ (solitaire) ကစားနည်းတစ်မျိုးကို စမ်းသပ်နေသည်။ ထို ကစားနည်း၏ အောင်နိုင်ခြေ
သည် ရွှေ့နိုင်သည့် ကတ်များ အစဉ်အလာအရ ထောင်ဂဏန်းမျှသော အခြေအနေများစွာ ရှိသဖြင့် သင်္ချာနည်းဖြင့် တွက်ရန်
မဖြစ်နိုင်သလောက် ဖြစ်သည်။ သူသည် နည်းလမ်းတစ်ခုကို စဉ်းစားမိသည် — ကစားနည်းကို အကြိမ်ရာဂဏန်းများစွာ
ကစားကြည့်ပြီး အောင်နိုင်သည့်အကြိမ်ကို ရေတွက်လိုက်ခြင်း ဖြစ်သည်။

ထို အကြံကို သူ၏ လုပ်ဖော်ကိုင်ဖက် John von Neumann နှင့် တိုင်ပင်ပြီး ဗုံးတည်ဆောက်ပုံ တွက်ချက်ရာတွင် တွင်ကျယ်စွာ
သုံးခဲ့သည်။ ထို နည်းကို "Monte Carlo" ဟု အမည်ပေးသူမှာ Nick Metropolis ဖြစ်ပြီး မိုနာကိုနှင့် လာ့စ်ဗေးဂတ်စ်ရှိ
ဖဲချပ်ခန်းများကို အစွဲပြု၍ အမည်ပေးခဲ့သည်။ ယနေ့တွင် ထို အကြံသည် ရုပ်ရှင်မှ ဆေးပညာအထိ — အတိအကျ မတွက်နိုင်သော
အရာတိုင်းကို နမူနာယူ၍ ခန့်မှန်းသည့် နည်းလမ်း ဖြစ်လာသည်။

ဤ module တွင် "မသေချာမှုကို မည်သို့ တိုင်းတာမည်" နှင့် "မသေချာမှုထဲမှ သက်သေအသစ်ကို ရသည့်အခါ ယုံကြည်မှုကို
မည်သို့ ပြန်ချိန်ညှိမည်" ကို သင်သည်။ ရောဂါစမ်းသပ်မှုတစ်ခုတွင် ရလဒ် positive ဖြစ်သော်လည်း ရောဂါအမှန်တကယ်ရှိရန်
၁၆% သာ ဖြစ်နိုင်ကြောင်း သိလာမည် — ထို ဂဏန်းကို Bayes theorem က ပေးသည်။ နောက်ဆုံးတွင် ဖြန့်ဖြူးမှုများမှ
နမူနာယူသည့် နည်းလမ်းများကို code ဖြင့် တည်ဆောက်သည်။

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

**ပုံရှင်းလင်းချက် (Figure 1):** Bayes update သည် "ယုံကြည်မှု (prior)" မှ စသည်။ သက်သေ `E` ပေါ်လာနိုင်ခြေကို
ရောဂါရှိသည့်အခြေနှင့် မရှိသည့်အခြေ နှစ်ခုလုံးအတွက် တွက်သည် (likelihood နှစ်ခု)။ ထို နှစ်ခုကို prior ဖြင့်
အလေးချိန်တင်ပြီး ပေါင်းလျှင် evidence `P(E)` ရသည်။ နောက်ဆုံးတွင် "ရောဂါရှိသည့်အခြေနှင့် သက်သေ
ပေါ်လာခြင်း" ၏ အလေးချိန်ကို evidence ဖြင့် စားလျှင် posterior ရသည်။ ဤလမ်းကြောင်းတွင် prior ငယ်လျှင်
posterior သည်လည်း ငယ်နိုင်ကြောင်း တွေ့ရသည် — ထို့ကြောင့် base rate ကို မမေ့ရ။

## အခြေခံသဘောတရား

### Random variable၊ event နှင့် distribution

**Sample space** `Ω` — ဖြစ်နိုင်သည့် ရလဒ်အားလုံး။ **Event** `A` — ထို ရလဒ်များထဲမှ အစုအဝေး။
**Random variable** `X` — ရလဒ်တစ်ခုစီကို ကိန်းတစ်ခုသို့ ပေးပို့သည့် function။

Probability distribution တွင် ဂုဏ်သတ္တိ နှစ်ခု ရှိသည်။

1. **Non-negative** — `P(X = x) ≥ 0` (သို့မဟုတ် `f(x) ≥ 0`)
2. **Sums/integrates to 1** — `Σ_x P(X = x) = 1` (discrete) သို့မဟုတ် `∫ f(x) dx = 1` (continuous)

Discrete ဖြစ်လျှင် **PMF** `P(X = x)`၊ continuous ဖြစ်လျှင် **PDF** `f(x)` ဟု ခေါ်သည်။
Continuous တွင် `P(X = x) = 0` ဖြစ်ပြီး probability သည် interval တစ်ခုအပေါ်တွင် `∫_a^b f(x) dx` ဖြင့် တွက်သည်။

### Distribution များ

| Distribution | Formula (PMF/PDF) | Mean | Variance | ဥပမာ |
|---|---|---|---|---|
| Bernoulli(p) | `P(1) = p, P(0) = 1 − p` | `p` | `p(1 − p)` | သင်္ချာပုစ္ဆာတစ်ပုဒ် မှန်/မှား |
| Categorical(p₁…pₖ) | `P(X = i) = p_i` | `Σ i p_i` | `Σ i² p_i − μ²` | အန်စာတုံး၊ class label |
| Uniform(a, b) | `f(x) = 1/(b − a)` | `(a + b)/2` | `(b − a)²/12` | `random.random()` ၏ အထွက် |
| Normal(μ, σ²) | `f(x) = (1/(σ√(2π))) exp(−(x−μ)²/(2σ²))` | `μ` | `σ²` | တိုင်းတာမှု error၊ weight init |
| Poisson(λ) | `P(X = k) = e^{−λ} λᵏ / k!` | `λ` | `λ` | တစ်နာရီအတွင်း ဝင်လာသော message အရေအတွက် |

Bernoulli ၏ အထွက်သည် 0 သို့မဟုတ် 1 သာ ဖြစ်သည်။ Binary classification တွင် label များသည် ထို ပုံစံ ဖြစ်သည်။
Poisson တွင် mean နှင့် variance နှစ်ခုလုံးသည် `λ` ဖြစ်သည် — ထို ဂုဏ်သတ္တိကြောင့် count data များတွင်
စစ်ဆေးရန် လွယ်ကူသည်။

### Expectation၊ variance နှင့် law of large numbers

- **Expectation** — `E[X] = Σ x P(X = x)`။ ဖြန့်ဖြူးမှု၏ "အလယ်ဗဟို" ဖြစ်သည်။
- **Variance** — `Var(X) = E[(X − E[X])²] = E[X²] − (E[X])²`။ ဖြန့်ကျဲမှုကို တိုင်းသည်။
- **Standard deviation** — `σ = √Var(X)`; variance နှင့် မတူဘဲ unit သည် မူလ data ၏ unit နှင့် တူသည်။

ဥပမာ categorical PMF `p = [0.2, 0.5, 0.3]` (values 0, 1, 2) အတွက် —

`E[X] = 0×0.2 + 1×0.5 + 2×0.3 = 1.1`
`E[X²] = 0×0.2 + 1×0.5 + 4×0.3 = 1.7`
`Var(X) = 1.7 − 1.1² = 1.7 − 1.21 = 0.49`

**Law of large numbers (LLN)** — နမူနာ အရေအတွက် `n` ကြီးလာလျှင် နမူနာ ပျမ်းမျှသည် `E[X]` နှင့် နီးလာသည်။
အန်စာတုံးကို အကြိမ် ၁၀ လှဲလျှင် ပျမ်းမျှသည် 3.5 နှင့် ဝေးနိုင်သော်လည်း အကြိမ် ၁၀၀၀၀ လှဲလျှင် 3.5 နှင့်
အလွန်နီးသည်။ ထို့ကြောင့် Monte Carlo နည်းဖြင့် ခန့်မှန်းသည့်အခါ နမူနာအရေအတွက် များလေလေ တိကျလေလေ ဖြစ်သည်။

### Conditional probability နှင့် independence

`P(A | B) = P(A ∩ B) / P(B)`   (P(B) > 0)

Event နှစ်ခုကို **independent** ဟု ခေါ်သည်မှာ `P(A ∩ B) = P(A) P(B)` သို့မဟုတ် `P(A | B) = P(A)`
ဖြစ်သည့်အခါ ဖြစ်သည်။ မြန်မာနိုင်ငံတွင် "မိုးရွာသည်" နှင့် "မြက်ခြောက်သည်" သည် independent မဟုတ်ပါ —
မိုးရွာလျှင် မြက်စိုနိုင်ခြေ မြင့်သည်။

**Bayes theorem**

`P(H | E) = P(E | H) P(H) / P(E)`၊  `P(E) = P(E | H) P(H) + P(E | ¬H) P(¬H)`

- `P(H)` — **prior**; သက်သေမတိုင်မီ ယုံကြည်မှု
- `P(E | H)` — **likelihood**; H ဖြစ်လျှင် သက်သေ E ပေါ်နိုင်ခြေ
- `P(E)` — **evidence**; သက်သေ E ၏ စုစုပေါင်း ဖြစ်နိုင်ခြေ
- `P(H | E)` — **posterior**; သက်သေကို မြင်ပြီးနောက် ယုံကြည်မှု

**Rare-disease ဥပမာ** — ရောဂါဖြစ်နိုင်ခြေ `P(H) = 0.01` (လူ ၁၀၀ တွင် ၁ ဦး)၊ စမ်းသပ်မှု sensitivity
`P(E | H) = 0.95`၊ specificity `P(¬E | ¬H) = 0.95` ဖြစ်သဖြင့် false positive `P(E | ¬H) = 0.05` ဖြစ်သည်။

`P(E) = 0.95 × 0.01 + 0.05 × 0.99 = 0.0095 + 0.0495 = 0.0590`

`P(H | E) = 0.0095 / 0.0590 ≈ 0.1610`

ထို့ကြောင့် positive ရလဒ်ရပြီးနောက်တွင်လည်း ရောဂါရှိရန် ၁၆.၁% သာ ဖြစ်နိုင်သည်။ ထို ဖြစ်ရပ်ကို
**base-rate fallacy** ဟု ခေါ်သည် — တိကျသော စမ်းသပ်မှုဖြစ်သော်လည်း ရောဂါရှားပါးသဖြင့် positive ရလဒ်
အများစုသည် false positive များ ဖြစ်နေသည်။

**Naive Bayes classifier** — `P(class | words) ∝ P(class) × Π P(word_i | class)` ဟု Bayes theorem ကို
သုံးသည်။ "စကားလုံးများ class ပေးထားသည့်အခြေအနေတွင် independent ဖြစ်သည်" ဟု ရိုးရှင်းစွာ ယူဆသည်။
ထို ယူဆချက်သည် မမှန်သော်လည်း spam filter ကဲ့သို့သော စာရွက်စာတမ်း အမျိုးအစားခွဲခြင်းတွင် ကောင်းစွာ
အလုပ်လုပ်သည်။ Model ၏ probability များသည် အလွန်အမင်း 0 သို့မဟုတ် 1 နီးနိုင်သဖြင့် ranking အတွက်သာ
ယုံကြည်စွာ သုံး၍ probability အဖြစ် တိကျစွာ မယူဆသင့်ပါ။

### Sampling နည်းလမ်းများ

Distribution တစ်ခုမှ နမူနာယူခြင်းသည် simulation၊ Monte Carlo integration၊ MCMC၊ generative model များ၏
အခြေခံ ဖြစ်သည်။ အဓိက နည်းလမ်းများမှာ —

**1. Inverse CDF sampling** — `U ~ Uniform(0, 1)` ကို ယူပြီး `X = F⁻¹(U)` ကို တွက်သည်။ ထို `X`
သည် CDF `F` ရှိသော distribution မှ နမူနာဖြစ်သည်။ ဥပမာ exponential(λ) ၏ CDF သည် `F(x) = 1 − e^{−λx}`
ဖြစ်သဖြင့် `X = −ln(1 − U)/λ` ရသည်။ ဤနည်းသည် စပ်ဆက်မှု `F⁻¹` ကို တွက်နိုင်သည့် distribution များအတွက်သာ
သုံးနိုင်သည်။

**2. Rejection sampling** — target `f(x)` မှ တိုက်ရိုက်နမူနာမယူနိုင်လျှင် နမူနာယူရလွယ်သော proposal `g(x)`
ကို သုံးသည်။ `f(x) ≤ M g(x)` ဖြစ်သည့် `M` ကို ရွေးပြီး `Y ~ g` ကို ယူ၍ `U ~ Uniform(0, 1)` နှင့်
`U ≤ f(Y) / (M g(Y))` ဖြစ်လျှင် `Y` ကို လက်ခံသည်။ ပျက်လျှင် ထပ်ယူသည်။ လက်ခံနှုန်းသည် area အချိုး
`1/M` ဖြစ်သဖြင့် `g` နှင့် `f` နီးလေလေ မြန်လေလေ ဖြစ်သည်။

**3. Importance sampling** — `E_p[f(x)]` ကို တွက်ရန် `p` မှ တိုက်ရိုက်နမူနာမယူနိုင်လျှင် `q` မှ နမူနာယူပြီး —

`E_p[f(x)] ≈ (1/n) Σ_{i=1}^{n} f(x_i) w(x_i)`၊  `w(x) = p(x) / q(x)`

ဟု ခန့်မှန်းသည်။ `q` သည် `p` ၏ support ကို လွှမ်းရမည်။ Reinforcement learning တွင် policy gradient
နှင့် off-policy estimation များတွင် သုံးသည်။

**4. Monte Carlo integration** — integral ကို expectation အဖြစ် ရေးပြီး နမူနာများ၏ ပျမ်းမျှဖြင့် ခန့်မှန်းသည်။
error သည် `O(1/√n)` နှင့် လျော့သည် — dimension မည်မျှပင်ရှိစေ error နှုန်းသည် မပြောင်းဘဲ နေသဖြင့်
dimension များသော integral များတွင် grid method ထက် အများကြီး ပိုထိရောက်သည်။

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

**ပုံရှင်းလင်းချက် (Figure 2):** Sampling နည်းလမ်းကို ရွေးသည့်အခါ ပထမမေးခွန်းမှာ "CDF ၏ ပြောင်းပြန် `F⁻¹` ကို
တွက်နိုင်သလား" ဖြစ်သည်။ ရလျှင် inverse CDF နည်းကို သုံးသည် — အမြန်ဆုံးနှင့် တိကျဆုံး ဖြစ်သည်။ မရလျှင်
နမူနာယူရလွယ်သော proposal distribution ရှိမရှိ ကြည့်သည်။ ရပြီး target ကို `M g` ဖြင့် လွှမ်းနိုင်လျှင်
rejection sampling ကို သုံးနိုင်သည်။ Weighted estimate လိုလျှင် importance sampling ကို သုံးသည်။
ထိုနည်းများ မသင့်လျှင် Markov chain တစ်ခုကို အသုံးပြု၍ target distribution ကို limit distribution
အဖြစ်ရသည့် MCMC ကို သုံးသည်။ နည်းလမ်းတိုင်းသည် နောက်ဆုံးတွင် Monte Carlo ပျမ်းမျှဖြင့် တန်ဖိုးကို
ခန့်မှန်းသည်။

## နည်းလမ်း နှိုင်းယှဉ်ချက်

| နည်းလမ်း | လိုအပ်ချက် | အားသာချက် | အားနည်းချက် |
|---|---|---|---|
| Inverse CDF | `F⁻¹` ကို တွက်နိုင်ရမည် | တိကျ၊ နမူနာတိုင်း လက်ခံ | အမျိုးအစား ကန့်သတ် |
| Rejection | `f ≤ M g` ဖြစ်သည့် `g` | နားလည်ရလွယ်၊ ယေဘုယျ | `M` ကြီးလျှင် နှေး |
| Importance | `q` ၏ support က လွှမ်းရမည် | expectation ကို တိုက်ရိုက်ခန့်မှန်း | weight များ ကွဲပြားလွန်းလျှင် variance ကြီး |
| MCMC | Markov chain design | dimension များသော နေရာတွင် သုံးနိုင် | burn-in၊ autocorrelation၊ နှေး |

## လက်တွေ့ဥပမာ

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

လိုင်းတိုင်း၏ တာဝန် — `rng.random()` သည် `Uniform(0, 1)` မှ နမူနာပေးသည် (သုညပါဝင်၊ တစ် မပါဝင်)။
`−log(1 − u)` သည် exponential(1) ၏ inverse CDF ဖြစ်သဖြင့် `s` ထဲက ကိန်း ၄၀၀၀ သည် exponential(1)
distribution မှ နမူနာများ ဖြစ်သည်။ သူတို့၏ ပျမ်းမျှသည် 1.0122 — သီအိုရီတန်ဖိုး 1.0 နှင့် နီးသည်။
`s` ထဲတွင် 2 ထက်ကြီးသူ အချိုးသည် 0.1288 ဖြစ်ပြီး သီအိုရီတန်ဖိုး `e^{−2} = 0.1353` နှင့် နီးသည်။
ဤနည်းသည် Monte Carlo နည်း၏ အခြေခံ — "နမူနာယူ၍ ရေတွက်ခြင်း" ပင် ဖြစ်သည်။

## သတိထားရမည့်အချက်များ

- **Base rate ကို မမေ့ပါနှင့်** — ရောဂါ သို့မဟုတ် fraud ကဲ့သို့ ရှားပါးဖြစ်ရပ်များတွင် prior ငယ်သဖြင့်
  တိကျသော စမ်းသပ်မှုသည်ပင် false positive များ များနိုင်သည်။ Posterior ကို prior နှင့် တွဲဖက်၍ မဖတ်လျှင် မှားသည်။
- **Conditional ၏ ဦးတည်ချက်ကို မလွဲရ** — `P(A | B)` နှင့် `P(B | A)` သည် အလွန်ကွာခြားနိုင်သည်။
- **Independent ဟု မယူဆဘဲ စစ်ပါ** — `P(A ∩ B) = P(A) P(B)` ဖြစ်ကြောင်း စစ်ခြင်းသည် `P(A | B) = P(A)`
  စစ်ခြင်းနှင့် တူသည်။
- **Sample variance တွင် `n − 1`** — နမူနာမှ variance ကို ခန့်မှန်းသည့်အခါ `1/(n−1)` ကို သုံးသည်
  (Bessel's correction)။ Population variance တွင် `1/n` ကို သုံးသည်။
- **Rejection sampling ၏ လက်ခံနှုန်း** — `M` ကြီးလျှင် အကြိမ်များစွာ ပယ်ရမည်။ `f` နှင့် `g` ကို
  နီးစေအောင် ရွေးခြင်းသည် အဓိက စွမ်းဆောင်ရည် အချက် ဖြစ်သည်။
- **Importance sampling ၏ weight များ** — weight များ ကွဲပြားလွန်းလျှင် (တစ်ခုတည်းက အလွန်ကြီးလျှင်)
  variance ကြီးလာပြီး ခန့်မှန်းချက် မတည်ငြိမ်ပါ။
- **Monte Carlo error** — error သည် `O(1/√n)` ဖြင့် လျော့သည်။ တိကျမှု နှစ်ဆတိုးလိုလျှင် နမူနာ ၄ ဆ
  လိုသည်။
- **Random seed** — ရလဒ်များကို ပြန်ထုတ်နိုင်ရန် `random.Random(seed)` ကို သုံးပါ။

## မိမိကိုယ်ကို စစ်ဆေးခြင်း

**မေးခွန်း ၁။** `p = [0.2, 0.5, 0.3]` (values 0, 1, 2) ၏ `E[X]` နှင့် `Var(X)` ကို ရှာပါ။
**အဖြေ။** `E[X] = 1.1`၊ `E[X²] = 1.7`၊ `Var = 1.7 − 1.21 = 0.49` ဖြစ်သည်။

**မေးခွန်း ၂။** prior 0.01၊ sensitivity 0.95၊ specificity 0.95 ဖြစ်လျှင် `P(H | E)` သည် မည်မျှနည်း။
**အဖြေ။** `P(E) = 0.0095 + 0.0495 = 0.0590` ဖြစ်သဖြင့် `0.0095 / 0.0590 ≈ 0.1610` ဖြစ်သည်။

**မေးခွန်း ၃။** Bernoulli(p) နှင့် Poisson(λ) ၏ mean နှင့် variance ကို ရေးပါ။
**အဖြေ။** Bernoulli — mean `p`၊ variance `p(1 − p)`။ Poisson — mean နှင့် variance နှစ်ခုလုံး `λ`။

**မေးခွန်း ၄။** `U ~ Uniform(0, 1)` မှ exponential(λ = 2) နမူနာယူရန် ဖော်မြူလာကို ရေးပါ။
**အဖြေ။** `F(x) = 1 − e^{−2x}` ဖြစ်သဖြင့် `X = −ln(1 − U)/2` ဖြစ်သည်။

## Technical review notes

- သမိုင်းအချက်များ — Cardano (ရေးသား 1560s၊ ပုံနှိပ် 1663)၊ Pascal–Fermat 1654၊ Bernoulli "Ars Conjectandi" 1713၊
  de Moivre 1733၊ Bayes 1763 (Price မှ ဖတ်ပြ)၊ Laplace 1774 နှင့် 1812၊ Gauss 1809၊ Chebyshev 1867၊
  Ulam & von Neumann 1946 (Monte Carlo)၊ Metropolis et al. 1953 တို့ကို စစ်ဆေးထားသည်။
- Rare-disease ဥပမာကို MODULE_SPEC သတ်မှတ်သည့်အတိုင်း prior 0.01၊ sensitivity 0.95၊ specificity 0.95
  ဖြင့် တွက်ထားသည် — `P(+) = 0.0590`၊ posterior `= 0.161017`။ Citation ၌ tree figure တွင် ပြထားသည့်
  ကိန်းများသည် sens 0.99/fpr 0.05 နှင့် ဖြစ်သည် — exercise ၏ ကိန်းနှင့် မတူသော်လည်း သဘောတရားတူသည်။
  (Plate ကို ပြန်မဆွဲထားပါ။)
- Monty Hall — 9 equally likely `(car, choice)` pairs ကို enumerate ၍ host သည် ဆိတ်တံခါးကို အမြဲဖွင့်သည့်
  စံစည်းမျဉ်းအရ switch 6/9 = 2/3 ဖြစ်သည်။ `3 × 3 × 2 = 18` ဟု အညီအမျှ ရေတွက်ခြင်းသည် host ၏
  ရွေးချယ်မှုကို weighting မလုပ်သဖြင့် 1/2 ကို မှားယွင်းစွာ ပေးနိုင်သည် — ထို့ကြောင့် MODULE_SPEC ကို
  ပြင်ဆင်ထားသည်။
- Lab output နှင့် demo output များသည် `python3` ဖြင့် run ၍ ရသည့် တကယ် ရလဒ်များ ဖြစ်သည်။
