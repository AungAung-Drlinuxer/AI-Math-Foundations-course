# Module 03 — Exercises

Exercise တိုင်းကို ကိုယ်တိုင်ရေးပြီး `python3 modules/03_uncertainty_and_evidence/lab.py` ဖြင့် စစ်ပါ။

## Exercise 1 — categorical_expectation

**လိုအပ်ချက်** — PMF `[0.2, 0.5, 0.3]` ၏ ဂုဏ်သတ္တိများနှင့် expectation/variance ကို စစ်ပါ။

**အဆင့်များ**
1. $p = [0.2, 0.5, 0.3]$ ၏ sum သည် 1.0 ဖြစ်ကြောင်း၊ element အားလုံး ≥ 0 ဖြစ်ကြောင်း စစ်ပါ။
2. `values = [0, 1, 2]` ဖြင့် $E[X] = \sum  x p$ ကို တွက်ပါ — 1.1 စစ်ပါ။
3. $E[X^{2}] = \sum  x^{2} p$ — 1.7 စစ်ပါ။ $\operatorname{Var} = E[X^{2}] - E[X]^{2} = 0.49$ စစ်ပါ။
4. Poisson(λ = 3) ၏ PMF ကို k = 0…29 တွက် တွက်၍ sum ≈ 1၊ mean ≈ 3၊ var ≈ 3 စစ်ပါ။

**အောင်မြင်မှု စစ်နည်း** — output တွင် $\operatorname{Var} = 0.48999999999999977$ နှင့် `Poisson(3): ... mean = 3.000000` ပါသည်။

## Exercise 2 — bayes_posterior

**လိုအပ်ချက်** — rare-disease test ၏ posterior ကို Bayes theorem ဖြင့် တွက်ပါ။

**အဆင့်များ**
1. `prior = 0.01`, `sens = 0.95`, `spec = 0.95`၊ `fpr = 1 − spec` ကို သတ်မှတ်ပါ။
2. `p_pos = sens * prior + fpr * (1 − prior)` — 0.0590 စစ်ပါ။
3. `post = sens * prior / p_pos` — 0.16101694915254236 နှင့် tolerance `1e-9` အတွင်း တူရမည်။
4. ရလဒ်ကို print ပါ။

**အောင်မြင်မှု စစ်နည်း** — output တွင် `P(disease | +) = 0.161017 (≈ 0.1610)` ပါသည်။

## Exercise 3 — monty_hall_enumeration

**လိုအပ်ချက်** — Monty Hall ပြဿနာကို (ကားနေရာ, ရွေးချယ်မှု) တွဲ ၉ ခုဖြင့် enumerate ပါ။

**အဆင့်များ**
1. `car` ကို 0…2၊ `choice` ကို 0…2 ဖြင့် loop နှစ်ဆင့် လုပ်ပါ။
2. Host က ရွေးမထားသည့် တံခါးနှစ်ခုထဲမှ ဆိတ်တံခါးကို ဖွင့်သည်။ `choice == car` ဖြစ်လျှင် ဆိတ်တံခါးနှစ်ခုလုံး ဖြစ်သဖြင့် တစ်ခုကို ရွေးသည်။
3. `switch` သည် ရွေးမထားသည့်၊ မဖွင့်သည့် ကျန်တံခါး ဖြစ်သည်။ Stay နှင့် switch အောင်နှုန်းကို ရေတွက်ပါ။
4. `total == 9`, `wins_stay == 3`, `wins_switch == 6`, `wins_switch / total == 2/3` စစ်ပါ။

**အောင်မြင်မှု စစ်နည်း** — output တွင် `stay wins = 3/9 = 1/3; switch wins = 6/9 = 2/3` ပါသည်။

## Exercise 4 — inverse_cdf_sampling

**လိုအပ်ချက်** — Inverse CDF ဖြင့် exponential(1) မှ နမူနာယူ၍ Monte Carlo ခန့်မှန်းချက်ကို စစ်ပါ။

**အဆင့်များ**
1. `rng = random.Random(42)` နှင့် `n = 4000` ကို သတ်မှတ်ပါ။
2. `samples = [−math.log(1 − rng.random()) for _ in range(n)]` ဖြင့် နမူနာယူပါ။
3. ပျမ်းမျှသည် 1.0 နှင့် tolerance 0.1 အတွင်း၊ variance သည် 1.0 နှင့် tolerance 0.2 အတွင်း စစ်ပါ။
4. $P(X > 2)$ ကို ရေတွက်၍ $e^{-2} \approx  0.1353$ နှင့် tolerance 0.03 အတွင်း စစ်ပါ။

**အောင်မြင်မှု စစ်နည်း** — output တွင် `mean = 1.0122, var = 1.0564 (true 1.0)` ပါသည်။
