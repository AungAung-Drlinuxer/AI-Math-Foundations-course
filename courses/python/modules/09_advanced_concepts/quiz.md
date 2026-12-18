# Module 09 — Quiz

မေးခွန်း 6 ခု။ ရွေးချယ်စရာ 4 ခုစီ။ အဖြေမှန်နှင့် ရှင်းလင်းချက်ကို အောက်တွင် ဖော်ပြထားသည်။

**မေးခွန်း 1။** အောက်ပါ code သည် မည်သည့် output ကို ထုတ်သနည်း။

```python
def squares(n):
    for i in range(n):
        yield i * i

gen = squares(4)
print(next(gen), next(gen), list(gen))
```

- A. `0 1 [0, 1, 4, 9]`
- B. `0 1 [4, 9]`
- C. `0 4 [1, 9]`
- D. `[0, 1, 4, 9] 0 1`

**အဖြေ — B။** `next(gen)` ပထမအကြိမ်က `0` ကို ပေးပြီး ဒုတိယအကြိမ်က `1` ကို ပေးသည်။ ထို့နောက် `list(gen)` က ကျန်ရှိသည့် `[4, 9]` ကိုသာ ဆွဲထုတ်သည်။ generator သည် ရပ်ထားသည့် နေရာမှ ဆက်လုပ်သဖြင့် အစမှ ပြန်မစပါ။

**မေးခွန်း 2။** အောက်ပါ code သည် မည်သည့် output ကို ထုတ်သနည်း။

```python
it = iter([1, 2])
print(list(it), list(it))
```

- A. `[1, 2] [1, 2]`
- B. `[1, 2] [2]`
- C. `[1, 2] []`
- D. `[] [1, 2]`

**အဖြေ — C။** iterator သည် တစ်ကြိမ်သာ ဖြတ်သန်းနိုင်သည်။ ပထမ `list(it)` က တန်ဖိုးအားလုံး ဆွဲထုတ်ပြီး ကုန်သွားသဖြင့် ဒုတိယအကြိမ်တွင် list အလွတ် ရသည်။

**မေးခွန်း 3။** `@trace` ဟူသည့် လိုင်းသည် `def add(a, b):` အပေါ်တွင် ရှိလျှင် မည်သည့် code နှင့် ညီသနည်း။

- A. `add = trace(add)`
- B. `trace = add(trace)`
- C. `add = add(trace)`
- D. `trace = trace(add)`

**အဖြေ — A။** `@trace` သည် module load သည့်အခါ `add = trace(add)` အဖြစ် ဖတ်သည်။ မူလ `add` ကို `trace` ထဲ ပို့ပြီး ပြန်ရသည့် `wrapper` ကို `add` အမည်ဖြင့် သိမ်းထားသည်။

**မေးခွန်း 4။** decorator ရေးရာတွင် `functools.wraps` မသုံးလျှင် decorate ခံသည့် function ၏ `__name__` သည် မည်သို့ ဖြစ်လာသနည်း။

- A. `add`
- B. `trace`
- C. `None`
- D. `wrapper`

**အဖြေ — D။** `functools.wraps` မပါလျှင် metadata မကူးဘဲ `__name__` သည် wrapper function ၏ အမည်ဖြစ်သည့် `wrapper` ဖြစ်လာသည်။ `functools.wraps` ထည့်မှ `add` ကို ပြန်ရသည်။

**မေးခွန်း 5။** အောက်ပါ code သည် မည်သည့် စာသားကို ပထမဆုံး print လုပ်သနည်း။

```python
@first
@second
def work():
    print("work body")
    return 1

work()
```

- A. `second: before`
- B. `first: before`
- C. `work body`
- D. `first: after`

**အဖြေ — B။** `@first` က `@second` အပေါ်တွင် ရှိသဖြင့် `work = first(second(work))` ဖြစ်သည်။ ခေါ်သည့်အခါ အပေါ်ဆုံး decorator ၏ wrapper က အပြင်ဆုံးတွင် run သဖြင့် `first: before` က အရင် ထွက်သည်။

**မေးခွန်း 6။** lab ၏ `memoize` decorator ဖြင့် `fib(12)` ကို ခေါ်လျှင် မူလ `fib` function သည် အမှန်တကယ် မည်သည့် အရေအတွက် run သနည်း။

- A. 12
- B. 144
- C. 13
- D. 1

**အဖြေ — C။** `fib(12)` ၏ ရလဒ်သည် `144` ဖြစ်သည်။ memoize ရှိသဖြင့် တန်ဖိုး တစ်ခုစီကို တစ်ကြိမ်သာ တွက်သည်။ `0` မှ `12` အထိ တန်ဖိုး 13 ခုအတွက် မူလ function ကို 13 ကြိမ်သာ ခေါ်သည်။
