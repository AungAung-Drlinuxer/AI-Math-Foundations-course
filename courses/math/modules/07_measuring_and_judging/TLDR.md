# Module 07 — TLDR (အနှစ်ချုပ်)

> ၃၀ စက္ကန့်အတွင်း ဖတ်ရန် — အသေးစိတ်ကို `explanation.md` တွင် ဆက်ဖတ်ပါ။

## ၅ ချက် အနှစ်ချုပ်

- Norm နှင့် distance သည် vector နှစ်ခု မည်မျှ ကွာသည်ကို တိုင်းသည် — L1၊ L2၊ L∞ တို့သည် မတူညီသော မေးခွန်းများကို ဖြေသည်။
- Cosine similarity သည် ဦးတည်ချက်ကိုသာ တိုင်းသဖြင့် scale မပြောင်းလဲသည့် ဂုဏ်ရှိသည်။
- Data အမျိုးအစား (vector၊ set၊ string၊ distribution) အလိုက် သင့်တော်သည့် distance ကို ရွေးရသည်။
- Mean၊ variance နှင့် z-score သည် data ၏ spread ကို ဖော်ပြပြီး Pearson နှင့် Spearman သည် correlation ကို ဖော်ပြသည်။
- Convex function ၏ local minimum တိုင်းသည် global minimum ဖြစ်သဖြင့် optimization ၏ အာမခံချက်ကို convexity က ဆုံးဖြတ်သည်။

## အဓိက formula များ

| formula | ဘာကို ဆိုလိုသည် | ဘယ်အခါ သုံးမည် |
|---|---|---|
| $\|x\|_2 = \sqrt{\sum_i x_i^2}$ | Euclidean norm၊ vector ၏ အလျား | distance နှင့် loss တိုင်းရန် |
| $\cos(\theta) = \dfrac{x \cdot y}{\|x\|_2 \, \|y\|_2}$ | vector နှစ်ခု၏ ဦးတည်ချက် တူမှု | embedding နှိုင်းယှဉ်ရန် |
| $\sigma^2 = \dfrac{1}{n} \sum_i (x_i - \bar{x})^2$ | population variance | data ၏ spread တိုင်းရန် |
| $z = \dfrac{x - \bar{x}}{\sigma}$ | z-score၊ mean မှ ကွာဟမှုကို standard deviation unit ဖြင့် | feature normalize ရန် |
| $f(t x + (1-t) y) \le t f(x) + (1-t) f(y)$ | convex function ၏ အဓိပ္ပာယ် | optimization အာမခံချက် စစ်ရန် |
| $f(E[X]) \le E[f(X)]$ | Jensen's inequality | convex loss ကို ဆန်းစစ်ရန် |

## သော့ချက် ၃ ချက် (နားလည်ရန် အရေးကြီးသည်)

1. **Norm ရွေးချယ်မှုနှင့် scale** — L1/L2 distance သည် feature ၏ unit ပေါ်တွင် မူတည်သဖြင့် scale မတူသော feature များတွင် ကိန်းကြီး feature တစ်ခုတည်းကိုသာ လွှမ်းမိုးစေသည်။ ထို့ကြောင့် z-score ဖြင့် standardize လုပ်ရသည်။ Cosine သည် magnitude ကို လုံးဝ မကြည့်ဘဲ angle ကိုသာ တိုင်းသဖြင့် စာရွက်စာတမ်း အရှည်မတူသော်လည်း အကြောင်းအရာ တူလျှင် မြင့်နေသည်။

2. **Pearson နှင့် Spearman** — Pearson သည် linear correlation ကိုသာ တိုင်းသည်။ `$y = x^3$` ကဲ့သို့ monotonic ဖြစ်သော်လည်း မျဉ်းမဟုတ်သော correlation တွင် Pearson သည် `0.943118` သာ ရသော်လည်း Spearman သည် `1.0` ရသည်။ ထို့ကြောင့် monotonic correlation ကို အပြည့်အဝ ဖမ်းလိုလျှင် Spearman ကို သုံးရသည်။

3. **Convexity ၏ အခန်းကဏ္ဍ** — convex function ၏ local minimum တိုင်းသည် global minimum ဖြစ်သဖြင့် gradient descent သည် မည်သည့်နေရာမှ စစေ တူညီသော တောင်ကြားသို့ ရောက်သည်။ စစ်ဆေးရန် second derivative `$\ge 0$` သို့မဟုတ် Hessian positive semi-definite ဖြစ်ရသည်။ သို့သော် neural network ၏ loss surface သည် non-convex ဖြစ်သဖြင့် initialization နှင့် learning rate သည် ရလဒ်ကို သက်ရောက်သည်။

