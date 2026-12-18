# Module 04 — Information & Loss: သတင်းအချက်အလက်နှင့် Loss (ဆုံးရှုံးမှု)

![entropy curve](../../images/ch04_entropy_curve.svg)

*Figure — binary entropy curve။ $p = 0.5$ တွင် အမြင့်ဆုံး 1 bit၊ $p = 0$ သို့မဟုတ် `1` တွင် 0 bit။*

## ဇာတ်လမ်းအစ

ကစားပွဲတစ်ခု စမ်းကြည့်ပါ။ သူငယ်ချင်းတစ်ဦးက ၁ မှ ၁၀၀ အထိ ကိန်းတစ်ခုကို စိတ်ထဲ ထားလိုက်သည်။ သင်သည် "ဟုတ် /
မဟုတ်" ဟုသာ ဖြေနိုင်သော မေးခွန်းများဖြင့် ထို ကိန်းကို ရှာရမည်။ မေးခွန်း မည်မျှ လိုအပ်မည်ကို ခန့်မှန်းကြည့်ပါ။

နည်းလမ်းမှာ "ကိန်းခွဲခြမ်းစစ်ခြင်း" ဖြစ်သည် — "၅၀ ထက်ကြီးသလား"၊ ထို့နောက် ကျန်သည့်အပိုင်းကို ထပ်ခွဲ၊ ထပ်ခွဲ။
မေးခွန်းတစ်ခုလျှင် ဖြစ်နိုင်သည့်အရာ နှစ်ခုစီ ခွဲသွားသဖြင့် မေးခွန်း ၇ ခုဖြင့် $2^{7} = 128$ ခုအထိ ခွဲနိုင်သည်။
ထို့ကြောင့် ၁ မှ ၁၀၀ အထိ ကိန်းကို မေးခွန်း ၇ ခုဖြင့် အမြဲ ရှာနိုင်သည်။ သတင်းအချက်အလက် သီအိုရီအရမူ
ပျမ်းမျှအားဖြင့် $\log_{2} 100 \approx  6.64$ bit သာ လိုသည်။ ဟုတ်/မဟုတ် အဖြေတစ်ခုစီသည် **bit** တစ်ခုဖြစ်သည်။

ထို ကစားပွဲမှ ဆက်လက်စဉ်းစားစရာများ ပေါ်လာသည် — ကိန်းများ၏ ဖြစ်နိုင်ခြေ တူညီခြင်း မရှိလျှင် ပျမ်းမျှ မေးခွန်း
အရေအတွက် မည်သို့ ပြောင်းသွားမည်နည်း။ ထို ပျမ်းမျှ အရေအတွက်ကို **entropy** ဟု ခေါ်သည်။ Model တစ်ခုက
ဖြန့်ဖြူးမှု $q$ ကို ခန့်မှန်းပြီး အမှန်တကယ် ဖြန့်ဖြူးမှုက $p$ ဖြစ်လျှင် ဘယ်လောက် bit ပိုကုန်သွားသနည်း။
ထို ပိုကုန်မှုကို **KL divergence** ဟု ခေါ်ပြီး ပိုကုန်သည့် bit များဖြင့် တွက်ထားသည့် စုစုပေါင်းကို
**cross-entropy** ဟု ခေါ်သည်။ ထို cross-entropy သည်ပင် ယနေ့ classification model အားလုံး၏
loss function ဖြစ်သည်။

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

**Clausius နှင့် Boltzmann (1865–1877)** — "entropy" ဟူသော စကားလုံးကို ရူပဗေဒတွင် စတင်သုံးခဲ့သည်။
Rudolf Clausius က 1865 တွင် အပူစက်ဝိုင်း၏ ဦးတည်ချက်ကို တိုင်းတာရန် entropy ကို မိတ်ဆက်ခဲ့သည်။
Ludwig Boltzmann က 1877 တွင် entropy နှင့် microstate အရေအတွက် ဆက်စပ်မှုကို ဖော်ပြခဲ့သည် —
$S = k \log W$ ဟူသော ပုံစံကို သူ၏ အလုပ်မှ ရသည် (Planck က 1900 တွင် ထို ပုံစံကို ရေးခဲ့သည်)။

**Harry Nyquist (1924) နှင့် Ralph Hartley (1928)** — သတင်း ပို့ဆောင်မှုတွင် "အချက်အလက် ပမာဏ" ကို
ဖြစ်နိုင်သော သင်္ကေတ (symbol) အရေအတွက်၏ logarithm ဖြင့် တိုင်းတာနိုင်သည်ဟု ဖော်ပြခဲ့သည် — $H = \log N$။
ဤသည်မှာ entropy ၏ အစောဆုံး ပုံစံ ဖြစ်သည်။

**Claude Shannon (1948)** — "A Mathematical Theory of Communication" စာတမ်းဖြင့် information theory ကို
တစ်ခုတည်းသော ဘာသာရပ်အဖြစ် တည်ထောင်ခဲ့သည်။ သူက "bit" ဟူသော ဝေါဟာရကို သုံးခဲ့ပြီး entropy ကို
$H = -\sum  p \log_{2} p$ ဟု သတ်မှတ်ခဲ့သည်။ "entropy" ဟူသော အမည်ကို John von Neumann က အကြံပြုခဲ့သည်ဟု
အများက ပြောကြသည် — အကြောင်းမှာ အမည်ကို မည်သူမျှ နားမလည်သဖြင့် ငြင်းခုံမှု မဖြစ်နိုင်ဟု ဆိုသည်။

**Solomon Kullback နှင့် Richard Leibler (1951)** — "On Information and Sufficiency" စာတမ်းတွင်
ဖြန့်ဖြူးမှု နှစ်ခုကြား ကွာခြားမှုကို တိုင်းတာသည့် divergence ကို မိတ်ဆက်ခဲ့သည်။ ယနေ့ ၎င်းကို
**KL divergence** ဟု ခေါ်သည်။

**၂၀၁၀ နောက်ပိုင်း** — Cross-entropy သည် classification နှင့် language model များ၏ အဓိက loss function ဖြစ်လာသည်။
Language model ၏ ကောင်းမှုကို **perplexity** = $2^H$ (သို့မဟုတ် $\exp(\operatorname{CE})$) ဖြင့် တိုင်းတာသည်။
KL divergence ကို knowledge distillation၊ variational autoencoder (VAE) နှင့် t-SNE စသည့် နေရာများတွင်
regularizer အဖြစ် သုံးသည်။

![Claude Shannon](../../images/shannon.jpg)

*ပုံ — Claude Shannon (1958, MIT Photo Service), public domain, Wikimedia Commons*

## အခြေခံသဘောတရား

### Intuitive Explanation — အံ့အားသင့်မှုကို တိုင်းခြင်း

