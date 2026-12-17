# Module 19 — Feature Stores and Training-Serving Skew

## ဇာတ်လမ်းအစ

Subscription ဝန်ဆောင်မှု ကုမ္ပဏီတစ်ခု၏ data team သည် churn model တစ်ခု တည်ဆောက်သည်။ Label တစ်ခုစီသည် "label day နောက်ပိုင်း ရက် ၃၀ အတွင်း ဝယ်ယူမှု လုံးဝ မရှိသူ" ဟု သတ်မှတ်သည်။ Team သည် label များကို user feature table နှင့် `user_id` ပေါ်တွင် join လုပ်ပြီး `days_since_last_purchase` feature တစ်ခုတည်းဖြင့် rule တစ်ခု သင်ယူသည်။ Offline accuracy သည် 0.948 ရသည်။ အလွန်ကောင်းသော ရလဒ် ဖြစ်သည်။

သို့သော် live traffic ပေါ်ရောက်သောအခါ model သည် ပိုဟောင်းပြီး ပိုရိုးရှင်းသော version ထက်ပင် ဆိုးရွားစွာ အလုပ်လုပ်သည်။ အကြောင်းရင်း နှစ်ခု ရှိသည်။ ပထမ — feature table သည် user တစ်ဦးစီ၏ နောက်ဆုံးတန်ဖိုးကိုသာ သိမ်းထားပြီး၊ ထိုတန်ဖိုးသည် label day များထက် ရက်သတ္တပတ်များစွာ နောက်ကျသော အချိန်မှ ဖြစ်သည်။ Day 115 တွင် နောက်ဆုံးဝယ်ယူခဲ့သူသည် day 175 snapshot တွင် idle ရက် ၆၀ ပြနေသည်။ ဆိုလိုသည်မှာ feature ထဲတွင် label ၏ အဖြေ ကိုယ်တိုင် ပါနေသည်။ ဒုတိယ — အခြား team တစ်ခုက serving feature များကို သီးခြား service တစ်ခုထဲတွင် ပြန်ရေးထားသည်။ ၎င်းတို့၏ ရက် ၃၀ window တွင် တစ်ရက် ပိုပါနေပြီး၊ user အသစ်အတွက် default တန်ဖိုးသည် 365 အစား -1 ဖြစ်နေသည်။

ချို့ယွင်းချက် နှစ်ခုလုံး၏ အရင်းအမြစ်သည် တစ်ခုတည်း ဖြစ်သည် — training နှင့် serving သည် "တူညီသော feature" ကို နည်းလမ်း နှစ်မျိုးဖြင့် တွက်ချက်ခဲ့ခြင်း ဖြစ်သည်။ ဤ module သည် ထိုပြဿနာကို ဖြေရှင်းသည့် feature store ၏ အစိတ်အပိုင်းများကို သုညမှ တည်ဆောက်သည် — registry၊ backfill၊ point-in-time join၊ TTL ပါသော online store နှင့် skew check။

## သမိုင်းနောက်ခံ

Feature store ဟူသော အယူအဆသည် model ကိုယ်တိုင် မဟုတ်ဘဲ model ပတ်လည်ရှိ system ၏ ပြဿနာများကို လေ့လာရာမှ ပေါ်ထွက်လာသည်။ **Sculley et al. (NeurIPS 2015)** ၏ "Hidden Technical Debt in Machine Learning Systems" စာတမ်းသည် ML system တစ်ခုတွင် model code သည် အစိတ်အပိုင်း အသေးငယ်ဆုံးသာ ဖြစ်ပြီး data collection၊ feature extraction၊ serving infrastructure တို့က အဓိက ကုန်ကျစရိတ် ဖြစ်ကြောင်း ဖော်ပြခဲ့သည်။ ထိုစာတမ်းက data dependency နှင့် pipeline debt ကို စနစ်တကျ အမည်တပ်ပေးခဲ့သည်။

လက်တွေ့တွင် Uber သည် ၂၀၁၇ ခုနှစ်ဝန်းကျင်က Michelangelo platform ကို မိတ်ဆက်ခဲ့ပြီး၊ ထို platform ၏ feature sharing အစိတ်အပိုင်းသည် ယနေ့ feature store များ၏ ရှေ့ပြေးပုံစံ ဖြစ်သည်။ Open-source ဘက်တွင် **Feast** ကို ၂၀၁၉ ခုနှစ်တွင် Gojek နှင့် Google ပူးပေါင်း၍ ထုတ်ဝေခဲ့သည်။ Feast ၏ offline store / online store ခွဲခြားပုံနှင့် point-in-time join သည် ဤ module တွင် သုညမှ ရေးသည့် အစိတ်အပိုင်းများနှင့် တိုက်ရိုက် ကိုက်ညီသည်။

