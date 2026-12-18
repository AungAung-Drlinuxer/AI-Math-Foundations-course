# Module 04 — TLDR (အနှစ်ချုပ်)

> ၃၀ စက္ကန့်အတွင်း ဖတ်ရန် — အသေးစိတ်ကို `explanation.md` တွင် ဆက်ဖတ်ပါ။

## ၅ ချက် အနှစ်ချုပ်
- ဖြစ်နိုင်ခြေ ငယ်လေလျှင် ရလဒ်တစ်ခု၏ သတင်း (surprisal) ကြီးလေလျှင် ဖြစ်သည်။
- Entropy သည် ဖြန့်ဖြူးမှုတစ်ခုလုံး၏ ပျမ်းမျှ မသေချာမှု (bit) ကို တိုင်းသည်။
- Cross-entropy သည် model ၏ ခန့်မှန်းချက် $q$ ဖြင့် အမှန် $p$ ကို code လုပ်ရန် လိုအပ်သည့် bit အရေအတွက် ဖြစ်သည်။
- $\operatorname{CE}(p, q) = H(p) + \operatorname{KL}(p \| q)$ — cross-entropy မှ entropy ကို နုတ်လျှင် KL divergence ရပြီး အမြဲ $\ge 0$ ဖြစ်သည်။
- Softmax နှင့် cross-entropy ကို တွဲသုံးခြင်းသည် classification ၏ စံ loss ဖြစ်ပြီး gradient သည် ရိုးရှင်းသည့် $q - \operatorname{onehot}(y)$ ဖြစ်သည်။

## အဓိက formula များ
| formula | ဘာကို ဆိုလိုသည် | ဘယ်အခါ သုံးမည် |
|---|---|---|
| $I(x) = -\log_{2} p(x)$ | ရလဒ်တစ်ခု၏ surprisal (bit) | သတင်းပမာဏကို တိုင်းသည့်အခါ |
| $H(p) = -\sum p \log_{2} p$ | ဖြန့်ဖြူးမှု၏ entropy | မသေချာမှုကို တိုင်းသည့်အခါ |
| $\operatorname{CE}(p, q) = -\sum p \log_{2} q$ | cross-entropy loss | classifier နှင့် language model ၏ loss |
| $\operatorname{KL}(p \| q) = \sum p \log_{2}(p/q)$ | ဖြန့်ဖြူးမှုနှစ်ခု၏ ဝေးမှု | distillation၊ VAE၊ t-SNE |
| $\operatorname{softmax}(z)_i = e^{z_i} / \sum_j e^{z_j}$ | logit မှ probability | classification head |
| $\operatorname{perplexity} = \exp(\operatorname{CE})$ | ထိရောက်သော ရွေးချယ်စရာ အရေအတွက် | language model အကဲဖြတ်သည့်အခါ |

## သော့ချက် ၃ ချက် (နားလည်ရန် အရေးကြီးသည်)
1. **Entropy သည် ပျမ်းမျှ surprisal ဖြစ်သည်** — Fair coin တွင် $H = 1$ bit၊ uniform 4 တွင် $H = 2$ bit၊ uniform 8 တွင် $3$ bit ဖြစ်သည်။ Loaded coin $[0.9, 0.1]$ တွင်မူ $H = -(0.9 \log_{2} 0.9 + 0.1 \log_{2} 0.1) \approx 0.469$ bit သာ ဖြစ်သည် — ရလဒ်ကို ကြိုခန့်မှန်းနိုင်သဖြင့် မသေချာမှု နည်းသည်။ ဖြန့်ဖြူးမှု ပိုစုစည်းလာလေလျှင် entropy လျော့လာလေလျှင် ဖြစ်သည်။
2. **Cross-entropy ကို loss အဖြစ် သုံးခြင်းသည် maximum likelihood ဖြစ်သည်** — One-hot label အတွက် $\operatorname{CE} = -\log q_y$ ဖြစ်ပြီး မှန်သော class ၏ probability ငယ်လေလျှင် loss ကြီးလေလျှင် ဖြစ်သည်။ ဥပမာ $-\ln(0.7) \approx 0.3567$ nats ဖြစ်ပြီး $-\ln(0.01) \approx 4.6052$ nats ဖြစ်သည်။ ဒေတာကို အဖြစ်ဆုံးဖြစ်စေသည့် parameter ကို ရှာခြင်းနှင့် cross-entropy အနည်းဆုံးဖြစ်စေသည့် parameter ကို ရှာခြင်း တူညီသည်။
3. **Softmax သည် numerical stability ကို ဂရုစိုက်ရသည်** — $z_i$ ကြီးလျှင် $\exp(z_i)$ overflow ဖြစ်နိုင်သဖြင့် ဖော်မြူလာ မပြောင်းဘဲ အကြီးဆုံး $m = \max(z)$ ကို နုတ်သည်။ Gradient သည် $q - \operatorname{onehot}(y)$ ဖြစ်သဖြင့် မှန်သော class ၏ probability တိုးစေရန် လမ်းညွှန်ပြီး မှားသော class များ၏ probability လျော့စေရန် လမ်းညွှန်သည်။

