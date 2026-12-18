# Module 03 — TLDR (အနှစ်ချုပ်)

> ၃၀ စက္ကန့်အတွင်း ဖတ်ရန် — အသေးစိတ်ကို `explanation.md` တွင် ဆက်ဖတ်ပါ။

## ၅ ချက် အနှစ်ချုပ်
- Probability သည် \"ရေရှည်တွင် မည်မျှ မကြာခဏ ဖြစ်သနည်း\" ကို တိုင်းသည့် ကိန်း ဖြစ်သည်။
- Expectation သည် ပျမ်းမျှတန်ဖိုး၊ variance သည် ထို ပျမ်းမျှမှ ဖြန့်ကျဲမှုကို တိုင်းသည်။
- Bayes theorem သည် သက်သေအသစ် (evidence) ရသည့်အခါ ယုံကြည်မှု (prior) ကို posterior အဖြစ် ပြန်ချိန်ညှိပေးသည်။
- Rare-disease ဥပမာတွင် စမ်းသပ်မှု ၉၅% တိကျသော်လည်း positive ရလျှင် posterior သည် ၁၆.၁% သာ ဖြစ်သည် — ဤသည်ကို base-rate fallacy ဟု ခေါ်သည်။
- Sampling (inverse CDF၊ rejection၊ importance၊ Monte Carlo) သည် တွက်၍မရသော ပမာဏကို နမူနာများ၏ ပျမ်းမျှဖြင့် ခန့်မှန်းသည်။

## အဓိက formula များ
| formula | ဘာကို ဆိုလိုသည် | ဘယ်အခါ သုံးမည် |
|---|---|---|
| $E[X] = \sum_x x\, P(X = x)$ | ဖြန့်ဖြူးမှု၏ ပျမ်းမျှတန်ဖိုး | ရေရှည် ပျမ်းမျှကို လိုသည့်အခါ |
| $\operatorname{Var}(X) = E[X^{2}] - (E[X])^{2}$ | ပျမ်းမျှမှ ဖြန့်ကျဲမှု | တည်ငြိမ်မှုကို တိုင်းသည့်အခါ |
| $P(A \mid B) = P(A \cap B) / P(B)$ | B ဖြစ်လျှင် A ဖြစ်ခြေ | အခြေအနေတစ်ခု သိပြီးနောက် |
| $P(H \mid E) = P(E \mid H) P(H) / P(E)$ | Bayes update | သက်သေအသစ်မှ ယုံကြည်မှု ပြန်ချိန်သည့်အခါ |
| $E[X] \approx (1/n) \sum_{i=1}^{n} x_i$ | Monte Carlo ခန့်မှန်းချက် | expectation ကို နမူနာဖြင့် ခန့်မှန်းသည့်အခါ |
| $X = F^{-1}(U),\; U \sim \operatorname{Uniform}(0,1)$ | inverse CDF sampling | CDF ၏ inverse ရှိသည့် distribution များအတွက် |

## သော့ချက် ၃ ချက် (နားလည်ရန် အရေးကြီးသည်)
1. **Bayes သည် prior ကို မမေ့စေသည်** — သက်သေ တိကျလျှင်ပင် prior (base rate) ငယ်လျှင် posterior ငယ်နေနိုင်သည်။ Rare-disease တွင် prior $0.01$၊ sensitivity $0.95$၊ specificity $0.95$ ဖြစ်လျှင် evidence $P(E) = 0.0095 + 0.0495 = 0.0590$ ဖြစ်ပြီး posterior သည် $0.0095 / 0.0590 \approx 0.161$ သာ ဖြစ်သည်။ Positive ရလဒ် အများစုသည် false positive ဖြစ်နေခြင်းကို ဤကိန်းက ပြသည်။
2. **Conditional probability ၏ ဦးတည်ချက်သည် အရေးကြီးသည်** — $P(A \mid B)$ နှင့် $P(B \mid A)$ သည် အလွန်ကွာခြားနိုင်သည်။ တစ်ခုသည် B ကို သိပြီးနောက် A ၏ ဖြစ်ခြေဖြစ်ပြီး အခြားတစ်ခုသည် ဆန့်ကျင်ဘက် ဖြစ်သည်။ ထို့ကြောင့် ရောဂါရှိလျှင် positive ပြခြေ (sensitivity) နှင့် positive ဖြစ်လျှင် ရောဂါရှိခြေ (posterior) ကို မရောထွေးရ။
3. **Monte Carlo error သည် $O(1/\sqrt{n})$ ဖြင့် လျော့သည်** — နမူနာ $4000$ ဖြင့် error သည် $1/\sqrt{4000} \approx 0.0158$ ပမာဏ ဖြစ်သည်။ တိကျမှု နှစ်ဆတိုးလိုလျှင် နမူနာ ၄ ဆ လိုသည်။ Dimension မည်မျှပင်ရှိစေ error နှုန်း မပြောင်းသဖြင့် dimension မြင့် integral များတွင် grid method ထက် ပိုထိရောက်သည်။