Training-serving skew ဟူသော ဝေါဟာရကို **Google ၏ Rules of Machine Learning** (Martin Zinkevich) က စနစ်တကျ သတ်မှတ်ပေးခဲ့သည်။ Rule #29 က serving အချိန်တွင် feature များကို log မှတ်ရန်၊ Rule #32 က training pipeline နှင့် serving pipeline အကြား code ကို တတ်နိုင်သမျှ ပြန်သုံးရန် ညွှန်ကြားသည်။ **Breck et al. (SysML 2019)** ၏ "Data Validation for Machine Learning" စာတမ်းသည် Google ၏ TFX platform အတွင်း TensorFlow Data Validation ဖြင့် training data နှင့် serving data ကို နှိုင်းယှဉ်စစ်ဆေးပုံကို ဖော်ပြသည်။ ယနေ့ feature store သည် production ML system တိုင်းနီးပါး၏ အခြေခံ အစိတ်အပိုင်း ဖြစ်လာသည်။

## အခြေခံသဘောတရား

### Feature တစ်ခု၊ reader နှစ်ဦး

Training နှင့် serving သည် feature တစ်ခုတည်းကို ပုံစံ မတူညီဘဲ တောင်းဆိုသည် —

| ဂုဏ်သတ္တိ | Training (offline) | Serving (online) |
|---|---|---|
| မေးခွန်း | "(entity, time) pair သန်းပေါင်းများစွာအတွက် တန်ဖိုးက အဘယ်နည်း" | "ယခုအချိန်တွင် ဤ entity တစ်ခု၏ တန်ဖိုးက အဘယ်နည်း" |
| အချိန် | အတိတ်က အမှတ်များစွာ | ပစ္စက္ခ |
| ပမာဏ | Job တစ်ခုလျှင် row သန်းချီ | Request တစ်ခုလျှင် row တစ်ခု |
| Latency | မိနစ်ပိုင်း ကြာနိုင်သည် | Millisecond အနည်းငယ်သာ |
| Storage | Offline store — timestamp ပါသော history အပြည့် | Online store — entity တစ်ခုလျှင် နောက်ဆုံးတန်ဖိုး တစ်ခု |

Feature store သည် store နှစ်ခုလုံးကို definition တစ်စုတည်းမှ ဖြည့်ပေးသည်။ **Materialization** ဟူသည် offline store မှ နောက်ဆုံးတန်ဖိုးများကို online store သို့ ကူးထည့်သည့် job ဖြစ်သည်။

**Figure 1 — Feature store ၏ လမ်းကြောင်းနှစ်ခု**

```mermaid
flowchart LR
    R["Raw events"] --> D["Feature definitions<br/>registry ထဲတွင်"]
    D --> O["Offline store<br/>timestamp ပါ history"]
    O --> J["Point-in-time join<br/>label များနှင့်"]
    J --> T["Training set"]
    O --> M["Materialize"]
    M --> N["Online store<br/>entity တစ်ခုလျှင် နောက်ဆုံးတန်ဖိုး"]
    N --> S["Serving request"]
    S --> L["Logged features"]
    L --> K["Skew check"]
    J --> K
```

**ပုံရှင်းလင်းချက် (Figure 1):** Raw event များသည် registry ထဲရှိ definition တစ်စုတည်းမှ offline store သို့ စီးဝင်သည်။ Training လမ်းကြောင်းသည် point-in-time join ဖြင့် label များနှင့် တွဲဖက်ပြီး training set ထုတ်သည်။ Serving လမ်းကြောင်းသည် materialization ဖြင့် online store မှ နောက်ဆုံးတန်ဖိုးကို ဖတ်သည်။ Serving အချိန်တွင် log မှတ်ထားသော feature များကို training join နှင့် ပြန်နှိုင်းလျှင် skew check ဖြစ်လာသည်။ လမ်းကြောင်း နှစ်ခုလုံးသည် definition တစ်ခုတည်းကို မျှသုံးခြင်းက အဓိက အာမခံချက် ဖြစ်သည်။

### Entity, timestamp နှင့် TTL

Feature row တိုင်းကို ဖော်ပြသည့် အခြေခံ အသုံးအနှုန်း လေးခု ရှိသည် —

