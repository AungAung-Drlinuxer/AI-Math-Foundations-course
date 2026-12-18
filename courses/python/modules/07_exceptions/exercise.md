# လေ့ကျင့်ခန်း — Module 07 (Exception Handling)

လေ့ကျင့်ခန်း တစ်ခုစီကို `modules/07_exceptions/lab.py` ထဲတွင်
`exercise_1` … `exercise_6` အမည်ဖြင့် ရေးပါ။ စမ်းသပ်မှု အောင်မြင်လျှင်
`PASS [EX_n] ...` ကို print လုပ်ပြီး မအောင်မြင်လျှင် `AssertionError`
မြှင့်တင်ပါ။ standard library သာ သုံးရမည်။

## Exercise 1 — စာသားမှ ဂဏန်းသို့ ဘေးကင်းစွာ ပြောင်းခြင်း

**EX_1**

`safe_int(raw)` ဟူသည့် function ကို ရေးပါ။ ၎င်းသည် `raw` ကို `int` အဖြစ်
ပြောင်းရန် ကြိုးစားရမည်။

လိုအပ်ချက်များ —

- ပြောင်းလဲမှု အောင်မြင်လျှင် ရရှိသည့် `int` ကို ပြန်ပေးရမည်။
- `ValueError` ဖြစ်ပေါ်လျှင် `None` ကို ပြန်ပေးရမည်။
- `TypeError` ကို မဖမ်းရ — ၎င်းသည် ခေါ်သူ၏ bug ဖြစ်သဖြင့် အပြင်သို့
  ပျံ့ခွင့် ပြုရမည်။
- ပတ်လည် နေရာလွတ် (space) ပါလျှင် `int` က ကိုယ်တိုင် ဖြတ်တောက်
  ပေးသဖြင့် ထပ်မံ မလုပ်ရ။

စမ်းသပ်ရမည့် တန်ဖိုးများ — `"42"` → `42`၊ `"4.2"` → `None`၊ `" 7 "` →
`7`၊ `None` → `TypeError`။

မျှော်လင့်ရသည့် output —

```text
PASS [EX_1] ValueError only, TypeError propagates
```

## Exercise 2 — try/except/else/finally ၏ အစီအစဉ်

**EX_2**

`divide(a, b)` ဟူသည့် function ကို ရေးပါ။ ၎င်းသည် `(value, stages)` ဟူသည့်
tuple ကို ပြန်ပေးရမည်။ `stages` သည် လုပ်ဆောင်ခဲ့သည့် block အမည်များ၏
စာရင်း ဖြစ်သည်။

လိုအပ်ချက်များ —

- `try` စတင်သည်နှင့် `"try"` ကို စာရင်းထဲ ထည့်ရမည်။
- သုညဖြင့် စားလျှင် `"except:ZeroDivisionError"` ကို ထည့်ပြီး
  `value` ကို `None` ထားရမည်။
- အောင်မြင်လျှင် `"else"` ကို ထည့်ရမည်။
- `finally` တွင် `"finally"` ကို အမြဲ ထည့်ရမည်။ `finally` ထဲတွင်
  `return` မထည့်ရ။

စမ်းသပ်ရမည့် တန်ဖိုးများ — `divide(10, 4)` → `(2.5, ["try", "else",
"finally"])`၊ `divide(1, 0)` → `(None, ["try", "except:ZeroDivisionError",
"finally"])`။

မျှော်လင့်ရသည့် output —

```text
PASS [EX_2] try -> else/finally ordering
```

## Exercise 3 — exception အမျိုးအစား ခွဲခြားခြင်း

**EX_3**

`classify(raw)` ဟူသည့် function ကို ရေးပါ။ ၎င်းသည် စာသားတစ်ခုကို
`"int"`၊ `"float"` သို့မဟုတ် `"text"` အဖြစ် ခွဲခြားရမည်။

လိုအပ်ချက်များ —

- အရင် `int(raw)` ကို ကြိုးစားရမည်။ အောင်မြင်လျှင် `"int"` ပြန်ပေးရမည်။
- `ValueError` ဖြစ်လျှင် `float(raw)` ကို ကြိုးစားရမည်။ အောင်မြင်လျှင်
  `"float"` ပြန်ပေးရမည်။
- ထိုမှလည်း `ValueError` ဖြစ်လျှင် `"text"` ပြန်ပေးရမည်။
- `except` block များကို အစဉ်လိုက် စစ်သည့် အပြုအမူကို အသုံးချရမည်။
  `try` တစ်ခုတည်းတွင် `except ValueError` နှစ်ခု မထည့်ရ။

စမ်းသပ်ရမည့် တန်ဖိုးများ — `"10"` → `"int"`၊ `"2.5"` → `"float"`၊
`"1e3"` → `"float"`၊ `"abc"` → `"text"`။

