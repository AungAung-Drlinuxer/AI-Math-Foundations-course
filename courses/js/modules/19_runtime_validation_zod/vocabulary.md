# Module 19 — ဝေါဟာရ

| **Term** | မြန်မာ ရှင်းလင်းချက် | တွေ့ရသည့်နေရာ |
|---|---|---|
| **Type erasure** | compile ပြီးလျှင် TypeScript type များ ပျောက်သွားခြင်း။ runtime တွင် type စစ်ဆေးမှု မကျန်သဖြင့် validation သီးသန့် လိုအပ်သည်။ | 19.1 — ပြဿနာ |
| **Runtime validation** | run နေစဉ် ပြင်ပမှ ဝင်လာသော data ၏ shape နှင့် type ကို အမှန်တကယ် စစ်ဆေးခြင်း။ | 19.1–19.2 |
| **Zod** | schema ကြေညာပြီး runtime validation လုပ်ပေးသော library။ schema မှ static type ကိုပါ ထုတ်ယူနိုင်သည်။ | 19.2 — schema |
| **Schema** | data ၏ shape၊ type နှင့် ကန့်သတ်ချက်များကို ကြေညာထားသော object — `z.object({...})`။ | 19.2 — UserSchema |
| **z.infer** | schema မှ TypeScript type ကို ထုတ်ယူသည့် helper။ validator နှင့် type တစ်ခုတည်းမှ လာသဖြင့် မကိုက်ညီမှု မဖြစ်နိုင်ပါ။ | 19.2 — single source |
| **parse** | data ကို စစ်ပြီး မအောင်လျှင် throw လုပ်ခြင်း။ အောင်လျှင် typed data ပြန်သည်။ | 19.3 — parse vs safeParse |
| **safeParse** | throw မလုပ်ဘဲ `{ success: true, data }` သို့မဟုတ် `{ success: false, error }` result ပြန်ခြင်း။ API boundary အတွက် သင့်တော်သည်။ | 19.3 — result branch |
| **issues** | validation error တစ်ခုချင်း၏ စာရင်း။ `path` နှင့် `code` ပါဝင်သဖြင့် မည်သည့် field မှားကြောင်း တိကျစွာ ပြနိုင်သည်။ | 19.3 — error.issues |
| **path** | issue ဖြစ်ပွားရာ field ၏ တည်နေရာ — nested object တွင် `["profile", "name"]` ကဲ့သို့ array ဖြစ်သည်။ | 19.3 — issue.path |
| **z.enum** | သတ်မှတ်ထားသော literal တန်ဖိုးများထဲမှ တစ်ခုကိုသာ လက်ခံခြင်း။ အပြင်ဘက် value အားလုံး ငြင်းပယ်သည်။ | 19.4 — role enum |
| **optional** | field မရှိလျှင် လက်ခံခြင်း။ ရှိလာလျှင်မူ သတ်မှတ်ထားသော စည်းမျဉ်းအတိုင်း စစ်သည် — `min(1)` ဆိုလျှင် string အလွတ် မရပါ။ | 19.4 — nested optional |
| **default** | field မရှိသောအခါ အလိုအလျောက် ဖြည့်ပေးသော တန်ဖိုး။ output type တွင် ထို field သည် မဖြစ်မနေ ပါဝင်လာသည်။ | 19.4 — QuerySchema |
| **coerce** | input ကို အရင် type ပြောင်းပြီးမှ စစ်ခြင်း — `z.coerce.number()` သည် `"2"` ကို `2` အဖြစ် ဖတ်သည်။ | 19.4 — query string |
| **trim** | string ၏ အစွန်းရှိ whitespace ကို ဖယ်ရှားခြင်း။ validation မတိုင်မီ သန့်ရှင်းစေသည်။ | 19.4 — q field |
| **strictObject** | schema တွင် မကြေညာထားသော key ပါလာလျှင် ငြင်းပယ်ခြင်း။ သာမန် `z.object` သည် ထို key များကို ဖြတ်ထုတ်ရုံသာ ဖြစ်သည်။ | 19.4 — unrecognized_keys |
| **as cast** | type ကို compiler အား အတင်းပြောခြင်းသာ ဖြစ်ပြီး runtime တွင် ဘာမှ မစစ်ပါ။ ပြင်ပ data အတွက် အန္တရာယ်ရှိသည်။ | 19.1 — ပြဿနာ |
| **Boundary pattern** | နယ်စပ်တွင် တစ်ကြိမ်သာ စစ်ပြီး အတွင်းပိုင်းသို့ typed data ပို့ခြင်း။ function တိုင်း ပြန်စစ်စရာ မလိုတော့ပါ။ | 19.5 — API boundary |