- **Entity** — feature က ဖော်ပြသည့် key။ ဥပမာ `user_id` သို့မဟုတ် `card_id`။
- **Event timestamp** — တန်ဖိုး မှန်ကန်လာသည့် အချိန်။ "Day 14 အထိ purchase count" ၏ event timestamp သည် day 14 ဖြစ်သည်။
- **Created timestamp** — system က row ကို ရေးသည့် အချိန်။ ယနေ့ run သော backfill သည် event timestamp အဟောင်းများပါသည့် row များကို created timestamp အသစ်ဖြင့် ရေးသည်။
- **TTL (time to live)** — တန်ဖိုးတစ်ခု၏ အများဆုံး သက်တမ်း။ TTL ထက် ပိုဟောင်းသော တန်ဖိုးကို missing ဟု သတ်မှတ်ပြီး reader သည် default ကို သုံးရမည်။

Entity, source နှင့် TTL တူညီသော feature အစုကို **feature view** ဟု ခေါ်သည်။

### Point-in-time correct join

Training row တစ်ခုသည် label ကို label time တွင် ရှိနှင့်ပြီးသော feature တန်ဖိုးများနှင့် တွဲပေးရမည်။ Point-in-time join (as-of join ဟုလည်း ခေါ်သည်) သည် label တစ်ခုစီအတွက် အောက်ပါ အဆင့်များကို လုပ်သည် —

1. Entity တူညီသော feature row များကို ရှာသည်။
2. Event timestamp သည် label timestamp နှင့် တူညီသော သို့မဟုတ် ယင်းထက် စောသော (at or before) row များကိုသာ ထားသည်။
3. ထို row များထဲမှ နောက်ဆုံး row ကို ယူသည်။
4. `label.day − match.day > ttl_days` ဖြစ်လျှင် ထို row ကို ဖယ်ထုတ်သည်။ ဤညီမျှခြင်းတွင် `label.day` သည် label ၏ နေ့၊ `match.day` သည် ရွေးထားသော feature row ၏ နေ့၊ `ttl_days` သည် ခွင့်ပြုသည့် အများဆုံး သက်တမ်း ဖြစ်သည်။

User တစ်ဦး၊ day 16 ရှိ label တစ်ခုနှင့် အပတ်စဉ် feature row များ၏ ဥပမာ —

| Feature row day | `purchases_30d` | Point-in-time join | Naive join (`user_id` သက်သက်) |
|---|---|---|---|
| 7 | 4 | | |
| 14 | 3 | ရွေးချယ်ခံရသည် | |
| 21 | 1 | Future — ဖယ်ထုတ် | |
| 28 | 0 | Future — ဖယ်ထုတ် | ရွေးချယ်ခံရသည် |

Label သည် day 17 မှ 46 အတွင်း ဝယ်ယူမှု ရှိမရှိ မေးသည်။ Day 28 row သည် label day နောက်ပိုင်း တိတ်ဆိတ်သွားသော နေ့များကို ရေတွက်ပြီးသား ဖြစ်သည်။ Purchase 0 ဟု ပြနေခြင်းသည် label တိုင်းတာမည့် အဖြစ်အပျက် ကိုယ်တိုင် ဖြစ်သည်။ Naive join သည် အဖြေကို input ထဲ ကူးထည့်လိုက်ခြင်း ဖြစ်သည်။ [Time series module](../17_time_series/explanation.md) တွင် data ကို အချိန်ဖြင့် ခွဲရသည့် အကြောင်းရင်းနှင့် တူညီသည် — point-in-time join သည် ထိုစည်းမျဉ်းကို split point တစ်ခုတည်းအစား row တိုင်းအတွက် အသုံးချခြင်း ဖြစ်သည်။

![Point-in-time join — label time မတိုင်မီ row ကိုသာ ရွေးချယ်ပုံ](../../images/ch19_point_in_time.svg)

*Figure — Label day 16 အတွက် day 14 row ကိုသာ ရွေးပြီး day 21 နှင့် 28 row များကို future ဟု ပယ်ထုတ်ပုံ။*

### Training-serving skew ၏ အကြောင်းရင်းများ

Google ၏ Rules of Machine Learning သည် training-serving skew ကို training အချိန်နှင့် serving အချိန် performance ကွာခြားမှုဟု သတ်မှတ်သည်။ Feature pipeline များတွင် အောက်ပါ အကြောင်းရင်း လေးမျိုး ထပ်ခါထပ်ခါ ပေါ်လာသည် —

| အကြောင်းရင်း | ဖြစ်ပျက်ပုံ | ဥပမာ |
|---|---|---|
| Two code paths | Training နှင့် serving က feature ကို code မတူဘဲ တွက်ခြင်း | Serving window တွင် `now - 30` နေ့ ပိုပါနေခြင်း |
| Stale features | Serving ဖတ်သည့် တန်ဖိုး၏ သက်တမ်းက training သုံးခဲ့သည့် သက်တမ်းနှင့် မတူခြင်း | Training က အပတ်စဉ် snapshot ဖတ်ပြီး service အသစ်က တန်ဖိုးအသစ် တွက်ခြင်း |
| Different defaults | Missing value ကို လမ်းကြောင်းနှစ်ခုက မတူဘဲ ဖြည့်ခြင်း | Training က 365၊ serving က -1 |
| Time travel | Training က label time နောက်ပိုင်း တန်ဖိုးကို ဖတ်ခြင်း | Naive join က label တိုင်းအတွက် နောက်ဆုံး snapshot ဖတ်ခြင်း |