မျှော်လင့်ရသည့် output —

```text
PASS [EX_3] int / float / text classification
```

## Exercise 4 — custom exception အဆင့်ဆင့်

**EX_4**

`AppError`၊ `InvalidInput` နှင့် `NotFound` ဟူသည့် exception class သုံးခုကို
ရေးပါ။

လိုအပ်ချက်များ —

- `AppError` သည် `Exception` မှ ဆင်းသက်ရမည်။
- `InvalidInput(field, message)` သည် `AppError` မှ ဆင်းသက်ပြီး
  `super().__init__` ကို `"<field>: <message>"` ဖြင့် ခေါ်ရမည်။
  `self.field` ကို သိမ်းထားရမည်။
- `NotFound(key)` သည် `AppError` မှ ဆင်းသက်ပြီး `"missing key: <key>"`
  ကို သတင်းစကား အဖြစ် ထားရမည်။ `self.key` ကို သိမ်းထားရမည်။
- `except InvalidInput` ကို `except AppError` အပေါ်တွင် ထားရမည်။
  မဟုတ်လျှင် ဒုတိယ block သို့ မရောက်တော့ပါ။
- `"missing"` ဟူသည့် အမည်ဖြင့် ခေါ်လျှင် `NotFound` ဖြစ်ပြီး
  `"bad"` ဖြင့် ခေါ်လျှင် `InvalidInput` ဖြစ်ရမည်။

မျှော်လင့်ရသည့် output —

```text
PASS [EX_4] hierarchy: NotFound and InvalidInput under AppError
```

## Exercise 5 — exception chaining

**EX_5**

`load_level(raw)` ဟူသည့် function ကို ရေးပါ။ ၎င်းသည် အဆင့်တန်ဖိုး
(၁ နှင့် အထက်) ကို ပြန်ပေးရမည်။

လိုအပ်ချက်များ —

- `int(raw)` က `ValueError` မြှင့်တင်လျှင် `InvalidInput("level", ...)`
  ကို `from exc` ဖြင့် မြှင့်တင်ရမည်။
- တန်ဖိုး `1` ထက် နည်းလျှင် `InvalidInput("level", ...)` ကို
  အကြောင်းရင်း မပါဘဲ မြှင့်တင်ရမည်။
- ဖမ်းသည့် နေရာတွင် `exc.__cause__` သည် `ValueError` ဖြစ်ကြောင်း
  စစ်ရမည်။ ဒုတိယ အခြေအနေတွင် `__cause__` သည် `None` ဖြစ်ရမည်။

စမ်းသပ်ရမည့် တန်ဖိုးများ — `load_level("x")` → `InvalidInput`၊
`load_level("0")` → `InvalidInput`၊ `load_level("3")` → `3`။

မျှော်လင့်ရသည့် output —

```text
PASS [EX_5] cause preserved, second raise has no cause
```

## Exercise 6 — validator နှင့် finally

**EX_6**

`validate(record)` ဟူသည့် function ကို ရေးပါ။ ၎င်းသည် dict တစ်ခုကို
စစ်ဆေးပြီး အမှား အားလုံးကို စုစည်းရမည်။

လိုအပ်ချက်များ —

- `ValidationReport(errors)` ဟူသည့် `AppError` ဆင်းသက် class ကို ရေးပါ။
  `self.errors` တွင် tuple အဖြစ် သိမ်းထားရမည်။
- `name` မရှိ၊ ဗလာ သို့မဟုတ် `str` မဟုတ်လျှင် `"name: required"` ကို
  ထည့်ရမည်။
- `quantity` ကို `int` အဖြစ် မပြောင်းနိုင်လျှင်
  `"quantity: integer required"` ကို ထည့်ရမည်။
- `quantity` သည် သုည သို့မဟုတ် အနုတ်ဖြစ်လျှင်
  `"quantity: must be positive"` ကို ထည့်ရမည်။
- အမှား တစ်ခုအထက် ရှိလျှင် `ValidationReport` ကို မြှင့်တင်ရမည်။
- အမှား မရှိလျှင် `True` ပြန်ပေးရမည်။
- `finally` block တွင် စစ်ဆေးမှု အရေအတွက် ကို တိုးရမည်။ ထို
  အရေအတွက်သည် မြှင့်တင်မှု ဖြစ်သည့်အခါတွင်လည်း တိုးရမည်။

စမ်းသပ်ရမည့် တန်ဖိုးများ — `{"name": "", "quantity": "x"}` →
`("name: required", "quantity: integer required")`၊
`{"name": "pen", "quantity": "0"}` → `("quantity: must be positive",)`၊
`{"name": "pen", "quantity": "3"}` → `True`။

မျှော်လင့်ရသည့် output —

```text
PASS [EX_6] aggregated errors and finally counter
```
