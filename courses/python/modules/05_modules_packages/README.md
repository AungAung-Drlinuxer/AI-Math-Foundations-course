# Module 05 — Modules နှင့် Packages

Python ၏ စံနှုန်းသတ်မှတ်ထားသည့် ဖိုင်ဖွဲ့စည်းမှုတွင် code အားလုံးကို ဖိုင် တစ်ခုတည်း
ထဲတွင် မရေးရပါ။ Module နှင့် package ဖွဲ့စည်းမှုကို အသုံးပြု၍ code ကို အကြောင်း
အလိုက် ခွဲခြားထားနိုင်သည်။ ဤ module တွင် import စနစ်၏ အလုပ်လုပ်ပုံ၊ ကိုယ်ပိုင်
module ဖန်တီးခြင်း၊ package တည်ဆောက်ခြင်း၊ standard library ၏ အသုံးများသည့်
module များနှင့် pip/virtual environment ၏ အခန်းကဏ္ဍကို လေ့လာရမည်။

## ဤ module ပြီးဆုံးလျှင် လုပ်နိုင်လာမည့် အရာများ

- `import`၊ `from ... import`၊ `as` နှင့် star import ၏ ကွာခြားချက်ကို ရှင်းပြနိုင်ခြင်း။
- ကိုယ်ပိုင် module ဖိုင် ဖန်တီးပြီး အခြား ဖိုင်မှ import လုပ်နိုင်ခြင်း။
- `__name__ == "__main__"` guard ၏ အလုပ်လုပ်ပုံကို နားလည်ခြင်း။
- `__init__.py` ပါသည့် package တစ်ခု တည်ဆောက်ပြီး submodule များကို ခေါ်ယူနိုင်ခြင်း။
- `math`၊ `random`၊ `datetime`၊ `json`၊ `collections`၊ `itertools` ကဲ့သို့သော
  standard library module များကို လုပ်ငန်းတွင် တိုက်ရိုက် အသုံးချနိုင်ခြင်း။
- `pip` နှင့် virtual environment ဖြင့် dependency ကို project အလိုက် ခွဲခြားနိုင်ခြင်း။

## သင်ခန်းစာ စာရင်း

1. import စနစ်၏ အလုပ်လုပ်ပုံ — module object၊ `sys.modules` cache နှင့် `sys.path`။
2. Import ပုံစံ လေးမျိုး — plain import၊ from-import၊ alias နှင့် star import။
3. ကိုယ်ပိုင် module ဖန်တီးခြင်းနှင့် `__main__` guard။
4. Package ဖွဲ့စည်းမှု — `__init__.py`၊ submodule နှင့် `__all__`။
5. Standard library အကျဉ်းချုပ် — ဂဏန်းတွက်ချက်မှု၊ ဒေတာ၊ အချိန်၊ serialization။
6. `pip` နှင့် virtual environment ဖြင့် dependency စီမံခြင်း။
7. အမှားများ၊ သတိပြုရန်ချက်များနှင့် ကိုယ်တိုင် စစ်ဆေးမေးခွန်းများ။

## ဖိုင်တစ်ခုစီ၏ အခန်းကဏ္ဍ

| ဖိုင် | အခန်းကဏ္ဍ |
|---|---|
| `README.md` | module ၏ ရည်မှန်းချက်၊ သင်ခန်းစာ စာရင်းနှင့် run command |
| `explanation.md` | concept ရှင်းလင်းချက်၊ diagram ငါးခု၊ run နိုင်သည့် code နမူနာများ |
| `exercise.md` | ကိုယ်တိုင် ရေးရမည့် လေ့ကျင့်ခန်း ခြောက်ခု |
| `solution.md` | လေ့ကျင့်ခန်း တစ်ခုစီ၏ အဖြေ၊ ရှင်းလင်းချက်နှင့် မျှော်လင့်ရလဒ် |
| `lab.py` | အဖြေများကို တိတ်ဆိတ်စွာ စမ်းသပ်သည့် အလိုအလျောက် lab |

## Run command

```bash
python3 modules/05_modules_packages/lab.py
```

lab.py သည် `exercise_1` မှ `exercise_6` အထိ function ခြောက်ခုကို run ပြီး
အောင်မြင်လျှင် နောက်ဆုံးလိုင်းတွင်
`[PASS] All 6/6 exercises passed successfully.` ကို ထုတ်ပြသည်။