Rule #32 ၏ ညွှန်ကြားချက်အရ feature store သည် definition တစ်ခုတည်းကို လမ်းကြောင်းနှစ်ခုလုံးက ခေါ်သုံးစေခြင်းဖြင့် ဤပြဿနာကို ဖြေရှင်းသည်။

### Feature registry

Registry သည် feature definition များ၏ catalog ဖြစ်သည်။ Entry တစ်ခုစီတွင် name, entity, source, transformation, window, default value, TTL, owner, version နှင့် description ပါသည်။ လုံခြုံစေသည့် စည်းမျဉ်း နှစ်ခု ရှိသည် —

- လမ်းကြောင်းနှစ်ခုလုံးသည် definition ကို registry မှ ဖတ်ရမည်။ မည်သည့် service ကမျှ transformation ၏ ကိုယ်ပိုင်မိတ္တူ မထားရ။
- Definition ပြောင်းလဲမှုတိုင်းသည် version အသစ် ဖန်တီးရမည်။ Version အဟောင်း ကျန်ရှိနေသဖြင့် model အဟောင်းများသည် မိမိတို့ လေ့လာခဲ့သည့် feature ကို ဆက်သုံးနိုင်သည်။

Model တစ်ခုသည် definition ကို `spend_30d@1` ကဲ့သို့ reference ဖြင့် pin လုပ်သည်။ `@` မပါသော name သည် version အသစ်ဆုံးကို ဖတ်သည်။ `@` ပါပြီး version နံပါတ် မပါသော reference သည် `ValueError` ထုတ်ရမည် — ထို့ကြောင့် typo တစ်ခုက သတိပေးချက် မပါဘဲ version အသစ်ဆုံးကို ဖတ်မိသည့် အန္တရာယ် မရှိပါ။ Lab တွင် definition ၏ fingerprint ကို SHA-256 hash ၏ ပထမ ၁၂ လုံးဖြင့် တွက်သည် — definition ပြောင်းလျှင် hash ပြောင်းရမည်။

### Backfill

Feature အသစ်တွင် history မရှိပါ။ Training က အတိတ် label time တိုင်း၌ ၎င်း၏ တန်ဖိုးကို လိုသည်။ **Backfill** သည် definition ကို အတိတ်နေ့စွဲ တစ်ခုစီတွင် run ပြီး entity နှင့် date တစ်ခုစီအတွက် row တစ်ခု ရေးသည်။ Run တိုင်းသည် မိမိနေ့စွဲအထိ timestamp ရှိသော event များကိုသာ ဖတ်ရမည်။ Window condition ကို code အနေဖြင့် —

```python
visible = [e for e in events if e.day <= as_of]
if self.window_days is not None:
    visible = [e for e in visible if e.day > as_of - self.window_days]
```

`e.day` သည် event ၏ နေ့၊ `as_of` သည် တွက်ချက်သည့် နေ့၊ `window_days` သည် window အကျယ် ဖြစ်သည်။ `e.day > as_of - window_days` ဟူသော condition က window သည် `as_of - window_days` နေ့ကို မထည့်ဘဲ `as_of` နေ့ကို ထည့်ကြောင်း သတ်မှတ်သည် — ဤ တစ်ရက် ကွာခြားချက်သည် skew ၏ အဖြစ်များသော အရင်းအမြစ် ဖြစ်သည်။

Backfill ၏ ကုန်ကျစရိတ်သည် entity အရေအတွက် × နေ့စွဲ အရေအတွက် အတိုင်း ကြီးထွားသည်။ သတိထားရမည့် leak တစ်ခုလည်း ရှိသည် — ယနေ့ run သော backfill သည် event timestamp အဟောင်းပါသည့် row များ ရေးသော်လည်း၊ နောက်ကျရောက်လာသော သို့မဟုတ် နောက်မှ ပြင်ဆင်ထားသော data ကို ဖတ်မိနိုင်သည်။ တင်းကျပ်သော point-in-time join သည် created timestamp သည်လည်း label time အထိသာ ဖြစ်ကြောင်း ထပ်စစ်ရမည်။

### Skew ကို ရှာဖွေခြင်း

