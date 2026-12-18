# Module 12 — လေ့ကျင့်ခန်း ၆ ခု

လေ့ကျင့်ခန်း တစ်ခုစီကို `lab.py` ထဲတွင် `exercise_1` မှ `exercise_6` အထိ
function အဖြစ် ရေးပါ။ Logger အသစ် တစ်ခုစီအတွက် အမည် မတူညီအောင်
သတ်မှတ်ပါ။ Test မလုပ်မီ `logger.handlers.clear()` နှင့်
`logger.propagate = False` ကို အသုံးပြုပါ။

## Exercise 1 — level ဖြင့် စစ်ထုတ်ခြင်း

`io.StringIO` ကို အသုံးပြုပြီး `StreamHandler` တစ်ခု တည်ဆောက်ပါ။
Logger ၏ level ကို `WARNING` သတ်မှတ်ပြီး level ငါးခုစလုံးဖြင့်
စာသား တစ်ကြောင်းစီ ရေးပါ။

- handler သို့ ရောက်သည့် လိုင်း အရေအတွက်သည် ၃ ဖြစ်ရမည်။
- ထို လိုင်းများ၏ level အမည်များသည် `WARNING`, `ERROR`, `CRITICAL`
  ဖြစ်ကြောင်း စစ်ပါ။
- `DEBUG` နှင့် `INFO` မပါကြောင်း စစ်ပါ။

## Exercise 2 — `format` နှင့် `datefmt`

`logging.Formatter` တစ်ခု တည်ဆောက်ပါ။ Format သည်
`"%(asctime)s|%(name)s|%(levelname)s|%(message)s"` ဖြစ်ရမည်။
`datefmt` သည် `"%Y-%m-%d %H:%M:%S"` ဖြစ်ရမည်။

- `formatter.converter = time.gmtime` ကို သတ်မှတ်ပါ။
- `created = 1700000000.0` ထားသည့် `LogRecord` တစ်ခု ကိုယ်တိုင်
  ဖန်တီးပါ။
- ရလဒ် စာသားသည် `2023-11-14 22:13:20|app.db|INFO|row inserted: id=7`
  ဖြစ်ကြောင်း စစ်ပါ။

## Exercise 3 — `FileHandler` နှင့် handler level

`tempfile.TemporaryDirectory()` ထဲတွင် `run.log` ဖိုင် တစ်ခု ဖန်တီးပါ။
`FileHandler` ၏ level ကို `WARNING` သတ်မှတ်ပါ။ Logger ၏ level ကို
`DEBUG` သတ်မှတ်ပါ။

- `info`, `warning`, `error` သုံးကြောင်း ရေးပါ။
- ဖိုင် ထဲတွင် လိုင်း နှစ်လိုင်းသာ ရှိကြောင်း စစ်ပါ။
- `handler.level` သည် `logging.WARNING` နှင့် ညီကြောင်း စစ်ပါ။
- ဖိုင် လမ်းကြောင်းကို `print` ဖြင့် မထုတ်ပါ။

## Exercise 4 — `RotatingFileHandler`

`RotatingFileHandler` ကို `maxBytes=250`, `backupCount=2` ဖြင့်
တည်ဆောက်ပါ။ စာသား ရှည်သည့် record ရှစ်ခု ရေးပါ။

- ဖိုင် လှည့်ခြင်း ဖြစ်ကြောင်း စစ်ပါ — `rotate.log` ဖြင့် စသည့်
  ဖိုင် နှစ်ခု ရှိရမည်။
- `backupCount` ကြောင့် ဖိုင် အရေအတွက်သည် ၃ ထက် မကျော်ကြောင်း စစ်ပါ။
- ဖိုင် အမည် သို့မဟုတ် လမ်းကြောင်းကို မထုတ်ပါ။ အရေအတွက်ကိုသာ
  ထုတ်ပါ။

## Exercise 5 — Propagation

`shop` ဟူသည့် parent logger တွင် `StreamHandler` တစ်ခု တပ်ပါ။
`shop.cart` ဟူသည့် child logger ဖန်တီးပါ။

- `propagate = True` ဖြစ်စဉ် child မှ ရေးသည့် record သည် parent ၏
  handler သို့ ရောက်ကြောင်း စစ်ပါ။
- `propagate = False` ပြောင်းပြီးနောက် ထပ်ရေးသည့် record သည်
  ထို handler သို့ မ ရောက်ကြောင်း စစ်ပါ။
- ရောက်သည့် လိုင်း အရေအတွက်ကို နှစ်ကြိမ် နှိုင်းယှဉ်ပါ။

## Exercise 6 — logger နှစ်ခု တူညီသည့် ဖိုင်

`api` နှင့် `worker` ဟူသည့် logger နှစ်ခု ဖန်တီးပါ။ နှစ်ခုစလုံးတွင်
တူညီသည့် `FileHandler` တစ်ခုတည်းကို တပ်ပါ။ Format သည်
`"%(name)s|%(levelname)s|%(message)s"` ဖြစ်ရမည်။

- `api` မှ `info` တစ်ကြောင်း၊ `worker` မှ `error` တစ်ကြောင်း ရေးပါ။
- ဖိုင် ထဲတွင် လိုင်း နှစ်လိုင်း ရှိကြောင်း စစ်ပါ။
- လိုင်း တစ်ခုစီကို `|` ဖြင့် ခွဲပြီး logger အမည် နှင့် level ကို
  စစ်ပါ။
- `propagate = False` ဖြစ်သောကြောင့် log တစ်ကြောင်းလျှင် တစ်ကြိမ်သာ
  ပါကြောင်း စစ်ပါ။
