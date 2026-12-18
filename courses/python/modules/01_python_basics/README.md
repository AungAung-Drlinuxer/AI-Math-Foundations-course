# Module 01 — Python အခြေခံ

ဤ module သည် course တစ်ခုလုံး၏ အခြေခံ ဖြစ်သည်။ syntax နှင့် semantics
ကွာခြားချက်၊ indentation ဖြင့် block ဖွဲ့စည်းပုံ၊ variable binding နှင့်
dynamic typing၊ datatype ခြောက်မျိုး၊ string အညွှန်း နှင့် အပိုင်းဖြတ်ခြင်း၊
operator အုပ်စု ငါးမျိုး နှင့် precedence တို့ကို အစဉ်လိုက် ဖုံးလွှမ်းထားသည်။
နောက် module အားလုံးသည် ဤအခြေခံအပေါ် တည်ဆောက်ထားသည်။

## ဤ module ပြီးဆုံးလျှင် လုပ်နိုင်လာမည့် အရာများ

- indentation မှားလျှင် ဖြစ်ပေါ်သည့် `IndentationError` ကို ဖတ်ပြီး
  ပြင်နိုင်မည်။
- variable တစ်ခုကို object တစ်ခုနှင့် ချိတ်ဆက်ပုံ၊ ထို ချိတ်ဆက်မှုကို
  နောက်တစ်ကြိမ် ပြောင်းလဲပုံကို ရှင်းပြနိုင်မည်။
- `int`, `float`, `complex`, `str`, `bool`, `None` တို့ကို ခွဲခြားပြီး
  လိုအပ်သည့် အချိန်တွင် ပြောင်းလဲနိုင်မည်။
- string ကို အညွှန်း နှင့် အပိုင်းဖြတ်ခြင်းဖြင့် ခွဲထုတ်နိုင်မည်။
- arithmetic, comparison, logical, bitwise, assignment operator တို့ကို
  ရည်ရွယ်ချက်နှင့် အံကိုက် ရွေးချယ်နိုင်မည်။
- expression တစ်ခု၏ ရလဒ်ကို precedence အစီအစဉ်ဖြင့် ကြိုတင် ခန့်မှန်းနိုင်မည်။

## သင်ခန်းစာ စာရင်း

1. ပြဿနာ — စက်သည် ရည်ရွယ်ချက်ကို မခန့်မှန်းနိုင်
2. Syntax — indentation, comment, line continuation
3. Variable — binding, naming convention, dynamic typing
4. Datatype — int, float, complex, str, bool, None နှင့် promotion
5. String — အညွှန်း၊ အပိုင်းဖြတ်ခြင်း၊ immutability
6. Operator — arithmetic, comparison, logical, bitwise, assignment, precedence
7. အမှား အမျိုးအစားများ — `NameError`, `IndentationError`, `TypeError`, `ValueError`
8. သတိပြုရန် အချက်များ နှင့် ကိုယ်တိုင် စစ်ဆေးရန် မေးခွန်း

## ဖိုင်တစ်ခုစီ၏ အခန်းကဏ္ဍ

| ဖိုင် | အခန်းကဏ္ဍ |
|---|---|
| `README.md` | module ၏ ရည်မှန်းချက်၊ သင်ခန်းစာ စာရင်း၊ run command |
| `explanation.md` | အယူအဆ ရှင်းလင်းချက်၊ ဇယား၊ mermaid ပုံ နှစ်ခု၊ run နိုင်သည့် code |
| `exercise.md` | ကိုယ်တိုင် ရေးရမည့် လေ့ကျင့်ခန်း ခြောက်ခု |
| `solution.md` | လေ့ကျင့်ခန်း တစ်ခုစီ၏ အဖြေ နှင့် ရှင်းလင်းချက် |
| `lab.py` | စမ်းသပ်မှု အလိုအလျောက် run သည့် script |

## Run လုပ်ခြင်း

```bash
python3 modules/01_python_basics/lab.py
```

lab သည် လေ့ကျင့်ခန်း တစ်ခုစီကို စမ်းသပ်ပြီး အောင်မြင်လျှင်
`[PASS]` လိုင်း ခြောက်လိုင်း နှင့် အဆုံးသတ် လိုင်း တစ်လိုင်း ထုတ်သည်။
မအောင်မြင်လျှင် `AssertionError` ဖြင့် ရပ်တန့်သည်။

## လိုအပ်ချက်

- Python 3.12
- ပြင်ပ package မလိုပါ။ standard library သာ သုံးထားသည်။
