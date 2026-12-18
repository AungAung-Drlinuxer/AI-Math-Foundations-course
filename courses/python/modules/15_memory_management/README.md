# Module 15 — Memory Management

ဤ module တွင် Python သည် object များအတွက် memory ကို မည်သို့ ခွဲဝေပေးသည်၊
မည်သည့်အချိန်တွင် ပြန်လည် ရယူသည် ဆိုသည်ကို လေ့လာသည်။ အဓိက ယန္တရား
နှစ်ခု ဖြစ်သည့် reference counting နှင့် garbage collection ကို ခွဲခြားပြီး
`tracemalloc` ဖြင့် memory အသုံးပြုမှုကို တိုင်းတာခြင်းအထိ ဆက်လက်သည်။

## ဤ module ပြီးဆုံးလျှင် လုပ်နိုင်လာမည့် အရာများ

- object တစ်ခု၏ reference count မည်သို့ တိုးခြင်း/လျော့ခြင်း ဖြစ်သည်ကို
  `sys.getrefcount` ဖြင့် စစ်ဆေးနိုင်ခြင်း။
- reference count သုည ဖြစ်သည့်အခါ object ချက်ချင်း ပြန်လွှတ်ခံရခြင်းကို
  `__del__` ဖြင့် လေ့လာနိုင်ခြင်း။
- cyclic reference ကို ဖန်တီးပြီး `gc.collect()` ဖြင့် ကောက်ယူခြင်း။
- `gc.get_stats()`၊ `gc.get_threshold()`၊ `gc.garbage` ကို ဖတ်နိုင်ခြင်း။
- mutable default argument ကြောင့် ဖြစ်ပေါ်သည့် ချို့ယွင်းချက်ကို
  ရှာဖွေ ပြုပြင်နိုင်ခြင်း။
- `tracemalloc` ဖြင့် မည်သည့် ကုဒ်လိုင်းက memory မည်မျှ ယူသည်ကို
  တိုင်းတာနိုင်ခြင်း။

## သင်ခန်းစာ စာရင်း

1. object ၏ lifecycle — ဖန်တီးခြင်း၊ အသုံးပြုခြင်း၊ ပြန်လွှတ်ခြင်း။
2. reference counting နှင့် `sys.getrefcount` ၏ အဓိပ္ပာယ်။
3. cyclic reference — reference counting ၏ ကန့်သတ်ချက်။
4. `gc` module ၏ function များ နှင့် generation သုံးဆင့် စနစ်။
5. mutable default argument နှင့် အခြား ချိတ်ဆက်မှု အန္တရာယ်များ။
6. generator ဖြင့် memory ခြိုးခြံခြင်း။
7. `tracemalloc` ဖြင့် memory တိုင်းတာခြင်း။

## ဖိုင်တစ်ခုစီ၏ အခန်းကဏ္ဍ

| ဖိုင် | အကြောင်းအရာ |
|---|---|
| `README.md` | ဤမိတ်ဆက် နှင့် လမ်းညွှန် |
| `explanation.md` | သီအိုရီ၊ ဥပမာ ကုဒ်၊ ပုံ ခြောက်ခု နှင့် self-check မေးခွန်းများ |
| `exercise.md` | လေ့ကျင့်ခန်း ခြောက်ခု၏ လိုအပ်ချက်များ |
| `solution.md` | လေ့ကျင့်ခန်း တစ်ခုစီ၏ အဖြေ၊ ရှင်းလင်းချက် နှင့် မျှော်လင့်ရလဒ် |
| `lab.py` | standard library သာ သုံးထားသည့် စမ်းသပ်မှု ခြောက်ခု |

## Run လုပ်ခြင်း

```bash
python3 modules/15_memory_management/lab.py
```

မျှော်လင့်ရသည့် နောက်ဆုံးလိုင်း —

```text
[PASS] All 6/6 exercises passed successfully.
```

`lab.py` သည် `sys.getrefcount`၊ `gc` နှင့် `tracemalloc` ကို အသုံးပြုသည်။
မည်သည့် ပြင်ပ package မှ မလိုအပ်ပါ။