## သင်္ကေတများ ဖတ်ပုံ

| သင်္ကေတ | ဖတ်ပုံ (English) | မြန်မာ အသံထွက် |
|---|---|---|
| $\|x\|_1$ | "L one norm of x" | အယ်လ်ဝမ်း နောမ် အော့ဖ် အက်စ် |
| $\|x\|_\infty$ | "L infinity norm of x" | အယ်လ် အင်ဖိနီတီ နောမ် အော့ဖ် အက်စ် |
| $\cos(\theta)$ | "cosine of theta" | ကိုဆိုင် အော့ဖ် သေးတာ |
| $\bar{x}$ | "x bar" | အက်စ် ဘား |
| $\sigma^2$ | "sigma squared" | ဆစ်ဂမာ စကွဲယား |
| $\nabla^2 f(x)$ | "Hessian of f at x" | ဟက်စီယန် အော့ဖ် အက်ဖ် |
| $f(E[X]) \le E[f(X)]$ | "f of expected X at most expected f of X" | အက်ဖ် အော့ဖ် အက်စ်ပက်တက် အက်စ် |

သင်္ကေတ အားလုံး၏ ဖတ်ပုံကို [`../../SYMBOLS.md`](../../SYMBOLS.md) တွင် ကြည့်ပါ။

## လက်တွေ့ အသုံးဝင်သည့်နေရာ (AI engineering)

- MSE loss သည် residual ၏ L2 norm စတုရန်းဖြစ်ပြီး MAE loss သည် L1 norm ဖြစ်သည် — distance ရွေးချယ်မှုသည် loss ရွေးချယ်မှု ဖြစ်သည်။
- RAG retrieval တွင် query နှင့် document vector ကို cosine similarity ဖြင့် နှိုင်းယှဉ်၍ အနီးဆုံး document များကို ရွေးသည်။
- LayerNorm နှင့် BatchNorm သည် activation များ၏ mean ကို နုတ်၍ standard deviation ဖြင့် စားသည့် z-score ဖော်မြူလာပင် ဖြစ်သည်။
- L1 regularization (Lasso) သည် weight များကို သုညသို့ တွန်းပို့၍ sparse ဖြစ်စေသည်။
- Linear regression နှင့် L2 logistic regression ၏ loss သည် convex ဖြစ်သဖြင့် ဖြေရှင်းချက် ထူးခြားပြီး တွက်ချက်မှု တည်ငြိမ်သည်။

## မေးခွန်း ၃ ခု — အဖြေနှင့်

**မေးခွန်း 1။** `$x = (1, 2)$`, `$y = (4, 6)$` အတွက် cosine similarity သည် မည်မျှနည်း။
**အဖြေ —** `$x \cdot y = 16$`၊ `$\|x\|_2 = \sqrt{5}$`၊ `$\|y\|_2 = \sqrt{52}$` ဖြစ်သဖြင့် `$16 / (\sqrt{5} \cdot \sqrt{52}) = 16 / 16.1245 = 0.992278$` ရသည်။ magnitude ကို ချိန်ညှိထားသဖြင့် တန်ဖိုးသည် 1 နှင့် နီးသည်။

**မေးခွန်း 2။** `[2, 4, 4, 4, 5, 5, 7, 9]` ၏ sample variance သည် မည်မျှနည်း၊ population variance နှင့် အဘယ်ကြောင့် ကွာသနည်း။
**အဖြေ —** squared deviation ပေါင်းလဒ်သည် `32` ဖြစ်သဖြင့် sample variance သည် `$32/7 = 4.571429$` ဖြစ်သည်။ population variance သည် `$32/8 = 4$` ဖြစ်သည်။ Bessel's correction အတွက် `$n-1$` ဖြင့် စားသဖြင့် sample variance သည် အနည်းငယ် ကြီးသည်။

**မေးခွန်း 3။** `$f(x) = x^3$` သည် convex ဟုတ်မဟုတ် အဘယ်ကြောင့်နည်း။
**အဖြေ —** `$f''(x) = 6x$` ဖြစ်သဖြင့် `$x < 0$` တွင် အနုတ်ဖြစ်သည်။ Second difference ဖြင့် စစ်လျှင် `$g(0) - 2g(-1) + g(-2) = 0 + 2 - 8 = -6 < 0$` ဖြစ်သဖြင့် convex မဟုတ်ပါ။
