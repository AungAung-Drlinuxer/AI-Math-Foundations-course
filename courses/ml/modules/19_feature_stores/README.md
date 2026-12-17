# Module 19 — Feature Stores and Training-Serving Skew (Feature Stores နှင့် Training-Serving Skew)

> Source lesson — [feature-stores-and-training-serving-skew](https://aiengineeringfromscratch.com/learn/ml-fundamentals/feature-stores-and-training-serving-skew)။ မူရင်း English lesson အပြည့်အစုံကို [SOURCE.md](SOURCE.md) တွင် ထားရှိသည်။
> Type — Build။ Lab — exercise ၄ ခု (standard library သာ)။

## ရည်ရွယ်ချက်

Feature တစ်ခုတွင် definition တစ်ခုသာ ရှိရမည်ဖြစ်ပြီး reader နှစ်ဦး — training path နှင့် serving path — ရှိသည်။ Reader နှစ်ဦး ကွဲလွဲသွားလျှင် model သည် မိမိ လေ့လာခဲ့ဖူးသော input မျိုး မဟုတ်သည့် input ကို လက်တွေ့တွင် တွေ့ရသည်။ ဤ module သည် feature store ၏ အစိတ်အပိုင်းများကို သုညမှ တည်ဆောက်စေသည် — feature registry၊ backfill၊ point-in-time join၊ TTL ပါသော online store၊ skew check။ ထို့ပြင် naive join က future value များကို training data ထဲ ကူးထည့်ပုံ (leakage) နှင့် training-serving skew ၏ အကြောင်းရင်း လေးမျိုးကို ကိန်းဂဏန်းဖြင့် သက်သေပြစေရန် ဖြစ်သည်။

## လိုအပ်ချက်

- [Module 10 — Feature Engineering](../10_feature_engineering/explanation.md) — feature transformation နှင့် leakage အခြေခံ
- [Module 17 — Time Series](../17_time_series/explanation.md) — time-based split ၏ အကြောင်းရင်း
- [Module 18 — ML Pipelines](../18_ml_pipelines/explanation.md) — reproducible pipeline နှင့် versioning
- Python ၏ dataclass၊ list comprehension၊ dict နှင့် `bisect` module အသုံးပြုနိုင်ခြင်း

## ပါဝင်သည့် အကြောင်းအရာ

| အစဉ် | Source heading | အကျဉ်းချုပ် |
|---|---|---|
| 1 | The Problem | Churn model ၏ offline accuracy 0.948 သည် live တွင် အဘယ်ကြောင့် ကျဆင်းသနည်း |
| 2 | Two readers of the same feature | Offline store နှင့် online store ၏ ကွာခြားချက်၊ materialization |
| 3 | Entities, timestamps, and TTL | Entity, event timestamp, created timestamp, TTL နှင့် feature view |
| 4 | Point-in-time correct joins | Label time မတိုင်မီ နောက်ဆုံး feature row ကိုသာ ရွေးသည့် as-of join |
| 5 | Causes of training-serving skew | Two code paths, stale features, different defaults, time travel |
| 6 | A feature registry | Definition catalog၊ version pinning၊ `spend_30d@1` reference |
| 7 | Backfills | အတိတ်နေ့စွဲများအတွက် history ပြန်တွက်ခြင်းနှင့် created timestamp leak |
| 8 | Detecting skew | Logged serving features နှင့် training join ကို နှိုင်းယှဉ်ခြင်း |
| 9 | Build It (Steps 1–6) | Registry, backfill, PIT join, leak measurement, online store, skew check |
| 10 | Use It / Ship It | Feast ၏ counterpart များနှင့် feature-skew audit skill |

## Lab exercise များ

| # | Exercise | တစ်လိုင်း ရည်ရွယ်ချက် |
|---|---|---|
| 1 | `point_in_time_join` | PIT join သည် future row မပါကြောင်းနှင့် naive join က future ကို leak လုပ်ကြောင်း စစ်ခြင်း |
| 2 | `feature_versioning` | Definition ပြောင်းလျှင် version hash ပြောင်းကြောင်းနှင့် backfill idempotency စစ်ခြင်း |
| 3 | `training_serving_skew` | Second code path ၏ window/default ကွဲလွဲမှုကို parity test ဖြင့် ဖမ်းမိကြောင်း စစ်ခြင်း |
| 4 | `online_offline_consistency` | Materialized online value နှင့် offline PIT join တူညီကြောင်းနှင့် TTL expiry စစ်ခြင်း |

## ဖိုင်စာရင်း

| ဖိုင် | အလုပ်တာဝန် |
|---|---|
| `README.md` | ဤဖိုင် |
| `explanation.md` | အဓိက သင်ခန်းစာ — ဇာတ်လမ်း၊ သမိုင်း၊ သဘောတရား၊ နှိုင်းယှဉ်ချက်၊ AI connection၊ ဥပမာ |
| `exercise.md` | Exercise ၄ ခု၏ လိုအပ်ချက်နှင့် စစ်နည်း |
| `solution.md` | အဖြေ ၄ ခု (တကယ် run ရလဒ်နှင့်တကွ) |
| `vocabulary.md` | ဝေါဟာရဇယား |
| `quiz.md` | ရွေးချယ်ဖြေ မေးခွန်း ၆ ခု |
| `lab.py` | Standard library သာ သုံးသော offline lab |
| `SOURCE.md` | မူရင်း English lesson (ပြင်ခွင့်မရှိ) |

## Lab ကို run ခြင်း

Course root မှ run ရမည် —

```bash
python3 modules/19_feature_stores/lab.py
```

Exercise တိုင်း အောင်မြင်လျှင် `[OK] exercise_N — ...` လိုင်း ထွက်ပြီး၊ နောက်ဆုံးလိုင်းတွင် အောက်ပါအတိုင်း ထွက်ရမည် —

```text
[PASS] All 4/4 exercises passed successfully.
```

## အရေးကြီး

ဤ course ၏ သမိုင်းအချက်များနှင့် သင်္ချာဖော်မြူလာများကို စစ်ဆေးထားသည်။ သို့သော် library version နှင့် API များသည် ပြောင်းလဲနိုင်သဖြင့် run မီ မိမိ version ၏ official documentation ကို စစ်ပါ။