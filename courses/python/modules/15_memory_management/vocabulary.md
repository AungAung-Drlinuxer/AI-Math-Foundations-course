# Module 15 — Vocabulary

ဤ module တွင် သုံးထားသည့် technical term များကို English အတိုင်းထားပြီး မြန်မာလို အတိုချုပ် ရှင်းပြထားသည်။

| Term | မြန်မာ ရှင်းလင်းချက် | တွေ့ရသည့်နေရာ |
|---|---|---|
| **object** | memory ပေါ်တွင် တည်ရှိပြီး အမည်များက ညွှန်ပြသည့် တန်ဖိုး၊ သေတ္တာ နှင့် တူသည် | 2. Beginner |
| **name** | object တစ်ခုကို ချိတ်ဆက်ထားသည့် အမည်၊ စတစ်ကာ နှင့် တူသည် | 2. Beginner |
| **reference count** | object တစ်ခုကို ညွှန်ပြသည့် ကိုးကား အရေအတွက်၊ သုည ဖြစ်လျှင် memory ပြန်လွှတ်သည် | 3. Core |
| **reference counting** | count သုည ဖြစ်သည်နှင့် object ကို ချက်ချင်း ပြန်လွှတ်သည့် ယန္တရား | 3. Core |
| **garbage collection** | reference counting ဖြင့် မဖျက်နိုင်သည့် သံသရာများကို ရှာဖွေ ဖျက်သည့် ယန္တရား | 3. Core |
| **sys.getrefcount** | object ၏ ကိုးကား အရေအတွက်ကို ပြန်ပေးသည့် function၊ ကိုယ်တိုင် တစ် ထပ်တိုးသဖြင့် တန်ဖိုး တစ် ပိုသည် | 3. Core |
| **del** | အမည်၊ index သို့မဟုတ် key ကို ဖျက်သည်၊ object ကို တိုက်ရိုက် မဖျက်ပါ | 2. Beginner |
| **cyclic reference** | object နှစ်ခု အချင်းချင်း ညွှန်ပြသဖြင့် count သုည မဖြစ်တော့သည့် သံသရာ | 3. Core |
| **gc.collect()** | သံသရာ ရှာဖွေမှုကို ယခု ချက်ချင်း လုပ်ပြီး ကောက်ယူသည့် object အရေအတွက် ပြန်ပေးသည် | 3. Core |
| **generation** | gc သည် object များကို အသက်အလိုက် ခွဲထားသည့် အဆင့် သုံးဆင့် (0၊ 1၊ 2) | 4. Advanced |
| **gc.garbage** | ဖျက်၍ မရသည့် object များ စုစည်းသည့် list၊ အလိုအလျောက် မရှင်းပါ | 4. Advanced |
| **resurrection** | __del__ ထဲတွင် object ကို gc.garbage ထဲ ထည့်၍ ပြန်သက်သေစေခြင်း | 4. Advanced |
| **__del__** | object ပျက်သည့် အခါ ခေါ်သည့် finalizer၊ အချိန် အာမခံချက် မရှိ | 4. Advanced |
| **mutable default argument** | default အဖြစ် ထားသည့် list သို့မဟုတ် dict ကို function ခေါ်တိုင်း ပြန်သုံးသဖြင့် ရလဒ် ရောထွေးခြင်း | 3. Core |
| **__defaults__** | function ၏ default တန်ဖိုးများကို ပြသည့် attribute၊ mutable default ကို ရှာရန် သုံးသည် | 3. Core |
| **sentinel object** | object() ဖြင့် ဖန်တီးသည့် တစ်ခုတည်း ဖြစ်သည့် အမှတ်အသား၊ mutable default ကို ရှောင် ရန် သုံးသည် | 3. Core |
| **generator** | အခြေခံ တစ်ခုချင်း ထုတ်ပေးသဖြင့် memory ကို ကိန်းသေ ထိန်းထားသည့် object | 3. Core |
| **tracemalloc** | allocation တစ်ခုစီကို မှတ်တမ်းတင်ပြီး မည်သည့် ကုဒ်လိုင်းက memory ယူသည်ကို ပြသည့် ကိရိယာ | 5. Expert |
| **memory leak** | ကိုးကား မလိုတော့သည့် object များ ဆက်ရှင်နေသဖြင့် memory တဖြည်းဖြည်း တိုးလာခြင်း | 1. ပြဿနာ |
| **immortal object** | Python 3.12 တွင် counter ကို ပိတ်ထားသည့် object၊ 1၊ None၊ True စသည် | 5. Expert |
| **pymalloc** | 512 bytes အောက် object ငယ်များကို pool နှင့် arena ဖြင့် ခွဲဝေသည့် small-object allocator | 5. Expert |
| **sys.getsizeof** | object တစ်ခုတည်း၏ byte အရေအတွက်ကို ပြန်ပေးသည်၊ အတွင်းပိုင်း string များ မပါ | 5. Expert |
| **deepcopy** | အဆင့်တိုင်း မိတ္တူ ဖန်တီးသည့် copy၊ shallow copy သည် အတွင်းပိုင်းကို မျှဝေ သုံးသည် | 4. Advanced |
