# Module 20 — Exercises

Exercise တိုင်းကို ကိုယ်တိုင်ရေးပြီး အောက်ပါ command ဖြင့် စစ်ပါ —

```bash
python3 modules/20_ml_system_design/lab.py
```

Exercise တိုင်း အောင်မြင်လျှင် `[OK] exercise_N — ...` လိုင်း ထွက်မည်။ လေးခုလုံး အောင်မြင်လျှင် နောက်ဆုံးလိုင်းတွင် `[PASS] All 4/4 exercises passed successfully.` ထွက်မည်။ Latency နှင့် traffic အားလုံးသည် simulated ဖြစ်ပြီး `random.Random(42)` ဖြင့် deterministic ဖြစ်သည်။ သဘောတရားနှင့် ဖော်မြူလာများကို `explanation.md` တွင် ပြန်ကြည့်နိုင်သည်။ အဖြေ code နှင့် တကယ် run ရလဒ်များကို `solution.md` တွင် ဖော်ပြထားသည်။

## Exercise 1 — latency_budget_tradeoff

**ရည်ရွယ်ချက်** — Model complexity တိုးလာလျှင် latency တိုးလာပုံကို percentile ဖြင့် တိုင်းပြီး p95 latency budget အတွင်း အကြီးဆုံး model ကို ရွေးချယ်ရန်။

**ပေးထားသည့် data** — Model configuration သုံးခု — `small rule + tiny model` (mean 8.0 ms, sd 4.0), `medium model` (mean 30.0 ms, sd 12.0), `large ensemble` (mean 90.0 ms, sd 40.0)။ `random.Random(42)` ဖြင့် configuration တစ်ခုလျှင် request sample 2000 ခု (`max(0.1, rng.gauss(mean, sd))`)။ Budget သည် p95 100 ms။

**ရေးရမည့်အရာ**
1. `percentile(sorted_values, q)` — nearest-rank နည်းဖြင့် `k = max(1, ceil(q / 100 × n))` ရှိပြီး k ခုမြောက် (1-indexed) တန်ဖိုးကို ပြန်ပါ။ Sample ဗလာဖြစ်လျှင် `ValueError` ထုတ်ပါ။
2. Configuration တစ်ခုစီ၏ sample များကို sort ပြီး p95 တွက်ပါ။ `p95 <= budget_ms` ဖြစ်လျှင် feasible ဟု မှတ်ပါ။
3. Feasible ဖြစ်သော model များထဲမှ mean အကြီးဆုံး (complexity အမြင့်ဆုံး) model ကို ရွေးပါ။

**အောင်မြင်မှုကို စစ်သည့် နည်းလမ်း** — Small နှင့် medium သည် budget အတွင်း ဝင်ရမည်၊ large ensemble သည် ကျော်ရမည်။ ရွေးချယ်မှုသည် `medium model` ဖြစ်ရမည်။ Run တွင် p95 တန်ဖိုးများ 14.79 ms, 49.66 ms, 153.34 ms ထွက်သည်။

## Exercise 2 — batch_vs_online_scoring

**ရည်ရွယ်ချက်** — Batch နှင့် online serving ၏ နေ့စဉ်ကုန်ကျစရိတ်ကို ဖော်မြူလာဖြင့် တွက်ပြီး workload အလိုက် မည်သည့် mode သက်သာကြောင်းနှင့် cost crossover ကို ရှာရန်။

**ပေးထားသည့် data** — ဈေးနှုန်းများ — batch prediction $0.40 သန်းလျှင်၊ lookup $0.25 သန်းလျှင်၊ online replica $0.50 တစ်နာရီလျှင်၊ replica တစ်ခု 200 QPS၊ အနည်းဆုံး replica 2 ခု။ Workload နှစ်ခု — nightly churn (entity 2M, run 1 ကြိမ်/day, lookup 1M/day, peak 40 QPS) နှင့် feed ranking (entity 5M, freshness ကြောင့် run 24 ကြိမ်/day, lookup 2M/day, peak 120 QPS)။

**ရေးရမည့်အရာ**
1. `batch_cost_per_day(entities, runs_per_day, ...)` — `predictions / 1e6 × 0.40 + requests_per_day / 1e6 × 0.25`။
2. `online_cost_per_day(peak_qps, ...)` — `replicas = max(2, ceil(peak_qps / 200))` ပြီး `replicas × 0.50 × 24`။
3. Workload နှစ်ခုစီအတွက် ဈေးတွက်ပြီး သက်သာသော mode ရွေးပါ။
4. Entity 5M နှင့် lookup 2M/day ကို ပုံသေထားပြီး run 1 မှ 48 အထိ loop ပတ်ကာ batch ဈေးသည် online ဈေး ($24.00) ကို ပထမဆုံး ကျော်သည့် runs/day ကို ရှာပါ။
5. Latency simulation — batch lookup သည် `uniform(2, 6)` ms 1000 ခု၊ online scoring သည် `20 + gauss(35, 10)` ms 1000 ခု။ p95 နှစ်ခု နှိုင်းပါ။

