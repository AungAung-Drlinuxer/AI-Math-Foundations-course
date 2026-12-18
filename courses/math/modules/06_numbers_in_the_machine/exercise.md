# Module 06 — Exercises

Exercise တိုင်းကို ကိုယ်တိုင်ရေးပြီး `python3 modules/06_numbers_in_the_machine/lab.py` ဖြင့် စစ်ပါ။

## Exercise 1 — shape_rules

**လိုအပ်ချက်** — NumPy ၏ broadcasting နှင့် matmul shape စည်းမျဉ်းကို `numpy` မပါဘဲ တည်ဆောက်ပါ။

**အဆင့်များ**
1. `broadcast_shapes(a, b)` — shape နှစ်ခုကို ညာဘက်မှ စီ၍ axis တိုင်း `x == y or x == 1 or y == 1` စစ်ပါ။
2. `broadcast_shapes((2, 3), (3,)) == (2, 3)`, `((2,1),(1,3)) == (2,3)`, `((4,1,5),(1,3,5)) == (4,3,5)`, `((),(2,3)) == (2,3)` စစ်ပါ။
3. `matmul_shape((2,3),(3,4)) == (2,4)`, `((5,2,3),(3,4)) == (5,2,4)` စစ်ပါ။
4. `(2,3) + (2,4)` နှင့် `(2,3) × (4,5)` တို့ `ValueError` ဖြစ်ကြောင်း စစ်ပါ။

**အောင်မြင်မှု စစ်နည်း** — output တွင် `[OK] exercise_1 — shape_rules` ပါသည်။

## Exercise 2 — stable_softmax

**လိုအပ်ချက်** — max-subtraction ပါသော softmax ကို ရေး၍ overflow ကို ရှောင်ပါ။

**အဆင့်များ**
1. `naive_softmax` ကို `[1000, 999, 998]` တွင် ခေါ်၍ `OverflowError` ဖြစ်ကြောင်း စစ်ပါ။
2. `stable_softmax` — $m = \max(z)$, $e = \exp(z - m)$, $p = e / \operatorname{sum}(e)$။
3. `sum(p) == 1` (tol `1e-12`) စစ်ပါ။
4. $p \approx [0.6652, 0.2447, 0.0900]$ (tol `1e-3`) စစ်ပါ။

**အောင်မြင်မှု စစ်နည်း** — output တွင် `stable softmax([1000, 999, 998]) = [0.665241, 0.244728, 0.090031]` ပါသည်။

## Exercise 3 — logsumexp_identity

**လိုအပ်ချက်** — $\log \sum \exp(z) = m + \log \sum \exp(z - m)$ ကို စစ်ပါ။

**အဆင့်များ**
1. $\operatorname{logsumexp}(z)$ ကို ရေးပါ။
2. $\operatorname{logsumexp}([1000, 999, 998])$ သည် $1000 + \log(1 + e^{-1} + e^{-2}) = 1000.407606$ နှင့်
   tol `1e-9` အတွင်း တူကြောင်း စစ်ပါ။
3. $\operatorname{log\_softmax} = z - \operatorname{logsumexp}(z)$ ကို တွက်၍ `exp` ယူလျှင် sum 1 ဖြစ်ကြောင်း စစ်ပါ။
4. Naive `log(sum(exp(z)))` သည် `OverflowError` ဖြစ်ကြောင်း စစ်ပါ။

**အောင်မြင်မှု စစ်နည်း** — output တွင် `logsumexp([1000, 999, 998]) = 1000.407606` ပါသည်။

## Exercise 4 — kahan_sum

**လိုအပ်ချက်** — Kahan summation ကို တည်ဆောက်၍ naive sum နှင့် နှိုင်းယှဉ်ပါ။

**အဆင့်များ**
1. `naive = sum 0.1` ကို ၁,၀၀၀,၀၀၀ ကြိမ် လုပ်ပါ။
2. Kahan algorithm — `y = x − c; t = total + y; c = (t − total) − y; total = t`။
3. `naive error ≈ 1.33e−6` ဖြစ်ကြောင်း၊ Kahan error `< naive/100` နှင့် `< 1e−12` ဖြစ်ကြောင်း စစ်ပါ။
4. `math.fsum` နှင့်လည်း နှိုင်းယှဉ်ပါ။

**အောင်မြင်မှု စစ်နည်း** — output တွင် `Kahan = 100000.0 (error 0.000e+00); math.fsum = 100000.0` ပါသည်။
