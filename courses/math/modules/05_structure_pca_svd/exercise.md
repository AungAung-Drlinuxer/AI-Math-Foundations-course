# Module 05 — Exercises

Exercise တိုင်းကို ကိုယ်တိုင်ရေးပြီး `python3 modules/05_structure_pca_svd/lab.py` ဖြင့် စစ်ပါ။

## Exercise 1 — center_and_covariance

**လိုအပ်ချက်** — `data = [(1,2), (3,4), (5,7), (7,8)]` ၏ mean နှင့် covariance matrix ကို တွက်ပါ။

**အဆင့်များ**
1. `xs`, `ys` column များ၏ mean ကို တွက်ပါ — 4.0 နှင့် 5.25 စစ်ပါ။
2. `C[a][b] = Σ (X[i][a] − mean_a)(X[i][b] − mean_b) / (n − 1)` ကို တွက်ပါ — $[[20/3, 7], [7, 22.75/3]]$ စစ်ပါ။
3. Diagonal နှစ်ခုလုံး အပေါင်းကိန်းဖြစ်ကြောင်း၊ matrix symmetric ဖြစ်ကြောင်း စစ်ပါ။
4. $corr = cxy / \sqrt{cxx \cdot  cyy}$ ကို တွက်ပါ — `0.984495` စစ်ပါ။

**အောင်မြင်မှု စစ်နည်း** — output တွင် `mean = (4.0, 5.25); cov = [[6.6667, 7.0000], [7.0000, 7.5833]]` ပါသည်။

## Exercise 2 — power_iteration

**လိုအပ်ချက်** — $A = [[4, 1], [1, 3]]$ ၏ top eigenpair ကို power iteration ဖြင့် ရှာပါ။

**အဆင့်များ**
1. $v = [1.0, 0.0]$ မှစပါ။
2. ၂၀၀ ကြိမ်တိုင်တွင် $w = A v$, $v = w / \| w\|$၊ နောက်ဆုံးတွင် $\lambda = v^{T} A v$ ကို တွက်ပါ။
3. $\lambda$ သည် $(7 + \sqrt{5})/2 = 4.618034$ နှင့် tolerance `1e-6` အတွင်း တူရမည်။
4. `A v == λ v` နှင့် `‖v‖ == 1` စစ်ပါ။ $\lambda_{1} + \lambda_{2} = \operatorname{trace} = 7$ စစ်ပါ။

**အောင်မြင်မှု စစ်နည်း** — output တွင် `dominant eigenvalue = 4.618034` ပါသည်။

## Exercise 3 — pca_projection

**လိုအပ်ချက်** — exercise 1 ၏ data ကို PC1 ပေါ်သို့ project ၍ variance အချိုးကို တွက်ပါ။

**အဆင့်များ**
1. Covariance matrix $C$ ကို တည်ဆောက်ပါ။
2. Power iteration ဖြင့် $v$ (PC1) နှင့် $\lambda_{1}$ ကို ရယူပါ။
3. `total = cxx + cyy` နှင့် `ratio = λ₁ / total` ကို တွက်ပါ — `ratio > 0.80` စစ်ပါ။
4. Score များမှ projected variance ကို တိုက်ရိုက်တွက်၍ $\lambda_{1}$ နှင့် တူကြောင်း စစ်ပါ။

**အောင်မြင်မှု စစ်နည်း** — output တွင် `99.23% of total (> 80%)` ပါသည်။

## Exercise 4 — svd_rank_one

**လိုအပ်ချက်** — $A = u v^{T}$ (rank-1) အတွက် singular value တစ်ခုသာ ရှိကြောင်း စစ်ပါ။

**အဆင့်များ**
1. $u = [1, 2]$, $v = [3, 1]$ ဖြင့် $A = [[3, 1], [6, 2]]$ တည်ဆောက်ပါ။
2. `det(A) == 0` ဖြစ်ကြောင်း (rank 1) စစ်ပါ။
3. $A^{T}A$ ပေါ်တွင် power iteration လုပ်၍ $\sigma_{1} = \sqrt{50} = 7.071068$ စစ်ပါ။
4. $U \Sigma V^{T}$ ကို singular triple တစ်ခုတည်းဖြင့် ပြန်တည်ဆောက်၍ error `< 1e-9` စစ်ပါ။

**အောင်မြင်မှု စစ်နည်း** — output တွင် `σ1 = 7.071068 (= √50), σ2 = 0` နှင့် `reconstruction error = 9.93e-16` ပါသည်။
