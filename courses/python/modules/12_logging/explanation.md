# Module 12 — Logging

## ၀။ ဤ module ကို မည်သို့ ဖတ်ရမည်

`print()` ဖြင့် အခြေအနေ စစ်ဆေးခြင်းသည် script ငယ် တစ်ခုတွင် လုံလောက်သည်။
သို့သော် application တစ်ခုကို လူ နှစ်ဦး ပြင်ဆင်၍ module ဆယ်ခုခွဲထားသောအခါ၊
ထို application သည် ရက် ရာနှင့်ချီ ဆက်လက် run နေသောအခါ `print()` ၏ စာသား
များသည် မည်သည့် အချိန်က၊ မည်သည့် module က၊ မည်မျှ အရေးပါသနည်း ဆိုသည့်
မေးခွန်း သုံးခုကို မဖြေနိုင်တော့ပါ။ `logging` module သည် ထို မေးခွန်းများကို
အစိတ်အပိုင်း သုံးခု ခွဲ၍ ဖြေသည် — **logger** (မည်သူ ပြောသနည်း)၊ **handler**
(မည်သည့် နေရာသို့ ရောက်မည်)၊ **formatter** (မည်သည့် ပုံစံဖြင့် ပေါ်မည်)။
အစိတ်အပိုင်း သုံးခုကို သီးခြား ပြင်နိုင်ခြင်းသည် `print()` နှင့် အကြီးမားဆုံး
ကွာခြားချက် ဖြစ်သည်။

ဤ module ကို အဆင့် လေးဆင့်ဖြင့် ရေးထားသည်။ အဆင့်တစ်ခုစီသည် ဖတ်ရှုသူ၏
လုပ်ငန်းခွင်ကို ကျယ်စေသည် — ပထမ အဆင့်တွင် level ငါးခုကို ခွဲခြားတတ်ရန်
သာလိုသည်။ နောက်ဆုံး အဆင့်တွင် `LogRecord` တစ်ခု ဖန်တီးခံရသည့် အခိုက်အတန့်
မှစ၍ ဖိုင် ထဲသို့ byte ရောက်သည့် အခိုက်အတန့် အထိ ဖြစ်ပျက်ပုံကို
နားလည်ရမည်။

| အဆင့် | ဖြေသည့် မေးခွန်း | အခန်း | ကြိုတင် လိုအပ်ချက် |
|---|---|---|---|
| Beginner | log ဆိုသည်မှာ ဘာလဲ။ level ငါးခုကို ဘယ်လို ခွဲမည်နည်း။ | ၂ | `print()` နှင့် `if` ကို သုံးတတ်ရန် |
| Core | format၊ ဖိုင်၊ rotation ကို ဘယ်လို သတ်မှတ်မည်နည်း။ | ၃ | function နှင့် `with` ကို သုံးတတ်ရန် |
| Advanced | logger အများအပြား၊ propagation၊ filter၊ handler အစဉ် | ၄ | class နှင့် attribute ကို နားလည်ရန် |
| Expert | module အတွင်း ဖြစ်ပျက်ပုံ၊ lock၊ buffer၊ ကုန်ကျစရိတ် | ၅ | thread နှင့် `atexit` အကြောင်း ဖတ်ဖူးရန် |

ဤ module ၏ code အားလုံးကို Python 3.12 ဖြင့် run ပြီး ရရှိသည့် output ကို
`# →` comment အဖြစ် တိုက်ရိုက် ထည့်ထားသည်။ ဖတ်ရှုသူသည် ထို code ကို
ကူးယူ၍ run လျှင် တူညီသည့် output ကို ရရှိမည်။ အချိန်၊ ယာယီ ဖိုင် လမ်းကြောင်း
နှင့် object လိပ်စာ တို့ကို output တွင် မထုတ်ထားပါ — ထို တန်ဖိုးများသည်
run တစ်ကြိမ်နှင့် တစ်ကြိမ် မတူညီနိုင်သောကြောင့် ဖြစ်သည်။ ထို နေရာများတွင်
လိုင်း အရေအတွက်၊ ဖိုင် အတွင်း အကြောင်းအရာ သို့မဟုတ် level ကိန်း ကို
ထုတ်ပြထားသည်။

> **မှတ်ချက်** — ဤ module တွင် ပုံ ခြောက်ခု ပါသည်။ တစ်ခုစီ၏ အောက်တွင်
> ပုံကို အဆင့်ဆင့် ရှင်းပြသည့် စာပိုဒ် တစ်ခု ရှိသည်။ ပုံကို မြင်ရုံဖြင့်
> မလုံလောက်ပါ — ထို စာပိုဒ်သည် မည်သည့် နေရာမှ စ၍ မည်သည့် နေရာသို့
> သွားသည်ကို ဖတ်ပြသည်။

## ၁။ ပြဿနာ — `print()` ဖြင့် စစ်ဆေးခြင်း၏ ကန့်သတ်ချက်

Program တစ်ခု မှားယွင်းသည့်အခါ ပထမ လုပ်သည့် အလုပ်မှာ `print()` ဖြင့်
တန်ဖိုးများကို ထုတ်ကြည့်ခြင်း ဖြစ်သည်။ ထို နည်းလမ်းသည် မှားသည့်
အလုပ် မဟုတ်ပါ — သေးငယ်သည့် script တွင် အကောင်းဆုံး ကိရိယာ ဖြစ်သည်။
ပြဿနာမှာ ထို ကုဒ်သည် ကြီးထွားလာသည့် application ထဲတွင် မပြောင်းလဲဘဲ
ကျန်ရှိနေခြင်း ဖြစ်သည်။ `print()` သည် "ဤ စာသားကို ယခု ပြပါ" ဟု ဆိုသည်။
Log သည် "ဤ ဖြစ်ရပ် ဖြစ်ပျက်ခဲ့သည်၊ အရေးပါမှု အဆင့် ဤမျှ ရှိသည်၊ ထို ဖြစ်ရပ်ကို
ဤ နေရာသို့ ပို့ပါ" ဟု ဆိုသည်။ ထို နှစ်ခုသည် တူညီသည့် လုပ်ငန်း မဟုတ်ပါ။

### ၁.၁ `print()` က မပေးနိုင်သည့် အရာ ရှစ်မျိုး

- **အဆင့်အတန်း မရှိခြင်း။** "အချက်အလက်" နှင့် "ပျက်စီးမှု" ကို
  မခွဲခြားနိုင်ပါ။ လိုင်း တစ်ထောင် အတွင်း မည်သည့် လိုင်းက
  အရေးကြီးသည်ကို ဖတ်ရှုသူက ကိုယ်တိုင် ဆုံးဖြတ်ရသည်။
- **အချိန် မပါခြင်း။** ဖြစ်ရပ် နှစ်ခု ကြားတွင် မည်မျှ ကြာခဲ့သည်ကို
  မသိနိုင်ပါ။ အခြား စနစ်၏ log နှင့် အချိန် ချိန်ညှိ၍ မရပါ။
- **နေရာ မပါခြင်း။** မည်သည့် module၊ function၊ လိုင်း နံပါတ် မှ
  လာသည်ကို မသိနိုင်ပါ။ Module ဆယ်ခု ရှိလျှင် လိုင်း တစ်ခုကို
  ရှာရန် မိနစ် များစွာ ကုန်သည်။
- **ပို့သည့် နေရာ တစ်ခုတည်း။** standard output သို့သာ ရေးသည်။
  ဖိုင် သို့ ပို့ရန် `file=` ကို ကိုယ်တိုင် ကိုင်တွယ်ရပြီး log
  စုဆောင်းသည့် စနစ်သို့ ပို့ရန် ကုဒ် တစ်ခုလုံး ပြန်ရေးရသည်။
- **ပိတ်ရန် နည်းလမ်း မရှိခြင်း။** Production တွင် debug စာသား
  မလိုပါ။ ပိတ်ရန် နည်းလမ်းမှာ comment လုပ်ခြင်း သို့မဟုတ်
  ကုဒ် ဖျက်ခြင်း ဖြစ်ပြီး နောက်တစ်ကြိမ် ပြန်ရေးရမည်။
- **ဖိုင် လှည့်ခြင်း မရှိခြင်း။** ဖိုင် သည် အဆက်မပြတ် ကြီးထွားပြီး
  disk ပြည့်သည့်အခါ application ကိုယ်တိုင် ရပ်သွားသည်။
- **စမ်းသပ်ရန် ခက်ခြင်း။** Test တွင် output ကို ဖမ်းရပြီး အခြား
  စာသား အားလုံးပါ ပါလာသည်။ Handler ကို လဲလှယ်နိုင်သည့်
  စနစ်တွင် ထို ပြဿနာ မရှိပါ။
- **ဖွဲ့စည်းပုံ မရှိခြင်း။** လူ ဖတ်ရန် စာသားကိုသာ ထုတ်သည်။
  စက်ဖြင့် ရှာရန် field များ (level၊ logger အမည်၊ အချိန်) ကို
  သီးခြား လိုအပ်သည်။

### ၁.၂ ပြဿနာ သုံးခု — လက်တွေ့ ဖြစ်ရပ်

**ဖြစ်ရပ် တစ် — သန်းခေါင်ယံ ဖုန်းလာခြင်း။** Server နှေးလာသည်။ Log တွင်
လိုင်း နှစ်သောင်း ရှိသည်။ မည်သည့် လိုင်းက error ဖြစ်သည်ကို
ခွဲထုတ်ရန် နည်းလမ်း မရှိပါ။ Level ရှိပါက `grep ERROR` တစ်ကြိမ်ဖြင့် ပြီးသည်။

**ဖြစ်ရပ် နှစ် — ဖိုင် လှည့်ရန် မေ့ခြင်း။** Application သည် ဖိုင် တစ်ခုတည်းသို့
တစ်နှစ်ပတ်လုံး ရေးသည်။ Disk ပြည့်သည့်အခါ database သို့ ရေးခြင်း ပျက်သည်။
အမှန်တကယ် ပျက်သည်မှာ log ကြောင့် ဖြစ်သည်။

**ဖြစ်ရပ် သုံး — module နှစ်ခု ရောနှောခြင်း။** `api.py` နှင့် `worker.py` နှစ်ခုစလုံး
`print("start")` ဟု ရေးထားသည်။ Log တွင် `start` နှစ်ကြိမ် ပေါ်ပြီး မည်သည့်
module က ပြောသည်ကို မသိနိုင်ပါ။

### ၁.၃ ဖြေရှင်းချက် — အစိတ်အပိုင်း သုံးခု

`logging` module သည် ဖြစ်ရပ် တစ်ခုကို အစိတ်အပိုင်း သုံးခု အဖြစ် ခွဲသည်။

- **Logger** — ဖြစ်ရပ်ကို လက်ခံသည်။ အမည် ရှိသည် (`app.db` စသည်)။
  ကိုယ်ပိုင် အနိမ့်ဆုံး level ရှိသည်။ ထို level မမီသည့် ဖြစ်ရပ်ကို
  လုံးဝ လက်မခံပါ။
- **Handler** — လက်ခံထားသည့် ဖြစ်ရပ်ကို မည်သည့် နေရာသို့ ရေးမည်ကို
  ဆုံးဖြတ်သည်။ Terminal၊ ဖိုင်၊ network စသည်။ Handler တစ်ခုစီတွင်
  ကိုယ်ပိုင် level ရှိသည်။
- **Formatter** — ဖြစ်ရပ်၏ field များကို စာသား တစ်လိုင်း အဖြစ်
  ပြောင်းသည်။ `%(asctime)s %(levelname)s %(message)s` စသည့် ပုံစံဖြင့်။

ထို သုံးခုကို သီးခြား ပြင်နိုင်ခြင်းသည် အဓိက အကျိုးကျေးဇူး ဖြစ်သည်။
Code ထဲတွင် `logger.info("order %s paid", order_id)` ဟု တစ်ကြိမ်တည်း
ရေးထားပြီး ပို့သည့် နေရာကို configuration ဖြင့် ပြောင်းနိုင်သည်။
Terminal တွင် အတိုချုပ်ကို ကြည့်ရင်း ဖိုင်တွင် အသေးစိတ်ကို သိမ်းနိုင်သည်။
ထို အလုပ်ကို code မပြင်ဘဲ လုပ်နိုင်သည်။

### ၁.၄ နှိုင်းယှဉ်ချက်

| လိုအပ်ချက် | `print()` | `logging` |
|---|---|---|
| အဆင့်အတန်း ခွဲခြားမှု | မရှိ | `DEBUG` မှ `CRITICAL` အထိ |
| အချိန် နှင့် လိုင်း နံပါတ် | ကိုယ်တိုင် ထည့်ရသည် | formatter က ထည့်ပေးသည် |
| ဖိုင် သို့ ရေးမှု | ကိုယ်တိုင် ဖိုင် ဖွင့်ရသည် | `FileHandler` |
| ဖိုင် လှည့်ခြင်း | မရှိ | `RotatingFileHandler` |
| အဆင့် ဖြင့် ပိတ်ခြင်း | မရ | `setLevel()` |
| Module အလိုက် ခွဲခြားမှု | မရှိ | logger အမည် ဖြင့် ခွဲသည် |
| Test တွင် ဖမ်းယူမှု | ခက် | handler ကို လဲလှယ်နိုင်သည် |
| နေရာ တစ်ခုမှ နေရာ များစွာ | မရ | handler တစ်ခုစီက သီးခြား ရေးသည် |
| စက်ဖြင့် ရှာနိုင်သည့် field | မရှိ | level၊ name၊ lineno၊ pathname |
| စာသား ဖန်တီးမှု ကုန်ကျစရိတ် | ခေါ်တိုင်း ကုန်သည် | level မမီလျှင် မကုန်ပါ |
| ထုတ်သည့် လမ်းကြောင်း | standard output | standard error (default) |
| Thread များစွာ အတွင်း အစဉ် | ရောနှောနိုင်သည် | record တစ်ခုစီကို lock ဖြင့် ကာကွယ်သည် |

နောက်ဆုံး နှစ်ကြောင်းသည် လူ အများစု မသိသည့် အချက် ဖြစ်သည်။
`print()` သည် `sys.stdout` သို့ ရေးသည်။ `logging.StreamHandler` သည်
`sys.stderr` သို့ ရေးသည်။ ထို ကွာခြားချက်ကို အခန်း ၃ ၏ handler
ဥပမာများတွင် ထပ်မံ တွေ့ရမည်။