**Information** ကို နေ့စဉ်ဘဝ သတင်းများဖြင့် စဉ်းစားကြည့်ပါ။ "မနက်ဖြန် နေထွက်မည်" ဟူသော သတင်းသည်
သင်ကို လုံးဝ အံ့အားသင့်စေခြင်း မရှိပါ — သေချာပြီးသား ဖြစ်သဖြင့် သတင်းအချက်အလက် အသစ် မပါပါ။
"ဒင်္ဂါးပြား ခေါင်းကျသည်" ဟူသော သတင်းကမူ ဖြစ်နိုင်ခြေ တစ်ဝက်စီ ရှိသည့်အရာကို ဖြေရှင်းပေးသဖြင့်
အချက်အလက် အနည်းငယ် ပါသည်။ "ထီပေါက်သည်" ဟူသော သတင်းကမူ အလွန်ဖြစ်ခဲသည့်အရာ ဖြစ်သဖြင့်
အံ့အားသင့်မှု အလွန်ကြီးမားသည်။ ဤသို့ **ဖြစ်ခဲလေ အချက်အလက် များလေ** ဟူသော အကြံသည်
information theory ၏ အနှစ်သာရ ဖြစ်သည်။ ထို အံ့အားသင့်မှုကို ဟုတ်/မဟုတ် မေးခွန်း အရေအတွက် (bit) ဖြင့်
တိုင်းတာသည် — ဇာတ်လမ်းအစ၏ ကိန်းရှာ ကစားပွဲနှင့် တိုက်ရိုက် ဆက်စပ်သည်။

**Entropy** ကို "ရလဒ် မမြင်ရမီ ပျမ်းမျှ ဘယ်လောက် အံ့အားသင့်ရမည်နည်း" ဟု မှတ်ထားပါ။ ဒင်္ဂါးပြား
မျှတလျှင် ခေါင်း/ပန်း နှစ်ခုလုံး ဖြစ်နိုင်ခြေ တူသဖြင့် မသေချာမှု အများဆုံး ဖြစ်သည်။ ဒင်္ဂါးပြားက
ခေါင်းဘက် အလွန်အမင်း ယိမ်းနေလျှင် ရလဒ်ကို ကြိုတင်ခန့်မှန်း၍ ရသဖြင့် မသေချာမှု နည်းသည်။ ရလဒ်
သေချာပြီးသား ဖြစ်လျှင် မသေချာမှု သုည ဖြစ်သည်။ Entropy သည် ထို မသေချာမှု၏ ပျမ်းမျှ တိုင်းတာချက် ဖြစ်သည်။

**Cross-entropy** ကို "မှားနေသော ခန့်မှန်းချက်ဖြင့် ကစားရသည့် ကစားပွဲ" ဟု မြင်ပါ။ ကိန်းရှာ ကစားပွဲတွင်
ကိန်းအားလုံး ဖြစ်နိုင်ခြေ တူသည်ဟု ယူဆ၍ မေးခွန်း စီထားလျှင် အကောင်းဆုံး ဖြစ်သည်။ သို့သော်
ကိန်းအချို့က ပိုဖြစ်နိုင်ကြောင်း သိလျက် မျှတသည်ဟု ယူဆထားသော မေးခွန်းအစီအစဉ်ကို သုံးလျှင်
ပျမ်းမျှ မေးခွန်း ပိုမေးရသည်။ ထို ပိုကုန်သော မေးခွန်းအရေအတွက်သည် cross-entropy နှင့် entropy ၏
ခြားနားချက် ဖြစ်သည်။ Model ၏ ခန့်မှန်းချက်သည် အမှန်နှင့် ဝေးလေ ပိုကုန်လေ ဖြစ်သည်။

**Loss** အဖြစ် သုံးသည့်အခါ အဓိပ္ပာယ်မှာ ရိုးရှင်းသည် — model က မှန်ကန်သော အဖြေကို ပေးထားသည့်
probability ပေါ်တွင် ပြစ်ဒဏ် သတ်မှတ်ခြင်း ဖြစ်သည်။ 0.99 ပေးလျှင် ပြစ်ဒဏ် အလွန်နည်းသည်။ 0.01 ပေးလျှင် ပြစ်ဒဏ် အလွန်ကြီးသည်။
ထို ပြစ်ဒဏ်သည် probability ၏ negative logarithm ဖြစ်ပြီး ယနေ့ neural network များကို သင်ကြားပေးသည့်
အဓိက ဆရာ ဖြစ်သည်။

### Visual Explanation — ပုံများဖြင့် ကြည့်ခြင်း

အထက်ပါ plate ပုံ၏ လက်ဝဲဘက်တွင် **binary entropy curve** ကို မြင်ရသည်။ ဒင်္ဂါးပြား၏ ခေါင်းကျနိုင်ခြေ $p$ ကို
x ဝင်ရိုးတွင် ထားပြီး entropy $H(p)$ ကို y ဝင်ရိုးတွင် bit ဖြင့် ပြထားသည်။ $p = 0.5$ တွင် မျဉ်းကွေးသည်
အမြင့်ဆုံး `1` bit သို့ ရောက်သည် — မသေချာမှု အများဆုံး အမှတ် ဖြစ်သည်။ $p = 0.1$ တွင်မူ `0.47` bit ခန့်သာ
ရှိသည်ဟု ပုံတွင် မှတ်သားထားသည် — ခေါင်းကျရန် ဖြစ်နိုင်ခြေ နည်းသဖြင့် ရလဒ်ကို ကြိုခန့်မှန်း၍ ရသည်။
$p = 0$ နှင့် $p = 1$ နှစ်ဖက်စလုံးတွင် မျဉ်းကွေးသည် သုညသို့ ဆင်းသွားသည် — ရလဒ် သေချာလျှင်
အံ့အားသင့်စရာ မရှိတော့ပါ။

ပုံ၏ ညာဘက်တွင် ကိန်းသုံးခု၏ ဆက်နွယ်မှုကို ဘောင်များဖြင့် ပြထားသည် —

1. $H(p) = -\sum  p \log p$ — ဖြန့်ဖြူးမှုတစ်ခုလုံး၏ မသေချာမှု။
2. $H(p, q) = -\sum  p \log q$ — cross-entropy။ Classifier သို့မဟုတ် language model ၏ loss ဖြစ်သည်။
3. $D(p \| q) = \sum p \log(p/q)$ — KL divergence။ Cross-entropy ထဲမှ entropy ကို နုတ်ထားခြင်း ဖြစ်ပြီး
   အမြဲ သုည သို့မဟုတ် အပေါင်းကိန်း ဖြစ်သည်။

**Figure 1 — Bit မှ cross-entropy သို့**

