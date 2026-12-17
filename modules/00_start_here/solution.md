# Module 00 — Solutions

အောက်ပါ output များသည် `python3 modules/00_start_here/lab.py` ၏ တကယ် run ရလဒ်များ ဖြစ်သည်။
Snippet တိုင်းသည် သီးသန့် run ၍ ရသည့် ရလဒ်နှင့် အတူ ပြထားသည်။

## Exercise 1 — sigma_sum

`Σ_{i=1}^{n} i` ကို `for` loop ဖြင့် ပေါင်းပြီး `n(n + 1) // 2` ဖြင့် တိုက်စစ်သည်။

```python
def sigma(n):
    total = 0
    for i in range(1, n + 1):
        total += i
    return total

for n in (10, 100):
    loop_value = sigma(n)
    formula = n * (n + 1) // 2
    assert loop_value == formula
    print(f"Sigma i (i=1..{n}) = {loop_value}  (formula n(n+1)/2 = {formula})")
```

Run ရလဒ် —

```
Sigma i (i=1..10) = 55  (formula n(n+1)/2 = 55)
Sigma i (i=1..100) = 5050  (formula n(n+1)/2 = 5050)
```

`range(1, n + 1)` သည် `1` မှ `n` အထိ ပေးသဖြင့် သင်္ချာ၏ `i = 1 … n` နှင့် တိတိကျကျ တူသည်။

## Exercise 2 — function_and_graph

Function table ကို list comprehension ဖြင့် တည်ဆောက်ပြီး slope ကို နှစ်မှတ်အကြား ပြောင်းလဲမှုနှုန်းဖြင့် တွက်သည်။

```python
def f(x):
    return 2 * x + 1

table = [(x, f(x)) for x in range(4)]
print("function table f(x) = 2x + 1:", table)
slope = (f(3) - f(1)) / (3 - 1)
intercept = f(0)
assert abs(slope - 2.0) < 1e-12 and intercept == 1
print(f"slope = {slope}, y-intercept = {intercept}")
```

Run ရလဒ် —

```
function table f(x) = 2x + 1: [(0, 1), (1, 3), (2, 5), (3, 7)]
slope = 2.0, y-intercept = 1
```

## Exercise 3 — log_and_exp

Logarithm ၏ ထုတ်ကုန်ကို ပေါင်းခြင်းသို့ ပြောင်းသည့် ဂုဏ်သတ္တိနှင့် `exp(log x) = x` ကို စစ်သည်။

```python
import math
assert math.log2(8) == 3.0
a, b = 6.0, 7.0
lhs, rhs = math.log(a * b), math.log(a) + math.log(b)
assert abs(lhs - rhs) < 1e-12
x = 5.0
assert abs(math.exp(math.log(x)) - x) < 1e-12
print(f"log2(8) = {math.log2(8)}, log(6*7) = {lhs:.6f} = log 6 + log 7")
print(f"exp(log(5)) = {math.exp(math.log(x)):.6f}")
```

Run ရလဒ် —

```
log2(8) = 3.0, log(6*7) = 3.737670 = log 6 + log 7
exp(log(5)) = 5.000000
```

`math.log` သည် base e (ln) ဖြစ်သဖြင့် `ln 42 ≈ 3.737670` ရသည်။

## Exercise 4 — python_lists

List comprehension နှင့် `for` loop သည် ရလဒ်တူကြောင်းနှင့် sum/mean ကို စစ်သည်။

```python
squares = [x * x for x in range(1, 6)]
manual = []
for x in range(1, 6):
    manual.append(x * x)
assert squares == manual == [1, 4, 9, 16, 25]
total = 0
for v in squares:
    total += v
mean = total / len(squares)
assert mean == sum(squares) / len(squares) == 11.0
print(f"squares = {squares}, sum = {total}, mean = {mean}")
```

Run ရလဒ် —

```
squares = [1, 4, 9, 16, 25], sum = 55, mean = 11.0
```

`sum(squares) = 55` ဖြစ်ပြီး အဖွဲ့ဝင် ၅ ခု ရှိသဖြင့် mean သည် `55 / 5 = 11.0` ဖြစ်သည်။
