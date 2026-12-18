# Module 03 — Uncertainty & Evidence (မသေချာမှုနှင့် သက်သေခံချက်)

> Source lessons recaps — 06 Probability and Distributions · 07 Bayes' Theorem · 16 Sampling Methods။
> Type — Build (lessons ၃ ခု ကို ပေါင်းစပ်)။ Lab — ၄ exercise။

![bayes tree](../../images/ch03_bayes_tree.svg)

*Figure — ရောဂါရှိ/မရှိ နှင့် စမ်းသပ်မှု +/− ကို ပြသည့် probability tree။*

## ရည်ရွယ်ချက်

Random variable နှင့် distribution များကို ဖော်မြူလာဖြင့်လည်းကောင်း၊ code ဖြင့်လည်းကောင်း ကိုင်တွယ်နိုင်စေရန် ဖြစ်သည်။
Conditional probability နှင့် Bayes theorem ကို တွက်၍ base-rate fallacy ကို ရှင်းလင်းစေရမည်။
နောက်ဆုံးတွင် **sampling** — inverse CDF၊ rejection၊ importance၊ Monte Carlo — ကို code ဖြင့်
တည်ဆောက်၍ ဖြန့်ဖြူးမှုများမှ နမူနာယူနည်းကို နားလည်ရမည်။

## လိုအပ်ချက် (Prerequisites)

- Module 00 — $\sum$, $\log$, $\exp$
- Module 01 — vector၊ matrix၊ dot product
- အပိုင်းကိန်း (fraction) နှင့် ရာခိုင်နှုန်း တွက်ချက်နိုင်ခြင်း

## အကြောင်းအရာ စာရင်း

| အစဉ် | အကြောင်းအရာ | အကျဉ်းချုပ် |
|---|---|---|
| 1 | Random variable၊ event၊ PMF/PDF | ဖြစ်နိုင်ခြေ ဖြန့်ဖြူးမှုနှင့် ၎င်း၏ ဂုဏ်သတ္တိများ |
| 2 | Distribution များ | Bernoulli၊ categorical၊ uniform၊ normal၊ Poisson |
| 3 | Expectation နှင့် variance | $E[X]$, $\operatorname{Var}(X) = E[X^{2}] - E[X]^{2}$, LLN |
| 4 | Conditional probability နှင့် independence | $P(A \mid  B) = P(A \cap  B) / P(B)$ |
| 5 | Bayes theorem | prior၊ likelihood၊ evidence၊ posterior |
| 6 | Rare-disease ဥပမာ နှင့် Naive Bayes | base-rate fallacy၊ spam filter |
| 7 | Sampling | inverse CDF၊ rejection၊ importance၊ Monte Carlo |

## Exercise ၄ ခု

| # | Exercise | တစ်လိုင်း ရည်ရွယ်ချက် |
|---|---|---|
| 1 | `categorical_expectation` | PMF ပေါင်းလဒ် 1 နှင့် $E[X] = 1.1$, $\operatorname{Var} = 0.49$ စစ်ခြင်း |
| 2 | `bayes_posterior` | prior 0.01၊ sens/spec 0.95 → posterior ≈ 0.1610 စစ်ခြင်း |
| 3 | `monty_hall_enumeration` | ၉ တွဲ enumerate ၍ switch အောင်နှုန်း 2/3 စစ်ခြင်း |
| 4 | `inverse_cdf_sampling` | $-\ln(1 - u)$ ဖြင့် exponential(1) နမူနာယူ၍ mean ≈ 1 စစ်ခြင်း |

## ဖိုင်စာရင်း

| ဖိုင် | အလုပ်တာဝန် |
|---|---|
| `README.md` | ဤဖိုင် — ရည်ရွယ်ချက်၊ လိုအပ်ချက်၊ အကြောင်းအရာ၊ exercise စာရင်း |
| `explanation.md` | အဓိက သင်ခန်းစာ — ဇာတ်လမ်း၊ သမိုင်း၊ သဘောတရား၊ ဥပမာ၊ self-check |
| `exercise.md` | Exercise ၄ ခု — လိုအပ်ချက်၊ အဆင့်များ၊ အောင်မြင်မှု စစ်နည်း |
| `solution.md` | Exercise ၄ ခု၏ အဖြေ (တကယ် run ရလဒ်နှင့်တကွ) |
| `lab.py` | Offline lab — `exercise_1()` မှ `exercise_4()` အထိ |

## Lab ကို run ခြင်း

```bash
python3 modules/03_uncertainty_and_evidence/lab.py
python3 run_all_labs.py --module 03 --verbose
```

## အရေးကြီး

ဤ course ၏ သမိုင်းအချက်များနှင့် သင်္ချာဖော်ပြချက်များကို စစ်ဆေးထားသည်။ သို့သော် library version နှင့် API များသည်
ပြောင်းလဲနိုင်သဖြင့် run မီ မိမိ version ၏ official documentation ကို စစ်ပါ။
