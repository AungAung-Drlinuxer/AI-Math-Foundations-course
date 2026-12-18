# Module 06 — TLDR (အနှစ်ချုပ်)

> ၃၀ စက္ကန့်အတွင်း ဖတ်ရန် — အသေးစိတ်ကို `explanation.md` တွင် ဆက်ဖတ်ပါ။

## ၅ ချက် အနှစ်ချုပ်

- Tensor တိုင်းတွင် shape၊ dtype နှင့် device ရှိပြီး element အရေအတွက်သည် shape အားလုံး၏ ထုတ်ကုန် ဖြစ်သည်။
- Broadcasting သည် shape နှစ်ခုကို ညာဘက်မှ စီ၍ dimension တူခြင်း သို့မဟုတ် တစ်ခုမှာ 1 ဖြစ်ခြင်းကိုသာ ခွင့်ပြုသည်။
- Floating point သည် သင်္ချာကိန်း အစစ် မဟုတ်သဖြင့် `0.1 + 0.2` သည် `0.3` နှင့် တိတိကျကျ မညီပါ။
- Overflow၊ underflow နှင့် catastrophic cancellation ကြောင့် ML တွက်ချက်မှုများ တိတ်တဆိတ် ပြိုလဲနိုင်သည်။
- max-subtraction နှင့် log-sum-exp identity ဖြင့် softmax နှင့် cross-entropy ကို တည်ငြိမ်စွာ တွက်ရသည်။

## အဓိက formula များ

| formula | ဘာကို ဆိုလိုသည် | ဘယ်အခါ သုံးမည် |
|---|---|---|
| $\operatorname{softmax}(z)_i = \dfrac{\exp(z_i - m)}{\sum_j \exp(z_j - m)}$ | $m = \max(z)$ ကို နုတ်ထားသော တည်ငြိမ်သည့် softmax | logits မှ probability distribution ထုတ်ရန် |
| $\log \sum_i \exp(z_i) = m + \log \sum_i \exp(z_i - m)$ | log-sum-exp identity | log-softmax နှင့် cross-entropy ကို တည်ငြိမ်စွာ တွက်ရန် |
| $(-1)^{s} \times (1.m) \times 2^{e-1023}$ | IEEE 754 double ၏ တန်ဖိုး | dtype ၏ range နှင့် တိကျမှု ခန့်မှန်းရန် |
| $2 m k n$ | `$(m,k) \times (k,n)$` matmul ၏ FLOPs | compute နှင့် training cost ခန့်မှန်းရန် |
| $\text{element count} \times \text{itemsize}$ | tensor ယူသည့် byte အရေအတွက် | VRAM နှင့် bandwidth ခန့်မှန်းရန် |

## သော့ချက် ၃ ချက် (နားလည်ရန် အရေးကြီးသည်)

1. **Broadcasting စည်းမျဉ်း** — shape နှစ်ခုကို ညာဘက်မှ စီသည်။ axis တစ်ခုစီတွင် dimension နှစ်ခု တူညီလျှင် သို့မဟုတ် တစ်ခုမှာ 1 ဖြစ်လျှင် element-wise တွက်နိုင်သည်။ 1 ဖြစ်သော dimension သည် ကျန်တစ်ဖက်၏ အရွယ်အစားအထိ ဆွဲဆန့်သည်။ `3` နှင့် `4` ကဲ့သို့ မတူညီ၍ နှစ်ခုလုံး 1 မဟုတ်လျှင် error ဖြစ်သည်။ ဤ စည်းမျဉ်းကို သိထားလျှင် bias ပေါင်းခြင်း၏ shape အလွဲကို ကာကွယ်နိုင်သည်။

2. **Floating point ၏ ကန့်သတ်ချက်** — double တွင် bit 64 ခုကို sign 1၊ exponent 11၊ significand 52 ဟု ခွဲသည်။ ကိန်းကြီးပိုင်းတွင် ulp ကြီးသဖြင့် တိကျမှု လျော့သည် — `1e16` ပေါ်သို့ `1.0` ပေါင်းလျှင် တန်ဖိုး မပြောင်းပါ။ နီးစပ်သော ကိန်းကြီးနှစ်ခု နုတ်ခြင်းသည် ရလဒ်ငယ်ထဲမှ အဓိပ္ပာယ်ရှိသော digit များကို ဖျက်ဆီးသည် — ထို အခြေအနေကို catastrophic cancellation ဟု ခေါ်သည်။