## ၂။ အဆင့် ၁ — Beginner: level ငါးခု နှင့် ပထမဆုံး log လိုင်း

### ၂.၁ စိတ်ထဲ ထားရမည့် ပုံစံ တစ်ခု

Log လိုင်း တစ်လိုင်းကို စာအိတ် တစ်ခု နှင့် နှိုင်းယှဉ်နိုင်သည်။ စာအိတ်၏
အပြင်ဘက်တွင် လိပ်စာ သုံးခု ရှိသည် — **မည်မျှ အရေးကြီးသည်** (level)၊
**မည်သူ ပို့သည်** (logger အမည်)၊ **ဘယ်အချိန်က ပို့သည်** (အချိန်)။
အတွင်းတွင် စာသား ရှိသည်။ `print()` သည် အတွင်းစာ ကိုသာ ထုတ်သည်။
Log သည် စာအိတ် တစ်ခုလုံးကို ထုတ်သည်။

ထို အတွေးဖြင့် ဖတ်လျှင် ကျန်သည့် အခန်းများ လွယ်ကူသွားမည်။ Format
ဆိုသည်မှာ စာအိတ် အပြင်ဘက်တွင် ဘယ် လိပ်စာ ဘယ်နေရာမှာ ပေါ်မည်ကို
သတ်မှတ်ခြင်း ဖြစ်သည်။ Handler ဆိုသည်မှာ စာအိတ်ကို ဘယ် သေတ္တာထဲ
ထည့်မည်ကို သတ်မှတ်ခြင်း ဖြစ်သည်။ Level ဆိုသည်မှာ မည်သည့် စာအိတ်ကို
လွှတ်မည်၊ မည်သည့် စာအိတ်ကို မီးရှို့မည်ကို ဆုံးဖြတ်ခြင်း ဖြစ်သည်။

### ၂.၂ level ငါးခု

Level တစ်ခုစီတွင် ကိန်း တန်ဖိုး ရှိသည်။ ကိန်း ကြီးလေ အရေးပါလေ
ဖြစ်သည်။ ထို ကိန်းသည် အလှဆင်ရန် မဟုတ်ပါ — နှိုင်းယှဉ်ခြင်း
(`>=`) အတွက် အမှန်တကယ် အသုံးပြုသည်။

| Level | ကိန်း | အဓိပ္ပာယ် | ဥပမာ | Production တွင် |
|---|---|---|---|---|
| `DEBUG` | 10 | ရောဂါ ရှာဖွေရန် အသေးစိတ် အချက်အလက် | variable တန်ဖိုး၊ SQL statement | များသောအားဖြင့် ပိတ်ထားသည် |
| `INFO` | 20 | ပုံမှန် လုပ်ဆောင်မှု အောင်မြင်ကြောင်း | "server started on port 8000" | ဖွင့်ထားသည် |
| `WARNING` | 30 | မမျှော်လင့်သည့် အခြေအနေ၊ သို့သော် program ဆက်လုပ် | disk 91% ပြည့်နေသည် | ဖွင့်ထားသည် |
| `ERROR` | 40 | လုပ်ဆောင်ချက် တစ်ခု မအောင်မြင်ခြင်း | ဖိုင် ဖွင့်မရခြင်း | ဖွင့်ထားသည်၊ သတိပေးချက် ပို့သည် |
| `CRITICAL` | 50 | program ကိုယ်တိုင် ဆက်လုပ် မရနိုင်ခြင်း | database connection လုံးဝ ပျက်ခြင်း | ဖွင့်ထားသည်၊ ချက်ချင်း လူကို ခေါ်သည် |

Level တစ်ခုစီ၏ ကိန်း တန်ဖိုးကို ကုဒ် ထဲတွင် တိုက်ရိုက် စစ်နိုင်သည်။
`logging` module သည် ထို ကိန်းများကို module-level constant အဖြစ်
ပေးထားသည်။

```python
import logging

for name in ("DEBUG", "INFO", "WARNING", "ERROR", "CRITICAL", "NOTSET"):
    print(name, getattr(logging, name))
# → DEBUG 10
# → INFO 20
# → WARNING 30
# → ERROR 40
# → CRITICAL 50
# → NOTSET 0
print(logging.getLevelName(30), logging.getLevelName("ERROR"))
# → WARNING ERROR
print(logging.getLevelName(35))
# → Level 35
print(logging.WARNING > logging.INFO, logging.CRITICAL - logging.ERROR)
# → True 10
```

`NOTSET` သည် သုည ဖြစ်သည်။ ၎င်းသည် "level အားလုံး" ဟု အဓိပ္ပာယ်
မရပါ — "မသတ်မှတ်ထားခြင်း" ဟု အဓိပ္ပာယ် ရသည်။ ထို အဓိပ္ပာယ်
ကွာခြားချက်သည် အခန်း ၄ တွင် အရေးကြီးလာမည်။ `getLevelName()` သည်
ကိန်းမှ အမည်သို့ ပြောင်းသည်။ မသိသည့် ကိန်း တစ်ခု ပေးလျှင်
`Level 35` ဟု ပြန်ပေးသည် — error မဟုတ်ပါ။ ထို အပြုအမူကို စမ်းသပ်ရာတွင်
သုံးနိုင်သည်။

Level ၏ အဓိပ္ပာယ်ကို မိမိ ကိုယ်တိုင် ဆုံးဖြတ်သည့် အခါ အောက်ပါ
စည်းမျဉ်း သုံးခုက ကူညီသည်။

1. **`DEBUG` သည် ဖွင့်ထားလျှင် ဖတ်မည့် စာသား ဖြစ်သည်။** ပုံမှန်
   အခြေအနေတွင် မည်သူမျှ မဖတ်ပါ။ ထို စာသားကို ထုတ်ရန် ကုန်ကျစရိတ်
   ရှိသည်ဟု ခံစားရလျှင် ထို စာသား သည် `DEBUG` ဖြစ်သည်။
2. **`INFO` သည် လုပ်ငန်း အခြေအနေ ဖြစ်သည်။** ဖတ်ရှုသူသည် ဤ
   လိုင်းများကို ဖတ်၍ "စနစ်က ဘာလုပ်နေသည်" ကို သိရမည်။ မည်သူ မှ
   မဖတ်မည့် စာသားကို `INFO` မထည့်ရပါ။
3. **`WARNING` သည် လုပ်ဆောင်ချက် တစ်ခု မပျက်သေးသော်လည်း
   လူက ကြည့်သင့်သည့် အခြေအနေ ဖြစ်သည်။** `ERROR` သည်
   လုပ်ဆောင်ချက် တစ်ခု ပျက်ခြင်း ဖြစ်သည်။ ထို နှစ်ခုကို ရောနှောလျှင်
   သတိပေးချက် စနစ် သည် အသုံးမဝင်တော့ပါ။

### ၂.၃ ပထမဆုံး log လိုင်း — အဆင့်ဆင့် ခြေရာခံခြင်း

အောက်ပါ program ငယ်ကို run ကြည့်ပါ။ ထို code သည် မည်သည့် စာသားကို
မျှ မထုတ်ပါ။ ထို အံ့သြဖွယ် ရလဒ်သည် `logging` ၏ အရေးကြီးဆုံး
အပြုအမူ တစ်ခုကို ပြသည်။

```python
import logging

root = logging.getLogger()
print("root level at import:", root.level, "handlers:", len(root.handlers))
# → root level at import: 30 handlers: 0

logging.info("before any config: this goes nowhere")

print("handlers after the first module-level call:", len(root.handlers))
# → handlers after the first module-level call: 1

logging.basicConfig(level=logging.DEBUG, format="%(levelname)s|%(name)s|%(message)s")

print("after basicConfig: level", root.level, "handlers", len(root.handlers),
      "handler level", root.handlers[0].level)
# → after basicConfig: level 30 handlers 1 handler level 0

logging.debug("first debug line")
```

ထို program ၏ output တွင် စာသား တစ်လိုင်း မှ မပါပါ။ အဘယ်ကြောင့်
ဖြစ်သည်ကို အဆင့်တစ်ဆင့်စီ ကြည့်ပါ။

| အဆင့် | လုပ်ဆောင်ချက် | `root.level` | handler အရေအတွက် | ဖြစ်ပျက်မှု |
|---|---|---|---|---|
| ၁ | `import logging` | 30 | 0 | root သည် `WARNING` တွင် ရပ်ထားသည် |
| ၂ | `logging.info(...)` | 30 | 1 | module-level function က `basicConfig()` ကို အလိုအလျောက် ခေါ်သည် |
| ၃ | `basicConfig(level=DEBUG)` | 30 | 1 | handler ရှိပြီးသား ဖြစ်သောကြောင့် ဘာမှ မလုပ်ပါ |
| ၄ | `logging.debug(...)` | 30 | 1 | 10 < 30 ဖြစ်သောကြောင့် record ပင် မဖန်တီးပါ |

အဓိက သင်ခန်းစာ နှစ်ခု ရရှိသည်။ ပထမ — `logging.info()` စသည့်
module-level function များသည် root logger တွင် handler မရှိသေးလျှင်
`basicConfig()` ကို ကိုယ်တိုင် ခေါ်သည်။ ထို့ကြောင့် ထို function တစ်ခုကို
အရင် ခေါ်လိုက်လျှင် နောက်မှ ရေးသည့် `basicConfig(level=...)` သည်
အသက်မဝင်တော့ပါ။ ဒုတိယ — root logger ၏ မူလ level သည် `WARNING` (30)
ဖြစ်သည်။ `DEBUG` နှင့် `INFO` ကို မြင်ရန် level ကို တိုက်ရိုက်
သတ်မှတ်ရသည်။

ထို ထောင်ချောက်ကို ရှောင်ရန် နည်းလမ်း နှစ်ခု ရှိသည်။ `force=True`
ပေးခြင်း သို့မဟုတ် module-level function များကို မသုံးဘဲ logger object
ဖြင့်သာ ရေးခြင်း ဖြစ်သည်။

```python
import logging

logging.basicConfig(
    level=logging.WARNING,
    format="%(levelname)s:%(name)s:%(message)s",
    force=True,
)

logging.debug("cache miss for key=7")
logging.info("request handled in 12ms")
logging.warning("disk 91% full")
logging.error("payment gateway timeout")
logging.critical("database unreachable")
# → WARNING:root:disk 91% full
# → ERROR:root:payment gateway timeout
# → CRITICAL:root:database unreachable
```

`force=True` သည် root logger တွင် handler ရှိပြီးသား ဖြစ်လျှင်ပင်
handler များကို ဖယ်ရှားပြီး အသစ် ပြန်တပ်သည်။ ထို လိုင်းကို မထည့်လျှင်
အပေါ် အဆင့် တစ်ဆင့်တွင် တွေ့ခဲ့သည့် အတိုင်း ပြင်ဆင်မှု အသက်မဝင်ပါ။
`%(name)s` သည် logger အမည်ကို ထုတ်သည်။ ဤ နေရာတွင် logger ကို
သီးခြား မဖန်တီးထားသောကြောင့် အမည်သည် `root` ဖြစ်သည်။

`level=logging.WARNING` သတ်မှတ်လျှင် `DEBUG` နှင့် `INFO` ကို
လုံးဝ မထုတ်ပါ။ ထို လိုင်း နှစ်လိုင်းသည် record အဖြစ် ပင်
မဖန်တီးခံရပါ။ ထို အချက်သည် ကုန်ကျစရိတ် နှင့် ဆက်စပ်သည် —
ဖန်တီးမခံရသည့် record ကို format လုပ်ရန် မလိုပါ။

```mermaid
flowchart TD
    A["logger.debug() / info() / warning() ..."] --> B{"record.levelno >= effective level ?"}
    B -->|မမှန်| X["ပယ်ဖျက် — record ပင် မဖန်တီး"]
    B -->|မှန်| C["LogRecord ဖန်တီး"]
    C --> D["logger ၏ handler များသို့ ပို့"]
    D --> E{"record.levelno >= handler.level ?"}
    E -->|မမှန်| Y["ထို handler က ပယ်"]
    E -->|မှန်| F["formatter ဖြင့် စာသား ဖန်တီး"]
    F --> G["stream သို့မဟုတ် ဖိုင်သို့ ရေး"]
    G --> H{"propagate = True ?"}
    H -->|မှန်| I["parent logger သို့ ဆက် ပို့"]
    H -->|မမှန်| Z["ဤနေရာတွင် ရပ်"]
```

**Figure 1 — log record တစ်ခု ထုတ်လွှတ်ခံရခြင်း ရှိ မရှိ ဆုံးဖြတ်သည့် အဆင့်ဆင့်**

ပုံရှင်းလင်းချက်။ လုပ်ငန်းစဉ်သည် ဘယ်ဘက်အပေါ်မှ စတင်သည်။
`logger.debug()` စသည့် method တစ်ခု ခေါ်သည့်အခါ ပထမ စစ်ဆေးမှုမှာ
record ၏ level သည် logger ၏ level နှင့် ညီ သို့မဟုတ် ကြီးပါသလား
ဆိုသည့် အချက် ဖြစ်သည်။ မမှန်လျှင် record ကို လုံးဝ မဖန်တီးပါ —
ဤ အဆင့်တွင် ပယ်ခြင်းသည် ကုန်ကျစရိတ် အနည်းဆုံး ဖြစ်သည်။
မှန်လျှင် `LogRecord` object ကို ဖန်တီးပြီး logger ၏ handler များသို့
ပို့သည်။ Handler တစ်ခုစီတွင်လည်း ကိုယ်ပိုင် level ရှိသည်။ ထို level
မမီလျှင် ထို handler က ပယ်သည်။ မီလျှင် formatter က စာသား ဖန်တီးပြီး
stream သို့မဟုတ် ဖိုင်သို့ ရေးသည်။ နောက်ဆုံးတွင် `propagate` သည်
`True` ဖြစ်လျှင် record ကို parent logger သို့ ဆက် ပို့သည်။ ဤ အဆင့်
နှစ်ဆင့် (logger level နှင့် handler level) ရှိသည်ကို နားလည်ထားလျှင်
"log မထွက်သည့်" ပြဿနာ အများစုကို ဖြေရှင်းနိုင်မည်။

