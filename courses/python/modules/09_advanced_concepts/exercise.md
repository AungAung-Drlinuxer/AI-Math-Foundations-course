# Module 09 — လေ့ကျင့်ခန်း

လေ့ကျင့်ခန်း တစ်ခုစီကို `solutions` ကို မကြည့်မီ ကိုယ်တိုင် ရေးပါ။
ဖိုင် တစ်ခုတည်းထဲ (`practice.py`) ရေးပြီး `python3 practice.py` ဖြင့် run
နိုင်သည်။ library အပို မလိုအပ်ပါ။

## Exercise 1 — ကိုယ်ပိုင် iterator ရေးခြင်း

`EvenNumbers` class တစ်ခု ရေးပါ။

- `__init__(self, limit)` သည် ထိပ်ဆုံး တန်ဖိုး `limit` ကို လက်ခံရမည်။
- `__iter__` သည် မိမိကိုယ်ကို ပြန်ပေးရမည်။
- `__next__` သည် `0` မှ စပြီး `2` ခြားဖြင့် `limit` မရောက်မီအထိ ထုတ်ရမည်။
- `limit` သို့ ရောက်လျှင် `StopIteration` ကို မြှင့်ရမည်။

`list(EvenNumbers(10))` နှင့် `sum(EvenNumbers(10))` ကို print လုပ်ပါ။

## Exercise 2 — generator ဖြင့် အစုအဖွဲ့ ခွဲခြင်း

`batches(items, size)` generator function တစ်ခု ရေးပါ။

- `items` list ကို `size` အရေအတွက် စီဖြင့် ခွဲပြီး sublist တစ်ခုချင်း
  `yield` လုပ်ရမည်။
- နောက်ဆုံး အစုသည် `size` ထက် ငယ်နိုင်သည်။
- ရလဒ်ကို တစ်ကြိမ်တည်း list အဖြစ် မတည်ဆောက်ရ၊ `yield` ဖြင့်သာ ထုတ်ရမည်။

`batches([1, 2, 3, 4, 5, 6, 7], 3)` ကို `list()` ဖြင့် ပြောင်းပြီး print လုပ်ပါ။

## Exercise 3 — generator expression ဖြင့် ပေါင်းလဒ်

`1` မှ `30` အထိ ကိန်းများထဲမှ စုံကိန်း (`n % 2 == 0`) များ၏ နှစ်ထပ်ကိန်း
ပေါင်းလဒ်ကို generator expression တစ်ကြောင်းတည်းဖြင့် တွက်ပါ။

- list comprehension ကို မသုံးရ။
- ထို generator expression ကို variable တစ်ခုသို့ ပေးပြီး `next()` နှစ်ကြိမ်
  ခေါ်ကာ ပထမ တန်ဖိုး နှစ်ခုကိုလည်း print လုပ်ပါ။

## Exercise 4 — ခေါ်ခြင်းကို မှတ်တမ်းတင်သည့် decorator

`log_calls` decorator တစ်ခု ရေးပါ။

- မူလ function ကို ခေါ်မီ function အမည်နှင့် positional argument များကို print
  လုပ်ရမည်။
- မူလ function ၏ ရလဒ်ကို print လုပ်ပြီး ထို ရလဒ်ကို ပြန်ပေးရမည်။
- `functools.wraps` ကို သုံးရမည်။

`multiply(a, b)` function ကို decorator တပ်ပြီး `multiply(3, 4)` နှင့်
`multiply.__name__` ကို print လုပ်ပါ။

## Exercise 5 — ထပ်ကြိုးစားသည့် decorator

`retry(times)` decorator ရေးပါ။

- `times` ကြိမ်အထိ မူလ function ကို ခေါ်ရမည်။
- `ValueError` ဖြစ်လျှင် ထို ကြိုးစားမှုကို မှတ်တမ်းတင်ပြီး နောက်တစ်ကြိမ်
  ထပ်ခေါ်ရမည်။
- ကြိုးစားမှု အားလုံး မအောင်လျှင် နောက်ဆုံး exception ကို ပြန်မြှင့်ရမည်။
- အောင်မြင်လျှင် ရလဒ်ကို ချက်ချင်း ပြန်ပေးရမည်။

တစ်ကြိမ်စီတွင် `ValueError` မြှင့်ပြီး တတိယအကြိမ်တွင် အောင်မြင်သည့် function
တစ်ခုဖြင့် စမ်းသပ်ပါ။

## Exercise 6 — decorator နှစ်ခု ထပ်ခြင်း

`memoize` နှင့် `count_calls` decorator နှစ်ခု ရေးပါ။

- `memoize` သည် argument တူသည့် ခေါ်ခြင်းကို ထပ်မတွက်ဘဲ cache မှ ပြန်ပေးရမည်။
- `count_calls` သည် wrapper တွင် `calls` attribute ထည့်ပြီး ခေါ်တိုင်း တိုးရမည်။
- `count_calls` ကို အပေါ်ဆုံး၊ `memoize` ကို အောက်တွင် ထားပြီး `slow_double`
  function ကို တပ်ပါ။

`slow_double(5)`, `slow_double(5)`, `slow_double(7)` ကို ခေါ်ပြီး
`slow_double.calls` ကို print လုပ်ပါ။
