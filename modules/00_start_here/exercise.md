# Module 00 — Exercises

Exercise တိုင်းကို ကိုယ်တိုင်ရေးပြီး `python3 modules/00_start_here/lab.py` ဖြင့် စစ်ပါ။

## Exercise 1 — sigma_sum

**လိုအပ်ချက်** — `Σ_{i=1}^{n} i` ကို `for` loop ဖြင့် တွက်ပြီး formula `n(n + 1) // 2` နှင့် တိုက်စစ်ပါ။

**အဆင့်များ**
1. `sigma(n)` function တစ်ခု ရေးပါ။ `total = 0` မှ စ၍ `for i in range(1, n + 1): total += i` ဖြင့် ပေါင်းပါ။
2. `n = 10` နှင့် `n = 100` အတွက် loop ရလဒ်နှင့် formula ရလဒ်ကို နှိုင်းယှဉ်ပါ။
3. ရလဒ်နှစ်ခုကို print ပါ။

**အောင်မြင်မှု စစ်နည်း** — `sigma(10) == 55`, `sigma(100) == 5050` ဖြစ်ပြီး `assert` မကျရ။

## Exercise 2 — function_and_graph

**လိုအပ်ချက်** — `f(x) = 2x + 1` အတွက် function table တစ်ခု ထုတ်ပြီး slope နှင့် y-intercept ကို ရှာပါ။

**အဆင့်များ**
1. `f(x)` function ကို သတ်မှတ်ပါ။
2. `x = 0, 1, 2, 3` အတွက် `(x, f(x))` tuple များ၏ list ကို list comprehension ဖြင့် တည်ဆောက်ပါ။
3. `slope = (f(3) − f(1)) / (3 − 1)` ကို တွက်ပါ။ `intercept = f(0)` ကို ယူပါ။
4. slope = 2.0 နှင့် intercept = 1 ဖြစ်ကြောင်း စစ်ပါ။

**အောင်မြင်မှု စစ်နည်း** — table သည် `[(0, 1), (1, 3), (2, 5), (3, 7)]` ဖြစ်ပြီး `slope == 2.0`, `intercept == 1` ဖြစ်သည်။

## Exercise 3 — log_and_exp

**လိုအပ်ချက်** — logarithm နှင့် exponential ၏ ဂုဏ်သတ္တိ ၃ ခုကို code ဖြင့် စစ်ပါ။

**အဆင့်များ**
1. `math.log2(8) == 3.0` ဖြစ်ကြောင်း assert ပါ။
2. `a = 6.0`, `b = 7.0` အတွက် `math.log(a * b)` နှင့် `math.log(a) + math.log(b)` ကို tolerance `1e-12` ဖြင့် နှိုင်းယှဉ်ပါ။
3. `math.exp(math.log(5.0))` သည် 5.0 နှင့် tolerance `1e-12` အတွင်း တူကြောင်း စစ်ပါ။
4. ရလဒ်များကို print ပါ။

**အောင်မြင်မှု စစ်နည်း** — သုံးခုလုံး ဖြတ်ပြီး `[OK] exercise_3` လိုင်း ထွက်သည်။

## Exercise 4 — python_lists

**လိုအပ်ချက်** — list comprehension နှင့် `for` loop သည် တူညီသော ရလဒ် ပေးကြောင်း စစ်ပါ။

**အဆင့်များ**
1. `squares = [x * x for x in range(1, 6)]` ကို ရေးပါ။
2. `for` loop ဖြင့် `manual` list တူညီအောင် တည်ဆောက်ပါ။
3. `squares == manual == [1, 4, 9, 16, 25]` ဖြစ်ကြောင်း စစ်ပါ။
4. `squares` ၏ sum နှင့် mean ကို လက်နှင့်တွက်ထားသည့် 55 နှင့် 11.0 နှင့် နှိုင်းယှဉ်ပါ။

**အောင်မြင်မှု စစ်နည်း** — `squares == [1, 4, 9, 16, 25]`, `sum == 55`, `mean == 11.0` ဖြစ်သည်။