## သင်္ကေတများ ဖတ်ပုံ
| သင်္ကေတ | ဖတ်ပုံ (English) | မြန်မာ အသံထွက် |
|---|---|---|
| $P(A)$ | \"probability of A\" | ပရော့ဘာဘီလီတီ |
| $P(A \mid B)$ | \"probability of A given B\" | ဂစ်ဗန် |
| $E[X]$ | \"expectation of X\" / \"E of X\" | အက်စ်ပက်တေးရှင်း |
| $\operatorname{Var}(X)$ | \"variance of X\" | ဗေးရီးယန့်စ် |
| $\mu, \sigma$ | \"mu\", \"sigma\" | မျူး / ဆစ်မာ |
| $\Omega$ | \"capital Omega, the sample space\" | အိုမေးဂါ |
| $\sum_x p(x)$ | \"sum over x of p of x\" | ဆမ်းမေးရှင်း |
| $\int f(x)\,dx$ | \"integral of f of x d x\" | အင်တီဂရယ် |

သင်္ကေတ အားလုံး၏ ဖတ်ပုံ အပြည့်အစုံကို `../../SYMBOLS.md` တွင် ကြည့်ပါ။

## လက်တွေ့ အသုံးဝင်သည့်နေရာ (AI engineering)
- **Softmax သည် categorical distribution ဖြစ်သည်** — Classification head သည် logit vector ကို softmax ဖြင့် probability ပြောင်းသည်။ ဥပမာ $[2, 1, 0.1]$ အတွက် $[0.6590, 0.2424, 0.0986]$ ရပြီး ပေါင်းလျှင် 1 ဖြစ်သည်။
- **Attention သည် distribution အောက်ရှိ expectation ဖြစ်သည်** — Attention weight များသည် ပေါင်းလျှင် 1 ဖြစ်သဖြင့် value vector များကို အလေးချိန်တင်ပေါင်းခြင်းသည် expectation တစ်ခု ဖြစ်သည်။
- **Weight initialization နှင့် dropout** — Weight များကို Normal distribution မှ နမူနာယူ၍ dropout သည် Bernoulli(p) ဖြင့် neuron ဖွင့်/ပိတ်သည်။
- **Mini-batch gradient သည် Monte Carlo ခန့်မှန်းချက် ဖြစ်သည်** — mini-batch ၏ gradient သည် data အားလုံး၏ gradient ကို နမူနာဖြင့် ခန့်မှန်းခြင်း ဖြစ်သည်။
- **Base rate ကို fraud detection တွင် အသုံးချသည်** — ရှားပါးဖြစ်ရပ်များတွင် threshold ကို precision နှင့် recall ဖြင့် ချိန်ရသည်။

## မေးခွန်း ၃ ခု — အဖြေနှင့်
**မေးခွန်း 1။** $p = [0.2, 0.5, 0.3]$ (values 0, 1, 2) ၏ $\operatorname{Var}(X)$ ကို ရှာပါ။
**အဖြေ —** $E[X] = 1.1$၊ $E[X^{2}] = 0 + 0.5 + 1.2 = 1.7$ ဖြစ်သဖြင့် $\operatorname{Var}(X) = 1.7 - 1.21 = 0.49$ ဖြစ်သည်။ Standard deviation သည် $\sqrt{0.49} = 0.7$ ဖြစ်သည်။

**မေးခွန်း 2။** $P(A \mid B)$ နှင့် $P(B \mid A)$ သည် အဘယ်ကြောင့် မတူသနည်း။
**အဖြေ —** နှစ်ခုသည် မတူညီသော မေးခွန်းကို ဖြေသည်။ $P(A \mid B) = P(A \cap B)/P(B)$ သည် B ဖြစ်ပြီးသားအခါ A ဖြစ်ခြေကို တိုင်းပြီး $P(B \mid A)$ သည် ဆန့်ကျင်ဘက် ဖြစ်သည်။ ရောဂါရှိလျှင် positive ပြခြေ $0.95$ ရှိသော်လည်း positive ဖြစ်လျှင် ရောဂါရှိခြေသည် $0.161$ သာ ဖြစ်သည်။

**မေးခွန်း 3။** Monte Carlo error ကို တစ်ဝက်လျော့လိုလျှင် နမူနာ မည်မျှ လိုသနည်း။
**အဖြေ —** error သည် $O(1/\sqrt{n})$ ဖြစ်သဖြင့် error ကို တစ်ဝက်လျော့ရန် နမူနာ ၄ ဆ လိုသည်။ ဥပမာ နမူနာ $4000$ မှ $16000$ သို့ တိုးရသည်။
