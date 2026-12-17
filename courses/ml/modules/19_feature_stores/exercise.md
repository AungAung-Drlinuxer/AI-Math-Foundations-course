# Module 19 — Exercises

Exercise တိုင်းကို ကိုယ်တိုင်ရေးပြီး အောက်ပါ command ဖြင့် စစ်ပါ —

```bash
python3 modules/19_feature_stores/lab.py
```

Exercise တိုင်း အောင်မြင်လျှင် `[OK] exercise_N — ...` လိုင်း ထွက်မည်။ လေးခုလုံး အောင်မြင်လျှင် နောက်ဆုံးလိုင်းတွင် `[PASS] All 4/4 exercises passed successfully.` ထွက်မည်။ သဘောတရားနှင့် ဖော်မြူလာများကို `explanation.md` တွင် ပြန်ကြည့်နိုင်သည်။ အဖြေ code နှင့် တကယ် run ရလဒ်များကို `solution.md` တွင် ဖော်ပြထားသည်။

## Exercise 1 — point_in_time_join

**ရည်ရွယ်ချက်** — Event timestamp အလိုက် feature ကို join လုပ်သည့် point-in-time (as-of) join ကို ရေးပြီး future row မပါကြောင်း သက်သေပြရန်။

**ပေးထားသည့် data** — User `u1` ၏ အပတ်စဉ် feature row လေးခု (day 7 → 4.0, day 14 → 3.0, day 21 → 1.0, day 28 → 0.0) နှင့် day 16 ရှိ label တစ်ခု။ ထို့ပြင် `random.Random(42)` ဖြင့် ထုတ်သော user 60 ဦး၏ event များနှင့် day 100, 120, 140 ရှိ label 180 ခု။

**ရေးရမည့်အရာ**
1. `point_in_time_join(labels, rows, ttl_days=None)` — entity အလိုက် row များကို day ဖြင့် sort ပြီး `bisect.bisect_right(days, label.day) - 1` ဖြင့် label day အထိ နောက်ဆုံး row ကို ရွေးပါ။ TTL ကျော်လွန်လျှင် (`label.day - match.day > ttl_days`) ဖယ်ထုတ်ပါ။
2. `naive_latest_join(labels, rows)` — entity key သက်သက်ဖြင့် နောက်ဆုံး row ကို ပြန်ပေးသည့် မှားယွင်းသော join ကိုလည်း ရေးပါ။

**အောင်မြင်မှုကို စစ်သည့် နည်းလမ်း** — လက်ဥပမာတွင် PIT join သည် day 14 row (value 3.0) ကို ရွေးရမည်၊ naive join သည် day 28 row ကို ရွေးရမည်။ Bulk test တွင် PIT join ၏ future row အရေအတွက်သည် 0 ဖြစ်ရမည်၊ naive join တွင် 0 ထက် များရမည်။ TTL 10 ရက် စည်းမျဉ်းကို row တိုင်းအတွက် `assert` ဖြင့် စစ်သည်။

## Exercise 2 — feature_versioning

**ရည်ရွယ်ချက်** — Feature definition ၏ version စနစ်ကို ရေးပြီး definition ပြောင်းလျှင် hash ပြောင်းကြောင်းနှင့် backfill ၏ idempotency ကို စစ်ရန်။

**ပေးထားသည့် data** — `spend_30d` ၏ version နှစ်ခု — v1 (window 30 ရက်) နှင့် v2 (window 7 ရက်)။ `random.Random(42)` ဖြင့် ထုတ်သော user `u1` ၏ event 20 ခုနှင့် snapshot day 7 မှ 98 အထိ။

**ရေးရမည့်အရာ**
1. `FeatureDefinition.fingerprint()` — name, entity, aggregate, window, default, version ကို ပေါင်း၍ SHA-256 hash ၏ ပထမ ၁၂ လုံး ထုတ်ပါ။
2. `FeatureRegistry.register` — name+version တူညီပြီး definition တူလျှင် လက်ခံပါ။ Definition မတူလျှင် `ValueError` ထုတ်ပါ။
3. `FeatureRegistry.resolve` — `name@version` ကို တိကျစွာ ဖြေပါ။ `@` မပါလျှင် version အသစ်ဆုံး။ `name@` (version မပါ) ဆိုလျှင် `ValueError`။
4. `backfill` ကို နှစ်ကြိမ် run ပြီး row များ တစ်ထပ်တည်း တူကြောင်း စစ်ပါ။