ပုံထဲတွင် မြှား နှစ်ခု ကွဲထွက်သည့် နေရာ နှစ်ခု ကို သတိထားပါ။
ပထမ ကွဲသည့် နေရာသည် logger ၏ level ဖြစ်ပြီး ဒုတိယ ကွဲသည့် နေရာသည်
handler ၏ level ဖြစ်သည်။ ထို နေရာ နှစ်ခုကို မခွဲခြားနိုင်လျှင်
"`setLevel()` ခေါ်ပြီးသား ဖြစ်သော်လည်း log မထွက်" ဆိုသည့်
အခြေအနေတွင် ပြဿနာ ရှာရန် နာရီ များစွာ ကုန်နိုင်သည်။

### ၂.၄ ပထမ ရက်သတ္တပတ်၏ အမှား သုံးခု

**အမှား တစ် — `basicConfig()` ကို နှစ်ကြိမ် ခေါ်ခြင်း။** အခန်း ၂.၃ တွင်
တွေ့ခဲ့သည့် အတိုင်း ဒုတိယ အကြိမ် ခေါ်မှုသည် တိတ်ဆိတ်စွာ
ဘာမှ မလုပ်ပါ။ အမှား မတက်၊ သတိပေးချက် မထွက်။ ထို အပြုအမူသည်
အလွန် ခက်ခဲသည့် bug ဖြစ်စေနိုင်သည်။ ဖြေရှင်းချက်မှာ `force=True`
ဖြစ်သည်။

**အမှား နှစ် — စာသားကို အရင် ဖန်တီးခြင်း။** `logger.debug(f"data {payload}")`
ဟု ရေးလျှင် f-string သည် `logger.debug()` ကို မ ခေါ်မီ အလုပ်လုပ်သည်။
Level မမီလျှင်ပင် ထို စာသား ဖန်တီးမှု ကုန်ကျစရိတ် ကို ပေးရသည်။
`logger.debug("data %s", payload)` ဟု ရေးလျှင် စာသား ဖန်တီးမှုကို
level စစ်ပြီးမှ လုပ်သည်။ ထို ကွာခြားချက်ကို အခန်း ၃.၅ တွင်
အသေးစိတ် တိုင်းတာ ပြမည်။

**အမှား သုံး — `WARNING` ကို အလွယ် သုံးခြင်း။** မသေချာသည့်
အခြေအနေ တိုင်းကို `WARNING` ဟု ရေးလျှင် log ဖိုင် ထဲတွင်
သတိပေးချက် ရာနှင့်ချီ ပေါ်လာသည်။ ထို အခါ အမှန်တကယ် အရေးကြီးသည့်
သတိပေးချက်ကို ရှာရန် မဖြစ်နိုင်တော့ပါ။ စည်းမျဉ်းမှာ ရိုးရှင်းသည် —
လူ တစ်ဦး လုပ်ဆောင်ရမည့် အလုပ် ရှိလျှင် `WARNING`၊ လုပ်ဆောင်ချက်
တစ်ခု ပျက်လျှင် `ERROR`၊ ထို နှစ်ခုစလုံး မဟုတ်လျှင် `INFO` ဖြစ်သည်။

## ၃။ အဆင့် ၂ — Core: format၊ ဖိုင် နှင့် rotation

Core အဆင့်တွင် အလုပ်ခွင်း၌ နေ့စဉ် သုံးမည့် API များ ပါသည်။ ဤ အခန်း
ပြီးဆုံးလျှင် application တစ်ခုအတွက် log စနစ် တစ်ခုလုံးကို ကိုယ်တိုင်
တည်ဆောက်နိုင်မည်။

### ၃.၁ `basicConfig()` ၏ parameter များ

`basicConfig()` သည် root logger အတွက် handler တစ်ခုကို ဖန်တီးပေးသည့်
အဆင်ပြေသည့် function ဖြစ်သည်။ Parameter များမှာ အောက်ပါအတိုင်း
ဖြစ်သည်။

| Parameter | အဓိပ္ပာယ် | မူလ တန်ဖိုး |
|---|---|---|
| `level` | root logger ၏ အနိမ့်ဆုံး level | `WARNING` (မပြောင်းလျှင်) |
| `filename` | log ဖိုင်၏ လမ်းကြောင်း | မရှိ (stderr သို့ ရေး) |
| `filemode` | `"a"` (ဆက် ထည့်) သို့မဟုတ် `"w"` (အဟောင်း ဖျက်) | `"a"` |
| `format` | စာသား ပုံစံ | `%(levelname)s:%(name)s:%(message)s` |
| `datefmt` | `%(asctime)s` ၏ ပုံစံ | `%Y-%m-%d %H:%M:%S` |
| `handlers` | အသင့် ဖန်တီးထားသည့် handler object များ | `None` |
| `force` | ရှိပြီးသား handler များကို ဖယ်ရှားပြီး အသစ် တပ်သည် | `False` |
| `encoding` | `filename` ဖြင့် ဖွင့်သည့် ဖိုင်၏ encoding | `"locale"` |
| `errors` | encode မရသည့် အခါ ပြုမူပုံ | `"backslashreplace"` |
| `style` | `format` ၏ အမျိုးအစား (`%`၊ `{`၊ `$`) | `"%"` |

Parameter အားလုံးကို တစ်ခါတည်း ပေးရန် မလိုပါ။ `basicConfig()` သည်
စစ်ဆေးမှု အနည်းငယ် လုပ်ပြီး ကျန်သည့် တန်ဖိုးများကို မူလ တန်ဖိုးဖြင့်
ဖြည့်သည်။ သတိထားရမည့် အချက် တစ်ခု ရှိသည် — `stream` နှင့်
`filename` ကို တွဲ၍ မပေးရပါ။

```python
import io
import logging

try:
    logging.basicConfig(stream=io.StringIO(), filename="x.log", force=True)
except ValueError as exc:
    print("ValueError:", exc)
# → ValueError: 'stream' and 'filename' should not be specified together
```

`encoding` ၏ မူလ တန်ဖိုးသည် `"locale"` ဖြစ်သည်။ ထို တန်ဖိုးသည်
စက်၏ locale encoding ကို အသုံးပြုသည်။ Linux တွင် များသောအားဖြင့်
UTF-8 ဖြစ်သော်လည်း Windows တွင် `cp1252` ဖြစ်နိုင်သည်။ ထို အခါ
မြန်မာ စာသား ပါသည့် log လိုင်းသည် `UnicodeEncodeError` ဖြင့်
ပျက်နိုင်သည်။ ထို့ကြောင့် `encoding="utf-8"` ကို တိုက်ရိုက်
ပေးခြင်းသည် အကောင်းဆုံး ဖြစ်သည်။

### ၃.၂ format နှင့် datefmt

Format သည် `LogRecord` ၏ attribute များကို စာသား အဖြစ် ပြောင်းသည်။
Attribute တစ်ခုစီကို `%(attribute)s` ပုံစံဖြင့် ရေးသည်။ အသုံးများသည့်
attribute များမှာ အောက်ပါအတိုင်း ဖြစ်သည်။

| Field | ထုတ်သည့် အချက် | ဥပမာ တန်ဖိုး |
|---|---|---|
| `%(asctime)s` | အချိန် (လူ ဖတ်နိုင်သည့် ပုံစံ) | `2023-11-15 06:13:20,123` |
| `%(created)f` | အချိန် (Unix timestamp) | `1700000000.123456` |
| `%(msecs)03d` | မီလီစက္ကန့် | `123` |
| `%(name)s` | logger အမည် | `app.db` |
| `%(levelname)s` | level ၏ အမည် | `WARNING` |
| `%(levelno)d` | level ၏ ကိန်း | `30` |
| `%(message)s` | log စာသား | `disk 91% full` |
| `%(module)s` | ခေါ်သည့် module အမည် | `db` |
| `%(filename)s` | ဖိုင် အမည် | `db.py` |
| `%(pathname)s` | ဖိုင်၏ လမ်းကြောင်း အပြည့် | `/srv/app/db.py` |
| `%(funcName)s` | function အမည် | `insert_row` |
| `%(lineno)d` | ခေါ်သည့် လိုင်း နံပါတ် | `42` |
| `%(process)d` | process ID | `8123` |
| `%(threadName)s` | thread အမည် | `MainThread` |

`%(message)s` သည် အထူး ဖြစ်သည်။ ၎င်းသည် attribute အဖြစ် သိမ်းထားခြင်း
မဟုတ်ပါ — formatter က `record.getMessage()` ကို ခေါ်သည့် အခါမှ
ဖန်တီးသည်။ ထို အကြောင်းကြောင့် newline ပါသည့် စာသား သို့မဟုတ်
`%s` ဖြင့် ဖြည့်ရမည့် argument များ ပါဝင်နိုင်သည်။

```python
import logging

logging.basicConfig(
    level=logging.DEBUG,
    format="%(asctime)s|%(name)s|%(levelname)s|%(message)s",
    datefmt="%Y-%m-%d %H:%M:%S",
    force=True,
)
record = logging.LogRecord("app.db", logging.INFO, "db.py", 42,
                           "row inserted: %s", ("id=7",), None)
record.created = 1700000000.0
formatter = logging.getLogger().handlers[0].formatter
print(formatter.format(record))
# → 2023-11-15 06:13:20|app.db|INFO|row inserted: id=7
```

`LogRecord` ကို ကိုယ်တိုင် ဖန်တီးပြီး `created` ကို ပုံသေ တန်ဖိုး
ထည့်ခြင်းသည် ဥပမာ အတွက် အချိန် မပြောင်းလဲစေရန် ဖြစ်သည်။
လက်တွေ့ တွင် `logger.info()` ကို ခေါ်လျှင် အချိန်ကို အလိုအလျောက်
ဖြည့်ပေးသည်။ ပြသသည့် အချိန်သည် စက်၏ local time ဖြစ်သည်။
`datefmt` တွင် သတ်မှတ်သည့် ပုံစံသည် `strftime` ၏ ပုံစံ အတိုင်း ဖြစ်သည်။
`datefmt` ကို မပေးလျှင် မူလ ပုံစံသည် `2023-11-15 06:13:20,123` ဖြစ်ပြီး
မီလီစက္ကန့် ပါသည်။ `datefmt` ပေးလျှင် မီလီစက္ကန့် ပျောက်သွားသည်။

`LogRecord` ၏ attribute များကို တိုက်ရိုက် ကြည့်နိုင်သည်။
`LogRecord("svc.api", logging.ERROR, "/srv/app/api.py", 128, "upstream %s returned %d", ("billing", 503), None)`
ဟု ဖန်တီးလျှင် `levelno` သည် 40၊ `filename` သည် `api.py`၊ `module` သည်
`api`၊ `lineno` သည် 128 ဖြစ်သည်။ အရေးကြီးသည့် အချက် နှစ်ခု ရှိသည်။
ပထမ — `msg` နှင့် `args` သည် သီးခြား သိမ်းထားပြီး စာသား ဖန်တီးမှုကို
`getMessage()` ခေါ်သည့် အခါမှ လုပ်သည်။ ဒုတိယ — `funcName` သည်
`None` ဖြစ်သည်။ `LogRecord` ကို ကိုယ်တိုင် ဖန်တီးလျှင် Python သည်
ခေါ်သည့် function ကို မသိပါ။ `logger.info()` ဖြင့် ရေးလျှင် `funcName`
ကို stack frame မှ ဖတ်ပြီး ဖြည့်ပေးသည် — ထို ဖတ်ခြင်းသည် အခမဲ့
မဟုတ်ပါ (အခန်း ၅.၄ တွင် တိုင်းတာ ပြထားသည်)။

`format` တွင် `style="{"` ပေးလျှင် `str.format` ပုံစံ (`{levelname}:{message}`)
ကို သုံးနိုင်သည်။ Field အမည် ရေးသည့် ပုံစံသာ ပြောင်းသည်၊ ထုတ်သည့်
အကြောင်းအရာ မပြောင်းပါ။ ဤ course တွင် ဥပမာ အားလုံးသည် `%` ပုံစံကို
သုံးသည်။ မည်သည့် ပုံစံကို ရွေးသည်ဖြစ်စေ တစ်ခုတည်းကို
တစ်လျှောက်လုံး သုံးခြင်းက ဖတ်ရှုရ လွယ်သည်။

Format string တစ်ခု မှားလျှင် error သည် အလွန်စောသည်။
`logging.Formatter("%s")` ဟု ရေးလျှင် ထို object ဖန်တီးသည့်
အခိုက်အတန့်တွင် `ValueError` တက် သည်။ Log ရေးသည့် အချိန်အထိ
စောင့်မထားပါ။ ထို အပြုအမူသည် ကောင်းသည် — မှားသည့် format ကို
application စတင်သည့် အခိုက်တွင် သိရသည်။

### ၃.၃ handler — နေရာ သုံးမျိုး

Handler သည် record တစ်ခုကို ဘယ်နေရာသို့ ရေးမည်ကို ဆုံးဖြတ်သည်။
အသုံးများသည့် handler သုံးခုမှာ အောက်ပါအတိုင်း ဖြစ်သည်။

| Handler | ရေးသည့် နေရာ | အဓိက parameter |
|---|---|---|
| `StreamHandler` | `sys.stderr` (မူလ) | `stream` |
| `FileHandler` | ဖိုင် | `filename`၊ `mode`၊ `encoding`၊ `delay` |
| `RotatingFileHandler` | ဖိုင် (အရွယ်အစား အလိုက် လှည့်သည်) | `maxBytes`၊ `backupCount` |

Handler တစ်ခုစီတွင် ကိုယ်ပိုင် level ရှိသည်။ မူလ တန်ဖိုးသည်
`NOTSET` (0) ဖြစ်ပြီး "အားလုံး လက်ခံသည်" ဟု အဓိပ္ပာယ် ရသည်။
ထို အချက်ကြောင့် `setLevel()` ကို handler တွင် မခေါ်လျှင် logger ၏
level က သတ်မှတ်သည့် record အားလုံးကို ထို handler က ရေးသည်။

```python
import logging
import os
import tempfile

with tempfile.TemporaryDirectory() as tmp:
    path = os.path.join(tmp, "run.log")
    handler = logging.FileHandler(path, encoding="utf-8")
    handler.setLevel(logging.WARNING)
    handler.setFormatter(logging.Formatter("%(levelname)s|%(message)s"))

    logger = logging.getLogger("app.file")
    logger.handlers.clear()
    logger.propagate = False
    logger.setLevel(logging.DEBUG)
    logger.addHandler(handler)

    logger.info("starting")
    logger.warning("disk 91% full")
    logger.error("write failed")
    handler.close()

    with open(path, encoding="utf-8") as fp:
        lines = fp.read().splitlines()
    print(len(lines))
    # → 2
    print(lines)
    # → ['WARNING|disk 91% full', 'ERROR|write failed']
    print(handler.level, logger.level, logger.getEffectiveLevel())
    # → 30 10 10
    print(repr(handler.mode), handler.delay, handler.encoding)
    # → 'a' False utf-8
```

