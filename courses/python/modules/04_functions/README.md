# Module 04 — Functions (def, argument, lambda, map/filter)

ဤ module တွင် function ဖြင့် ကုဒ်ကို ပြန်လည် အသုံးချနိုင်အောင် စုစည်းပုံကို
လေ့လာမည်။ `def` ဖြင့် function သတ်မှတ်ခြင်းမှ စ၍ argument ချိတ်ဆက်ပုံ၊
scope၊ lambda၊ `map()`/`filter()` နှင့် `sorted(key=...)` အထိ
အဆင့်လိုက် ဖော်ပြထားသည်။

## ဤ module က ဖုံးလွှမ်းသည့် အကြောင်းအရာ

- `def` ဖြင့် function သတ်မှတ်ခြင်း၊ ခေါ်ခြင်း နှင့် `return` ဖြင့်
  တန်ဖိုး ပြန်ပေးခြင်း။
- parameter နှင့် argument ၏ ကွာခြားချက်၊ default argument၊ keyword
  argument နှင့် keyword-only parameter။
- `*args` နှင့် `**kwargs` ဖြင့် အရေအတွက် မသတ်မှတ်ထားသည့် argument
  များကို လက်ခံခြင်း။
- local/global scope၊ `global` keyword နှင့် closure။
- lambda၊ `map()`၊ `filter()`၊ `sorted(key=...)` ဖြင့် စီခြင်း။
- docstring ရေးခြင်း နှင့် function ကို သေးငယ်သည့် အပိုင်းများအဖြစ်
  ခွဲခြင်း။

## သင်ခန်းစာ စာရင်း

1. ပြဿနာ — ကုဒ် မိတ္တူ ထပ်ခါတလဲလဲ ရေးခြင်း
2. function သတ်မှတ်ခြင်း နှင့် ခေါ်ခြင်း
3. default argument နှင့် keyword argument
4. `*args` နှင့် `**kwargs`
5. scope နှင့် `global`
6. lambda function
7. `map()`, `filter()` နှင့် `sorted(key=...)`
8. function ကို သေးငယ်စွာ ခွဲခြင်း နှင့် docstring
9. အမှားများ နှင့် သတိပြုရန်
10. Self-check မေးခွန်းများ

## ဖိုင်တစ်ခုစီ၏ အခန်းကဏ္ဍ

| ဖိုင် | အခန်းကဏ္ဍ |
|---|---|
| `README.md` | module ၏ ရည်ရွယ်ချက်၊ သင်ခန်းစာ စာရင်း နှင့် run command |
| `explanation.md` | သီအိုရီ၊ နှိုင်းယှဉ်ဇယား၊ diagram နှင့် run နိုင်သည့် code နမူနာများ |
| `exercise.md` | ကိုယ်တိုင်ရေးရန် လေ့ကျင့်ခန်း ခြောက်ခု |
| `solution.md` | လေ့ကျင့်ခန်း တစ်ခုစီ၏ အဖြေ၊ ရှင်းလင်းချက် နှင့် မျှော်လင့်ရလဒ် |
| `lab.py` | အလိုအလျောက် စစ်ဆေးသည့် လက်တွေ့ lab |

## Run command

```bash
python3 modules/04_functions/lab.py
```

lab သည် လေ့ကျင့်ခန်း ခြောက်ခုကို အစဉ်လိုက် စမ်းသပ်ပြီး အောင်မြင်လျှင်
`[PASS] All 6/6 exercises passed successfully.` ကို နောက်ဆုံးလိုင်းအဖြစ်
ထုတ်ပေးသည်။ မအောင်မြင်လျှင် `AssertionError` ဖြင့် ရပ်တန့်သည်။ lab တွင်
standard library သာ အသုံးပြုထားသဖြင့် dependency ထည့်သွင်းရန်
မလိုအပ်ပါ။