**အောင်မြင်မှုကို စစ်သည့် နည်းလမ်း** — Nightly batch $1.05/day သည် online $24.00/day အောက် ငယ်ရမည်။ Feed တွင် batch $48.50/day သည် online $24.00/day ထက် ကြီးရမည်။ Crossover သည် 12 runs/day ဖြစ်ရမည် (11 runs $22.50 < $24.00 < 12 runs $24.50)။ Lookup p95 သည် 6 ms အောက်၊ online p95 သည် lookup ထက် ကြီးရမည်။

## Exercise 3 — shadow_deploy_compare

**ရည်ရွယ်ချက်** — Shadow deployment ၏ log မှ old/new prediction disagreement rate ကို တွက်ပြီး promotion policy ဖြင့် canary သို့ တိုးမြှင့်သင့်မသင့် ဆုံးဖြတ်ရန်။

**ပေးထားသည့် data** — `random.Random(42)` ဖြင့် request 2000 ခု။ Request တစ်ခုစီတွင် `days_idle = max(0, gauss(10, 8))`။ Old model သည် `days_idle > 14` threshold rule။ New model သည် `days_idle + gauss(0, 3)` score ကို threshold 12 ဖြင့် ဖြတ်သည်။

**ရေးရမည့်အရာ**
1. Request တိုင်းအတွက် old prediction နှင့် new prediction ကို log မှတ်ပါ။
2. Disagreement အရေအတွက်နှင့် rate (`disagreements / n`) ကို တွက်ပါ။
3. Old နှင့် new ၏ positive rate ကို သီးခြား တွက်ပါ။
4. Promotion policy — `rate <= 0.20` ဖြစ်လျှင် canary သို့ တိုးမြှင့်၊ မဟုတ်လျှင် shadow တွင် ဆိုင်းငံ့။

**အောင်မြင်မှုကို စစ်သည့် နည်းလမ်း** — Disagreement 0 ထက် များရမည်။ Rate သည် count မဟုတ်ဘဲ share (0.5 အောက်) ဖြစ်ရမည်။ ပထမ row 5 ခုကို threshold 14 ဖြင့် သီးခြား ပြန်တွက်၍ log နှင့် ကိုက်ညီကြောင်း စစ်သည်။ Run တွင် disagreement 264၊ rate 0.132 ထွက်ပြီး policy အရ promote ဖြစ်သည်။

## Exercise 4 — fallback_and_circuit_breaker

**ရည်ရွယ်ချက်** — Model service timeout ဖြစ်လျှင် heuristic fallback သုံးပြီး၊ ဆက်တိုက် ပျက်လျှင် circuit breaker ဖွင့်ကာ dead service ကို ခဏ မခေါ်တော့ဘဲ၊ ပြန်ကောင်းလာလျှင် ပိတ်ပေးသည့် resilience pattern ကို ရေးရန်။

**ပေးထားသည့် data** — Request 30 ခု (t = 0..29)။ t 5..14 တွင် service degraded (latency `gauss(160, 15)`)၊ ကျန်အချိန်တွင် `gauss(35, 8)`။ Timeout သည် 100 ms။ Breaker သည် failure_threshold 3, cooldown 5။

**ရေးရမည့်အရာ**
1. `CircuitBreaker` class — state သုံးမျိုး (`closed`, `open`, `half-open`)။ `record(ok, now)` တွင် အောင်မြင်လျှင် failure counter ကို သုညချပြီး closed ပြန်ဖြစ်ပါ။ ပျက်လျှင် counter တိုးပြီး threshold ရောက်လျှင် သို့မဟုတ် half-open တွင် ပျက်လျှင် open ဖြစ်ပါ။ Open ဖြစ်ပြီး cooldown ကျော်လျှင် half-open သို့ ကူးပါ။
2. Request loop — breaker open ဖြစ်ပြီး cooldown မကျော်သေးလျှင် service ကို မခေါ်ဘဲ fallback (heuristic baseline) ဖြင့် ချက်ချင်း ဖြေပါ။ Latency သည် timeout ကျော်လျှင် fallback သုံးပြီး failure record လုပ်ပါ။ မကျော်လျှင် model ဖြင့် ဖြေပြီး success record လုပ်ပါ။
3. Request တိုင်း၏ (t, latency, source, breaker state) timeline ကို print ထုတ်ပါ။

**အောင်မြင်မှုကို စစ်သည့် နည်းလမ်း** — Fallback အသုံးပြုမှု 0 ထက် များရမည်။ Breaker open state ရောက်ရမည်၊ open အတွင်း short-circuit လုပ်သော call ရှိရမည်။ နောက်ဆုံး request တွင် breaker closed ပြန်ဖြစ်ရမည်။ Model ဖြင့် ဖြေသော အရေအတွက် + fallback အရေအတွက် = 30 (failed request သုည) ဖြစ်ရမည်။ Run တွင် model 18 ခု, fallback 12 ခု (short-circuit 8 ခု) ထွက်သည်။