# Module 04 — Information & Loss (သတင်းအချက်အလက်နှင့် Loss (ဆုံးရှုံးမှု))

> Source lesson recap — 09 Information Theory။
> Type — Deep။ Lab — ၄ exercise။

![entropy curve](../../images/ch04_entropy_curve.svg)

*Figure — binary entropy $H(p) = -p \log_{2} p - (1 - p) \log_{2} (1 - p)$။*

## ရည်ရွယ်ချက်

"အချက်အလက် ဘယ်လောက်ပါသလဲ" ဟူသော မေးခွန်းကို bit ဖြင့် တိုင်းတာနည်းကို သင်ပေးသည်။ Surprisal၊ entropy၊
cross-entropy နှင့် KL divergence တို့ကို တစ်ဆက်တည်း တည်ဆောက်ပြီး classification model ၏ loss function သည်
အဘယ်ကြောင့် cross-entropy ဖြစ်သည်ကို နားလည်စေသည်။ Softmax နှင့် ၎င်း၏ gradient $p - y$ ကို
ကိုယ်တိုင်တွက်နိုင်ရမည်။

## လိုအပ်ချက် (Prerequisites)

- Module 00 — $\sum$, $\log_{2}$, $\exp$
- Module 01 — vector၊ matrix
- Module 03 — probability၊ expectation
- Python `math` module

## အကြောင်းအရာ စာရင်း

| အစဉ် | အကြောင်းအရာ | အကျဉ်းချုပ် |
|---|---|---|
| 1 | Surprisal | $I(x) = -\log_{2} p(x)$ — မထင်မှတ်မှုကို bit ဖြင့်တိုင်း |
| 2 | Entropy | $H(p) = -\sum  p \log_{2} p$ — ပျမ်းမျှ အံ့အားသင့်မှု |
| 3 | Cross-entropy နှင့် KL | $\operatorname{CE}(p,q) = H(p) + \operatorname{KL}(p\| q)$၊ $\operatorname{KL} \ge  0$ |
| 4 | Bits နှင့် nats၊ perplexity | $\log_{2}$ vs $\ln$၊ $\operatorname{perplexity} = 2^H$ / $\exp(H)$ |
| 5 | Cross-entropy loss | one-hot label၊ NLL၊ softmax |
| 6 | Softmax gradient | $\partial L/\partial z = p - y$ |

## Exercise ၄ ခု

| # | Exercise | တစ်လိုင်း ရည်ရွယ်ချက် |
|---|---|---|
| 1 | `entropy_bits` | fair coin 1.0၊ uniform 4 → 2.0၊ deterministic → 0.0 စစ်ခြင်း |
| 2 | `cross_entropy_and_kl` | $p = [0.5, 0.25, 0.25]$, $q = [0.4, 0.4, 0.2]$ → `CE − H == KL` စစ်ခြင်း |
| 3 | `perplexity` | $\exp(H_{\text{nats}})$ နှင့် $2^{H_{\text{bits}}}$ ကို uniform distribution များတွင် စစ်ခြင်း |
| 4 | `softmax_gradient` | logits `[2, 1, 0.1]`, label `[0, 1, 0]` → $p - y$ စစ်ခြင်း |

## ဖိုင်စာရင်း

| ဖိုင် | အလုပ်တာဝန် |
|---|---|
| `README.md` | ဤဖိုင် |
| `explanation.md` | အဓိက သင်ခန်းစာ |
| `exercise.md` | Exercise ၄ ခု |
| `solution.md` | အဖြေ ၄ ခု (တကယ် run ရလဒ်နှင့်တကွ) |
| `lab.py` | Offline lab |

## Lab ကို run ခြင်း

```bash
python3 modules/04_information_and_loss/lab.py
python3 run_all_labs.py --module 04 --verbose
```

## အရေးကြီး

ဤ course ၏ သမိုင်းအချက်များနှင့် သင်္ချာဖော်ပြချက်များကို စစ်ဆေးထားသည်။ သို့သော် library version နှင့် API များသည်
ပြောင်းလဲနိုင်သဖြင့် run မီ မိမိ version ၏ official documentation ကို စစ်ပါ။