Logger ၏ level သည် `DEBUG` ဖြစ်သောကြောင့် record သုံးခုစလုံး ဖန်တီးခံရသည်။
သို့သော် handler ၏ level သည် `WARNING` (30) ဖြစ်သောကြောင့် `INFO` ကို
ဖိုင် ထဲ မရေးပါ။ ရလဒ်မှာ လိုင်း နှစ်လိုင်း ဖြစ်သည်။ `handler.mode` သည်
`'a'` ဖြစ်သည် — ထို ဖိုင် ရှိပြီးသား ဖြစ်လျှင် အဟောင်းကို မဖျက်၊
ဆက် ထည့်သည်။ `delay` သည် `False` ဖြစ်သည် — handler ဖန်တီးသည့်
အခိုက်တွင် ဖိုင် ဖွင့်သည်။ `mode="w"` ပေးလျှင် run တိုင်း ဖိုင် အဟောင်း
ပျက်သည်။ `delay=True` ပေးလျှင် ပထမ record ရောက်သည့် အခါမှ
ဖိုင် ဖွင့်သည်။

`logger.propagate = False` ထားခြင်းသည် record ကို root logger သို့
ဆက် မပို့စေရန် ဖြစ်သည်။ အခန်း ၄ တွင် ထို အကြောင်းကို
အသေးစိတ် ဖတ်မည်။

Handler တစ်ခုစီတွင် formatter ကိုယ်ပိုင် တပ်နိုင်သည်။ ထို ကြောင့်
ဖိုင်တွင် အသေးစိတ် field များ ပါသည့် လိုင်း ကို သိမ်းရင်း terminal တွင်
အတိုချုပ် ကို သာ ကြည့်နိုင်သည်။ Record တစ်ခုကို handler အားလုံးသို့
`addHandler()` ခေါ်သည့် အစဉ်အတိုင်း ပို့သည်။

```text
logger.warning("disk 91% full")
      |
      v
+---------------------------+
| LogRecord                 |
| levelno = 30              |
| name    = 'app'           |
| msg     = 'disk 91% full' |
+---------------------------+
      |             |
      v             v
+-------------+  +-------------+
| H1 level 20 |  | H2 level 40 |
| accepts     |  | drops       |
+-------------+  +-------------+
      |
      v
+--------------+
| Formatter    |
| %(message)s  |
+--------------+
      |
      v
   stderr
```

**Figure 2 — record တစ်ခုကို handler နှစ်ခုက လက်ခံခြင်း နှင့် ပယ်ခြင်း**

ပုံရှင်းလင်းချက်။ ထိပ်တွင် `logger.warning()` ခေါ်မှုက `LogRecord`
တစ်ခုကို ဖန်တီးသည်။ ထို record တွင် `levelno = 30` ပါသည်။ Record
သည် အောက်သို့ ဆင်းပြီး handler နှစ်ခုသို့ တစ်ချိန်တည်း ဖြန့်သည်။
ဘယ်ဘက် handler ၏ level သည် 20 ဖြစ်သောကြောင့် 30 >= 20 မှန်၍
လက်ခံသည်။ ညာဘက် handler ၏ level သည် 40 ဖြစ်သောကြောင့်
30 >= 40 မမှန်၊ ထို handler က ပယ်သည်။ လက်ခံသည့် ဘယ်ဘက်
လမ်းကြောင်းသာ formatter သို့ ဆက်သွားပြီး စာသား ဖန်တီးကာ
stderr သို့ ရေးသည်။ ဤ ပုံသည် "logger level တစ်ခု၊ handler level
တစ်ခု" ဆိုသည့် အဆင့် နှစ်ဆင့် စစ်ဆေးမှုကို တစ်ချက်တည်း
မြင်စေသည်။ Record တစ်ခုတည်းကို handler တစ်ခုက လက်ခံပြီး
အခြား တစ်ခုက ပယ်နိုင်သည် — ထို အချက်သည် "error များကို
ဖိုင်သို့၊ အားလုံးကို terminal သို့" ဆိုသည့် ပုံစံကို ဖြစ်စေသည်။

### ၃.၄ `RotatingFileHandler`

Log ဖိုင် သည် အချိန်ကြာလာသည်နှင့် ကြီးထွားသည်။ ဖိုင် တစ်ခုတည်း
အဆက်မပြတ် ကြီးထွားလျှင် disk ပြည့်နိုင်သည်။ `RotatingFileHandler`
သည် ဖိုင် အရွယ်အစား သတ်မှတ် တန်ဖိုးကို ကျော်လျှင် ဖိုင်ကို
`run.log.1` သို့ ရွှေ့ပြီး ဖိုင် အသစ် စသည်။ `backupCount` သည်
သိမ်းထားမည့် ဖိုင် အနောက်ဆုတ် အရေအတွက် ဖြစ်သည်။

```python
import logging
import os
import tempfile
from logging.handlers import RotatingFileHandler

with tempfile.TemporaryDirectory() as tmp:
    path = os.path.join(tmp, "rotate.log")
    handler = RotatingFileHandler(path, maxBytes=250, backupCount=2,
                                  encoding="utf-8")
    handler.setFormatter(logging.Formatter("%(message)s"))

    logger = logging.getLogger("app.rotate")
    logger.handlers.clear()
    logger.propagate = False
    logger.setLevel(logging.INFO)
    logger.addHandler(handler)

    for i in range(1, 9):
        logger.info("record %02d " % i + "x" * 40)
    handler.close()

    names = sorted(n for n in os.listdir(tmp) if n.startswith("rotate.log"))
    print(len(names), names)
    # → 2 ['rotate.log', 'rotate.log.1']
    for name in names:
        body = open(os.path.join(tmp, name), encoding="utf-8").read().splitlines()
        print(name, len(body), body[0][:12], "->", body[-1][:12])
    # → rotate.log 4 record 05 xx -> record 08 xx
    # → rotate.log.1 4 record 01 xx -> record 04 xx
```

Record တစ်ခုစီသည် ဘိုက် ၅၀ ခန့် ရှိသည်။ `maxBytes=250` ဖြစ်သောကြောင့်
record လေးခု ရေးပြီးနောက် ဖိုင် လှည့်သည်။ record ရှစ်ခုအတွက်
လိုင်း လေးလိုင်း ပါသည့် ဖိုင် နှစ်ခု ဖြစ်သည်။ ဖိုင် အမည်များကို
မထုတ်ဘဲ အရေအတွက်ကိုသာ ထုတ်ခြင်းသည် run တစ်ကြိမ်နှင့် တစ်ကြိမ်
output တူစေရန် ဖြစ်သည်။ ဖိုင် လမ်းကြောင်းတွင် ယာယီ directory အမည်
ပါသောကြောင့် ထို လမ်းကြောင်းကို ထုတ်လျှင် run တစ်ခုစီတွင် output
မတူညီနိုင်ပါ။

`backupCount` သည် အရေးကြီးသည်။ Record အရေအတွက် တိုးလာလျှင်
ဖိုင် အရေအတွက်သည် `backupCount + 1` ကို မကျော်ပါ။ အဟောင်းဆုံး
ဖိုင် ကို ဖျက်သည်။ Record နှစ်ဆယ် ရေးလျှင် ဖိုင် သုံးခု (`keep.log`၊
`keep.log.1`၊ `keep.log.2`) တွင် လိုင်း ဆယ့်နှစ်လိုင်း သာ ကျန်သည်။
ပထမ record ရှစ်ခု ပျောက်သွားသည်။ ထို အပြုအမူသည် မှားခြင်း မဟုတ်ပါ —
log သည် အဟောင်းကို အမြဲ သိမ်းရန် မဟုတ်ပါ။ Disk မပြည့်စေရန်
ကန့်သတ်ထားခြင်း ဖြစ်သည်။ သို့သော် `backupCount` ကို သေးလွန်းလျှင်
ပြဿနာ ရှာရန် လိုအပ်သည့် အချိန်တွင် log မရှိတော့ပါ။ ထို အချက်ကို
အခန်း ၇ တွင် ဆုံးဖြတ်ချက် လမ်းညွှန် အဖြစ် ဖတ်မည်။

```mermaid
flowchart LR
    W["logger.info(record)"] --> C{"stream.tell() + len(record) > maxBytes ?"}
    C -->|မမှန်| A["rotate.log သို့ ရေး"]
    C -->|မှန်| R["rotate.log ပိတ်"]
    R --> D2["အဟောင်းဆုံး .2 ကို ဖျက်"]
    D2 --> D1[".1 ကို .2 သို့ ရွှေ့"]
    D1 --> D0["rotate.log ကို .1 သို့ ရွှေ့"]
    D0 --> N["rotate.log အသစ် ဖွင့်"]
    N --> A
```

**Figure 3 — ဖိုင် လှည့်သည့် အစဉ် နှင့် backupCount ၏ အခန်းကဏ္ဍ**

ပုံရှင်းလင်းချက်။ လုပ်ငန်းစဉ်သည် ဘယ်ဘက်မှ စသည်။ Record တစ်ခု
ရေးမည့် အခါ handler သည် လက်ရှိ ဖိုင်၏ အရွယ်အစားနှင့် ရေးမည့်
record ၏ အရှည်ကို ပေါင်းပြီး `maxBytes` နှင့် နှိုင်းယှဉ်သည်။
မကျော်လျှင် ဖိုင် ထဲ တိုက်ရိုက် ရေးသည်။ ကျော်လျှင် ဖိုင်ကို
ပိတ်ပြီး အနောက်ဆုတ် ဖိုင်များကို တစ်ဆင့်စီ ရွှေ့သည်။ အစဉ်သည်
အရေးကြီးသည် — အဟောင်းဆုံး ဖိုင် (`.2`) ကို အရင် ဖျက်ပြီး၊
ထို့နောက် `.1` ကို `.2` သို့ ရွှေ့သည်။ ထို အစဉ်ကြောင့် ဖိုင် တစ်ခု
ကျော် မပျောက်ပါ။ နောက်ဆုံးတွင် `rotate.log` ကို `.1` သို့ ရွှေ့ပြီး
ဖိုင် အသစ် ဖွင့်သည်။ `backupCount` က ကန့်သတ်သည့် ဖိုင် အရေအတွက်
သည် ထို ကွင်းဆက်၏ အရှည်ကို ဆုံးဖြတ်သည်။ `backupCount=2` ဆိုလျှင်
ဖိုင် သုံးခု (လက်ရှိ တစ်ခု + အနောက်ဆုတ် နှစ်ခု) သာ ကျန်သည်။

### ၃.၅ %-style နှင့် f-string

Log စာသားကို ဖန်တီးရာတွင် `%s` ပုံစံ (`logger.info("user %s", name)`)
ကို ဦးစားပေးသင့်သည်။ အကြောင်းရင်းမှာ စာသား ဖန်တီးမှုကို level
စစ်ပြီးမှ လုပ်သောကြောင့် ဖြစ်သည်။ f-string သည် ခေါ်မှု မတိုင်မီ
အလုပ်လုပ်ပြီးသား ဖြစ်သည်။ သို့သော် ထို ကွာခြားချက်ကို တိတိကျကျ
နားလည်ရန် လိုသည် — argument ၏ တန်ဖိုးကို တွက်ချက်ခြင်းသည်
f-string ဖြစ်စေ `%s` ဖြစ်စေ ခေါ်မှု မတိုင်မီ ဖြစ်သည်။ ကွာခြားသည်မှာ
*interpolation* (စာသား အတွင်း ထည့်သွင်းခြင်း) သာ ဖြစ်သည်။

```python
import logging

logging.basicConfig(level=logging.WARNING, format="%(levelname)s|%(message)s",
                    force=True)
calls = 0

def payload():
    global calls
    calls += 1
    return "big-json-blob" * 3

class Lazy:
    def __init__(self, fn):
        self.fn = fn
    def __str__(self):
        return self.fn()

logging.debug("dump %s", payload())
print("plain arg:", calls)
# → plain arg: 1
logging.debug("dump %s", Lazy(payload))
print("lazy arg:", calls)
# → lazy arg: 1
```

`plain arg` သည် 1 ဖြစ်သည် — argument ကို Python က ခေါ်မှု မတိုင်မီ
တွက်ချက်ပြီးသား ဖြစ်သည်။ `lazy arg` သည်လည်း 1 ဖြစ်သည် —
`Lazy` object ၏ `__str__` ကို မခေါ်ရသေးပါ။ Record ကို format
မလုပ်သောကြောင့် ဖြစ်သည်။ ထို နည်းလမ်းသည် ကြီးမားသည့် object
ကို စာသား အဖြစ် ပြောင်းရန် ကုန်ကျစရိတ် ကြီးလျှင် အသုံးဝင်သည်။
လက်တွေ့တွင် ထို အခြေအနေ မျိုး မကြာခဏ မတွေ့ရပါ။ အရေးကြီးသည်မှာ
`%s` ပုံစံကို သုံးခြင်းသည် ဖတ်ရှုရ လွယ်ပြီး ကုန်ကျစရိတ် မပိုခြင်း
ဖြစ်သည်။

Argument အရေအတွက် မကိုက်လျှင် မည်သို့ ဖြစ်သနည်း။ Error သည်
log ခေါ်သည့် အခိုက်တွင် မ တက် ပါ။ Format လုပ်သည့် အခိုက်တွင် တက်
သည်။

```python
import logging

record = logging.LogRecord("t", logging.WARNING, "t.py", 1,
                           "bad %d/%s", (3,), None)
try:
    record.getMessage()
except TypeError as exc:
    print(type(exc).__name__, "|", exc)
# → TypeError | not enough arguments for format string
print(repr(record.msg), record.args)
# → 'bad %d/%s' (3,)
```

ထို အပြုအမူသည် ထင်ရှားသည့် အကျိုးဆက် တစ်ခု ရှိသည်။
`logger.warning("bad %d/%s", 3)` ဟု ရေးထားသည့် bug သည် log လိုင်း
ထွက်သည့် အခိုက်တွင်သာ ပေါ်သည်။ level မမီလျှင် ထို bug သည်
လုံးဝ မပေါ်ပါ။ ထို အခြေအနေတွင် logging module သည်
"Logging error" ဟု stderr တွင် ရေးပြီး ဆက်လုပ်သည် — program မရပ်ပါ။
ထို အပြုအမူကို အခန်း ၅ တွင် အတိအကျ ဖတ်မည်။

