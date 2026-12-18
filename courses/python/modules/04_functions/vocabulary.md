# Module 04 — Vocabulary

ဤ module တွင် သုံးထားသည့် technical term များကို English အတိုင်းထားပြီး မြန်မာလို အတိုချုပ် ရှင်းပြထားသည်။

| Term | မြန်မာ ရှင်းလင်းချက် | တွေ့ရသည့်နေရာ |
|---|---|---|
| **function** | `def` ဖြင့် သတ်မှတ်သည့်၊ အမည် နှင့် parameter နှင့် code အပိုင်း ပါဝင်သည့် တန်ဖိုး တစ်ခု | ၂။ Beginner |
| **parameter** | function သတ်မှတ်သည့် အခါ ကွင်းအတွင်း ရေးသည့် အမည် (အမည် ဖြစ်သည်) | ၂။ Beginner |
| **argument** | function ခေါ်သည့် အခါ ပေးသည့် တန်ဖိုး (တန်ဖိုး ဖြစ်သည်) | ၂။ Beginner |
| **return** | တန်ဖိုးကို ခေါ်သည့် နေရာသို့ ပို့ပြီး function ကို ရပ်စေသည့် statement၊ မပါလျှင် `None` ရသည် | ၂။ Beginner |
| **docstring** | function ၏ အလုပ်ကို ဖော်ပြသည့် `"""..."""` စာသား၊ `__doc__` တွင် သိမ်းထားသည် | ၂။ Beginner |
| **frame** | function တစ်ခု run နေစဉ် ၎င်း၏ local အမည်များ သိမ်းထားသည့် နေရာ | ၂။ Beginner |
| **default argument** | parameter တွင် တန်ဖိုး မပေးလျှင် သုံးမည့် ကြိုတင်သတ်မှတ်သည့် တန်ဖိုး | ၃။ Core — default argument |
| **keyword argument** | `အမည်=တန်ဖိုး` ပုံစံဖြင့် ခေါ်ခြင်း၊ အစီအစဉ် လိုက်နာရန် မလိုအပ် | ၃။ Core — keyword argument |
| **\*args** | positional argument အားလုံးကို tuple အဖြစ် စုယူသည့် parameter | ၃။ Core — `*args` |
| **\*\*kwargs** | keyword argument အားလုံးကို dict အဖြစ် စုယူသည့် parameter | ၃။ Core — `**kwargs` |
| **keyword-only parameter** | `*` ပြီးနောက်တွင် ရှိသည့် parameter၊ keyword ဖြင့်သာ ပေးနိုင်သည် | ၄။ Advanced — positional-only နှင့် keyword-only |
| **sentinel pattern** | mutable default ကို ရှောင်ရန် `None` ကို default ထားပြီး function အတွင်းတွင် object အသစ် ဖန်တီးသည့် ပုံစံ | ၃။ Core — ပြောင်းလဲနိုင်သည့် default |
| **scope** | အမည် တစ်ခု ရှိသည့် နေရာ၊ local၊ enclosing၊ global၊ builtin ဟူ၍ ခွဲခြားသည် | ၃။ Core — scope |
| **global** | function အတွင်းမှ module level အမည်ကို ပြင်ရန် ကြေညာသည့် keyword | ၃။ Core — scope |
| **LEGB** | အမည် ရှာသည့် အစီအစဉ် — Local၊ Enclosing၊ Global၊ Builtin | ၃။ Core — LEGB |
| **closure** | function အတွင်း ထပ်သတ်မှတ်ထားသည့် function သည် အပြင်ဘက် function ၏ local အမည်ကို မှတ်ထားနိုင်သည့် သဘော | ၃။ Core — closure |
| **nonlocal** | enclosing scope ၏ အမည်ကို ပြင်ရန် ကြေညာသည့် keyword | ၃။ Core — closure |
| **lambda** | expression တစ်ခုသာ ပါသည့် အမည်မဲ့ function၊ argument အဖြစ် ခဏ သုံးသည် | ၃။ Core — lambda |
| **map()** | element တစ်ခုစီကို function ဖြင့် ပြောင်းလဲပြီး iterator ပြန်ပေးသည့် builtin | ၃။ Core — map/filter |
| **filter()** | function က `True` ပြန်ပေးသည့် element များကိုသာ ထားသည့် builtin | ၃။ Core — map/filter |
| **sorted(key=...)** | key function ပြန်ပေးသည့် တန်ဖိုးဖြင့် စီသည့် function၊ မူရင်း list ကို မပြင်ပါ | ၃။ Core — map/filter |
| **UnboundLocalError** | function အတွင်း global အမည်ကို ဖတ်ပြီး ပြင်ရန် ကြိုးစားလျှင် ဖြစ်သည့် အမှား | ၃။ Core — UnboundLocalError |
| **pure function** | အပြင်ဘက် အခြေအနေကို မထိဘဲ အထည့်တန်ဖိုးမှ ရလဒ် ပြန်ပေးသည့် function | ၃။ Core — scope |