Rule #29 အရ serving အချိန်တွင် feature များကို log မှတ်ပြီး training တွင် ပြန်သုံးရမည်။ Log sample အနည်းငယ်ဖြင့်ပင် consistency စစ်နိုင်သည်။ Logged value တိုင်းကို entity နှင့် time တူညီစွာ training path က ထုတ်သည့် တန်ဖိုးနှင့် နှိုင်းယှဉ်သည်။ Feature တစ်ခုစီအတွက် mismatch rate နှင့် mean absolute difference ကို report ထုတ်သည် —

- `rate = mismatches / len(keys)` — `mismatches` သည် tolerance ထက် ကွာခြားသော value အရေအတွက်၊ `len(keys)` သည် နှိုင်းယှဉ်သည့် (entity, day) request အရေအတွက်။
- `mean_diff = sum(diffs) / len(keys)` — `diffs` သည် absolute difference များ၏ စာရင်း။

Lab ၏ policy အရ mismatch rate 1% (`max_mismatch_rate = 0.01`) ကျော်လျှင် ထို feature ကို SKEW ဟု flag ထုတ်သည်။ အကြောင်းရင်း ရှာရန် နှိုင်းယှဉ်မှု သုံးတွဲ စစ်ရမည် —

1. Online store read နှင့် training join — system တစ်ခုလုံးကို စစ်သည်။ Skew သုည ဖြစ်သင့်သည်။
2. Fresh computation နှင့် training join — staleness ကို သီးခြား ခွဲထုတ်သည်။
3. Second code path နှင့် fresh computation — window နှင့် default ကဲ့သို့ code ကွာခြားချက်ကို သီးခြား ခွဲထုတ်သည်။

**Figure 2 — Skew ၏ အကြောင်းရင်း ခွဲခြားစစ်ဆေးပုံ**

```mermaid
flowchart TD
    A["Logged serving features"] --> B["Online read vs training join"]
    B -->|"skew = 0"| C["System တစ်ခုလုံး ကိုက်ညီသည်"]
    B -->|"skew > 0"| D["Fresh compute vs training join"]
    D -->|"skew > 0"| E["Staleness — snapshot သက်တမ်း ကွာသည်"]
    D -->|"skew = 0"| F["Second code path vs fresh compute"]
    F -->|"skew > 0"| G["Code difference — window သို့မဟုတ် default"]
```

**ပုံရှင်းလင်းချက် (Figure 2):** ပထမ နှိုင်းယှဉ်မှုက system တစ်ခုလုံး၏ ကိုက်ညီမှုကို စစ်သည်။ Skew တွေ့လျှင် ဒုတိယ နှိုင်းယှဉ်မှုက freshness ကွာခြားချက် ရှိမရှိ ခွဲထုတ်သည်။ တတိယ နှိုင်းယှဉ်မှုက code ကွဲလွဲမှုကို အထီးကျန် စစ်ဆေးသည်။ ဤအစဉ်လိုက် ခွဲခြားမှုက ပြင်ဆင်ရမည့် နေရာကို တိကျစွာ ညွှန်ပြပေးသည်။ Skew check တစ်ခုတည်းဖြင့် အကြောင်းရင်း မသိနိုင်ဘဲ နှိုင်းယှဉ်မှု သုံးတွဲ လိုအပ်သည်။

### Build It နှင့် Use It — အနှစ်ချုပ်

Source lesson ၏ Build It အပိုင်းသည် အထက်ပါ အစိတ်အပိုင်းများကို အဆင့် ၆ ဆင့်ဖြင့် တည်ဆောက်သည် — (1) definition နှင့် registry၊ (2) offline store backfill (299 users × 25 snapshot days = 7475 rows)၊ (3) `bisect_right` သုံး point-in-time join၊ (4) naive join ၏ leak တိုင်းတာခြင်း၊ (5) online store နှင့် materialization၊ (6) skew check။ Leak တိုင်းတာချက်အရ naive join ဖြင့် သင်ထားသော rule ၏ offline accuracy သည် 0.948 ဖြစ်သော်လည်း day 145 test တွင် 0.763 သာ ရသည်။ PIT join ဖြင့် သင်ထားသော rule သည် offline 0.893 ဖြစ်ပြီး day 145 တွင် 0.876 ရသည် — leaked feature က fitted threshold ကို idle 19 ရက်မှ 53 ရက်သို့ ရွှေ့ပြောင်းခဲ့ခြင်း ဖြစ်သည်။