### ၃.၆ Exception ကို မှတ်တမ်း တင်ခြင်း

`except` block ထဲတွင် `logger.exception("lookup failed")` ကို ခေါ်လျှင်
traceback အပါ ရေးသည်။ ၎င်းသည် `logger.error(..., exc_info=True)` နှင့်
အတူတူ ဖြစ်သည်။ ထို ခေါ်မှုတွင် လိုင်း ခြောက်လိုင်း ထွက်သည် —
ပထမ လိုင်းသည် မိမိ ရေးသည့် စာသား ဖြစ်ပြီး ကျန်ငါးလိုင်းသည်
traceback ဖြစ်သည်။ ထို အရေအတွက်သည် exception အမျိုးအစားနှင့်
stack အနက် ပေါ် မူတည်သည်။ `logger.exception()` ကို `except` block
အပြင်တွင် ခေါ်လျှင် ၎င်းသည် "NoneType: None" ဟု ရေးသည် —
ထို စာသားသည် အသုံးမဝင်ပါ။ "log တွင် traceback မပါ" ဆိုသည့် bug
များ၏ အကြောင်းရင်းမှာ ထို အချက် ဖြစ်သည်။

## ၄။ အဆင့် ၃ — Advanced: logger သစ်ပင်၊ propagation နှင့် filter

### ၄.၁ logger အမည် နှင့် သစ်ပင်ပုံစံ

Logger များသည် အမည် ဖြင့် သစ်ပင်ပုံစံ (tree) ဖွဲ့စည်းသည်။ အမည်တွင်
အစက်ပါလျှင် အစက်သည် အဆင့်ခွဲကို ပြသည်။ `app.db` သည် `app` ၏
child ဖြစ်သည်။ `app` သည် root ၏ child ဖြစ်သည်။
ထို ဖွဲ့စည်းပုံကို `logging.Logger.manager.loggerDict` ဟု
ခေါ်သည့် dict တွင် သိမ်းထားသည်။

```python
import logging

print("registrations at start:", len(logging.Logger.manager.loggerDict))
# → registrations at start: 0
alpha = logging.getLogger("alpha")
print("after 'alpha':", sorted(logging.Logger.manager.loggerDict))
# → after 'alpha': ['alpha']
gamma = logging.getLogger("alpha.beta.gamma")
print("after deep name:", sorted(logging.Logger.manager.loggerDict))
# → after deep name: ['alpha', 'alpha.beta', 'alpha.beta.gamma']
print({k: type(v).__name__ for k, v in sorted(logging.Logger.manager.loggerDict.items())})
# → {'alpha': 'Logger', 'alpha.beta': 'PlaceHolder', 'alpha.beta.gamma': 'Logger'}
print("parent chain of gamma:", end=" ")
chain, node = [], gamma.parent
while node is not None:
    chain.append(node.name)
    node = node.parent
print(chain)
# → parent chain of gamma: ['alpha', 'root']
```

`alpha.beta` သည် `Logger` မဟုတ်ပါ — `PlaceHolder` ဖြစ်သည်။ ထို object
သည် "ဤ အမည်ကို တစ်စုံတစ်ခုက ရည်ညွှန်းဖူးသည်၊ သို့သော် logger
မဖန်တီးရသေးပါ" ဟု မှတ်ထားသည်။ `getLogger("alpha.beta")` ကို
ခေါ်သည့် အခါမှ `PlaceHolder` နေရာတွင် `Logger` အစစ် ဝင်လာသည်။
ထို အသေးစိတ်ကို သိထားခြင်းသည် `loggerDict` ကို စစ်ဆေးသည့်
အခါ အထောက်အကူ ဖြစ်သည်။

`gamma.parent` သည် `alpha` ဖြစ်သည်၊ `alpha.beta` မဟုတ်ပါ။ ထို အချက်
သည် အရေးကြီးသည် — parent ကို ရှာသည့် အခါ အမည် တစ်ဆင့်ချင်း
အနီးဆုံး `Logger` object ကို ယူသည်။ `PlaceHolder` ကို ကျော်သွားသည်။
ထို ကြောင့် `alpha.beta` ကို ဘယ်တော့မှ မခေါ်ခဲ့လျှင်ပင်
`alpha.beta.gamma` ၏ record သည် `alpha` ၏ handler သို့ တိုက်ရိုက်
ရောက်သည်။ ထို အပြုအမူသည် သစ်ပင်ပုံစံကို ကြည့်ရုံဖြင့် မထင်ရှားပါ။

```mermaid
flowchart TD
    R["root — level WARNING (မူလ)"] --> A["app — handler: file"]
    A --> D["app.db — level DEBUG"]
    A --> W["app.worker — level INFO"]
    D --> D1["app.db.pool — level NOTSET"]
    R --> L["library — propagate=False"]
```

**Figure 4 — logger အမည် ဖြင့် ဖွဲ့စည်းသည့် သစ်ပင်ပုံစံ နှင့် handler ရှိသည့် အဆင့်**

ပုံရှင်းလင်းချက်။ သစ်ပင်ထိပ်တွင် `root` logger ရှိသည်။ မူလ level သည်
`WARNING` ဖြစ်သည်။ ၎င်း၏ အောက်တွင် `app` ရှိပြီး `app` တွင် file
handler တစ်ခု တပ်ထားသည်။ ထို handler သည် သစ်ပင်၏ မည်သည့်
အဆင့်တွင်မဆို ရှိနိုင်သည် — ဤ နေရာတွင် အလယ်အဆင့်တွင် ရှိသည်။
`app` ၏ အောက်တွင် `app.db` (level `DEBUG`) နှင့် `app.worker`
(level `INFO`) ရှိသည်။ `app.db` သည် `app.db.pool` ကို ထပ်ခွဲထားပြီး
ထို အောက်ဆုံး logger တွင် level မသတ်မှတ်ထားပါ (`NOTSET`)။ Record
တစ်ခုကို `app.db` တွင် ထုတ်လျှင် ၎င်း၏ ကိုယ်ပိုင် handler မရှိပါက
`propagate` အတိုင်း `app` သို့ ရောက်ပြီး ထို နေရာရှိ file handler က
ရေးသည်။ ထို့နောက် `root` သို့ ဆက် ရောက်သည်။ ညာဘက်ရှိ `library`
တွင် `propagate=False` ထားသည့်အတွက် ၎င်း၏ record သည် root သို့
မရောက်ပါ။ Library များတွင် ဤ ပုံစံကို သုံးခြင်းသည် application ၏
log ဖိုင်ထဲသို့ library ၏ စာသား ရောမလာစေရန် ကာကွယ်သည်။

### ၄.၂ propagation ၏ အမှန်တကယ် သဘောတရား

Propagation နှင့် ပတ်သက်၍ လူ အများစု မှားတတ်သည့် အချက် တစ်ခု
ရှိသည်။ Record သည် parent logger သို့ ရောက်သည့် အခါ parent ၏
**level ကို ပြန်မစစ်ပါ**။ စစ်သည်မှာ handler ၏ level သာ ဖြစ်သည်။

```python
import io
import logging

buf = io.StringIO()
parent_handler = logging.StreamHandler(buf)
parent_handler.setFormatter(
    logging.Formatter("%(name)s|%(levelname)s|%(message)s"))

parent = logging.getLogger("svc")
parent.setLevel(logging.ERROR)
parent.handlers.clear()
parent.addHandler(parent_handler)
parent.propagate = False

child = logging.getLogger("svc.worker")
child.setLevel(logging.DEBUG)
child.info("info from child")

print(buf.getvalue().splitlines())
# → ['svc.worker|INFO|info from child']
print("parent level:", parent.level, "child level:", child.level)
# → parent level: 40 child level: 10
```

Parent ၏ level သည် `ERROR` (40) ဖြစ်သော်လည်း `INFO` (20) record သည်
buffer ထဲ ရောက်သည်။ အဘယ်ကြောင့်ဆိုလျှင် level စစ်ဆေးမှုသည်
record ကို ဖန်တီးသည့် logger တွင်သာ တစ်ကြိမ် ဖြစ်သည်။ ထို နောက်
ပိုင်းတွင် handler များ၏ level သာ စစ်သည်။ ထို အချက်သည် အလွန်
အသုံးဝင်သည် — child logger တွင် level ကို လျှော့ချပြီး လိုအပ်သည့်
module တစ်ခုတည်းအတွက် `DEBUG` ကို ဖွင့်နိုင်သည်။ Parent ၏ level
သည် ထို ဆုံးဖြတ်ချက်ကို အနှောင့်အယှက် မဖြစ်စေပါ။

သို့သော် ထို အချက်တွင် ဆန့်ကျင်ဘက် အခြမ်း ရှိသည်။ Parent logger ၏
level ကို မြှင့်လျှင် child ၏ log ကို မရပ်တန့်နိုင်ပါ။ Child ၏ level
ကိုသာ မြှင့်ရသည်။ ထို ကြောင့် root level ကို `ERROR` တင်လိုက်လျှင်
log အားလုံး ရပ်မည်ဟု ထင်ခြင်းသည် မှားသည်။
Library တစ်ခုက `propagate=False` မထားဘဲ ကိုယ်ပိုင် handler မပါလျှင်
ထို library ၏ log သည် root သို့ ရောက်ပြီး root ၏ handler က ရေးသည်။
ထို အခြေအနေတွင် root ၏ level သည် အကျိုးမသက်ရောက်ပါ။

Handler ၏ level ကမူ အမြဲ စစ်သည်။ ထို ကြောင့် record ကို ဖန်တီးသည့်
logger ၏ level ကို လျှော့ထားပြီး handler ၏ level ဖြင့် ထပ်မံ ကန့်သတ်နိုင်သည်။
Handler ၏ level မမီသည့် record ကို ထို handler က လက်မခံပါ။

### ၄.၃ log နှစ်ကြိမ် ထွက်ခြင်း

အခန်း ၄.၁ ၏ ပုံကို ပြန်ကြည့်ပါ။ `app.db` တွင် handler တစ်ခု ရှိပြီး
`propagate` သည် `True` ဖြစ်လျှင် record သည် `app` ၏ handler သို့
ရောက်မည်။ `app` တွင်လည်း handler ရှိလျှင် ထို handler ကလည်း
ရေးမည်။ ထို အခါ လိုင်း နှစ်လိုင်း ထွက်သည်။ ထို အပြုအမူသည်
မှားခြင်း မဟုတ်ပါ — တစ်ချိန်တည်းတွင် နေရာ နှစ်ခုသို့ ရေးခြင်း
ဖြစ်သည်။ ပြဿနာမှာ နေရာ နှစ်ခုစလုံး တူညီသည့် ဖိုင် ဖြစ်နေခြင်း
ဖြစ်သည်။

```python
import io
import logging

capture = io.StringIO()
root = logging.getLogger()
root.handlers.clear()
root.setLevel(logging.INFO)
root.addHandler(logging.StreamHandler(capture))

db = logging.getLogger("app.db")
db.setLevel(logging.INFO)
db.addHandler(logging.StreamHandler(capture))
db.info("row inserted")
print(capture.getvalue().splitlines())
# → ['row inserted', 'row inserted']

db.handlers.clear()
capture.truncate(0)
capture.seek(0)
db.info("row inserted")
print(capture.getvalue().splitlines())
# → ['row inserted']
```

ထို code သည် တမင်တကာ ဖန်တီးထားသည့် ဥပမာ ဖြစ်သည်။ လက်တွေ့တွင်
ထို အခြေအနေ ကို မသိဘဲ ဖန်တီးမိတတ်သည်။ အဖြစ်များသည့် ပုံစံမှာ
module တစ်ခုက `logging.basicConfig(...)` ခေါ်ပြီး နောက် တစ်ခုက
`logger.addHandler(logging.StreamHandler())` ခေါ်ခြင်း ဖြစ်သည်။
ထို အခါ root တွင်လည်း handler ရှိ၊ logger တွင်လည်း handler ရှိ၊
record သည် နှစ်ကြိမ် ရေးခံရသည်။

ဖြေရှင်းရန် နည်းလမ်း နှစ်ခု ရှိသည်။ ပထမ — handler ကို တစ်နေရာတည်း
(root) တွင်သာ ထားပြီး logger အားလုံး `propagate=True` ဖြင့်
ထို နေရာသို့ ပို့ခြင်း။ ဒုတိယ — logger တွင် ကိုယ်ပိုင် handler
ထားလျှင် `propagate=False` သတ်မှတ်ခြင်း။ ဒုတိယ နည်းလမ်းသည်
သစ်ပင်ပုံစံ၏ အကျိုးကျေးဇူးကို လျှော့ချသော်လည်း ထင်ရှားသည်။
Library တွင် ပထမ နည်းလမ်းကို သုံးရသည် — library သည် handler
မထည့်ရပါ။

### ၄.၄ handler မရှိသည့် logger — `lastResort`

`propagate=False` သတ်မှတ်ပြီး ကိုယ်ပိုင် handler မထည့်လျှင်
ဘာဖြစ်သနည်း။ Python တွင် `lastResort` ဟု ခေါ်သည့် အရန်နေရာ
တစ်ခု ရှိသည်။

```python
import logging

orphan = logging.getLogger("nightly.job")
orphan.handlers.clear()
orphan.propagate = False
orphan.setLevel(logging.DEBUG)
print("handlers:", len(orphan.handlers), "propagate:", orphan.propagate)
# → handlers: 0 propagate: False
print("lastResort:", logging.lastResort.level, type(logging.lastResort).__name__)
# → lastResort: 30 _StderrHandler
orphan.info("silent")
orphan.warning("printed by lastResort to stderr")
```

နောက်ဆုံး လိုင်း တစ်လိုင်းသာ ပေါ်သည်။ `INFO` ကို `lastResort` ၏
level ဖြစ်သည့် `WARNING` က ပိတ်ထားသည်။ ထို အပြုအမူသည်
မမျှော်လင့်သည့် နေရာတွင် စာသား ထွက်လာစေနိုင်သည်။ ထို ကြောင့်
`propagate=False` သတ်မှတ်လျှင် ကိုယ်ပိုင် handler ကိုပါ ထည့်ရန်
လိုအပ်သည်။

### ၄.၅ `getLogger(__name__)` — module တစ်ခုစီအတွက် logger

