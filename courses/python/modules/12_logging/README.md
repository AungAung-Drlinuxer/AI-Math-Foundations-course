# Module 12 — Logging

## ဤ module တွင် ဘာများ ပါဝင်သည်

Application တစ်ခု ကြီးလာသည်နှင့် `print()` ဖြင့် အခြေအနေ စစ်ဆေးခြင်းသည်
မလုံလောက်တော့ပါ။ မည်သည့် အချိန်တွင် မည်သည့် module မှ မည်သည့်
အဆင့်အတန်း ရှိသည့် ဖြစ်ရပ် ဖြစ်ပေါ်သည်ကို မှတ်တမ်း တင်ရန် လိုအပ်သည်။
Python ၏ built-in `logging` module သည် ထို လိုအပ်ချက်ကို ဖြည့်ဆည်းပေးသည်။
ဤ module တွင် log level, formatter, handler, logger အများအပြား နှင့်
propagation တို့ကို လေ့လာမည်။

## ဤ module ပြီးဆုံးလျှင် လုပ်နိုင်လာမည့် အရာများ

- `print()` နှင့် `logging` ၏ ကွာခြားချက်ကို ရှင်းပြနိုင်မည်။
- level ငါးခုကို အသုံးပြုပြီး ဖြစ်ရပ်၏ အရေးပါမှုကို ခွဲခြားနိုင်မည်။
- `basicConfig()` ဖြင့် format နှင့် `datefmt` ကို သတ်မှတ်နိုင်မည်။
- `StreamHandler` နှင့် `FileHandler` ကို သီးခြား level ဖြင့် တွဲသုံးနိုင်မည်။
- `getLogger(__name__)` ဖြင့် module အလိုက် logger ခွဲနိုင်မည်။
- `RotatingFileHandler` ဖြင့် log ဖိုင် ကြီးထွားမှုကို ထိန်းနိုင်မည်။
- logger hierarchy နှင့် propagation ကို နားလည်မည်။

## သင်ခန်းစာ စာရင်း

1. ပြဿနာ — `print()` ဖြင့် စစ်ဆေးခြင်း၏ ကန့်သတ်ချက်
2. log level ငါးခု
3. `basicConfig()` နှင့် format
4. handler — နေရာ နှင့် level ခွဲခြားခြင်း
5. logger အများအပြား နှင့် propagation
6. `RotatingFileHandler`
7. အမှားများ နှင့် သတိပြုရန်

## ဖိုင်တစ်ခုစီ၏ အခန်းကဏ္ဍ

| ဖိုင် | အခန်းကဏ္ဍ |
|---|---|
| `README.md` | module ၏ ရည်မှန်းချက် နှင့် ဖိုင်များ၏ လမ်းညွှန် |
| `explanation.md` | level, handler, propagation ကို ပုံများ နှင့် code ဖြင့် ရှင်းလင်းချက် |
| `exercise.md` | ကိုယ်တိုင် ရေးရမည့် လေ့ကျင့်ခန်း ၆ ခု |
| `solution.md` | လေ့ကျင့်ခန်း ၆ ခု၏ အဖြေ နှင့် မျှော်လင့်ရလဒ် |
| `lab.py` | log ဖိုင်များကို temp directory ထဲတွင် စမ်းသပ်သည့် script |

## Run command

```bash
python3 modules/12_logging/lab.py
```

`lab.py` သည် log ဖိုင်များကို `tempfile` ဖြင့် ဖန်တီးသည့် ယာယီ
directory ထဲတွင်သာ ရေးသည်။ ထို directory ကို အလိုအလျောက် ဖျက်ပစ်သောကြောင့်
repo ထဲတွင် ဖိုင် မကျန်ရှိစေရ။ Script သည် ဖိုင် လမ်းကြောင်းကို
မထုတ်ပါ — record အရေအတွက် နှင့် level ကိုသာ ထုတ်သည်။ နောက်ဆုံး လိုင်းတွင်
`[PASS] All 6/6 exercises passed successfully.` ကို တွေ့ရမည်။