Use It အပိုင်းတွင် from-scratch code တိုင်း၏ Feast counterpart ရှိသည် — `FeatureDefinition`/`FeatureRegistry` သည် `Entity`, `FeatureView`, `Field` (`feast apply`)၊ `point_in_time_join` သည် `store.get_historical_features(...)`၊ `materialize` သည် `feast materialize-incremental`၊ `OnlineStore.read` သည် `store.get_online_features(...)` ဖြစ်သည်။ Feast ၏ TTL သည် query time နှင့် မဟုတ်ဘဲ entity dataframe ၏ timestamp တစ်ခုစီနှင့် နှိုင်းယှဉ်သည် — ဤ module ၏ TTL check နှင့် တူညီသည်။ `filter_by_created_timestamp=True` က backfill leak ကို ကာကွယ်သည်။ Tecton, Hopsworks နှင့် cloud platform များ၏ feature store များသည်လည်း ထို offline/online ခွဲခြားပုံကိုပင် သုံးသည်။ Ship It အပိုင်းက feature pipeline တစ်ခုကို time travel နှင့် skew အတွက် audit လုပ်သည့် skill ကို ထုတ်ပေးသည်။

## နည်းလမ်း နှိုင်းယှဉ်ချက်

Training data အတွက် feature ဖတ်သည့် နည်းလမ်း သုံးမျိုးကို နှိုင်းယှဉ်ပါမည် —

| နည်းလမ်း | အသုံးချမှု | အားသာချက် | အားနည်းချက် |
|---|---|---|---|
| Naive latest join (`user_id` သက်သက်) | အမြန်ဆုံး prototype၊ exploratory analysis | ရေးရ အလွန်လွယ်ကူသည်၊ storage တစ်ခုတည်း လိုသည် | Time travel leak — future value က label ၏ အဖြေကို ကူးထည့်နိုင်သည်။ Offline score လိမ်ညာတတ်သည် |
| Point-in-time join (TTL ပါ) | Training set တည်ဆောက်ခြင်း၊ backtest | Label time တွင် မြင်နိုင်ခဲ့သည့် တန်ဖိုးကိုသာ ပေးသည်။ TTL က ဟောင်းလွန်းသော တန်ဖိုးကို ဖယ်သည် | History အပြည့် လိုသည်။ Created timestamp leak ကို ထပ်စစ်ရန် လိုနိုင်သည် |
| Manual time split (single cutoff) | Time series forecasting၊ ရိုးရှင်းသော dataset | အကောင်အထည်ဖော်ရ လွယ်သည်၊ split point တစ်ခုတည်း စစ်ရသည် | Row တိုင်းအတွက် အာမခံချက် မပေးပါ။ Label time မတူညီသော row များအတွက် မလုံလောက်ပါ |

Serving ဘက်တွင်လည်း နည်းလမ်း နှစ်မျိုး နှိုင်းယှဉ်နိုင်သည် — serving service က feature ကို ကိုယ်တိုင် ပြန်တွက်ခြင်း (two code paths) သည် freshness ရသော်လည်း skew ဖြစ်နိုင်ခြေ မြင့်သည်။ Materialized online store ကို ဖတ်ခြင်းသည် skew သုည ရစေသော်လည်း snapshot သက်တမ်းအတွင်း stale ဖြစ်နေနိုင်သည်။ Model ကို မည်သည့် freshness ဖြင့် သင်ထားသည်ပေါ် မူတည်၍ ရွေးရမည် — အပတ်စဉ် snapshot ဖြင့် သင်ထားသော model အတွက် fresh value သည် အလိုအလျောက် ပိုကောင်းသည် မဟုတ်ပါ။

## AI နှင့် ဆက်စပ်မှု (AI Connection)

ယနေ့ ဉာဏ်ရည်တု (Artificial Intelligence) system များတွင် ဤ module ၏ အယူအဆများသည် နေရာတိုင်း၌ ရှိနေသည်။ Feature store သည် recommendation, fraud detection နှင့် churn prediction ကဲ့သို့ classical ML system များ၏ ကျောရိုး ဖြစ်သည်။ LLM ဘက်တွင်လည်း RAG (Retrieval-Augmented Generation) pipeline ၏ embedding index သည် online store တစ်မျိုးပင် ဖြစ်သည် — document အသစ်များ materialize လုပ်သည့် အချိန်နှင့် query ဖတ်သည့် အချိန်အကြား staleness ရှိနိုင်ပြီး၊ index version ကို pin မလုပ်လျှင် evaluation နှင့် serving ကွဲလွဲနိုင်သည်။ Agent tool calling တွင် tool ၏ output ကို log မှတ်ပြီး evaluation dataset အဖြစ် ပြန်သုံးခြင်းသည် Rule #29 ၏ "serving feature ကို log မှတ်ပြီး training တွင် ပြန်သုံး" ဟူသော နိယာမနှင့် တူညီသည်။ Model monitoring ၏ drift detection ([Module 21](../21_monitoring_and_drift/explanation.md)) သည်လည်း ဤ module ၏ logged-feature comparison အခြေခံပေါ်တွင် တည်ဆောက်ထားခြင်း ဖြစ်သည်။

