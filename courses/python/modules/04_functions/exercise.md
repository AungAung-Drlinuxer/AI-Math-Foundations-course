# Module 04 — လေ့ကျင့်ခန်းများ (Functions)

အောက်ပါ လေ့ကျင့်ခန်း ခြောက်ခုကို `modules/04_functions/lab.py` တွင်
`exercise_1` မှ `exercise_6` အထိ function အဖြစ် ရေးပါ။ function တစ်ခုစီတွင်
docstring ထည့်ရမည်။ ရလဒ်ကို `print` မဟုတ်ဘဲ `return` ဖြင့် ပြန်ပေးရမည်။

## Exercise 1 — default argument ဖြင့် အတိုးတွက်ချက်ခြင်း

`exercise_1(principal, rate=0.05, years=1)` ကို ရေးပါ။ မူလငွေ `principal`
ကို နှစ်စဉ် အတိုးနှုန်း `rate` ဖြင့် `years` နှစ် ထားလျှင် ရရှိမည့်
ငွေပမာဏကို `principal * (1 + rate) ** years` ဖြင့် တွက်ပြီး ဒဿမ
နှစ်နေရာအထိ round လုပ်ရမည်။

လိုအပ်ချက်

- `rate` နှင့် `years` တွင် default တန်ဖိုး ရှိရမည်။
- keyword argument ဖြင့် ခေါ်လျှင်လည်း အလုပ်လုပ်ရမည်။

```python
exercise_1(1000)
# → 1050.0
exercise_1(1000, years=2)
# → 1102.5
exercise_1(1000, 0.1, 2)
# → 1210.0
```

## Exercise 2 — `*args` ဖြင့် စာရင်း အကျဉ်းချုပ်

`exercise_2(*values)` ကို ရေးပါ။ ပေးလိုက်သည့် ကိန်းအားလုံး၏ အရေအတွက်၊
ပေါင်းလဒ် နှင့် ပျမ်းမျှကို အောက်ပါ dict အဖြစ် ပြန်ပေးရမည်။

- `"count"` — အရေအတွက် (int)
- `"total"` — ပေါင်းလဒ်
- `"mean"` — ပျမ်းမျှ (ဒဿမ နှစ်နေရာအထိ round)

argument တစ်ခုမျှ မပေးလျှင် key သုံးခုလုံး သုည ဖြစ်သည့် dict ပြန်ပေးရမည်။
သုညဖြင့် စားခြင်း မဖြစ်စေရန် အရေအတွက် သုည ဖြစ်သည့် အခြေအနေကို
သီးခြား စစ်ရမည်။

```python
exercise_2(4, 8, 6)
# → {'count': 3, 'total': 18, 'mean': 6.0}
exercise_2()
# → {'count': 0, 'total': 0, 'mean': 0.0}
```

## Exercise 3 — `**kwargs` ဖြင့် အညွှန်း တည်ဆောက်ခြင်း

`exercise_3(**fields)` ကို ရေးပါ။ keyword argument အားလုံးကို `key=value`
ပုံစံဖြင့် ကော်မာ နှင့် space ဖြင့် ချိတ်ထားသည့် စာသား တစ်ကြောင်း
ပြန်ပေးရမည်။ key များကို အက္ခရာ အစီအစဉ်ဖြင့် စီရမည်။ argument
တစ်ခုမျှ မပေးလျှင် စာသား အလွတ် ပြန်ပေးရမည်။

```python
exercise_3(name="Aung", role="dev")
# → name=Aung, role=dev
repr(exercise_3())
# → ''
```

## Exercise 4 — `sorted(key=...)` ဖြင့် စကားလုံး စီခြင်း

`exercise_4(words)` ကို ရေးပါ။ စကားလုံး စာရင်းကို အရှည် အတိုဆုံးမှ
အရှည်ဆုံးသို့ စီရမည်။ အရှည် တူညီလျှင် စာလုံး အသေး အက္ခရာ အစီအစဉ်ဖြင့်
စီရမည်။ မူရင်း list ကို မပြင်ဆင်ရ။

လိုအပ်ချက်

- `sorted()` ၏ `key` argument တွင် lambda သုံးရမည်။
- key သည် `(len(word), word.lower())` tuple ကို ပြန်ပေးရမည်။

```python
exercise_4(["Berry", "fig", "Apple", "kiwi"])
# → ['fig', 'kiwi', 'Apple', 'Berry']
```

## Exercise 5 — `map()` နှင့် `filter()` ကို ဆက်တွဲခြင်း

`exercise_5(values)` ကို ရေးပါ။ ကိန်းတစ်ခုစီကို နှစ်ထပ်ကိန်း တင်ပြီး
ရလဒ် 9 ထက် ကြီးသည့် တန်ဖိုးများကိုသာ ထားသည့် list ပြန်ပေးရမည်။

လိုအပ်ချက်

- `map()` နှင့် `filter()` နှစ်ခုလုံးကို lambda ဖြင့် အသုံးပြုရမည်။
- ရလဒ်ကို `list` အဖြစ် ပြန်ပေးရမည်။

```python
exercise_5([1, 2, 3, 4, 5])
# → [16, 25]
exercise_5([])
# → []
```

## Exercise 6 — စကားဝှက် စစ်ဆေးသည့် function

`exercise_6(password)` ကို ရေးပါ။ စည်းမျဉ်း လေးခုကို စစ်ပြီး အောက်ပါ
dict ပြန်ပေးရမည်။

- `"ok"` — စည်းမျဉ်း လေးခုလုံး ပြည့်မီလျှင် `True`
- `"missing"` — မပြည့်မီသည့် စည်းမျဉ်း အမည်များ၊ အစီအစဉ်မှာ
  `["length", "digit", "lower", "upper"]` အတိုင်း ဖြစ်ရမည်

စည်းမျဉ်းများ — အရှည် 8 နှင့် အထက်၊ ဂဏန်း တစ်လုံး အနည်းဆုံး ပါရမည်၊
စာလုံး အသေး တစ်လုံး အနည်းဆုံး ပါရမည်၊ စာလုံး အကြီး တစ်လုံး
အနည်းဆုံး ပါရမည်။

```python
exercise_6("Str0ngPwd")
# → {'ok': True, 'missing': []}
exercise_6("weak")
# → {'ok': False, 'missing': ['length', 'digit', 'upper']}
```

## စစ်ဆေးပုံ

```bash
python3 modules/04_functions/lab.py
```

လေ့ကျင့်ခန်း တစ်ခုစီအတွက် မျှော်လင့်ရလဒ် နှင့် နှိုင်းယှဉ်ပြီး ကွာခြားလျှင်
`AssertionError` ဖြင့် ရပ်တန့်သည်။ အားလုံး မှန်ကန်လျှင် နောက်ဆုံးလိုင်းတွင်
`[PASS] All 6/6 exercises passed successfully.` ကို မြင်ရမည်။
