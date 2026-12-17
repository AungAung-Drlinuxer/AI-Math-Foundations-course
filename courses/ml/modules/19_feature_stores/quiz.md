# Module 19 — Quiz

မေးခွန်း ၆ ခု။ ရွေးချယ်စရာ ၄ ခုစီ။ အဖြေမှန်နှင့် ရှင်းလင်းချက်ကို အောက်တွင် ဖော်ပြထားသည်။

**မေးခွန်း 1။** Feature row များသည် day 7 (value 4), day 14 (value 3), day 21 (value 1), day 28 (value 0) ဖြစ်သည်။ Day 16 ရှိ label အတွက် point-in-time join သည် မည်သည့်တန်ဖိုးကို ရွေးသနည်း။

- A. 4 (day 7 row)
- B. 3 (day 14 row)
- C. 1 (day 21 row)
- D. 0 (day 28 row)

**အဖြေ — B။** Point-in-time join သည် label day 16 အထိ (at or before) ဖြစ်သော row များထဲမှ နောက်ဆုံး row ကို ရွေးသည်။ Day 14 row သည် ထိုအခြေအနေနှင့် ကိုက်ညီသော နောက်ဆုံး row ဖြစ်သည်။ Day 21 နှင့် 28 သည် future ဖြစ်သဖြင့် ဖယ်ထုတ်ခံရသည်။

**မေးခွန်း 2။** TTL သည် 10 ရက် ဖြစ်ပြီး online store တွင် နောက်ဆုံး materialize လုပ်ထားသော row သည် day 140 ဖြစ်သည်။ Day 150 တွင် read လုပ်လျှင် ဘာရသနည်း။

- A. Day 140 row ၏ တန်ဖိုး
- B. Missing (default) — TTL ကျော်သွားပြီ
- C. Day 150 အတွက် တန်ဖိုးအသစ် တွက်ပေးသည်
- D. Error ထုတ်သည်

**အဖြေ — A။** Row ၏ သက်တမ်းသည် `150 − 140 = 10` ရက် ဖြစ်သည်။ TTL check သည် `now - row.day > ttl_days` (strictly greater) ဖြစ်သဖြင့် သက်တမ်း 10 ရက် အတိသည် ခွင့်ပြုဆဲ ဖြစ်သည်။ Day 151 ရောက်မှ missing ဖြစ်မည်။

**မေးခွန်း 3။** Churn model တစ်ခု၏ offline accuracy သည် 0.948 ဖြစ်သော်လည်း live traffic တွင် ပိုရိုးရှင်းသော model အဟောင်းထက် ဆိုးနေသည်။ Feature table သည် user တစ်ဦးစီ၏ နောက်ဆုံး snapshot ကိုသာ သိမ်းထားသည်။ အဖြစ်နိုင်ဆုံး အကြောင်းရင်းမှာ အဘယ်နည်း။

- A. Model သည် overfitting ဖြစ်နေသည်
- B. Learning rate မှားနေသည်
- C. Naive join က label time နောက်ပိုင်း snapshot မှ future value များကို training data ထဲ ကူးထည့်ခဲ့သည် (time travel)
- D. Training data နည်းလွန်းသည်

**အဖြေ — C။** နောက်ဆုံး snapshot သည် label day ထက် နောက်ကျသော အချိန်မှ ဖြစ်သဖြင့် feature ထဲတွင် label ၏ အဖြေ ပါနေနိုင်သည်။ ဤ leakage က offline score ကို လိမ်ညာမြင့်တက်စေပြီး live တွင် ကျဆင်းစေသည်။ Source ဥပမာတွင် threshold သည် idle 19 ရက်မှ 53 ရက်သို့ ရွှေ့သွားခဲ့သည်။

**မေးခွန်း 4။** `spend_30d@1` reference နှင့် `spend_30d` (bare name) ၏ ကွာခြားချက်မှာ အဘယ်နည်း။

- A. နှစ်ခုလုံး version အသစ်ဆုံးကို ဖတ်သည်
- B. `@1` သည် version 1 ကို တိကျစွာ ဖတ်ပြီး bare name သည် version အသစ်ဆုံးကို ဖတ်သည်
- C. `@1` သည် window 1 ရက်ကို ဆိုလိုသည်
- D. Bare name သည် error ထုတ်သည်

**အဖြေ — B။** Version pinning သည် model အဟောင်းများက မိမိတို့ လေ့လာခဲ့သည့် definition ကို ဆက်သုံးနိုင်စေသည်။ Bare name သည် version အသစ်ဆုံးကို ဖြေသည်။ `@` ပါပြီး version နံပါတ် မပါလျှင်မူ `ValueError` ထုတ်သည်။

**မေးခွန်း 5။** ယနေ့ run သော backfill တစ်ခုသည် event timestamp အဟောင်းများပါသည့် row များကို ရေးသည်။ တင်းကျပ်သော point-in-time join က ထပ်စစ်သင့်သည့် အချက်မှာ အဘယ်နည်း။

- A. Row ၏ created timestamp သည် label time အထိသာ ဖြစ်ကြောင်း
- B. Row ၏ file size
- C. Entity ၏ အမည် အရှည်
- D. Backfill run သည့် ကြာချိန်

**အဖြေ — A။** နောက်ကျရောက်လာသော သို့မဟုတ် နောက်မှ ပြင်ဆင်ထားသော data ကို ယနေ့ run သော backfill က ဖတ်မိနိုင်သည်။ Event timestamp မှန်သော်လည်း created timestamp က နောက်ကျနေလျှင် ထို row သည် label time တွင် မမြင်နိုင်ခဲ့သော အချက်အလက်ကို သယ်ဆောင်နေသည်။ Feast တွင် `filter_by_created_timestamp=True` က ဤစစ်ဆေးမှုကို လုပ်ပေးသည်။

**မေးခွန်း 6။** Serving service တစ်ခု၏ 30-day window သည် `as_of - 30 <= e.day <= as_of` ဖြစ်ပြီး training definition သည် `e.day > as_of - 30` ဖြစ်သည်။ ဤကွာခြားချက်သည် skew ၏ အကြောင်းရင်း လေးမျိုးထဲမှ မည်သည့်အမျိုးအစားနည်း။

- A. Stale features
- B. Time travel
- C. Two code paths — window boundary တစ်ရက် ကွာခြားခြင်း
- D. Feedback loop

**အဖြေ — C။** လမ်းကြောင်းနှစ်ခုက feature တစ်ခုတည်းကို code မတူဘဲ တွက်နေခြင်း ဖြစ်သည်။ Serving window တွင် `as_of - 30` နေ့ ပိုပါနေသဖြင့် boundary ပေါ်ရှိ event များအတွက် count ကွဲလွဲသည်။ ဖြေရှင်းနည်းမှာ definition တစ်ခုတည်းကို registry မှ လမ်းကြောင်းနှစ်ခုလုံး ဖတ်သုံးခြင်း (Rule #32) ဖြစ်သည်။