```mermaid
flowchart LR
  A["yes/no question<br/>1 bit"] --> B["surprisal I(x) = −log₂ p(x)"]
  B --> C["entropy H(p) = E[I(x)]"]
  C --> D["cross-entropy CE(p,q)"]
  C --> E["KL(p‖q) = CE − H"]
  D --> F["loss function"]
  E --> F
  F --> G["perplexity = 2^H"]
```

**ပုံရှင်းလင်းချက် (Figure 1):** ဟုတ်/မဟုတ် အဖြေတစ်ခုသည် bit တစ်ခုဖြစ်သည်။ ဖြစ်နိုင်ခြေ $p$ ရှိသော ရလဒ်တစ်ခု
ပေါ်လာလျှင် ရသည့် "အံ့အားသင့်မှု" သည် $-\log_{2} p$ bit ဖြစ်သည်။ ဖြစ်နိုင်ခြေ ငယ်သော ရလဒ်က ပိုအံ့အားသင့်စေသဖြင့်
bit ပိုများသည်။ ထို surprisal များ၏ ပျမ်းမျှကို entropy ဟု ခေါ်သည်။ Model ၏ ခန့်မှန်းချက် $q$ ဖြင့်
အမှန်တကယ် ဖြန့်ဖြူးမှု $p$ ကို code လုပ်ရာတွင် လိုအပ်သည့် bit များသည် cross-entropy ဖြစ်ပြီး
၎င်းမှ entropy ကို နုတ်လျှင် KL divergence ရသည်။ ထို နှစ်ခုလုံးကို loss အဖြစ် သုံးနိုင်ပြီး
perplexity သည် model က မည်မျှ ခန့်မှန်းရ ခက်နေသည်ကို ပြနိုင်သော ကိန်းတစ်ခု ဖြစ်သည်။

**Figure 2 — Logits မှ loss သို့**

```mermaid
flowchart LR
  Z["logits z"] --> M["m = max(z)"]
  M --> E["exp(z − m)"]
  E --> S["s = Σ exp"]
  S --> P["probs q = exp / s"]
  L["true label y"] --> N["NLL = −log q_y"]
  P --> N
  N --> G["∂L/∂z = q − onehot(y)"]
```

**ပုံရှင်းလင်းချက် (Figure 2):** Logits များကို အကြီးဆုံး $m$ နုတ်ပြီး exponential ယူသည်။ ထို တန်ဖိုးများကို ပေါင်းလျှင် $s$
ရပြီး တစ်ခုချင်းစီကို $s$ ဖြင့် စားလျှင် probability များ ရသည်။ မှန်သော class ၏ probability ကို $-\log$ ယူလျှင်
loss ရသည်။ ထို loss ကို logit များအပေါ် differentiate လျှင် $q - \operatorname{onehot}(y)$ ဟူသော ရိုးရှင်းသည့်
gradient ရသည် — ထို့ကြောင့် softmax + cross-entropy သည် ယနေ့ classification model များ၏ စံဖြစ်လာသည်။

### Mathematical Foundation — သင်္ချာအခြေခံ

#### Surprisal — မထင်မှတ်မှုကို bit ဖြင့် တိုင်းခြင်း

Event တစ်ခု၏ ဖြစ်နိုင်ခြေ $p(x)$ ဖြစ်လျှင် ၎င်း၏ **surprisal** (self-information) ကို —

$$I(x) = -\log_{2} p(x)$$

ဟု သတ်မှတ်သည်။ ဂုဏ်သတ္တိများ —

- သေချာဖြစ်သည့်အရာ ($p = 1$) → $I = 0$ bit — ဘာမှ အံ့အားသင့်စရာ မရှိ။
- ဖြစ်နိုင်ခြေ တူညီသော နှစ်ခုမှ တစ်ခု ($p = 0.5$) → $I = 1$ bit — ဟုတ်/မဟုတ် မေးခွန်း တစ်ခုနှင့် တူသည်။
- ရှားပါးသော ရလဒ် ($p = 1/8$) → $I = 3$ bit။
- ဖြစ်နိုင်ခြေ ငယ်လေ၊ surprisal ကြီးလေ။
- ဖြစ်ရပ် နှစ်ခု independent ဖြစ်လျှင် $I(x, y) = I(x) + I(y)$ — bit များ ပေါင်းထည့်သည်။

#### Entropy — ပျမ်းမျှ surprisal

$$H(p) = \sum  p(x) I(x) = -\sum  p(x) \log_{2} p(x)$$

Entropy သည် ထို ဖြန့်ဖြူးမှုမှ ထွက်လာသော ရလဒ်တစ်ခုစီ၏ ပျမ်းမျှ surprisal ဖြစ်သည်။ ၎င်းသည်
ဖြန့်ဖြူးမှုကို "ဖြစ်နိုင်ခြေ တူညီသော" အခြေအနေမှ မည်မျှ ဝေးနေသည်ကို တိုင်းတာသည့် ကိန်းလည်း ဖြစ်သည်။

- Fair coin `[0.5, 0.5]` → $H = 1$ bit
- Uniform 4 `[0.25, 0.25, 0.25, 0.25]` → $H = 2$ bits
- Uniform 8 → $H = 3$ bits
- Loaded coin `[0.9, 0.1]` → $H \approx  0.469$ bit
- သေချာသော ရလဒ် `[1.0]` → $H = 0$

Uniform distribution သည် ဖြန့်ဖြူးမှု n ခုရှိလျှင် entropy အမြင့်ဆုံး $\log_{2} n$ ရှိသည်။ ဖြန့်ဖြူးမှု
သည် ပိုစုစည်းလာလျှင် entropy လျော့သည်။ Binary entropy curve ကို အပေါ်ရှိ plate ပုံတွင် မြင်နိုင်သည် —
$p = 0.5$ တွင် အမြင့်ဆုံးဖြစ်ပြီး $p = 0$ နှင့် `1` တွင် သုညဖြစ်သည်။

#### Cross-entropy နှင့် KL divergence

အမှန်တကယ် ဖြန့်ဖြူးမှု $p$ ကို model ၏ ခန့်မှန်းချက် $q$ ဖြင့် code လုပ်သည့်အခါ လိုအပ်သည့် ပျမ်းမျှ bit အရေအတွက်ကို
**cross-entropy** ဟု ခေါ်သည်။

$$\operatorname{CE}(p, q) = -\sum  p(x) \log_{2} q(x)$$

အရေးကြီးသော ဆက်နွယ်မှုမှာ —

$$\operatorname{CE}(p, q) = H(p) + \operatorname{KL}(p \|  q)$$

ဤတွင် **KL divergence** သည် —

$$\operatorname{KL}(p \| q) = \sum p(x) \log_2 (p(x) / q(x))$$

KL divergence သည် "$q$ ဖြင့် $p$ ကို code လုပ်ရာတွင် $p$ ဖြင့် code လုပ်ရာထက် ပိုကုန်သည့် bit" ဖြစ်သည်။
ဂုဏ်သတ္တိများ —