Module တစ်ခုစီတွင် ထိပ်ပိုင်း၌ `logger = logging.getLogger(__name__)`
ဟု ရေးခြင်းသည် စံဖြစ်သည်။ `__name__` သည် module ၏ အမည် ဖြစ်သည်။
ထို အမည်သည် သစ်ပင်ပုံစံတွင် အလိုအလျောက် နေရာ ရသည်။

`db.py`:

```python
import logging

log = logging.getLogger(__name__)

def insert(row):
    log.debug("insert row id=%s", row["id"])
    return True
```

`app.py`:

```python
import logging
from db import insert

logging.basicConfig(level=logging.DEBUG,
                    format="%(name)-12s|%(levelname)-7s|%(message)s")
log = logging.getLogger(__name__)
log.info("starting")
insert({"id": 7})
# → __main__    |INFO   |starting
# → db          |DEBUG  |insert row id=7
```

ထို output သည် module အမည်ကို ဘယ်ဘက်တွင် ချိန်ညှိပြသည်။
`%(name)-12s` ၏ `-12` သည် ဘယ်ဘက် ချိန်ညှိပြီး အနည်းဆုံး
အကျယ် 12 လိုက်မ်း ယူသည်။ ထို ကြောင့် လိုင်းများ ညီညာသည်။
ပထမ လိုင်း၏ အမည်သည် `__main__` ဖြစ်သည်။ `app.py` ကို
တိုက်ရိုက် run သောကြောင့် ဖြစ်သည်။ Module အဖြစ် import လုပ်လျှင်
အမည်သည် `app` ဖြစ်မည်။ ထို ကွာခြားချက်သည် log ဖတ်ရှုသူကို
မှားယွင်းစေနိုင်သည်။ ထို ကြောင့် `__name__` ကို သုံးခြင်းသည်
"ဖိုင် အမည်" မဟုတ်၊ "import အမည်" ဖြစ်သည်ကို သိထားရသည်။

ဤ ပုံစံ၏ အကျိုးကျေးဇူးမှာ level ကို module အလိုက် ထိန်းနိုင်ခြင်း
ဖြစ်သည်။ Application တွင် "noisy" ဖြစ်သည့် module တစ်ခု ရှိလျှင်
ထို module ၏ logger ကို သာ ပိတ်နိုင်သည်။

```python
import logging

logging.basicConfig(level=logging.INFO, format="%(name)s|%(levelname)s|%(message)s",
                    force=True)
logging.getLogger("urllib3").setLevel(logging.WARNING)
logging.getLogger("app.verbose").setLevel(logging.WARNING)
print("urllib3 level:", logging.getLogger("urllib3").level)
# → urllib3 level: 30
print("root level:", logging.getLogger().level)
# → root level: 20
```

### ၄.၆ handler ၏ လုပ်ငန်းစဉ် နှင့် filter

Handler တစ်ခုကို record တစ်ခု ရောက်သည့် အခါ အဆင့် လေးဆင့်
ဖြစ်သည်။

1. Handler ၏ level နှင့် record ၏ level ကို နှိုင်းယှဉ်သည်။
2. Handler တွင် တပ်ထားသည့် filter များကို အစဉ်လိုက် ခေါ်သည်။
   filter တစ်ခုက `False` ပြန်လျှင် ထို record ကို ပယ်သည်။
3. formatter က စာသား ဖန်တီးသည်။
4. stream သို့ ရေးပြီး `flush()` ခေါ်သည်။

Filter သည် level ဖြင့် မခွဲနိုင်သည့် အခြေအနေများအတွက် ဖြစ်သည်။
ဥပမာ — health check request များကို log မတင်လိုခြင်း။

```python
import io
import logging

class NoHealthCheck(logging.Filter):
    def filter(self, record):
        return "GET /health" not in record.getMessage()

buf = io.StringIO()
handler = logging.StreamHandler(buf)
handler.setFormatter(logging.Formatter("%(message)s"))
handler.addFilter(NoHealthCheck())

logger = logging.getLogger("web.access")
logger.handlers.clear()
logger.propagate = False
logger.setLevel(logging.INFO)
logger.addHandler(handler)

for path in ("/health", "/cart", "/health", "/pay"):
    logger.info("GET %s 200", path)
print("kept:", buf.getvalue().splitlines())
# → kept: ['GET /cart 200', 'GET /pay 200']
print("filters on handler:", len(handler.filters))
# → filters on handler: 1
```

Filter ကို logger တွင်လည်း တပ်နိုင်သည်။ Logger တွင် တပ်လျှင်
record ကို handler များသို့ မပို့မီ စစ်သည်။ Handler တွင် တပ်လျှင်
ထို handler တစ်ခုတည်းအတွက် စစ်သည်။ ထို ကွာခြားချက်သည်
အသုံးဝင်သည် — ဖိုင်တွင် အားလုံး သိမ်းပြီး terminal တွင်
အချို့ကို ချန်နိုင်သည်။

Filter သည် record ကို ပြင်ဆင်လည်း ရသည်။ `filter()` ထဲတွင်
`record.rid = ...` ဟု attribute အသစ် ထည့်လျှင် formatter တွင်
`%(rid)s` ဖြင့် ဖတ်နိုင်သည်။ `extra={"rid": "ab12"}` ဖြင့် ပေးလိုက်သည့်
field သည်လည်း ထို နေရာတွင် ရောက်နေသည်။ `extra` ၏ key များသည်
`LogRecord` ၏ attribute အဖြစ် ထည့်ခံရသည်။ ထို နေရာတွင် သတိထားရမည့်
အချက် တစ်ခု ရှိသည် — ရှိပြီးသား attribute အမည်ကို သုံးလျှင်
`KeyError` တက်သည်။

```python
import io
import logging

logger = logging.getLogger("k")
logger.handlers.clear()
logger.propagate = False
logger.setLevel(logging.INFO)
logger.addHandler(logging.StreamHandler(io.StringIO()))
try:
    logger.info("boom", extra={"message": "x"})
except KeyError as exc:
    print("KeyError:", exc)
# → KeyError: "Attempt to overwrite 'message' in LogRecord"
```

ထို error သည် ကောင်းသည်။ `message` ကို ထပ်ရေးလျှင် formatter
က မည်သည့် တန်ဖိုးကို ယူမည်ကို မရှင်းတော့ပါ။ ထို ကြောင့် module
သည် တိတ်ဆိတ်စွာ မဖျက်ဘဲ error တက်သည်။ သတိထားရမည့် အချက် —
ထို error သည် level စစ်ဆေးမှု အောင်မြင်မှသာ တက်သည်။ `INFO` ကို
ပိတ်ထားသည့် application တွင် ထို bug သည် တိတ်ဆိတ်စွာ
ကွယ်နေမည်။

## ၅။ အဆင့် ၄ — Expert: module အတွင်း ဖြစ်ပျက်ပုံ

ဤ အခန်းသည် `logging` module ၏ source ကို ဖတ်ရှုသူ အတွက် ဖြစ်သည်။
Log ခေါ်မှု တစ်ခုသည် မည်သည့် method များ ဖြတ်သန်းသည်ကို သိထားလျှင်
"log မထွက်"၊ "log နှစ်ကြိမ် ထွက်"၊ "log နှေးသည်" ဆိုသည့် ပြဿနာ
သုံးမျိုးကို ကုဒ် မဖတ်ဘဲ ခန့်မှန်းနိုင်မည်။

### ၅.၁ `LogRecord` တစ်ခု ဖြတ်သန်းသည့် method များ

```text
logger.warning("disk full")
   |
   v
Logger._log()      isEnabledFor()
   |
   v
Logger.makeRecord() findCaller -> walk
   |
   v
Logger.handle()    logger filters
   |
   v
Logger.callHandlers() this + parents
   |
   v
Handler.handle()   level, acquire
   |
   v
Handler.emit()     formatter.format()
   |
   v
Stream.write() + flush()
```

**Figure 5 — log ခေါ်မှု တစ်ခု ဖြတ်သန်းသည့် method လမ်းကြောင်း**

ပုံရှင်းလင်းချက်။ လမ်းကြောင်းသည် အပေါ်မှ အောက်သို့ ဆင်းသည်။
`logger.warning()` ခေါ်သည့် အခါ ပထမ ရောက်သည့် နေရာမှာ
`Logger._log()` ဖြစ်ပြီး ထို နေရာတွင် `isEnabledFor()` ဖြင့် level ကို
စစ်သည်။ ထို စစ်ဆေးမှု မအောင်လျှင် အောက်သို့ မဆက်ပါ — ထို ကြောင့်
ပိတ်ထားသည့် level ၏ ကုန်ကျစရိတ်သည် အလွန် နည်းသည်။ အောင်လျှင်
`makeRecord()` က `LogRecord` ကို ဖန်တီးပြီး `findCaller()` ဖြင့်
ခေါ်သည့် ဖိုင်၊ လိုင်း နှင့် function အမည်ကို ရှာသည်။ ထို ရှာမှုသည်
stack frame များကို လျှောက်သည် — ထို နေရာသည် log ခေါ်မှု၏
အကုန်အကျဆုံး အပိုင်း ဖြစ်သည်။ ထို့နောက် `handle()` က logger တွင်
တပ်ထားသည့် filter များကို ခေါ်သည်။ `callHandlers()` သည် ဤ logger ၏
handler များကို အစဉ်လိုက် ခေါ်ပြီး `propagate=True` ဖြစ်လျှင်
parent များသို့ ဆက်တက် သည်။ Handler တစ်ခုစီတွင် `handle()` က
level ကို စစ်ပြီး lock ကို ယူကာ `emit()` ကို ခေါ်သည်။ `emit()` က
formatter ဖြင့် စာသား ဖန်တီးပြီး stream သို့ ရေးကာ `flush()` ခေါ်သည်။
ဤ လမ်းကြောင်းတွင် အဆင့် တစ်ဆင့်စီသည် "ပယ်နိုင်" သည့် နေရာ ဖြစ်သည် —
ထို ကြောင့် log မထွက်သည့် အကြောင်းရင်း ခြောက်ခု ရှိနိုင်သည်။

### ၅.၂ `isEnabledFor()` ၏ cache

`level` စစ်ဆေးမှုကို log ခေါ်မှု တိုင်းတွင် လုပ်ရသည်။ Application
တစ်ခုတွင် တစ်စက္ကန့်လျှင် ထောင် ဂဏန်း ခေါ်နိုင်သည်။ ထို ကြောင့်
module သည် ရလဒ်ကို logger object ပေါ်တွင် cache လုပ်ထားသည်။

```python
import logging

logger = logging.getLogger("cache.demo")
logger.handlers.clear()
logger.propagate = False
logger.setLevel(logging.INFO)
print("cache before:", dict(logger._cache))
# → cache before: {}
print("isEnabledFor(DEBUG):", logger.isEnabledFor(logging.DEBUG))
# → isEnabledFor(DEBUG): False
print("after DEBUG probe:", dict(logger._cache))
# → after DEBUG probe: {10: False}
print("isEnabledFor(WARNING):", logger.isEnabledFor(logging.WARNING))
# → isEnabledFor(WARNING): True
print("after WARNING probe:", dict(logger._cache))
# → after WARNING probe: {10: False, 30: True}
logger.setLevel(logging.DEBUG)
print("after setLevel:", dict(logger._cache))
# → after setLevel: {}
print("isEnabledFor(DEBUG):", logger.isEnabledFor(logging.DEBUG))
# → isEnabledFor(DEBUG): True
print("cache now:", dict(logger._cache))
# → cache now: {10: True}
```

Cache သည် ကိန်း (level no) မှ boolean သို့ ဆက်စပ်သည့် dict ဖြစ်သည်။
`setLevel()` ခေါ်တိုင်း cache ကို ရှင်းသည်။ ထို ကြောင့် level ပြောင်းလျှင်
ရလဒ် ချက်ချင်း မှန်လာသည်။ ဤ အသေးစိတ်ကို သိထားခြင်း၏ အကျိုးကျေးဇူးမှာ
`_cache` ကို ကိုယ်တိုင် မပြင်ရန် သိခြင်း ဖြစ်သည်။ တတိယပါတီ ကုဒ်တစ်ခုက
`logger.level` ကို တိုက်ရိုက် သတ်မှတ်လျှင် (`logger.level = 10`)
cache မရှင်းပါ — ထို အခါ log သည် ရှေးကျသည့် ဆုံးဖြတ်ချက်အတိုင်း
ဆက်လုပ်သည်။ `setLevel()` ကို သာ သုံးရသည်။

Level မမီသည့် ခေါ်မှုသည် format လုပ်ခြင်း လုံးဝ မရှိသည်ကို
အရေအတွက် ဖြင့် တိုင်းနိုင်သည်။

```python
import io
import logging

class CountingFormatter(logging.Formatter):
    def __init__(self, fmt):
        super().__init__(fmt)
        self.count = 0
    def format(self, record):
        self.count += 1
        return super().format(record)

formatter = CountingFormatter("%(message)s")
handler = logging.StreamHandler(io.StringIO())
handler.setFormatter(formatter)
logger = logging.getLogger("cost")
logger.handlers.clear()
logger.propagate = False
logger.setLevel(logging.WARNING)
logger.addHandler(handler)

for i in range(1000):
    logger.debug("noise %d", i)
print("formatter calls at WARNING:", formatter.count)
# → formatter calls at WARNING: 0

logger.setLevel(logging.DEBUG)
for i in range(1000):
    logger.debug("noise %d", i)
print("formatter calls at DEBUG:", formatter.count)
# → formatter calls at DEBUG: 1000
```

ခေါ်မှု တစ်ထောင် လုပ်ခဲ့သည်။ `WARNING` level တွင် formatter ကို
တစ်ကြိမ်မှ မခေါ်ပါ။ `DEBUG` level တွင် တစ်ထောင် ခေါ်သည်။ ထို
ကွာခြားချက်သည် "log ကုန်ကျစရိတ်" ၏ အဓိက အစိတ်အပိုင်း ဖြစ်သည်။
ထို ကြောင့် production တွင် level ကို မြင့်ထားခြင်းသည် ကုဒ် မပြင်ဘဲ
ကုန်ကျစရိတ် ကို လျှော့ချသည်။

သို့သော် ထို cache သည် `msg % args` ကို မတားပါ။ Argument ကို
Python က ခေါ်မှု မတိုင်မီ တွက်ချက်ပြီးသား ဖြစ်သည် (အခန်း ၃.၅)။
ထို ကြောင့် ကြီးမားသည့် စာသား ဖန်တီးမှုကို ရှောင်ရန်
`isEnabledFor()` ကို ကိုယ်တိုင် စစ်ရသည်။