3. **တည်ငြိမ်သော softmax** — $\exp$ ကို မတိုင်းမီ အကြီးဆုံး logit ကို နုတ်သည်။ numerator နှင့် denominator ကို $\exp(-m)$ ဖြင့် စားထားခြင်းနှင့် တူသဖြင့် ရလဒ် မပြောင်းပါ။ `softmax([1000, 999, 998])` သည် `[0.665241, 0.244728, 0.090031]` ဖြစ်ပြီး naive နည်း၏ `exp(1000)` ကဲ့သို့ overflow မဖြစ်ပါ။ log-sum-exp identity သည် log-softmax ကို `log(0)` မှ ကာကွယ်သည်။

## သင်္ကေတများ ဖတ်ပုံ

| သင်္ကေတ | ဖတ်ပုံ (English) | မြန်မာ အသံထွက် |
|---|---|---|
| $\operatorname{softmax}(z)$ | "softmax of z" | ဆော့ဖ်မက်စ် အော့ဖ် ဇက် |
| $\max(z)$ | "max of z" | မက်စ် အော့ဖ် ဇက် |
| $\sum_i \exp(z_i)$ | "sum of exp of z-sub-i" | ဆမ် အော့ဖ် အက်စ်ပို ဇက် ဆပ်ဘ်အိုင် |
| $\operatorname{logsumexp}(z)$ | "log sum exp of z" | လော့ဂ် ဆမ် အက်စ်ပို အော့ဖ် ဇက် |
| $W^{T}$ | "W transpose" | ဒဗလျူ ထြန်စပို့စ် |
| $\partial L / \partial z$ | "partial L partial z" | ပါရှယ် အယ်လ် ပါရှယ် ဇက် |
| $(-1)^{s}$ | "minus one to the power s" | မိုင်းနပ်စ်ဝမ်း တူး ပေါင်ဝါ အက်စ် |

သင်္ကေတ အားလုံး၏ ဖတ်ပုံကို [`../../SYMBOLS.md`](../../SYMBOLS.md) တွင် ကြည့်ပါ။

## လက်တွေ့ အသုံးဝင်သည့်နေရာ (AI engineering)

- Linear layer ၏ bias ပေါင်းခြင်း `(batch, out_features) + (out_features,)` သည် broadcasting ၏ တိုက်ရိုက် အသုံးချမှု ဖြစ်သည်။
- Transformer attention တွင် `Q K^{T} / \sqrt{d_k}` ဖြင့် score ကို ချိန်ညှိပြီး softmax ၏ overflow ကို ကာကွယ်သည်။
- Embedding table ၏ VRAM ကို element count × itemsize ဖြင့် ခန့်မှန်းသည် — fp16 သည် fp32 ၏ ထက်ဝက် ဖြစ်သည်။
- Cross-entropy ကို log-softmax ဖြင့် တွက်ခြင်းသည် ကြီးမားသော `exp` နှင့် `log(0)` နှစ်ခုလုံးကို ရှောင်သည်။
- Mixed precision တွင် loss scaling ဖြင့် fp16 ၏ gradient underflow ကို ကာကွယ်ပြီး accumulation ကို fp32 တွင် လုပ်သည်။

## မေးခွန်း ၃ ခု — အဖြေနှင့်

**မေးခွန်း 1။** `(2, 3, 4)` tensor သည် `float32` တွင် byte မည်မျှ ယူသနည်း။
**အဖြေ —** element count သည် `$2 \times 3 \times 4 = 24$` ဖြစ်ပြီး `float32` တွင် item တစ်ခုလျှင် byte ၄ ခု ဖြစ်သဖြင့် `$24 \times 4 = 96$` bytes ယူသည်။

**မေးခွန်း 2။** `(2, 3)` ကို `(2, 1)` နှင့် element-wise ပေါင်းလျှင် ရလဒ် shape ဘာနည်း။
**အဖြေ —** `(2, 3)`။ ညာဘက်မှ စီလျှင် axis 1 တွင် `3` နှင့် `1` ဖြစ်ပြီး 1 သည် 3 အထိ ဆွဲဆန့်သည်။ axis 0 တွင် `2` နှင့် `2` တူသဖြင့် ရလဒ် `(2, 3)` ဖြစ်သည်။

**မေးခွန်း 3။** `0.1` ကို ကိန်း တစ်သန်းကို အဆင့်ဆင့် ပေါင်းသောအခါ naive sum သည် အဘယ်ကြောင့် လွဲသနည်း။
**အဖြေ —** ပေါင်းလဒ် ကြီးလာသောအခါ ကိန်းငယ်စီ၏ အနိမ့်ဆုံး bit များသည် round လုပ်ခြင်းကြောင့် ဆုံးရှုံးသည်။ Kahan summation သည် ပျောက်သွားသော အပိုင်းကို `comp` တွင် သိမ်း၍ နောက်အဆင့်တွင် ပြန်ထည့်သဖြင့် `100000.0` ကို အတိအကျ ရသည်။