## လက်တွေ့ဥပမာ

အောက်ပါ snippet သည် point-in-time join နှင့် naive join ကို standard library ဖြင့် သုညမှ ရေးထားသည်။ Course root မည်သည့်နေရာမှမဆို run နိုင်သည် —

```python
import bisect
from collections import defaultdict

# feature rows (entity, day, purchases_30d) — weekly snapshots
rows = [("u1", 7, 4.0), ("u1", 14, 3.0), ("u1", 21, 1.0), ("u1", 28, 0.0)]
labels = [("u1", 16, 1), ("u1", 30, 0)]

def pit_join(labels, rows, ttl_days=None):
    by_entity = defaultdict(list)
    for entity, day, value in rows:
        by_entity[entity].append((day, value))
    index = {}
    for entity, erows in by_entity.items():
        erows.sort()
        index[entity] = [d for d, _ in erows]
    out = []
    for entity, label_day, label in labels:
        days = index.get(entity, [])
        pos = bisect.bisect_right(days, label_day) - 1
        match = by_entity[entity][pos] if pos >= 0 else None
        if match is not None and ttl_days is not None and label_day - match[0] > ttl_days:
            match = None
        out.append((entity, label_day, label, match))
    return out

def naive_join(labels, rows):
    latest = {}
    for entity, day, value in rows:
        if entity not in latest or day > latest[entity][0]:
            latest[entity] = (day, value)
    return [(entity, label_day, label, latest.get(entity)) for entity, label_day, label in labels]

for entity, day, label, match in pit_join(labels, rows, ttl_days=10):
    print(f"PIT   label day {day}: feature row day {match[0]}, purchases_30d = {match[1]}")
for entity, day, label, match in naive_join(labels, rows):
    print(f"naive label day {day}: feature row day {match[0]}, purchases_30d = {match[1]}")
```

တကယ် run ရလဒ် —

```text
PIT   label day 16: feature row day 14, purchases_30d = 3.0
PIT   label day 30: feature row day 28, purchases_30d = 0.0
naive label day 16: feature row day 28, purchases_30d = 0.0
naive label day 30: feature row day 28, purchases_30d = 0.0
```

Day 16 label အတွက် PIT join သည် day 14 row (value 3) ကို ရွေးပြီး naive join သည် day 28 row (value 0) ကို ရွေးသည်။ Value 0 သည် label တိုင်းတာမည့် "ဝယ်ယူမှု ရပ်သွားခြင်း" ကိုယ်တိုင် ဖြစ်သဖြင့် naive join ၏ input ထဲတွင် အဖြေ ပါနေသည်။ Day 30 label အတွက်မူ day 28 row သည် အတိတ် ဖြစ်သဖြင့် နည်းလမ်းနှစ်ခုလုံး တူညီစွာ ရွေးသည်။ Lab ၏ bulk test တွင် label 180 ခုအနက် naive join သည် 180 ခုလုံး future row ကို leak လုပ်ပြီး PIT join တွင် future row 0 ဖြစ်သည်။

## သတိထားရမည့်အချက်များ

- **Time travel leak** — entity key သက်သက်ဖြင့် join လုပ်ခြင်းသည် အန္တရာယ်အကြီးဆုံး အမှား ဖြစ်သည်။ Offline score မြင့်တက်ခြင်းသည် ကောင်းသော လက္ခဏာ မဟုတ်ဘဲ leakage ၏ လက္ခဏာ ဖြစ်နိုင်သည်။ Source ၏ ဥပမာတွင် 0.948 သည် 0.893 ထက် မြင့်သော်လည်း live တွင် 0.763 သာ ရသည်။
- **Created timestamp** — event timestamp မှန်သော်လည်း နောက်မှ ရေးသော row သည် နောက်ကျရောက်သော data ကို သယ်ဆောင်နိုင်သည်။ တင်းကျပ်သော join တွင် created timestamp ကိုပါ စစ်ရမည်။
- **Staleness ကို အလိုအလျောက် ဆိုးသည်ဟု မယူဆရ** — model ကို အပတ်စဉ် snapshot ဖြင့် သင်ထားလျှင် serving တွင် fresh value ပေးခြင်းက skew ဖြစ်စေသည်။ Training နှင့် serving ၏ freshness ကိုက်ညီရမည်။
- **Default ကွဲလွဲမှု** — missing value အတွက် default တစ်မျိုးတည်းကို registry မှ ဖြည့်စေရမည်။ 365 နှင့် -1 ကွာခြားချက်သည် user အသစ်များအတွက် ကြီးမားသော skew ဖြစ်စေသည်။
- **Window boundary** — `e.day > as_of - window_days` နှင့် `e.day >= as_of - window_days` သည် တစ်ရက် ကွာသည်။ ထိုတစ်ရက်က window count များ၏ 12.5% ကို ပြောင်းလဲစေနိုင်သည်။
- **Skew check ၏ key မကိုက်ညီမှု** — view နှစ်ခု၏ key မတူလျှင် check သည် error ထုတ်ရမည်။ Request ပျောက်နေခြင်းက skew ကို ဖုံးကွယ်နိုင်ပြီး request မပါသော check က ဘာမျှ မပြပါ။