### ၅.၃ Thread များစွာ နှင့် lock

`logging` module သည် thread-safe ဖြစ်သည်။ ထို အာမခံချက်ကို
`logging._lock` ဟု ခေါ်သည့် တစ်ခုတည်းသော `RLock` ဖြင့် ပေးသည်။

```python
import logging

print("_lock type:", type(logging._lock).__name__)
# → _lock type: RLock
```

`RLock` (reentrant lock) ဖြစ်ရခြင်း အကြောင်းရင်း ရှိသည်။ Handler
တစ်ခု၏ `emit()` ထဲမှ ထပ်၍ log ရေးလျှင် ထို thread သည် lock ကို
ထပ် ယူရသည်။ သာမန် `Lock` ဖြစ်လျှင် ထို နေရာတွင် ကိုယ်တိုင်
ကိုယ် ပိတ်မိမည်။

```python
import logging
import os
import tempfile
import threading

with tempfile.TemporaryDirectory() as tmp:
    path = os.path.join(tmp, "threads.log")
    handler = logging.FileHandler(path, encoding="utf-8")
    handler.setFormatter(logging.Formatter("%(threadName)s|%(message)s"))
    logger = logging.getLogger("pool")
    logger.handlers.clear()
    logger.propagate = False
    logger.setLevel(logging.INFO)
    logger.addHandler(handler)

    def work(n):
        for i in range(100):
            logger.info("worker %d line %d", n, i)

    threads = [threading.Thread(target=work, args=(n,), name="w%d" % n)
               for n in range(8)]
    for t in threads:
        t.start()
    for t in threads:
        t.join()
    handler.close()

    body = open(path, encoding="utf-8").read().splitlines()
    print("total lines:", len(body))
    # → total lines: 800
    print("distinct:", len(set(body)))
    # → distinct: 800
    print("torn lines:", sum(1 for line in body if "|worker" not in line))
    # → torn lines: 0
```

Thread ရှစ်ခုက တစ်ခုစီ လိုင်း တစ်ရာ ရေးသည်။ ရလဒ်မှာ လိုင်း ရှစ်ရာ
ဖြစ်ပြီး တစ်လိုင်းမှ မပျောက်၊ မရောနှော။ `torn lines` သည် သုည
ဖြစ်သည် — လိုင်း တစ်ခုတည်းကို thread နှစ်ခု တစ်ချိန်တည်း
မရေးနိုင်ပါ။ ထို အာမခံချက်သည် record တစ်ခုစီအတွက် lock ကို
`Handler.handle()` တွင် ယူခြင်းကြောင့် ဖြစ်သည်။

```mermaid
sequenceDiagram
    participant T1 as Thread w0
    participant T2 as Thread w1
    participant L as logging._lock
    participant F as threads.log
    T1->>L: acquire()
    T1->>F: write("w0|worker 0 line 0")
    T1->>L: release()
    T2->>L: acquire()
    T2->>F: write("w1|worker 1 line 0")
    T2->>L: release()
    Note over T1,F: record တစ်ခုစီသည် lock အောက်တွင် တစ်လိုင်းတည်း ရေးသည်
```

**Figure 6 — thread နှစ်ခု lock တစ်ခုကို အလှည့်ကျ ယူခြင်း**

ပုံရှင်းလင်းချက်။ ဤ ပုံသည် အချိန် အစဉ်အတိုင်း အောက်သို့ ဆင်းသည့်
ပုံစံ ဖြစ်သည်။ ပထမ thread က lock ကို ယူပြီး ဖိုင်သို့ လိုင်း တစ်လိုင်း
ရေးသည်။ ထို အတောအတွင်း ဒုတိယ thread သည် lock ကို မရနိုင်သောကြောင့်
စောင့်သည်။ ပထမ thread က lock ကို ပြန်ပေးပြီးမှ ဒုတိယ thread က
lock ကို ယူပြီး ကိုယ်ပိုင် လိုင်းကို ရေးသည်။ ထို အစဉ်ကြောင့်
လိုင်း တစ်လိုင်း၏ byte များ အလယ်တွင် အခြား thread ၏ byte များ
ဝင်မလာနိုင်ပါ။ ပုံ၏ အောက်ခြေ မှတ်ချက်က ထို အာမခံချက်၏ အနှစ်သာရ
ဖြစ်သည် — ကာကွယ်မှုသည် `logger` တွင် မဟုတ်ဘဲ handler ၏ ရေးသည့်
အဆင့်တွင် ရှိသည်။ ထို ကြောင့် logger တစ်ခုတည်းကို handler များစွာ
တပ်ထားလျှင်လည်း လိုင်း တစ်ခုစီသည် သီးခြား ကာကွယ်ခံရသည်။

### ၅.၄ အခြေခံ ကုန်ကျစရိတ် — `findCaller()` နှင့် `stacklevel`

Log ခေါ်မှု တိုင်းတွင် `findCaller()` က stack frame များကို လျှောက်သည်။
ထို လျှောက်မှုကို `stacklevel` parameter ဖြင့် ထိန်းသည်။

```python
import io
import logging

buf = io.StringIO()
handler = logging.StreamHandler(buf)
handler.setFormatter(logging.Formatter("%(funcName)s|%(message)s"))
logger = logging.getLogger("stack")
logger.handlers.clear()
logger.propagate = False
logger.setLevel(logging.INFO)
logger.addHandler(handler)

def helper():
    logger.info("from helper")

def wrapper():
    logger.info("via wrapper", stacklevel=2)

def outer():
    wrapper()

helper()
print("direct:", buf.getvalue().splitlines())
# → direct: ['helper|from helper']
buf.truncate(0)
buf.seek(0)
outer()
print("stacklevel=2:", buf.getvalue().splitlines())
# → stacklevel=2: ['outer|via wrapper']
```

`stacklevel=1` (မူလ) သည် `logger.info()` ကို တိုက်ရိုက် ခေါ်သည့်
function ကို ယူသည်။ `stacklevel=2` သည် တစ်ဆင့် အပေါ်သို့ တက်၍
`wrapper()` ကို ခေါ်သည့် `outer()` ကို ယူသည်။ Wrapper function
တစ်ခု ရေးပြီး log ကို အတွင်းမှ ထုတ်လျှင် ထို parameter ကို
မပေးလျှင် log တွင် wrapper ၏ အမည် ပေါ်မည် — ရောဂါ ရှာရာတွင်
မှားယွင်းစေသည်။

ထို frame လျှောက်ခြင်းသည် log ခေါ်မှု တစ်ခု၏ ကုန်ကျစရိတ်
အများစု ဖြစ်သည်။ ထို ကြောင့် တစ်စက္ကန့် သိန်း ဂဏန်း ခေါ်သည့်
loop အတွင်း `DEBUG` log ထားလျှင် ကုန်ကျစရိတ် သိသာလာသည်။
ထို ကြောင့် level ကို မြင့်ထားခြင်းသည် ထို လုပ်ငန်း တစ်ခုလုံးကို
ကျော်သွားစေသည်။

Format လုပ်ခြင်းသည် handler တစ်ခုစီအတွက် တစ်ကြိမ်စီ ဖြစ်သည်။
Handler သုံးခု တပ်ထားလျှင် format သုံးကြိမ် ဖြစ်သည်။

```python
import io
import logging

count = [0]

class Counting(logging.Formatter):
    def format(self, record):
        count[0] += 1
        return super().format(record)

logger = logging.getLogger("fan")
logger.handlers.clear()
logger.propagate = False
logger.setLevel(logging.INFO)
for i in range(3):
    h = logging.StreamHandler(io.StringIO())
    h.setFormatter(Counting("%(message)s-" + str(i)))
    logger.addHandler(h)

logger.info("x")
print("formatter calls for one record:", count[0])
# → formatter calls for one record: 3
```

Record တစ်ခုတည်းကို format သုံးကြိမ် လုပ်သည်။ ထို ကြောင့် handler
အရေအတွက် တိုးလျှင် ကုန်ကျစရိတ် အချိုးကျ တိုးသည်။ ထို အချက်သည်
"log တစ်ခုကို နေရာ ငါးခု ပို့ရန်" လိုအပ်မှသာ handler များစွာ
ထည့်သင့်သည်ကို ပြသည်။

### ၅.၅ Buffering နှင့် flush

`StreamHandler.emit()` သည် ရေးပြီးတိုင်း `flush()` ကို ခေါ်သည်။
ထို ကြောင့် log လိုင်းသည် program မဆုံးမီပင် ဖိုင် ထဲ ရောက်ပြီးသား
ဖြစ်သည်။ သာမန် `open()` ဖြင့် ရေးသည့် စာသားနှင့် နှိုင်းယှဉ်ကြည့်ပါ။

```python
import logging
import os
import tempfile

with tempfile.TemporaryDirectory() as tmp:
    raw_path = os.path.join(tmp, "raw.txt")
    log_path = os.path.join(tmp, "log.txt")

    raw = open(raw_path, "w", encoding="utf-8")
    raw.write("hello raw\n")

    handler = logging.FileHandler(log_path, encoding="utf-8")
    handler.setFormatter(logging.Formatter("%(message)s"))
    logger = logging.getLogger("flush")
    logger.handlers.clear()
    logger.propagate = False
    logger.setLevel(logging.INFO)
    logger.addHandler(handler)
    logger.info("hello log")

    print("raw file now:", repr(open(raw_path, encoding="utf-8").read()))
    # → raw file now: ''
    print("log file now:", repr(open(log_path, encoding="utf-8").read()))
    # → log file now: 'hello log\n'

    raw.close()
    print("raw after close:", repr(open(raw_path, encoding="utf-8").read()))
    # → raw after close: 'hello raw\n'
```

`open()` ဖြင့် ရေးသည့် စာသားသည် buffer တွင် ကျန်နေသည်။ ဖိုင် မပိတ်သေးသရွေ့
အခြား process တစ်ခုက ထို စာသားကို မမြင်နိုင်ပါ။ Log သည်
flush လုပ်ထားသောကြောင့် ချက်ချင်း မြင်နိုင်သည်။ ထို အခြေအနေသည်
log ဖိုင် ထဲတွင် ဘာမှ မတွေ့ခြင်း ဆိုသည့် ပြဿနာ အများစု၏
အဖြေ ဖြစ်သည် — အကြောင်းရင်းမှာ များသောအားဖြင့် flush မဟုတ်ဘဲ
level သို့မဟုတ် handler ဖြစ်သည်။

Handler တစ်ခုစီကို module က `_handlerList` ဟု ခေါ်သည့် weakref list
တွင် မှတ်ထားပြီး `logging.shutdown()` ကို `atexit` တွင် မှတ်ထားသည်။
Interpreter ပုံမှန် ပိတ်သည့် အခါ ထို function က handler အားလုံးကို
flush လုပ်ပြီး ပိတ်သည်။ ထို ကြောင့် `handler.close()` ကို ကိုယ်တိုင်
မခေါ်လျှင်ပင် log လိုင်း မပျောက်ပါ။ သို့သော် `os._exit()` ဖြင့်
ထွက်လျှင် ထို လုပ်ငန်းစဉ် မလည်ပတ်ပါ — buffer ထဲ ကျန်သည့် စာသား
ပျောက်နိုင်သည်။

### ၅.၆ ချို့ယွင်းသည့် handler

Stream သို့ ရေး၍ မရလျှင် (disk ပြည့်ခြင်း၊ ဖိုင် ပိတ်ခံရခြင်း)
ဘာဖြစ်သနည်း။ `StreamHandler.emit()` သည် ထို error ကို ဖမ်းပြီး
`handleError()` ကို ခေါ်သည်။ Program မရပ်ပါ။

```python
import io
import logging
import sys

class DeadStream:
    def write(self, text):
        raise OSError(28, "No space left on device")
    def flush(self):
        pass

good = io.StringIO()
good_handler = logging.StreamHandler(good)
good_handler.setFormatter(logging.Formatter("%(message)s"))
bad_handler = logging.StreamHandler(DeadStream())

logger = logging.getLogger("broken")
logger.handlers.clear()
logger.propagate = False
logger.setLevel(logging.INFO)
logger.addHandler(good_handler)
logger.addHandler(bad_handler)

saved = sys.stderr
sys.stderr = io.StringIO()
logger.info("still delivered")
error_text = sys.stderr.getvalue()
sys.stderr = saved

print("good handler got:", good.getvalue().splitlines())
# → good handler got: ['still delivered']
print("stderr has 'Logging error':", "Logging error" in error_text)
# → stderr has 'Logging error': True
print("stderr has 'OSError':", "OSError" in error_text)
# → stderr has 'OSError': True
```

ဤ အာမခံချက်သည် `StreamHandler` နှင့် `FileHandler` အတွက်သာ ဖြစ်သည်။
`Handler` ကို တိုက်ရိုက် အခြေခံ၍ ကိုယ်ပိုင် `emit()` ရေးလျှင် ထို
ကာကွယ်မှု မပါပါ — `emit()` ထဲ က error သည် `logger.info()` မှ တိုက်ရိုက်
ထွက်လာသည်။ ထို ကြောင့် ကိုယ်ပိုင် handler ရေးသည့် အခါ `emit()` ကို
`try/except` ဖြင့် ကာကွယ်ပြီး `self.handleError(record)` ကို ခေါ်ရသည်။

### ၅.၇ Production ပုံစံ — `dictConfig`

Application တွင် logger ဆယ်ခု၊ handler လေးခု ရှိလာလျှင် `basicConfig()`
မလုံလောက်တော့ပါ။ ထို အခါ `logging.config.dictConfig()` ဖြင့်
configuration တစ်ခုလုံးကို dict တစ်ခုတည်းမှ တည်ဆောက်သည်။ ထို dict ကို
YAML ဖိုင်မှ ဖတ်နိုင်သည်၊ ပတ်ဝန်းကျင် အလိုက် လဲလှယ်နိုင်သည်။

