# Module 12 — Vocabulary

ဤ module တွင် သုံးထားသည့် technical term များကို English အတိုင်းထားပြီး မြန်မာလို အတိုချုပ် ရှင်းပြထားသည်။

| Term | မြန်မာ ရှင်းလင်းချက် | တွေ့ရသည့်နေရာ |
|---|---|---|
| **logging** | Python ၏ built-in module၊ ဖြစ်ရပ်တစ်ခုကို level၊ အမည်၊ အချိန်နှင့်အတူ မှတ်တမ်းတင်သည် | ၁။ ပြဿနာ |
| **logger** | ဖြစ်ရပ်ကို လက်ခံသည့် object၊ အမည် ရှိပြီး ကိုယ်ပိုင် အနိမ့်ဆုံး level ရှိသည် | ၁။ ပြဿနာ |
| **handler** | လက်ခံရရှိသည့် record ကို မည်သည့်နေရာသို့ ရေးမည်ကို ဆုံးဖြတ်သည် (terminal, ဖိုင်, network) | ၁။ ပြဿနာ |
| **formatter** | record ၏ field များကို စာသား တစ်လိုင်းအဖြစ် ပြောင်းသည့် object | ၁။ ပြဿနာ |
| **log level** | ဖြစ်ရပ်၏ အရေးပါမှုကို ခွဲခြားသည့် အဆင့်၊ ကိန်း ကြီးလေ အရေးပါလေ ဖြစ်သည် | ၂။ Beginner |
| **DEBUG** | ရောဂါ ရှာဖွေရန် အသေးစိတ် အချက်အလက်၊ ကိန်းတန်ဖိုး 10 | ၂။ Beginner |
| **INFO** | ပုံမှန် လုပ်ဆောင်မှု အောင်မြင်ကြောင်း အသိပေးသည့် အဆင့်၊ ကိန်းတန်ဖိုး 20 | ၂။ Beginner |
| **WARNING** | မမျှော်လင့်သည့် အခြေအနေ၊ program ဆက်လုပ်နိုင်ဆဲ၊ ကိန်းတန်ဖိုး 30 | ၂။ Beginner |
| **ERROR** | လုပ်ဆောင်ချက် တစ်ခု မအောင်မြင်ခြင်း၊ ကိန်းတန်ဖိုး 40 | ၂။ Beginner |
| **CRITICAL** | program ကိုယ်တိုင် ဆက်လုပ် မရနိုင်ခြင်း၊ ကိန်းတန်ဖိုး 50 | ၂။ Beginner |
| **basicConfig()** | root logger အတွက် handler တစ်ခုကို ဖန်တီးပေးသည့် အဆင်ပြေသည့် function၊ `force=True` ဖြင့် ပြန်တပ်နိုင်သည် | ၃။ Core |
| **StreamHandler** | မူလအားဖြင့် `sys.stderr` သို့ ရေးသည့် handler | ၃။ Core |
| **FileHandler** | ဖိုင် တစ်ခုသို့ ရေးသည့် handler (`filename`, `mode`, `encoding`, `delay`) | ၃။ Core |
| **RotatingFileHandler** | ဖိုင် အရွယ်အစား သတ်မှတ်တန်ဖိုးကို ကျော်လျှင် ဖိုင်ကို လှည့်သည့် handler | ၃။ Core |
| **backupCount** | `RotatingFileHandler` တွင် သိမ်းထားမည့် ဖိုင် အနောက်ဆုတ် အရေအတွက် | ၃။ Core |
| **propagation** | record သည် child logger မှ parent logger သို့ ဆက်တက်၍ handler တစ်ခုစီတွင် ရေးခံရသည့် လုပ်ငန်းစဉ် | ၄။ Advanced |
| **propagate** | logger ပေါ်ရှိ attribute၊ `False` သတ်မှတ်လျှင် parent သို့ ဆက် မပို့ပါ | ၄။ Advanced |
| **getLogger(__name__)** | module တစ်ခုစီအတွက် import အမည်ဖြင့် logger ခွဲယူသည့် စံပုံစံ | ၄။ Advanced |
| **lastResort** | handler မရှိသည့် logger အတွက် အရန်နေရာ၊ `WARNING` နှင့် အထက်ကို stderr သို့ ရေးသည် | ၄။ Advanced |
| **filter** | level ဖြင့် မခွဲနိုင်သည့် record များကို စစ်ထုတ်သည့် object၊ `filter()` က `False` ပြန်လျှင် ပယ်သည် | ၄။ Advanced |
| **NullHandler** | ဘာမှ မရေးသည့် handler၊ library များတွင် ထည့်ရန်ဖြစ်ပြီး `lastResort` ကို တားသည် | ၆။ နှိုင်းယှဉ်ဇယား |
| **dictConfig** | logger၊ handler၊ formatter အားလုံးကို dict တစ်ခုတည်းမှ တည်ဆောက်သည့် configuration နည်းလမ်း | ၅။ Expert |