- $\operatorname{KL}(p \| q) \ge 0$ — အမြဲ သုည သို့မဟုတ် အပေါင်းကိန်း (Gibbs' inequality)။
- $\operatorname{KL}(p \| p) = 0$ — ဖြန့်ဖြူးမှု တူညီလျှင် ပိုကုန်မှု မရှိ။
- **Symmetry မရှိပါ** — $\operatorname{KL}(p \| q) \ne \operatorname{KL}(q \| p)$ ဖြစ်တတ်သည်။ ထို့ကြောင့် ၎င်းသည် "အကွာအဝေး" မဟုတ်ဘဲ
  "ဝေးနေမှု" (divergence) ဟု ခေါ်သည်။
- $\operatorname{CE}(p, q) \ge  H(p)$ — မည်သည့် $q$ ဖြင့်မျှ အမှန်ဖြန့်ဖြူးမှု $p$ ၏ entropy ထက် နည်းသော bit များဖြင့်
  code မလုပ်နိုင်ပါ။

One-hot label $p = [1, 0, 0]$ အတွက် $\operatorname{CE} = -\log_2 q_{\text{true}}$ သာ ကျန်သည်။ ဥပမာ $q = [0.7, 0.2, 0.1]$ ဖြစ်လျှင်
$\operatorname{CE} = -\log_{2} 0.7 \approx  0.5146$ bit ဖြစ်သည်။ Model က မှန်သော class ကို probability 1 ပေးလျှင် $\operatorname{CE} = 0$ ဖြစ်သည်။

#### Softmax နှင့် logits

Model ၏ နောက်ဆုံး layer သည် class တစ်ခုချင်းစီအတွက် ကိန်းမှန် **logit** များ $z = [z_{1}, \dots , z_{k}]$ ကို ထုတ်သည်။
ထို logits ကို probability အဖြစ် ပြောင်းရန် softmax ကို သုံးသည်။

$$\operatorname{softmax}(z)_i = \exp(z_i) / \sum _j \exp(z_j)$$

တန်ဖိုးများ အားလုံး အပေါင်းဖြစ်ပြီး ပေါင်းလျှင် 1 ဖြစ်သည့် probability ဖြန့်ဖြူးမှု ရသည်။ logit ကြီးလေ
probability ကြီးလေဖြစ်သည်။

**Numerical stability** — $z_i$ ကြီးလျှင် $\exp(z_i)$ သည် overflow ဖြစ်နိုင်သည် (ဥပမာ $\exp(1000)$ သည်
ကိန်းကြီးလွန်း၍ `inf` ဖြစ်သည်)။ ဖော်မြူလာကို ပြောင်းမထားဘဲ $z$ တိုင်းမှ အကြီးဆုံး $m = \max(z)$ ကို နုတ်လိုက်လျှင်
$\operatorname{softmax}(z) = \operatorname{softmax}(z - m)$ ဖြစ်သည် — အဖြေ မပြောင်းဘဲ တွက်ချက်မှု တည်ငြိမ်သွားသည်။ $\operatorname{softmax}([1000, 1001])$
ကို `[0, 1]` ပြောင်း၍ တွက်လျှင် `[0.268941, 0.731059]` ကို မှန်ကန်စွာ ရသည်။

**Negative log-likelihood (NLL)** — မှန်သော class ၏ index ကို $y$ ဟုခေါ်လျှင် NLL = $-\log q_y$ ဖြစ်သည်။
ဤသည် one-hot label အတွက် cross-entropy နှင့် တူသည်။

#### Cross-entropy ကို loss အဖြစ် အသုံးချခြင်း

Model ၏ parameter $\theta$ ဖြင့် ခန့်မှန်းထားသော ဖြန့်ဖြူးမှု $q_\theta$ ဖြစ်လျှင် နမူနာများအပေါ် ပျမ်းမျှ cross-entropy သည် —

$$L(\theta) = -(1/n) \sum _{i=1}^{n} \log q_\theta(y_i \mid  x_i)$$

ဤသည် **maximum likelihood estimation (MLE)** ၏ negative log-likelihood နှင့် တူသည်။ ဆိုလိုသည်မှာ "ဒေတာကို
အဖြစ်ဆုံးဖြစ်စေသည့် parameter" ကို ရှာခြင်းနှင့် "cross-entropy ကို အနည်းဆုံးဖြစ်စေသည့် parameter" ကို
ရှာခြင်းသည် တူညီသည်။ ထို့ကြောင့် framework များတွင် `CrossEntropyLoss` ဟု ရေးလျှင် ၎င်းသည် softmax ကို
အတွင်းမှာပင် တွက်ပြီး NLL ကို ယူသည်။

**Perplexity** — Language model တစ်ခု၏ ကောင်းမှုကို တိုင်းသည့် ကိန်း ဖြစ်သည်။

$\operatorname{perplexity} = 2^{\operatorname{CE}}$ (bit အခြေခံ) သို့မဟုတ် $\exp(\operatorname{CE})$ (natural log အခြေခံ)

"perplexity 20" ဆိုသည်မှာ model သည် နေရာတိုင်းတွင် ဖြစ်နိုင်သည့် ရွေးချယ်စရာ ၂၀ ခုခန့်ရှိသလို
မသေချာနေသည်ဟု ဆိုလိုသည်။ နည်းလေ ကောင်းလေ ဖြစ်သည်။

### Step-by-Step Examples — ကိန်းများဖြင့် လက်တွေ့တွက်ခြင်း

**ဥပမာ ၁ — Loaded coin ၏ entropy ကို တွက်ခြင်း**

$p = [0.9, 0.1]$ ဖြစ်သော ဒင်္ဂါးပြား၏ entropy ကို အဆင့်ဆင့် တွက်ပါ။

1. Surprisal များ — $-\log_{2} 0.9 \approx  0.152003$ bit၊ $-\log_{2} 0.1 \approx  3.321928$ bit။
2. ဖြစ်နိုင်ခြေဖြင့် အလေးချိန်ပေး၍ ပေါင်းသည် — $0.9 \times  0.152003 \approx  0.136803$၊ $0.1 \times  3.321928 \approx  0.332193$။
3. $H = 0.136803 + 0.332193 \approx  0.468996$ bit။

Fair coin ၏ $H = 1$ bit နှင့် နှိုင်းယှဉ်လျှင် ထက်ဝက်ခန့်သာ ရှိသည်။ ခေါင်းကျမည်ကို ကြိုတင်ခန့်မှန်း၍
ရသဖြင့် မသေချာမှု နည်းသွားခြင်း ဖြစ်သည်။ ဤတန်ဖိုးသည် lab ၏ exercise 1 ရလဒ် `0.468996` နှင့် တူသည်။

**ဥပမာ ၂ — Cross-entropy ကို H(p) + KL အဖြစ် ခွဲခြမ်းစိတ်ဖြာခြင်း**

Lab ၏ exercise 2 အတိုင်း $p = [0.5, 0.25, 0.25]$၊ $q = [0.4, 0.4, 0.2]$ ကို ယူပါ။

1. $H(p)$ — $0.5 \times  1 + 0.25 \times  2 + 0.25 \times  2 = 1.5$ bit (surprisal များမှာ $-\log_{2} 0.5 = 1$၊ $-\log_{2} 0.25 = 2$)။
2. $\operatorname{CE}(p, q)$ ၏ term များ — $-\log_{2} 0.4 \approx  1.321928$၊ $-\log_{2} 0.2 \approx  2.321928$ ဖြစ်သဖြင့်
   $0.5 \times  1.321928 \approx  0.660964$၊ $0.25 \times  1.321928 \approx  0.330482$၊ $0.25 \times  2.321928 \approx  0.580482$။
   ပေါင်းလျှင် $\operatorname{CE} \approx  1.571928$ bit။
3. $\operatorname{KL}(p \| q)$ ၏ term များ — $0.5 \times  \log_{2}(0.5/0.4) \approx  0.160964$၊ $0.25 \times  \log_{2}(0.25/0.4) \approx  -0.169518$၊
   $0.25 \times  \log_{2}(0.25/0.2) \approx  0.080482$။ ပေါင်းလျှင် $\operatorname{KL} \approx  0.071928$ bit။
4. စစ်ကြည့်ပါ — $\operatorname{CE} - H = 1.571928 - 1.5 = 0.071928 = \operatorname{KL}$။

KL ၏ term တစ်ခုချင်းစီသည် အနုတ် ဖြစ်နိုင်သော်လည်း စုစုပေါင်းသည် အမြဲ သုည သို့မဟုတ် အပေါင်း ဖြစ်သည်
(Gibbs' inequality)။ $q$ သည် $p$ နှင့် နီးသဖြင့် ပိုကုန်မှု `0.071928` bit သာ ရှိသည်။

**ဥပမာ ၃ — One-hot label ၏ cross-entropy loss (nats ဖြင့်)**

Class ၃ ခုရှိသော ဥပမာတွင် မှန်ကန်သော label သည် $y = [1, 0, 0]$ ဖြစ်ပြီး model က $q = [0.7, 0.2, 0.1]$ ဟု
ခန့်မှန်းသည်။ Framework များကဲ့သို့ natural log ($\ln$) ဖြင့် တွက်ပါ။

1. $i = 1$ — $y_{1} \ln(q_{1}) = 1 \times  \ln(0.7) \approx  -0.356675$
2. $i = 2$ နှင့် $i = 3$ — $y$ သုည ဖြစ်သဖြင့် term နှစ်ခုလုံး `0`
3. ပေါင်းလျှင် $-0.356675$၊ အနုတ်လက္ခဏာ ထည့်လျှင် $L \approx  0.356675$ nats။

Bit ဖြင့် တွက်လျှင် $-\log_{2} 0.7 \approx  0.514573$ bit ဖြစ်သည်။ ယူနစ် ပြောင်းလဲမှုကို စစ်ပါ —
$0.514573 \times  \ln 2 \approx  0.514573 \times  0.693147 \approx  0.356675$ nats ဖြစ်သဖြင့် နည်းနှစ်ခု ကိုက်ညီသည်။

ယုံကြည်မှု အဆင့်ဆင့်အတွက် loss ကို နှိုင်းယှဉ်ပါ —

| မှန်သော class ၏ probability | $L = -\ln q$ (nats) |
|---|---|
| 0.99 | 0.010050 |
| 0.85 | 0.162519 |
| 0.7 | 0.356675 |
| 0.01 | 4.605170 |

Probability ငယ်လေ loss ကြီးလေ ဖြစ်သည်။ နမူနာ နှစ်ခုပါသော batch တစ်ခုတွင် ပထမနမူနာက မှန်သော class ကို
`0.7`၊ ဒုတိယနမူနာက `0.85` ပေးလျှင် loss ပေါင်းလဒ်သည် $0.356675 + 0.162519 \approx  0.519194$ ဖြစ်ပြီး
ပျမ်းမျှ loss သည် $0.519194 / 2 \approx  0.259597$ nats ဖြစ်သည်။ ဤသည် $L(\theta)$ ဖော်မြူလာ၏ $(1/n)$ အစိတ်အပိုင်း ဖြစ်သည်။

**ဥပမာ ၄ — Softmax၊ NLL နှင့် gradient ကို တွက်ခြင်း**

Lab ၏ exercise 4 အတိုင်း $z = [2.0, 1.0, 0.1]$၊ မှန်သော class $y = [0, 1, 0]$ (class 1) ကို ယူပါ။

1. အကြီးဆုံး logit $m = 2.0$ ကို နုတ်သည် — $z - m = [0, -1.0, -1.9]$။
2. Exponential ယူသည် — $\exp(0) = 1.0$၊ $\exp(-1.0) \approx  0.367879$၊ $\exp(-1.9) \approx  0.149569$။
3. ပေါင်းလျှင် $s \approx  1.517448$ ဖြစ်သည်။
4. တစ်ခုချင်းစီကို $s$ ဖြင့် စားသည် — $q \approx  [0.659001, 0.242433, 0.098566]$။ ပေါင်းလဒ် `1` ဖြစ်သည်။
5. မှန်သော class 1 ၏ probability `0.242433` ကို $-\ln$ ယူလျှင် $\operatorname{NLL} \approx  1.417030$ nats။
6. Gradient — $\partial L/\partial z = q - \operatorname{onehot}(y) = [0.659001, 0.242433 - 1, 0.098566] = [0.659001, -0.757567, 0.098566]$။
   Gradient များ၏ ပေါင်းလဒ်သည် `0` ဖြစ်သည်။

မှန်သော class ၏ gradient သည် အနုတ် (probability တိုးစေရန်)၊ မှားသော class များ၏ gradient သည်
အပေါင်း (probability လျော့စေရန်) ဖြစ်သည်ကို တွေ့ရသည်။ ဤသည် softmax + cross-entropy ၏
သင်ယူမှု လမ်းကြောင်း ဖြစ်သည်။

**ဥပမာ ၅ — Perplexity ကို တွက်ခြင်း**

ဥပမာ ၄ ၏ model သည် မှန်သော class ကို probability `0.242433` ပေးထားသည်။

1. $\operatorname{NLL} \approx  1.417030$ nats ဖြစ်သဖြင့် $\operatorname{perplexity} = \exp(1.417030) \approx  4.124851$။
2. စစ်ကြည့်ပါ — $1 / 0.242433 \approx  4.124851$ ဖြစ်သဖြင့် perplexity သည် မှန်သော class ၏ probability
   ပြောင်းပြန်နှင့် တူသည်။ Model သည် ရွေးချယ်စရာ ၄ ခုခန့်ကြားတွင် မသေချာနေသည်ဟု ဖတ်နိုင်သည်။
3. Uniform 8-way choice အတွက် $H = 3$ bits ဖြစ်သဖြင့် $\operatorname{perplexity} = 2^{3} = 8$ — ရွေးချယ်စရာ ၈ ခုလုံး
   တူညီစွာ ဖြစ်နိုင်နေသည်။
4. $H = 1.5$ bits ရှိသော ဖြန့်ဖြူးမှုအတွက် $2^{1.5} \approx 2.828427$ ဖြစ်သည် (lab ၏ exercise 3 ရလဒ်နှင့် တူသည်)။

## နည်းလမ်း နှိုင်းယှဉ်ချက်

| ကိန်း | ဖော်မြူလာ | အဓိပ္ပာယ် | တန်ဖိုးအပိုင်းအခြား |
|---|---|---|---|
| Surprisal | $-\log_{2} p(x)$ | ရလဒ်တစ်ခု၏ အံ့အားသင့်မှု | ≥ 0 bit |
| Entropy | $-\sum  p \log_{2} p$ | ဖြန့်ဖြူးမှု၏ ပျမ်းမျှ surprisal | 0 … log₂ n |
| Cross-entropy | $-\sum  p \log_{2} q$ | $q$ ဖြင့် $p$ ကို code လုပ်ရန် လိုအပ် bit | ≥ H(p) |
| KL | $\sum  p \log_{2}(p/q)$ | ပိုကုန်သည့် bit | ≥ 0၊ symmetry မရှိ |
| Perplexity | $2^{\operatorname{CE}}$ | ထိရောက်သော ရွေးချယ်စရာ အရေအတွက် | ≥ 1 |

## AI နှင့် ဆက်စပ်မှု (AI Connection)

**Logits သည် linear layer ၏ ထွက်ကုန် ဖြစ်သည်** — Neural network ၏ နောက်ဆုံး layer သည် Module 01 တွင်
လေ့လာခဲ့သော $y = Wx + b$ ပင် ဖြစ်သည်။ Hidden representation $h$ ကို weight matrix $W$ နှင့် မြှောက်ပြီး
bias $b$ ပေါင်းလျှင် logit vector $z = Wh + b$ ရသည်။ ဥပမာ ၄ ၏ $z = [2.0, 1.0, 0.1]$ သည် ထိုသို့
ရလာသော ကိန်းများ ဖြစ်သည်။ Class တစ်ခုချင်းစီ၏ logit $z_i$ သည် class embedding $e_i$ (weight matrix ၏
row တစ်ခု) နှင့် $h$ ၏ dot product $e_i \cdot  h + b_i$ ဖြစ်သည် — ဆိုလိုသည်မှာ "ဤ input ၏ representation သည်
ဤ class ၏ embedding နှင့် မည်မျှ လိုက်ဖက်သနည်း" ကို dot product ဖြင့် တိုင်းခြင်း ဖြစ်သည်။ ထို့နောက် softmax က
logits ကို probability အဖြစ် ပြောင်းပြီး cross-entropy က loss ဖြစ်လာသည်။

**Training loop** — သင်ယူမှု တစ်ဆင့်ချင်းစီတွင် အောက်ပါအစဉ်အတိုင်း ဖြစ်ပျက်သည် —

1. **Forward** — input မှ layer များဖြတ်၍ logits $z$ ထုတ်သည်။ Softmax ဖြင့် $q$ ရသည်။
2. **Loss** — မှန်သော label $y$ နှင့် $q$ မှ cross-entropy $L = -\log q_y$ တွက်သည်။
3. **Backward** — $\partial L/\partial z = q - \operatorname{onehot}(y)$ မှ စ၍ chain rule ဖြင့် $W$၊ $b$ နှင့် အောက်ဘက် layer များ၏
   gradient များကို ပြန်တွက်သည်။ ဥပမာ ၄ တွင် မြင်ခဲ့သော $[0.659001, -0.757567, 0.098566]$ သည်
   ထို ပထမဆုံး gradient ဖြစ်သည်။
4. **Optimizer step** — gradient ၏ ဆန့်ကျင်ဘက် ဦးတည်ချက်သို့ parameter များကို အနည်းငယ် ရွှေ့သည်။
   မှန်သော class ၏ probability တိုးလာပြီး loss ငယ်လာသည်။

**Transformer attention** — Attention တွင် $Q K^{T} / \sqrt{d_k}$ ဖြင့် score များ တွက်ပြီး ထို score များအပေါ်
softmax သုံးသည်ကို Module 01 တွင် မြင်ခဲ့သည်။ ထို softmax သည် ဤ module ၏ softmax အတိအကျ ဖြစ်သည် —
$\exp$ မယူမီ အကြီးဆုံး score ကို နုတ်သည့် numerical stability နည်းကိုပင် သုံးသည်။ $\sqrt{d_k}$ ဖြင့် စားခြင်းသည်
score များ အလွန်ကြီးမလာစေရန် ထိန်းခြင်း ဖြစ်သည် — score ကြီးလွန်းလျှင် softmax သည် class တစ်ခုတည်းသို့
ပြင်းထန်စွာ စုစည်းသွားပြီး gradient များ ပျောက်ကွယ်နိုင်သဖြင့် ဖြစ်သည်။ Attention weight များသည်
ပေါင်းလျှင် 1 ဖြစ်သော ဖြန့်ဖြူးမှု ဖြစ်သဖြင့် ၎င်းတို့၏ entropy က attention တစ်ခုသည် အာရုံစိုက်မှု
ပြန့်ကျဲနေသလား၊ တစ်နေရာတည်းသို့ စူးစိုက်နေသလားကို တိုင်းတာနိုင်သည်။

**Language model နှင့် perplexity** — Language model တစ်ခုသည် နောက်စာလုံး (next token) ကို ခန့်မှန်းရာတွင်
vocabulary တစ်ခုလုံးအပေါ် classification လုပ်ခြင်း ဖြစ်သည်။ Logits သည် vocabulary အရွယ်အစားရှိသော
vector ဖြစ်ပြီး softmax ဖြင့် ဖြန့်ဖြူးမှု ရသည်။ စာသားတစ်ပိုဒ်၏ ပျမ်းမျှ cross-entropy $\operatorname{CE}$ (nats) မှ
$\operatorname{perplexity} = \exp(\operatorname{CE})$ ရသည်။ Perplexity 20 ဆိုသည်မှာ model သည် နေရာတိုင်းတွင် ရွေးချယ်စရာ ၂၀ ခုခန့်
ကြား မသေချာနေသည်ဟု အဓိပ္ပာယ်ရသည်။ Uniform 8-way choice ၏ perplexity 8 ဖြစ်ခြင်းသည် ဤအဓိပ္ပာယ်ကို
အတိအကျ ပြသည်။

**KL divergence ၏ အသုံးချမှုများ** — Knowledge distillation တွင် student model ၏ ဖြန့်ဖြူးမှုကို teacher ၏
soft label ဖြန့်ဖြူးမှုနှင့် နီးစေရန် KL (သို့မဟုတ် cross-entropy) ကို သုံးသည်။ VAE တွင် latent ဖြန့်ဖြူးမှုကို
prior နှင့် နီးစေရန် KL regularizer ထည့်သည်။ t-SNE တွင် high-dimensional နှင့် low-dimensional ဖြန့်ဖြူးမှု
နှစ်ခု၏ KL ကို လျော့ချခြင်းဖြင့် မြေပုံချသည်။ ထိုနေရာများအားလုံးတွင် "ဖြန့်ဖြူးမှု နှစ်ခု ဘယ်လောက် ဝေးသနည်း"
ဟူသော ဤ module ၏ မေးခွန်းကိုပင် ဖြေနေခြင်း ဖြစ်သည်။

**Figure 3 — Training loop တွင် cross-entropy ၏ နေရာ**

```mermaid
flowchart LR
  X["input x"] --> F["forward — z = Wh + b"]
  F --> SM["softmax — q"]
  SM --> CE["loss L = −log q_y"]
  Y["label y"] --> CE
  CE --> B["backward — ∂L/∂z = q − onehot(y)"]
  B --> O["optimizer step — W, b update"]
  O --> F
```

**ပုံရှင်းလင်းချက် (Figure 3):** Training loop သည် စက်ဝိုင်းပုံ လည်ပတ်သည်။ Forward pass က logits ထုတ်ပြီး
softmax ဖြင့် probability ပြောင်းသည်။ Cross-entropy က ထို probability နှင့် label မှ loss တစ်ခုတည်းကို
တွက်သည်။ Backward pass သည် $q - \operatorname{onehot}(y)$ ဟူသော ရိုးရှင်းသည့် gradient မှ စ၍ network တစ်ခုလုံး၏
parameter gradient များကို ဖြန့်ဝေသည်။ Optimizer က ထို gradient များဖြင့် parameter များကို ပြင်ပြီး
နောက်တစ်ကြိမ် forward pass သို့ ပြန်လည်သည်။ Loss ငယ်လာသည်နှင့်အမျှ မှန်သော class ၏ probability
မြင့်လာသည်။

## လက်တွေ့ဥပမာ — Python Implementation

```python
import math
logits = [2.0, 1.0, 0.1]
m = max(logits)
exps = [math.exp(v - m) for v in logits]
probs = [e / sum(exps) for e in exps]
print("probs =", [round(p, 6) for p in probs])
print("NLL (target 0) =", round(-math.log(probs[0]), 6))
print("H(p) =", round(-sum(p * math.log2(p) for p in probs), 4))
```

Run ရလဒ် —

```
probs = [0.659001, 0.242433, 0.098566]
NLL (target 0) = 0.41703
H(p) = 1.2216
```

လိုင်းတိုင်း၏ တာဝန် — `logits` မှ အကြီးဆုံး `2.0` ကို နုတ်ပြီး $\exp$ ယူသည်။ `exps = [1.0, 0.367879, 0.149569]` ဖြစ်ပြီး
ပေါင်းလျှင် `1.517448` ဖြစ်သဖြင့် `probs` သည် `[0.659001, 0.242433, 0.098566]` ဖြစ်သည်။ မှန်သော class 0 ၏
probability 0.659001 ကို $-\log$ ယူလျှင် NLL = 0.41703 ရသည် (`math.log` သည် natural log ဖြစ်သဖြင့် ယူနစ်မှာ
nats ဖြစ်သည်)။ $H(p)$ သည် ထို model ဖြန့်ဖြူးမှု၏ entropy 1.2216 bit ဖြစ်သည် (`log2` ဖြင့် တွက်ထားသည်)။
ဤနမူနာတွင် model သည် class 0 ကို 66% သေချာမှုဖြင့် ခန့်မှန်းနေပြီး loss သည် 0.417 nats ဖြစ်သည်။
မှန်သော class ကို class 1 သို့ ပြောင်းလျှင် NLL သည် 1.417030 ဖြစ်သွားမည်ကို ဥပမာ ၄ တွင် တွက်ခဲ့သည် —
ခန့်မှန်းချက် မှားလေ loss ကြီးလေ ဖြစ်သည်။

## သတိထားရမည့်အချက်များ

- **$0 \log 0$ ကို 0 ဟု သတ်မှတ်ပါ** — $p = 0$ ဖြစ်သော ရလဒ်သည် surprisal မရှိသဖြင့် $p \log p$ ကို
  0 ဟု ယူသည်။ Code တွင် `if p > 0` ဟု စစ်ရမည်။
- **Log base ကို သတိပြုပါ** — $\log_{2}$ ဖြင့် တိုင်းလျှင် ယူနစ်မှာ **bit**၊ $\ln$ ဖြင့် တိုင်းလျှင် **nats** ဖြစ်သည်။
  $\text{nats} = \text{bits} \times \ln 2$ ဖြစ်သည်။ Framework များတွင် $\ln$ ကို သုံးသည်။
- **KL သည် symmetry မရှိပါ** — $\operatorname{KL}(p\| q)$ နှင့် $\operatorname{KL}(q\| p)$ ကို မရောထွေးရ။ $q$ တွင် 0 ရှိသော နေရာတွင် $p > 0$
  ဖြစ်လျှင် KL သည် အဆုံးမရှိ ($\infty$) ဖြစ်သည်။
- **CE သည် H(p) ထက် မနည်းနိုင်ပါ** — CE ကို loss အဖြစ်သုံး၍ အနည်းဆုံးဖြစ်အောင် လုပ်ခြင်းသည် model ၏ $q$ ကို
  အမှန် $p$ နှင့် နီးစေခြင်း ဖြစ်သည်။ သို့သော် label ကို 0/1 ဖြင့် တင်းကျပ်စွာယူထားလျှင် model သည်
  အလွန်အမင်း ယုံကြည်လာတတ်သည် (overconfidence)။ **Label smoothing** က ထို ပြဿနာကို လျော့စေသည်။
- **Softmax ကို တိုက်ရိုက်မတွက်ပါနှင့်** — $\exp$ ကို မတိုင်းမီ $\max$ နုတ်ရမည်။ မဟုတ်လျှင် overflow ဖြစ်နိုင်သည်။
- **NLL နှင့် CE ၏ ကွာခြားချက်** — one-hot label အတွက် တူညီသည်။ Soft label (ဥပမာ distillation) အတွက်
  CE သည် $-\sum  p \log q$ ဖြစ်ပြီး NLL သည် $-\log q_y$ ဖြစ်သဖြင့် ကွဲသည်။
- **Perplexity ကို base နှင့် တွဲဖက်ပြောပါ** — $2^{\operatorname{CE}_{\text{bits}}}$ နှင့် $\exp(\operatorname{CE}_{\text{nats}})$ သည် တူညီသည်။ Base မဖော်ပြဘဲ
  ကိန်းတစ်ခုချင်းပြောလျှင် အဓိပ္ပာယ် မရှင်းပါ။

## မိမိကိုယ်ကို စစ်ဆေးခြင်း — Knowledge Check

**မေးခွန်း ၁။** $p = [0.25, 0.25, 0.25, 0.25]$ ၏ entropy သည် မည်မျှနည်း။
**အဖြေ။** $H = -4 \times  0.25 \log_{2} 0.25 = -4 \times  0.25 \times  (-2) = 2$ bit ဖြစ်သည်။ ရွေးချယ်စရာ ၄ ခုလုံး
ဖြစ်နိုင်ခြေ တူသဖြင့် $\log_{2} 4 = 2$ bit ဖြစ်သည်။

**မေးခွန်း ၂။** $p = [1, 0]$ နှင့် $q = [0.5, 0.5]$ အတွက် $\operatorname{CE}(p, q)$ ကို ရှာပါ။
**အဖြေ။** $\operatorname{CE} = -1 \times  \log_{2} 0.5 = 1$ bit ဖြစ်သည်။ $H(p) = 0$ ဖြစ်သဖြင့် $\operatorname{KL}(p \| q) = \operatorname{CE} - H = 1$ bit
ဖြစ်သည် — သေချာပြီးသား ရလဒ်ကို မျှတသည်ဟု ခန့်မှန်းထားသဖြင့် bit တစ်ခု ပိုကုန်ခြင်း ဖြစ်သည်။

**မေးခွန်း ၃။** $logits = [0, 0]$ အတွက် softmax သည် ဘာဖြစ်မည်နည်း။
**အဖြေ။** $\operatorname{softmax} = [0.5, 0.5]$ ဖြစ်သည်။ $\exp(0) = 1$ နှစ်ခုဖြစ်သဖြင့် ပေါင်းလဒ် `2` ဖြင့် စားလျှင်
တစ်ဝက်စီ ရသည်။ Logits တူညီလျှင် probability များ တူညီသည်။

**မေးခွန်း ၄။** $\operatorname{KL}(p \| q) = 0$ ဖြစ်သည့်အခါ ဘာကို ဆိုလိုသနည်း။
**အဖြေ။** $p$ နှင့် $q$ သည် တူညီသည်ဟု ဆိုလိုသည်။ KL သည် တိကျစွာ 0 ဖြစ်လျှင် ဖြန့်ဖြူးမှုနှစ်ခု ထပ်တူသည်။
ထိုအခါ $\operatorname{CE}(p, q) = H(p)$ ဖြစ်ပြီး ပိုကုန်သည့် bit မရှိပါ။

## Technical review notes

- သမိုင်းအချက်များ — Clausius 1865 (entropy ဟူသော ဝေါဟာရ)၊ Boltzmann 1877 (entropy–probability ဆက်နွယ်မှု)၊
  Nyquist 1924၊ Hartley 1928 ($H = \log N$)၊ Shannon 1948 ("A Mathematical Theory of Communication", Bell System
  Technical Journal)၊ Kullback & Leibler 1951 ("On Information and Sufficiency", Annals of Mathematical
  Statistics) တို့ကို စစ်ဆေးထားသည်။ $S = k \log W$ ပုံစံကို Planck (1900) က ရေးခဲ့ကြောင်း မှတ်ချက်ချထားသည်။
- ဥပမာတွက်ချက်မှုများ — $\operatorname{softmax}([2, 1, 0.1]) = [0.659001, 0.242433, 0.098566]$၊ NLL = 0.41703၊
  $H = 1.2216$၊ $\operatorname{CE}(bits) = 0.514573$၊ $\operatorname{KL} = 0.736966$ တို့ကို `python3` ဖြင့် run ၍ စစ်ထားသည်။
- $\operatorname{softmax}$ gradient $\partial L/\partial z = q - \operatorname{onehot}(y)$ သည် cross-entropy + softmax ပေါင်းစပ်မှုအတွက် မှန်ကန်ကြောင်း
  စာတမ်းများတွင် စံဖော်ပြချက် ဖြစ်သည်။
- Lab output နှင့် demo output များသည် `python3` ဖြင့် run ၍ ရသည့် တကယ် ရလဒ်များ ဖြစ်သည်။
- သင်ခန်းစာကို Introduction → Intuitive Explanation → Visual Explanation → Mathematical Foundation →
  Step-by-Step Examples → AI Connection → Python Implementation → Knowledge Check ဟူသော 8-part အစဉ်ဖြင့်
  ပြန်ဖွဲ့ထားသည်။ Intuitive/Visual wrapper အသစ်များ၊ AI Connection အပိုင်းနှင့် Figure 3 (training loop)
  ကို ထည့်ထားသည်။ Formula၊ variable၊ code နှင့် Run ရလဒ် မူရင်းများကို မပြောင်းထားပါ။
- Step-by-Step ဥပမာ ၅ ခု၏ ကိန်းများအားလုံးကို `python3` ဖြင့် run ၍ ပြန်လည်စစ်ဆေးထားသည် —
  $H([0.9, 0.1]) \approx  0.468996$၊ $\operatorname{CE} \approx  1.571928$၊ $\operatorname{KL} \approx  0.071928$၊ $-\ln 0.7 \approx  0.356675$၊
  $-\ln 0.85 \approx  0.162519$၊ $-\ln 0.99 \approx  0.010050$၊ $-\ln 0.01 \approx  4.605170$၊ batch ပေါင်းလဒ် $\approx  0.519194$၊
  ပျမ်းမျှ $\approx  0.259597$၊ NLL (class 1) $\approx  1.417030$၊ $\exp(1.417030) \approx  4.124851$၊ $2^{1.5} \approx 2.828427$။
- Python Implementation ရှင်းလင်းချက်ရှိ ကိန်းအမှားကို ပြင်ထားသည် — `exps` ၏ တတိယတန်ဖိုးသည်
  $\exp(-1.9) \approx  0.149569$ ဖြစ်ပြီး (ယခင်က `0.135335` ဟု မှားရေးထားသည်) ပေါင်းလဒ်သည် `1.517448` ဖြစ်သည်။
  NLL ၏ ယူနစ်ကို nats ဟု တိကျစွာ ဖော်ပြထားသည် (`math.log` သည် natural log ဖြစ်သည်)။