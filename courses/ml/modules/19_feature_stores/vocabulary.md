# Module 19 — Vocabulary

ဤ module တွင် သုံးထားသည့် technical term များကို English အတိုင်းထားပြီး မြန်မာလို အတိုချုပ် ရှင်းပြထားသည်။ တွေ့ရသည့်နေရာကို ညာဘက်ကော်လံတွင် ဖော်ပြထားသည်။

| Term | မြန်မာ ရှင်းလင်းချက် | တွေ့ရသည့်နေရာ |
|---|---|---|
| **Feature store** | Definition တစ်စုတည်းမှ feature များကို တွက်ချက်ပြီး training နှင့် serving နှစ်ခုလုံးသို့ ပေးဝေသည့် system။ | Module 19 · အခြေခံသဘောတရား |
| **Offline store** | Event timestamp ပါသော feature history အပြည့်။ Training job နှင့် backfill များက ဖတ်သည်။ | Module 19 · Feature တစ်ခု၊ reader နှစ်ဦး |
| **Online store** | Entity တစ်ခုလျှင် နောက်ဆုံးတန်ဖိုး တစ်ခုသာ ထားသည့် key-value store။ Serving path က millisecond အတွင်း ဖတ်သည်။ | Module 19 · Feature တစ်ခု၊ reader နှစ်ဦး |
| **Entity** | Feature က ဖော်ပြသည့် key။ ဥပမာ user တစ်ဦး၏ `user_id` သို့မဟုတ် card တစ်ခု၏ `card_id`။ | Module 19 · Entity, timestamp နှင့် TTL |
| **Event timestamp** | Feature တန်ဖိုး မှန်ကန်လာသည့် အချိန်။ Point-in-time join ၏ အဓိက စစ်ဆေးချက်။ | Module 19 · Entity, timestamp နှင့် TTL |
| **Created timestamp** | System က row ကို ရေးသည့် အချိန်။ Backfill leak ကို ကာကွယ်ရန် ထပ်စစ်ရသည်။ | Module 19 · Backfill |
| **TTL (time to live)** | Feature တန်ဖိုးတစ်ခု၏ အများဆုံး သက်တမ်း။ ကျော်လွန်လျှင် missing ဟု သတ်မှတ်ပြီး default သုံးသည်။ | Module 19 · Entity, timestamp နှင့် TTL |
| **Feature view** | Entity, source နှင့် TTL တူညီသော feature အစု။ Feast တွင် `FeatureView` အဖြစ် တွေ့ရသည်။ | Module 19 · Entity, timestamp နှင့် TTL |
| **Point-in-time join (as-of join)** | Label တစ်ခုစီကို label time အထိ နောက်ဆုံး feature row နှင့်သာ တွဲပေးသည့် join။ Future value မပါစေရန် အာမခံသည်။ | Module 19 · Point-in-time correct join |
| **Naive join** | Entity key သက်သက်ဖြင့် နောက်ဆုံး row ကို တွဲသည့် မှားယွင်းသော join။ Time travel leak ဖြစ်စေသည်။ | Module 19 · Point-in-time correct join |
| **Materialization** | Offline store မှ နောက်ဆုံး feature တန်ဖိုးများကို online store သို့ ကူးထည့်သည့် job။ | Module 19 · Feature တစ်ခု၊ reader နှစ်ဦး |
| **Backfill** | Feature အသစ်၏ history ကို အတိတ်နေ့စွဲများတွင် ပြန်တွက်ခြင်း။ Run တိုင်းသည် မိမိနေ့စွဲအထိ event ကိုသာ ဖတ်ရမည်။ | Module 19 · Backfill |
| **Training-serving skew** | Training အချိန်နှင့် serving အချိန်အကြား feature သို့မဟုတ် behavior ကွဲလွဲမှု။ Offline ကောင်းပြီး live ဆိုးသည့် အဓိက အကြောင်းရင်း။ | Module 19 · Skew ၏ အကြောင်းရင်းများ |
| **Time travel** | Training က label time နောက်ပိုင်း တန်ဖိုးကို ဖတ်မိခြင်း။ Leakage ၏ ပုံစံတစ်မျိုး။ | Module 19 · Skew ၏ အကြောင်းရင်းများ |
| **Feature registry** | Feature definition များ၏ catalog။ Version, owner, default, TTL တို့ကို တစ်နေရာတည်းတွင် ထိန်းသိမ်းသည်။ | Module 19 · Feature registry |
| **Version pinning (`name@version`)** | Model တစ်ခုက မိမိ လေ့လာခဲ့သည့် definition version ကို တိကျစွာ ချိတ်ထားခြင်း။ `spend_30d@1` ကဲ့သို့ ရေးသည်။ | Module 19 · Feature registry |
| **Idempotency** | Input တူညီသော run နှစ်ခု၏ output တစ်ထပ်တည်း တူညီခြင်း။ Backfill retry များ ဘေးကင်းစေသည်။ | Module 19 · Exercise 2 |
| **Mismatch rate** | Tolerance ထက် ကွာခြားသော value အရေအတွက်ကို စုစုပေါင်း request ဖြင့် စားခြင်း။ Skew check ၏ အဓိက ကိန်း။ | Module 19 · Skew ကို ရှာဖွေခြင်း |
| **Staleness** | ဖတ်သည့် တန်ဖိုး၏ သက်တမ်း။ Training နှင့် serving ၏ staleness ကိုက်ညီရမည်။ | Module 19 · Skew ၏ အကြောင်းရင်းများ |

ဝေါဟာရများကို `WRITING_RULES.md` ၏ သတ်မှတ်ချက်နှင့်အညီ သုံးထားသည်။