```python
import logging
import logging.config
import os
import tempfile

with tempfile.TemporaryDirectory() as tmp:
    config = {
        "version": 1,
        "disable_existing_loggers": False,
        "formatters": {
            "short": {"format": "%(levelname)s %(name)s %(message)s"},
            "verbose": {"format": "%(asctime)s %(levelno)d %(name)s %(message)s"},
        },
        "handlers": {
            "console": {"class": "logging.StreamHandler", "level": "INFO",
                        "formatter": "short"},
            "audit": {"class": "logging.FileHandler", "level": "INFO",
                      "formatter": "verbose", "encoding": "utf-8",
                      "filename": os.path.join(tmp, "audit.log")},
        },
        "loggers": {
            "svc": {"level": "DEBUG", "handlers": ["console"], "propagate": False},
            "svc.audit": {"level": "INFO", "handlers": ["audit"], "propagate": False},
        },
        "root": {"level": "WARNING", "handlers": ["console"]},
    }
    logging.config.dictConfig(config)

    logging.getLogger("svc").debug("warm cache")
    logging.getLogger("svc").info("request 1")
    logging.getLogger("svc.audit").info("user 7 exported")
    logging.getLogger("other").warning("unknown zone")
    # → INFO svc request 1
    # → WARNING other unknown zone

    for name in ("svc", "svc.audit"):
        for handler in logging.getLogger(name).handlers:
            handler.flush()
    body = open(os.path.join(tmp, "audit.log"), encoding="utf-8").read().splitlines()
    print("audit lines:", len(body))
    # → audit lines: 1
    print("audit starts with a date:", body[0][:4].isdigit())
    # → audit starts with a date: True
```

`svc` logger ၏ level သည် `DEBUG` ဖြစ်သည်။ `debug("warm cache")` ကို
console သို့ မပို့ပါ — console handler ၏ level သည် `INFO` ဖြစ်သောကြောင့်
ဖြစ်သည်။ `audit.log` တွင် လိုင်း တစ်လိုင်းသာ ပါသည်။ `svc.audit` တွင်
`propagate=False` ထားသောကြောင့် ထို လိုင်းသည် console သို့ မရောက်ပါ။
`disable_existing_loggers: False` သည် import ပြီးသား logger များကို
မပိတ်ရန် ဖြစ်သည်။ ထို key ကို မထည့်လျှင် တတိယပါတီ library ၏ log များ
တိတ်ဆိတ်စွာ ပျောက်သွားနိုင်သည်။

အလွန် မြန်သည့် application တွင် ဖိုင် ရေးခြင်းကို အခြား thread သို့
ရွှေ့ရန် `logging.handlers.QueueHandler` နှင့် `QueueListener` ကို
တွဲသုံးသည်။ Record ကို ဖန်တီးသည့် thread နှင့် ဖိုင် ရေးသည့် thread
မတူတော့သောကြောင့် အဓိက thread သည် disk ကို စောင့်ရန် မလိုပါ။
သတိထားရမည့် အချက် — `listener.stop()` ကို မခေါ်လျှင် queue ထဲတွင်
ကျန်နေသည့် record များ ပျောက်နိုင်သည်။

## ၆။ နှိုင်းယှဉ်ဇယား

Level တစ်ခုစီကို မည်သူ ဖတ်မည်၊ production တွင် မည်သို့ ထားမည်ကို
တစ်နေရာတည်း ချိန်ညှိ ကြည့်ရသည်။

| Level | ကိန်း | ဖတ်ရှုသူ | production မူလ | မှား လျှင် ဖြစ်သည့် ဆိုးကျိုး |
|---|---|---|---|---|
| `DEBUG` | 10 | developer သာ | ပိတ် | disk ပြည့်ခြင်း၊ ကုန်ကျစရိတ် |
| `INFO` | 20 | လုပ်ငန်း လုပ်ဆောင်သူ | ဖွင့် | ဖြစ်ရပ် မှတ်တမ်း ပျောက်ခြင်း |
| `WARNING` | 30 | လုပ်ငန်း လုပ်ဆောင်သူ | ဖွင့် | သတိပေးချက် ရှာ မတွေ့ခြင်း |
| `ERROR` | 40 | အင်ဂျင်နီယာ | ဖွင့်၊ အချက်ပေး | ပျက်စီးမှု ကို မသိခြင်း |
| `CRITICAL` | 50 | လူ (ချက်ချင်း) | ဖွင့်၊ ဖုန်း ခေါ် | စနစ် ရပ်ခြင်းကို နောက်ကျမှ သိခြင်း |

| ရွေးချယ်မှု | ဘယ်အခါ | ကုန်ကျစရိတ် | ပြောင်းလဲရ လွယ်ကူမှု |
|---|---|---|---|
| `basicConfig()` | script ငယ်၊ module တစ်ခု | အနည်းဆုံး | နည်း (ကုဒ် ပြင်ရသည်) |
| `addHandler()` ကိုယ်တိုင် | handler အစဉ် ထိန်းရန် | အလယ် | အလယ် |
| `dictConfig()` | logger များစွာ၊ ပတ်ဝန်းကျင် အလိုက် | အများဆုံး (စတင်ချိန်) | မြင့် (ဖိုင် ပြင်ရုံ) |
| `QueueHandler` | latency အလွန် အာရုံပြုရန် | thread တစ်ခု ပို | အလယ် |

| Handler | နေရာ | ဖိုင် ကြီးထွားမှု | သင့်တော်သည့် အလုပ် |
|---|---|---|---|
| `StreamHandler` | stderr | မရှိ | terminal၊ container log |
| `FileHandler` | ဖိုင် တစ်ခု | ထိန်းမရ | ကာလ တို၊ စမ်းသပ်မှု |
| `RotatingFileHandler` | ဖိုင် အစု | အရွယ်အစား ဖြင့် | server အများစု |
| `NullHandler` | မရှိ | မရှိ | library များ |

`NullHandler` သည် library တွင် ထည့်ရန် ဖြစ်သည်။ ၎င်းသည် ဘာမှ
မရေးပါ။ သို့သော် "handler ရှိပြီးသား" ဟု module ကို ပြောခြင်းဖြင့်
`lastResort` က မမျှော်လင့်ဘဲ stderr သို့ ရေးခြင်းကို တားသည်။

## ၇။ မည်သည့် အဆင့်ကို ဘယ်အချိန် သုံးရမည်

- **script တစ်ခု၊ လူ တစ်ဦး သုံး** → `basicConfig(level=INFO)` နှင့်
  `INFO`/`WARNING` သာ။ Format တွင် အချိန် ထည့်ရန် မလိုပါ။
- **service တစ်ခု** → `dictConfig()` ဖြင့် console နှင့်
  `RotatingFileHandler`။ `maxBytes` ကို ၁၀ MB ခန့်၊ `backupCount` ကို
  ရက် ခုနစ်ရက် နှင့် ကိုက်ညီသည့် အရေအတွက် ထားရသည်။
- **library တစ်ခု** → `getLogger(__name__)` နှင့် `NullHandler` သာ။
  `basicConfig()` ကို လုံးဝ မခေါ်ရပါ။
- **ရောဂါ ရှာနေသည့် အချိန်** → ထို module တစ်ခုတည်း၏ logger ကို
  `setLevel(DEBUG)` လုပ်သည်။ တစ်ခုလုံးကို `DEBUG` မလုပ်ရပါ။
- **latency ကို တိုင်းနေသည့် အချိန်** → `logging.disable()` ဖြင့်
  ခေတ္တ ပိတ်ပြီး တိုင်းသည်။ ထို အခါ log ၏ ကုန်ကျစရိတ် ပါဝင်မနေပါ။

## ၈။ အမှားများ နှင့် သတိပြုရန်

**`basicConfig()` ကို နှစ်ကြိမ် ခေါ်ခြင်း။** ဒုတိယ အကြိမ်သည်
တိတ်ဆိတ်စွာ ဘာမှ မလုပ်ပါ။ `force=True` သုံးရသည်။

**စာသားကို အရင် ဖန်တီးခြင်း။** `logger.debug(f"...{heavy}")` သည်
level မမီလျှင်ပင် အလုပ် လုပ်သည်။ `logger.debug("%s", heavy)` သုံးရသည်။

**`propagate` ကြောင့် log နှစ်ကြိမ်။** logger တွင် ကိုယ်ပိုင် handler
ရှိလျှင် `propagate=False` သတ်မှတ်ရသည်။ မဟုတ်လျှင် root ၏ handler က
ထပ် ရေးသည်။

**`backupCount` ကို မေ့ခြင်း။** မပေးလျှင် ဖိုင် လှည့်သည့် အခါ
အဟောင်း ဖိုင် တစ်ခုတည်း သာ ကျန်သည်။ ပြဿနာ ရှာရန် log မလုံလောက်ပါ။

**လုံခြုံရေး။** Log ထဲတွင် password၊ token၊ ကတ် နံပါတ် မရေးရပါ။
Log ဖိုင် ကို ဖတ်နိုင်သူ တိုင်းသည် ထို အချက်အလက်ကို မြင်နိုင်သည်။
`%(message)s` တွင် user input ကို တိုက်ရိုက် ထည့်လျှင် newline ဖြင့်
လိုင်း အတု ဖန်တီးနိုင်သည်။

## ၉။ ကိုယ်တိုင် စစ်ဆေးရန် မေးခွန်း

**၁။ (Beginner) `DEBUG` နှင့် `INFO` ကွာခြားချက်ကို ဖော်ပြပါ။**
`DEBUG` သည် ရောဂါ ရှာရန် အသေးစိတ် ဖြစ်ပြီး ပုံမှန် လုပ်ငန်းတွင်
မလိုအပ်ပါ။ `INFO` သည် ပုံမှန် လုပ်ဆောင်မှု အောင်မြင်ကြောင်း
အသိပေးသည့် အဆင့် ဖြစ်သည်။

**၂။ (Beginner) `basicConfig(level=logging.WARNING)` ထားလျှင်
`logging.info()` သည် ဘာဖြစ်မည်နည်း။**
Level မမီသောကြောင့် လုံးဝ မထုတ်ပါ။ Record ပင် မဖန်တီးပါ။

**၃။ (Core) Logger level နှင့် handler level ကွာခြားချက်ကို ရှင်းပြပါ။**
Logger level သည် မည်သည့် record ကို လက်ခံမည်ကို ဆုံးဖြတ်သည်။
Handler level သည် လက်ခံရရှိသည့် record ထဲမှ မည်သည့် အဆင့်ကို
ထို နေရာသို့ ရေးမည်ကို ဆုံးဖြတ်သည်။ နှစ်ခုစလုံးကို ကျော်မှ
log ထွက်သည်။

**၄။ (Core) `RotatingFileHandler(maxBytes=250, backupCount=2)` တွင်
ဖိုင် အများဆုံး မည်မျှ ရှိနိုင်သနည်း။**
သုံးခု ဖြစ်သည် — လက်ရှိ ဖိုင် တစ်ခု နှင့် အနောက်ဆုတ် နှစ်ခု။
ထို အရေအတွက် ကျော်လျှင် အဟောင်းဆုံး ဖိုင် ဖျက်ခံရသည်။

**၅။ (Advanced) `propagate = False` သတ်မှတ်ပြီး handler မထည့်လျှင်
ဘာဖြစ်မည်နည်း။**
`lastResort` handler က `WARNING` နှင့် အထက်ကို stderr သို့ ရေးသည်။
`INFO` နှင့် `DEBUG` ကို မည်သူမှ မရေးပါ။

**၆။ (Advanced) parent logger ၏ level သည် record ကို ရပ်တန့်နိုင်သလား။**
မနိုင်ပါ။ Level စစ်ဆေးမှုသည် ဖန်တီးသည့် logger တွင်သာ တစ်ကြိမ်
ဖြစ်သည်။ Parent သို့ ရောက်သည့် အခါ handler ၏ level သာ စစ်သည်။

**၇။ (Expert) `isEnabledFor()` သည် ဘာကြောင့် cache လုပ်သနည်း၊
cache ကို ဘယ်အခါ ရှင်းသနည်း။**
Log ခေါ်မှု တိုင်းတွင် parent များသို့ တက်၍ level ရှာခြင်း မလုပ်ရန်
ဖြစ်သည်။ `setLevel()` ခေါ်တိုင်း ထို logger ၏ cache ကို ရှင်းသည်။

**၈။ (Expert) Thread ရှစ်ခုက logger တစ်ခုတည်းသို့ တစ်ပြိုင်နက်
ရေးလျှင် လိုင်း များ ရောနှောနိုင်သလား။**
မရောနှောနိုင်ပါ။ `logging._lock` ဟု ခေါ်သည့် `RLock` ကို handler ၏
`handle()` တွင် record တစ်ခုစီအတွက် ယူသည်။ ထို ကြောင့် လိုင်း တစ်ခုကို
thread နှစ်ခု တစ်ချိန်တည်း မရေးနိုင်ပါ။

## ၁၀။ အနှစ်ချုပ်

- `print()` သည် စာသား ကို ထုတ်သည်။ Log သည် ဖြစ်ရပ်တစ်ခုကို level၊
  အမည်၊ အချိန် နှင့် အတူ မှတ်တမ်း တင်သည်။
- Level ငါးခုတွင် ကိန်း တန်ဖိုး ရှိသည်။ Logger ၏ level သည်
  "ဤ အဆင့် နှင့် အထက်" ကို လက်ခံသည်။
- Logger၊ handler၊ formatter သုံးခုကို သီးခြား ပြင်နိုင်သည်။
  ထို ခွဲခြားမှုသည် `logging` ၏ အဓိက တန်ဖိုး ဖြစ်သည်။
- Handler တစ်ခုစီတွင် level နှင့် formatter ကိုယ်ပိုင် ရှိသည်။
  ထို ကြောင့် error ကို ဖိုင်သို့၊ အားလုံးကို terminal သို့ ပို့နိုင်သည်။
- Logger အမည်တွင် အစက်ပါလျှင် သစ်ပင်ပုံစံ ဖြစ်သည်။ Record သည်
  `propagate` အတိုင်း parent သို့ တက်၍ handler တစ်ခုစီတွင်
  တစ်ကြိမ်စီ ရေးခံရသည်။
- `RotatingFileHandler` သည် ဖိုင် ကြီးထွားမှုကို ထိန်းသည်။
  `backupCount` က သိမ်းထားမည့် ဖိုင် အရေအတွက်ကို ဆုံးဖြတ်သည်။
- Level မမီသည့် ခေါ်မှုသည် record ပင် မဖန်တီးပါ။ ထို ကြောင့်
  level ကို မှန်ကန်စွာ ထားခြင်းသည် ကုဒ် မပြင်ဘဲ ကုန်ကျစရိတ် ကို
  လျှော့ချသည်။
- ထို အချက်များ ကို နားလည်လျှင် "ဘယ်အချိန်က ဘာဖြစ်ခဲ့သည်"
  ဆိုသည့် မေးခွန်းကို အမြဲ ဖြေနိုင်မည်။
