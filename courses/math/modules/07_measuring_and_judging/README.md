# Module 07 — Measuring & Judging (တိုင်းတာခြင်းနှင့် အကဲဖြတ်ခြင်း)

> Source lessons recaps — 14 Norms and Distances · 15 Statistics for ML · 18 Convex Optimization။
> Type — Build (lessons ၃ ခု ကို ပေါင်းစပ်)။ Lab — ၄ exercise။

![convex valley](../../images/ch07_convex_valley.svg)

*Figure — convex function တစ်ခု၏ valleys နှင့် non-convex function တစ်ခု၏ ထောက်ရှက်နေသော local minimum များ။*

## ရည်ရွယ်ချက်

"နှစ်ခု ဘယ်လောက် ကွာသလဲ"၊ "အချက်အလက် ဘယ်လောက် ကွဲပြားသလဲ"၊ "function တစ်ခု ဘယ်လိုပုံသဏ္ဍာန်ရှိသလဲ" ဟူသော
မေးခွန်းသုံးခုကို တိုင်းတာနည်းကို သင်ပေးသည်။ Norm များ (L1၊ L2၊ L∞)၊ metric များ (cosine၊ Mahalanobis၊
Jaccard၊ Levenshtein)၊ descriptive statistics နှင့် correlation များကို code ဖြင့် တွက်နိုင်ရမည်။
Convex set/function နှင့် Jensen's inequality ကို စစ်ဆေးတတ်ပြီး ML optimization တွင် convexity သည်
အဘယ်ကြောင့် အရေးကြီးသည်ကို နားလည်ရမည်။

## လိုအပ်ချက် (Prerequisites)

- Module 01 — vector၊ dot product၊ norm
- Module 02 — derivative၊ gradient၊ minimum
- Module 03 — mean၊ variance၊ expectation

## အကြောင်းအရာ စာရင်း

| အစဉ် | အကြောင်းအရာ | အကျဉ်းချုပ် |
|---|---|---|
| 1 | Norms နှင့် distances | $L_1$, $L_2$, $L_\infty$၊ Euclidean၊ Manhattan |
| 2 | Cosine similarity | scale-invariant angle measurement |
| 3 | အခြား metric များ | Mahalanobis၊ Jaccard၊ Levenshtein |
| 4 | Descriptive statistics | mean၊ median၊ variance (pop vs sample)၊ sd၊ z-score |
| 5 | Correlation | Pearson (linear)၊ Spearman (monotone) |
| 6 | Convexity | convex set/function၊ $f'' \ge 0$၊ Hessian PSD |
| 7 | Jensen's inequality | $f(E[X]) \le E[f(X)]$ |
| 8 | Optimization | local vs global minima၊ convexity အရေးကြီးရခြင်း |

## Exercise ၄ ခု

| # | Exercise | တစ်လိုင်း ရည်ရွယ်ချက် |
|---|---|---|
| 1 | `distance_metrics` | $x=(1,2)$, $y=(4,6)$ → L1=7၊ L2=5၊ cosine=0.99228 စစ်ခြင်း |
| 2 | `correlation_pearson_spearman` | $y = 2x+1$ → Pearson 1.0၊ $y = x^3$ → Spearman 1.0 (Pearson 0.943) စစ်ခြင်း |
| 3 | `spread_and_zscore` | mean 5၊ pop var 4၊ sample var 4.5714၊ z-scores sum 0 စစ်ခြင်း |
| 4 | `convexity_and_jensen` | $x^2$ convex၊ $x^3$ မဟုတ်၊ Jensen midpoint စစ်ခြင်း |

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
python3 modules/07_measuring_and_judging/lab.py
python3 run_all_labs.py --module 07 --verbose
```

## အရေးကြီး

ဤ course ၏ သမိုင်းအချက်များနှင့် သင်္ချာဖော်ပြချက်များကို စစ်ဆေးထားသည်။ သို့သော် library version နှင့် API များသည်
ပြောင်းလဲနိုင်သဖြင့် run မီ မိမိ version ၏ official documentation ကို စစ်ပါ။
