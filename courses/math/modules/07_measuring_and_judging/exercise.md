# Module 07 — Exercises

Exercise တိုင်းကို ကိုယ်တိုင်ရေးပြီး `python3 modules/07_measuring_and_judging/lab.py` ဖြင့် စစ်ပါ။

## Exercise 1 — distance_metrics

**လိုအပ်ချက်** — Norm များနှင့် cosine ကို တွက်ပါ။

**အဆင့်များ**
1. $x = (1, 2)$, $y = (4, 6)$ အတွက် L1၊ L2၊ L∞ ကို တွက်ပါ — 7၊ 5၊ 4 စစ်ပါ။
2. `dot`, `norm` helper ဖြင့် `cos = dot(x, y) / (norm(x) * norm(y))` ကို တွက်ပါ — `0.992278` (tol `1e-3`) စစ်ပါ။
3. `x`, `y` နှစ်ခုလုံးကို ၂ ဖြင့် မြှောက်လျှင် L1၊ L2 သည် ၂ ဆ ဖြစ်ကြောင်း စစ်ပါ။
4. `cos` သည် scale မပြောင်းကြောင်း၊ $L_\infty \le L_2 \le L_1$ ဖြစ်ကြောင်း စစ်ပါ။

**အောင်မြင်မှု စစ်နည်း** — output တွင် `L1 = 7, L2 = 5.0, L∞ = 4, cosine = 0.992278` ပါသည်။

## Exercise 2 — correlation_pearson_spearman

**လိုအပ်ချက်** — Pearson နှင့် Spearman correlation ကို တွက်ပါ။

**အဆင့်များ**
1. `pearson(a, b)` helper ကို ရေးပါ။
2. $y = 2x + 1$ (x = 1…5) အတွက် Pearson = 1.0 စစ်ပါ။
3. $y = x^3$ အတွက် Pearson ≈ `0.943118` စစ်ပါ (linear မဟုတ်သဖြင့် 1 မဟုတ်)။
4. `ranks(a)` helper ဖြင့် Spearman = `1.0` စစ်ပါ။ ပြောင်းပြန် sequence အတွက် $-1.0$ စစ်ပါ။

**အောင်မြင်မှု စစ်နည်း** — output တွင် `Spearman = 1.000000 (perfectly monotone)` ပါသည်။

## Exercise 3 — spread_and_zscore

**လိုအပ်ချက်** — `[2, 4, 4, 4, 5, 5, 7, 9]` ၏ descriptive statistics ကို တွက်ပါ။

**အဆင့်များ**
1. mean = 5.0၊ median = 4.5 စစ်ပါ။
2. Population variance = 4.0၊ sample variance = $32/7 = 4.571429$ စစ်ပါ။
3. $z = (x - \text{mean}) / \sqrt{\text{pop\_var}}$ ဖြင့် z-scores ကို တွက်ပါ — sum 0၊ mean(z²) = 1 စစ်ပါ။

**အောင်မြင်မှု စစ်နည်း** — output တွင် `pop var = 4.0 (sd 2.0), sample var = 4.571429` ပါသည်။

## Exercise 4 — convexity_and_jensen

**လိုအပ်ချက်** — $x^2$ နှင့် $x^3$ ကို convexity စစ်ပါ။

**အဆင့်များ**
1. $f(x) = x^2$ အတွက် second difference $f(1) - 2f(0) + f(-1) > 0$ စစ်ပါ။
2. $g(x) = x^3$ အတွက် second difference $g(0) - 2g(-1) + g(-2) = -6 < 0$ စစ်ပါ။
3. $t = 0.25, 0.5, 0.75$ အတွက် $f(tx + (1-t)y) \le t\, f(x) + (1-t)\, f(y)$ ကို $\left[0, 4\right]$ တွင် စစ်ပါ။
4. Jensen — `xs = [1, 3]` အတွက် $f(\text{mean}) = 4.0 \le \operatorname{mean}(f) = 5.0$ စစ်ပါ။

**အောင်မြင်မှု စစ်နည်း** — output တွင် `g(x)=x³: second difference at −1 → −6 < 0` ပါသည်။