## မိမိကိုယ်ကို စစ်ဆေးခြင်း

1. **မေးခွန်း — Point-in-time join သည် label day 16 အတွက် မည်သည့် row ကို ရွေးသနည်း (rows: day 7, 14, 21, 28)။** အဖြေ — day 14 row။ Label day အထိ (at or before) ဖြစ်သော row များထဲမှ နောက်ဆုံး row ဖြစ်သောကြောင့် ဖြစ်သည်။
2. **မေးခွန်း — TTL 10 ရက်ရှိပြီး နောက်ဆုံး materialize လုပ်ထားသော row သည် day 140 ဖြစ်လျှင် day 160 read သည် ဘာရသနည်း။** အဖြေ — missing (default)။ Row ၏ သက်တမ်းသည် 20 ရက် ဖြစ်ပြီး TTL ကို ကျော်လွန်သောကြောင့် ဖြစ်သည်။
3. **မေးခွန်း — Training-serving skew ၏ အကြောင်းရင်း လေးမျိုးကို အမည်တပ်ပါ။** အဖြေ — two code paths, stale features, different defaults, time travel။
4. **မေးခွန်း — `spend_30d@` ကဲ့သို့ reference ကို registry က ဘာကြောင့် ငြင်းပယ်သနည်း။** အဖြေ — `@` ပါပြီး version နံပါတ် မပါသဖြင့် typo ဖြစ်နိုင်သည်။ `ValueError` ထုတ်ခြင်းက version အသစ်ဆုံးကို မတော်တဆ ဖတ်မိခြင်းမှ ကာကွယ်သည်။

## Technical review notes

- SOURCE.md ၏ ကိန်းဂဏန်းများ (0.948, 0.893, 0.763, 0.876, threshold 19 → 53, 299 users × 25 days = 7475 rows, TTL 10, mismatch 1%) ကို မူရင်းအတိုင်း ထိန်းထားသည်။ 299 × 25 = 7475 ကို တွက်စစ်ပြီး မှန်ကန်သည်။
- Window condition `e.day > as_of - self.window_days` နှင့် TTL condition `label.day - match.day > ttl_days` ကို SOURCE code အတိုင်း ကူးထားသည်။
- သမိုင်းအချက်များ — Sculley et al. NeurIPS 2015, Breck et al. SysML 2019, Google Rules of ML (Rules #29, #32) တို့သည် SOURCE ၏ Further Reading တွင် ပါသည့်အတိုင်း ဖြစ်သည်။ Feast ကို ၂၀၁၉ တွင် Gojek နှင့် Google ပူးပေါင်းထုတ်ဝေခြင်းနှင့် Uber Michelangelo (၂၀၁၇ ဝန်းကျင်) သည် အများအသိအမှတ်ပြု အချက်များ ဖြစ်သော်လည်း SOURCE တွင် တိုက်ရိုက် မပါပါ။ ရက်စွဲ တိကျမှုကို မသေချာသေးသည့်အတွက် "ဝန်းကျင်" ဟု ရေးထားသည်။
- Lab ၏ skew rate များ (33.3%, 94.4%) သည် SOURCE demo ၏ rate များ (12.5%, 5.5%) နှင့် မတူပါ — lab သည် request pool သေးငယ်ပြီး new user အချိုး မြင့်သော သီးခြား dataset ကို သုံးသောကြောင့် ဖြစ်သည်။ Algorithm တူညီပြီး ကိန်းဂဏန်း ကွဲခြင်းကို သတိပြုရမည်။ Lab output အားလုံးကို ကိုယ်တိုင် run ၍ ကူးထည့်ထားသည်။
- ဤ explanation ၏ လက်တွေ့ဥပမာ snippet ကို သီးခြား run ၍ ရလဒ်ကို ကူးထည့်ထားသည်။ Lab ၏ exercise အစဉ်သည် lab.py အတိုင်း (1 PIT join, 2 versioning, 3 skew, 4 consistency) ဖြစ်ပြီး MODULE_SPEC ၏ ဖော်ပြအစဉ်နှင့် အနည်းငယ် ကွဲသည် — lab.py ကို အမှန်တကယ် အခြေခံထားသည်။