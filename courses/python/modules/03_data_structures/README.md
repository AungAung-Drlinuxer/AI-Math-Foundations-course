# Module 03 — Data Structures (list, tuple, set, dict)

ဤ module တွင် Python ၏ အခြေခံ data structure လေးမျိုးဖြစ်သည့် list, tuple,
set နှင့် dict တို့ကို လေ့လာမည်။ ယင်းတို့သည် တန်ဖိုး တစ်ခုတည်းမဟုတ်ဘဲ
တန်ဖိုး အများကို object တစ်ခုအတွင်း စုစည်းသိမ်းဆည်းရန် အသုံးပြုသည်။

## ဤ module က ဖုံးလွှမ်းသည့် အကြောင်းအရာ

- list ဖန်တီးခြင်း၊ index/slice ဖြင့် ရယူခြင်း၊ `append`, `extend`,
  `insert`, `pop`, `remove`, `sort`, `reverse` စသည့် method များ။
- list comprehension ဖြင့် loop ကို expression တစ်ကြောင်းအဖြစ် ပြောင်းခြင်း
  နှင့် nested list ကို ကိုင်တွယ်ခြင်း။
- tuple ၏ immutability၊ packing/unpacking၊ `*rest` ဖြင့် ခွဲယူခြင်း နှင့်
  dict key အဖြစ် အသုံးပြုခြင်း။
- set ဖြင့် ထပ်တူတန်ဖိုး ဖယ်ရှားခြင်း၊ union/intersection/difference/
  symmetric difference တို့ကို တွက်ချက်ခြင်း။
- dict ၏ key/value ပုံစံ၊ `get`, update, `items()` ဖြင့် iteration,
  dict comprehension နှင့် nested dict။
- မည်သည့် အခြေအနေတွင် မည်သည့် structure ကို ရွေးချယ်ရမည်ကို နှိုင်းယှဉ်
  ဆုံးဖြတ်နိုင်ခြင်း။

## သင်ခန်းစာ စာရင်း

1. ပြဿနာ — variable တစ်ခုစီဖြင့် သိမ်းခြင်း၏ ကန့်သတ်ချက်
2. list — အစီအစဉ်ရှိပြီး ပြောင်းလဲနိုင်သော စုစည်းမှု
3. tuple — ပြောင်းလဲ၍ မရသော စုစည်းမှု
4. set — ထပ်တူမရှိသော တန်ဖိုးများ၏ အစုအဝေး
5. dict — key ဖြင့် ရှာဖွေသော key/value စုစည်းမှု
6. နှိုင်းယှဉ်ဇယား နှင့် ရွေးချယ်ပုံ
7. အမှားများ နှင့် သတိပြုရန်
8. Self-check မေးခွန်းများ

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
python3 modules/03_data_structures/lab.py
```

lab သည် လေ့ကျင့်ခန်း ခြောက်ခုကို အစဉ်လိုက် စမ်းသပ်ပြီး အောင်မြင်လျှင်
`[PASS] All 6/6 exercises passed successfully.` ကို နောက်ဆုံးလိုင်းအဖြစ်
ထုတ်ပေးသည်။ မအောင်မြင်လျှင် `AssertionError` ဖြင့် ရပ်တန့်သည်။ lab တွင်
standard library သာ အသုံးပြုထားသဖြင့် `pip install` မလိုအပ်ပါ။
