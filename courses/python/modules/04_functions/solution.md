# Module 04 — အဖြေများ (Functions)

## Exercise 1 — default argument ဖြင့် အတိုးတွက်ချက်ခြင်း

```python
def exercise_1(principal, rate=0.05, years=1):
    """အတိုးနှုန်းဖြင့် ရရှိမည့် ငွေပမာဏကို ဒဿမ နှစ်နေရာအထိ ပြန်ပေးသည်။"""
    return round(principal * (1 + rate) ** years, 2)
```

default တန်ဖိုး ပါသည့် parameter နှစ်ခုသည် နောက်ဆုံးတွင် ရှိသည်။
ခေါ်သည့်အခါ `rate` ကို ချန်လှပ်ပြီး `years` ကို keyword ဖြင့်
ပေးနိုင်သည်။ `round()` သည် float ကို ဒဿမ နှစ်နေရာအထိ ဖြတ်သည်။

```python
print(exercise_1(1000))
# → 1050.0
print(exercise_1(1000, years=2))
# → 1102.5
print(exercise_1(1000, 0.1, 2))
# → 1210.0
```

## Exercise 2 — `*args` ဖြင့် စာရင်း အကျဉ်းချုပ်

```python
def exercise_2(*values):
    """ကိန်းများကို အရေအတွက်၊ ပေါင်းလဒ် နှင့် ပျမ်းမျှအဖြစ် စုစည်းသည်။"""
    count = len(values)
    total = sum(values)
    mean = round(total / count, 2) if count else 0.0
    return {"count": count, "total": total, "mean": mean}
```

`*values` သည် ပေးလိုက်သည့် positional argument အားလုံးကို tuple အဖြစ်
စုယူသည်။ `len()` နှင့် `sum()` သည် tuple တွင်လည်း အလုပ်လုပ်သည်။
အရေအတွက် သုည ဖြစ်လျှင် သုညဖြင့် စားခြင်း မဖြစ်စေရန် `if count`
ဖြင့် ကာကွယ်ထားသည်။ ဤနေရာတွင် `0.0` ကို သတ်မှတ်ထားသဖြင့်
ရလဒ် အမျိုးအစား တူညီနေသည်။

```python
print(exercise_2(4, 8, 6))
# → {'count': 3, 'total': 18, 'mean': 6.0}
print(exercise_2())
# → {'count': 0, 'total': 0, 'mean': 0.0}
```

## Exercise 3 — `**kwargs` ဖြင့် အညွှန်း တည်ဆောက်ခြင်း

```python
def exercise_3(**fields):
    """keyword argument များကို အက္ခရာ အစီအစဉ်ဖြင့် 'key=value' အဖြစ် ရေးသည်။"""
    return ", ".join(f"{key}={value}" for key, value in sorted(fields.items()))
```

`**fields` သည် keyword argument အားလုံးကို dict အဖြစ် စုယူသည်။
`sorted(fields.items())` သည် `(key, value)` အတွဲများကို key အစီအစဉ်ဖြင့်
စီသည်။ generator expression ဖြင့် စာသား တစ်ခုစီကို ဖန်တီးပြီး
`", ".join(...)` ဖြင့် ချိတ်သည်။ dict အလွတ် ဖြစ်လျှင် join သည်
စာသား အလွတ်ကို ပြန်ပေးသည်။

```python
print(exercise_3(name="Aung", role="dev"))
# → name=Aung, role=dev
print(repr(exercise_3()))
# → ''
```

## Exercise 4 — `sorted(key=...)` ဖြင့် စကားလုံး စီခြင်း

```python
def exercise_4(words):
    """စကားလုံးများကို အရှည်၊ ထို့နောက် စာလုံး အသေး အစီအစဉ်ဖြင့် စီသည်။"""
    return sorted(words, key=lambda word: (len(word), word.lower()))
```

`sorted()` သည် မူရင်း list ကို မပြောင်းဘဲ list အသစ် ပြန်ပေးသည်။
key function သည် tuple တစ်ခုကို ပြန်ပေးသဖြင့် Python သည် ပထမ
အချက်ဖြင့် စီပြီး တူညီလျှင် ဒုတိယ အချက်ဖြင့် ဆက်စီသည်။ ဤသို့
အဆင့်ဆင့် နှိုင်းယှဉ်ခြင်းကို tuple comparison ဟု ခေါ်သည်။

```python
print(exercise_4(["Berry", "fig", "Apple", "kiwi"]))
# → ['fig', 'kiwi', 'Apple', 'Berry']
print(exercise_4([]))
# → []
```

## Exercise 5 — `map()` နှင့် `filter()` ကို ဆက်တွဲခြင်း

```python
def exercise_5(values):
    """ကိန်းတစ်ခုစီကို နှစ်ထပ်ကိန်းတင်ပြီး 9 ထက် ကြီးသည့် ရလဒ်များ ထားသည်။"""
    squares = map(lambda value: value * value, values)
    return list(filter(lambda square: square > 9, squares))
```

`map()` သည် iterator ပြန်ပေးသဖြင့် `filter()` သို့ တိုက်ရိုက် ပို့နိုင်သည်။
ကြားတွင် `list()` မလိုအပ်ပါ။ `filter()` ၏ ရလဒ်ကို နောက်ဆုံးတွင်
`list()` ဖြင့် ပြောင်းသည်။ ဤပုံစံသည် loop နှစ်ခု ရေးရမည့် အလုပ်ကို
function နှစ်ခု ဆက်တွဲခြင်းဖြင့် ဖြေရှင်းသည်။

```python
print(exercise_5([1, 2, 3, 4, 5]))
# → [16, 25]
print(exercise_5([]))
# → []
```

## Exercise 6 — စကားဝှက် စစ်ဆေးသည့် function

```python
_PASSWORD_RULES = (
    ("length", lambda text: len(text) >= 8),
    ("digit", lambda text: any(char.isdigit() for char in text)),
    ("lower", lambda text: any(char.islower() for char in text)),
    ("upper", lambda text: any(char.isupper() for char in text)),
)


def exercise_6(password):
    """စည်းမျဉ်း လေးခုကို စစ်ပြီး မပြည့်မီသည့် အမည်များကို ပြန်ပေးသည်။"""
    missing = [name for name, rule in _PASSWORD_RULES if not rule(password)]
    return {"ok": not missing, "missing": missing}
```

စည်းမျဉ်း တစ်ခုစီကို အမည် နှင့် lambda အတွဲအဖြစ် tuple ထဲတွင် ထားသည်။
ဤသို့ ထားခြင်းဖြင့် စည်းမျဉ်း အသစ် ထည့်ရန် tuple ထဲတွင် တစ်လိုင်း
ထပ်ထည့်ရုံဖြစ်သည်။ list comprehension သည် မပြည့်မီသည့် အမည်များကို
အစီအစဉ်အတိုင်း စုသည်။ `not missing` သည် list အလွတ် ဖြစ်လျှင်
`True` ဖြစ်သဖြင့် `"ok"` ကို တိုက်ရိုက် တွက်နိုင်သည်။

```python
print(exercise_6("Str0ngPwd"))
# → {'ok': True, 'missing': []}
print(exercise_6("weak"))
# → {'ok': False, 'missing': ['length', 'digit', 'upper']}
```