**အောင်မြင်မှုကို စစ်သည့် နည်းလမ်း** — v1 နှင့် v2 ၏ fingerprint မတူရမည်။ Definition မတူဘဲ name+version တူသော registration သည် `ValueError` ထုတ်ရမည်။ `spend_30d@1` သည် window 30၊ bare name သည် version 2 ကို ဖြေရမည်။ Backfill run နှစ်ခု၏ (entity, day, values) များ တူညီရမည်။ Version နှစ်ခု၏ တန်ဖိုးများ ကွဲပြားရမည်။

## Exercise 3 — training_serving_skew

**ရည်ရွယ်ချက်** — Raw input တစ်ခုတည်းကို code path နှစ်ခုဖြင့် တွက်သောအခါ ဖြစ်ပေါ်သည့် skew ကို parity test ဖြင့် ဖမ်းမိရန်။

**ပေးထားသည့် data** — User 40 ဦး၏ event များ၊ အပတ်စဉ် snapshot (day 7–147)၊ day 142 နှင့် 146 ရှိ request များနှင့် history မရှိသော user အသစ် 10 ဦး၏ day 145 request များ။ Feature နှစ်ခု — `purchases_30d` (count, window 30, default 0) နှင့် `days_since_last_purchase` (days_since_last, default 365)။

**ရေးရမည့်အရာ**
1. `legacy_serving_features(events, as_of, window_days=30)` — window တွင် `as_of - window_days` နေ့ကိုပါ ထည့်ပြီး (`as_of - window_days <= e.day <= as_of`)၊ user အသစ်အတွက် default -1 ပေးသည့် မှားယွင်းသော second code path။
2. `detect_skew(training, serving, features, tolerance=1e-6, max_mismatch_rate=0.01)` — (entity, day) key တူညီသော view နှစ်ခုကို နှိုင်းယှဉ်ပြီး feature တစ်ခုစီ၏ mismatch rate နှင့် mean absolute difference ကို တွက်ပါ။ Key မတူလျှင် သို့မဟုတ် request မရှိလျှင် `ValueError` ထုတ်ပါ။
3. Training view ကို PIT join ဖြင့်၊ fixed serving view ကို definition တစ်ခုတည်းဖြင့် တည်ဆောက်ပါ။

**အောင်မြင်မှုကို စစ်သည့် နည်းလမ်း** — Legacy path ၏ report တွင် အနည်းဆုံး feature တစ်ခု SKEW flag ခံရမည်။ Fixed path တွင် feature အားလုံး၏ mismatch rate 0.0 ဖြစ်ရမည်။ Lab run တွင် legacy path သည် `purchases_30d` 33.3% နှင့် `days_since_last_purchase` 94.4% mismatch ပြသည်။

## Exercise 4 — online_offline_consistency

**ရည်ရွယ်ချက်** — Offline store မှ materialize လုပ်ထားသော online value သည် offline PIT join နှင့် တူညီကြောင်းနှင့် streaming aggregate သည် batch recomputation နှင့် tolerance အတွင်း တူကြောင်း စစ်ရန်။

**ပေးထားသည့် data** — User 30 ဦး၏ event များ၊ snapshot day 7–140၊ TTL 10 ရက်ရှိ `OnlineStore`၊ day 140 တွင် run သော materialization job။

**ရေးရမည့်အရာ**
1. `OnlineStore` — entity တစ်ခုလျှင် နောက်ဆုံး row တစ်ခုသာ ထားပါ။ Read တွင် row မရှိလျှင်၊ row day သည် now ထက် နောက်ကျလျှင်၊ သို့မဟုတ် `now - row.day > ttl_days` ဖြစ်လျှင် `None` ပြန်ပါ။
2. `materialize(rows, store, job_day)` — job day အထိ row များကိုသာ write လုပ်ပါ။
3. Entity 30 ဦး × day (141, 143, 145, 150) = read 120 ခုအတွက် online read နှင့် offline PIT join တန်ဖိုးများကို tolerance 1e-9 ဖြင့် နှိုင်းပါ။
4. Streaming aggregate — နေ့ 1 မှ 175 အထိ window ထဲ event များကို ထည့်/ဖယ် ပြုလုပ်ပြီး batch `compute` ရလဒ်နှင့် tolerance 1e-6 ဖြင့် နှိုင်းပါ။

**အောင်မြင်မှုကို စစ်သည့် နည်းလမ်း** — Read 120 ခုလုံးတွင် တန်ဖိုးများ တူညီရမည် (offline missing ဖြစ်လျှင် online လည်း missing ဖြစ်ရမည်)။ Day 160 read သည် TTL ကျော်သဖြင့် `None` ဖြစ်ရမည်။ Streaming နှင့် batch အကြား mismatch 0 ဖြစ်ရမည်။