## သင်္ကေတများ ဖတ်ပုံ
| သင်္ကေတ | ဖတ်ပုံ (English) | မြန်မာ အသံထွက် |
|---|---|---|
| $H(p)$ | \"entropy of p\" | အင်ထရိုပီ |
| $I(x)$ | \"self-information of x\" / \"surprisal of x\" | ဆဲလ်ဖ်အင်ဖော်မေးရှင်း |
| $\log_{2}$ | \"log base two\" | လော့ဂ် |
| $\operatorname{CE}(p, q)$ | \"cross-entropy of p and q\" | ခရော့စ်အင်ထရိုပီ |
| $\operatorname{KL}(p \| q)$ | \"K L divergence of p from q\" | ကေအယ်လ် ဒိုင်ဗါဂျန့်စ် |
| $\operatorname{softmax}(z)$ | \"softmax of z\" | ဆော့ဖ်မက်စ် |
| $\partial L / \partial z$ | \"partial L partial z\" | ပါရှယ် |
| $\exp(z)$ | \"exp of z\" / \"e to the z\" | အက်စ်ပိုနန့် |

သင်္ကေတ အားလုံး၏ ဖတ်ပုံ အပြည့်အစုံကို `../../SYMBOLS.md` တွင် ကြည့်ပါ။

## လက်တွေ့ အသုံးဝင်သည့်နေရာ (AI engineering)
- **Classification loss** — Logits သည် linear layer $z = Wh + b$ ၏ ထွက်ကုန်ဖြစ်ပြီး softmax နှင့် cross-entropy ကို စံအတိုင်း တွဲသုံးသည်။
- **Language model ၏ perplexity** — Next-token prediction သည် vocabulary တစ်ခုလုံးအပေါ် classification ဖြစ်ပြီး $\operatorname{perplexity} = \exp(\operatorname{CE})$ ဖြင့် အကဲဖြတ်သည်။ Perplexity 20 ဆိုသည်မှာ ရွေးချယ်စရာ 20 ခုခန့် မသေချာနေခြင်း ဖြစ်သည်။
- **Transformer attention** — Attention တွင်လည်း ဤ softmax ကိုပင် သုံးပြီး အကြီးဆုံး score နုတ်သည့် နည်းကို သုံးသည်။
- **Knowledge distillation နှင့် VAE** — Student ကို teacher ၏ soft label နှင့် နီးစေရန် KL ကို သုံးပြီး VAE တွင် latent ကို prior နှင့် နီးစေရန် KL regularizer ထည့်သည်။
- **Label smoothing** — One-hot label က ယုံကြည်လွန်းခြင်း (overconfidence) ကို လျော့စေသည်။

## မေးခွန်း ၃ ခု — အဖြေနှင့်
**မေးခွန်း 1။** Loaded coin $[0.9, 0.1]$ ၏ entropy သည် fair coin ထက် အဘယ်ကြောင့် နည်းသနည်း။
**အဖြေ —** $H([0.9, 0.1]) \approx 0.469$ bit ဖြစ်ပြီး fair coin ၏ $1$ bit ထက် နည်းသည်။ ခေါင်းကျမည်ကို $0.9$ ဖြစ်နိုင်ခြေဖြင့် ကြိုတင်ခန့်မှန်း၍ ရသဖြင့် မသေချာမှု (ပျမ်းမျှ surprisal) နည်းသည်။

**မေးခွန်း 2။** $\operatorname{CE}$ (nats) $= 1.417030$ ဖြစ်လျှင် perplexity မည်မျှနည်း။
**အဖြေ —** $\operatorname{perplexity} = \exp(1.417030) \approx 4.1249$ ဖြစ်သည်။ ၎င်းသည် မှန်သော class ၏ probability $0.242433$ ၏ ပြောင်းပြန် $1/0.242433$ နှင့် တူညီသည်။

**မေးခွန်း 3။** $\operatorname{KL}(p \| q)$ သည် အဘယ်ကြောင့် အမြဲ $\ge 0$ ဖြစ်သနည်း။
**အဖြေ —** Cross-entropy သည် entropy ထက် မနည်းနိုင်သဖြင့် (Gibbs' inequality) $\operatorname{KL} = \operatorname{CE} - H \ge 0$ ဖြစ်သည်။ $q$ ဖြင့် $p$ ကို code လုပ်ရာတွင် $p$ ဖြင့် code လုပ်ရာထက် bit ပိုကုန်ခြင်းသည် အနုတ် မဖြစ်နိုင်ပါ။
