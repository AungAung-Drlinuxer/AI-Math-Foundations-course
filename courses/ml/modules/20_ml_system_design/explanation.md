# Module 20 — ML System Design — From Problem to Deployed Model

## ဇာတ်လမ်းအစ

Subscription ကုမ္ပဏီတစ်ခုက "churn model တစ်ခု လုပ်ပေးပါ" ဟု တောင်းဆိုသည်။ Data scientist တစ်ဦးသည် gradient-boosted classifier တစ်ခု သင်ယူပြီး AUC 0.91 ရကြောင်း report တင်သည်။ သုံးလ ကြာသောအခါ ထို model ကို မည်သူမျှ မသုံးတော့ပါ။

အကြောင်းရင်းများသည် algorithm နှင့် လုံးဝ မသက်ဆိုင်ပါ။ Score တစ်ခုက မည်သည့် action ကို စတင်မည်ကို မည်သူကမျှ မဆုံးဖြတ်ခဲ့ပါ။ Score များသည် တစ်ပတ်တစ်ကြိမ်သာ ရောက်လာသော်လည်း retention team က ဖောက်သည်များကို နေ့စဉ် ဖုန်းခေါ်သည်။ Label သည် cancellation reason ပါ သိမ်းထားသော cancellations table မှ လာသဖြင့် feature တစ်ခုထဲတွင် အဖြေ ပါနေခဲ့သည်။ Support team အသုံးပြုနေကျ rule — "နှစ်ပတ်ကြာ မလှုပ်ရှားသူတိုင်းကို ဖုန်းခေါ်" — နှင့် model ကို မည်သူကမျှ မနှိုင်းယှဉ်ခဲ့ပါ။

ဤကျရှုံးမှု အားလုံးသည် training မစမီကပင် ဖြစ်ပွားခဲ့သည်။ ၎င်းတို့သည် design failure များ ဖြစ်သည်။ စာမျက်နှာ တစ်ခုစာ design document တစ်ခုက ထိုမေးခွန်း တစ်ခုစီကို ကြိုတင်မေးပေးနိုင်သည်။ ဤ module သည် ထို document ထဲရှိ ဆုံးဖြတ်ချက်များကို သင်ကြားပေးပြီး batch နှင့် online serving ကို ဈေးတွက်ခြင်း၊ model ကို baseline များနှင့် နှိုင်းယှဉ်ခြင်း၊ design document ကို checklist ဖြင့် အမှတ်ပေးခြင်း toolkit ကို တည်ဆောက်စေသည်။

## သမိုင်းနောက်ခံ

ML system design သည် သီးခြား ဘာသာရပ်တစ်ခုအဖြစ် ပေါ်လာသည်မှာ မကြာသေးပါ။ **Sculley et al. (NeurIPS 2015)** ၏ "Hidden Technical Debt in Machine Learning Systems" စာတမ်းသည် ပထမဆုံး စနစ်တကျ သတိပေးချက် ဖြစ်သည် — production ML system တစ်ခုတွင် model code သည် အစိတ်အပိုင်း အသေးငယ်ဆုံးသာ ဖြစ်ပြီး၊ ပတ်လည်ရှိ data dependency၊ feedback loop၊ configuration debt တို့က အဓိက ကုန်ကျစရိတ် ဖြစ်ကြောင်း ဖော်ပြခဲ့သည်။ ဤ module ၏ feedback loop အပိုင်းသည် ထိုစာတမ်း၏ direct/hidden feedback loop အယူအဆမှ ဆင်းသက်လာသည်။

**Google ၏ Rules of Machine Learning** (Martin Zinkevich) သည် လက်တွေ့ စည်းမျဉ်း ၄၃ ခုဖြင့် ပထမဆုံး model မှ production system အထိ လမ်းညွှန်ပေးသည်။ Rule #1 — "machine learning မပါဘဲ product launch လုပ်ရန် မကြောက်ပါနှင့်"၊ Rule #2 — "metric များကို အရင် design လုပ်ပြီး implement လုပ်ပါ"၊ Rule #3 — "ရှုပ်ထွေးသော heuristic ထက် machine learning ကို ရွေးပါ"။ ဤ module ၏ "when not to use ML" နှင့် metric အပိုင်းများသည် ထိုစည်းမျဉ်းများပေါ်တွင် အခြေခံသည်။

**Breck et al. (IEEE Big Data 2017)** ၏ "The ML Test Score" သည် production readiness ကို တိုင်းတာသည့် test ၂၈ ခု၏ rubric ဖြစ်သည်။ ဤ module ၏ design checker သည် ထို rubric ထက် သေးငယ်ပြီး test များ မတိုင်မီ မေးရမည့် design မေးခွန်းများကိုသာ မေးသည်။ A/B test ၏ စံလမ်းညွှန်အဖြစ် **Kohavi, Tang နှင့် Xu (2020)** ၏ "Trustworthy Online Controlled Experiments" (Cambridge University Press) ကို အသိအမှတ်ပြုကြသည်။ ယနေ့ ဤ design အလေ့အထများသည် MLOps ဟူသော ခေါင်းစဉ်အောက်တွင် စနစ်တကျ သင်ကြားလျက် ရှိသည်။

## အခြေခံသဘောတရား

### Business goal မှ ML task သို့

Business goal သည် ML task မဟုတ်ပါ။ မေးခွန်း လေးခုဖြင့် ပြောင်းလဲရမည် —

1. Model က အတိအကျ ဘာကို predict လုပ်မည်နည်း၊ မည်သည့် entity (user, payment, store, item) အတွက်နည်း။
2. မည်သည့် decision က prediction ကို သုံးမည်နည်း၊ မည်သူ သို့မဟုတ် မည်သည့် system က ထို decision ချမည်နည်း။
3. Prediction ကို မည်သည့်အချိန်တွင် လိုအပ်မည်နည်း၊ ထိုအချိန်တွင် မည်သည့် data ရှိနေမည်နည်း။
4. Decision ပိုကောင်းလာကြောင်း မည်သို့ သိနိုင်မည်နည်း။

| Business goal | Prediction | အသုံးပြုသည့် decision | ML task |
|---|---|---|---|
| Churn လျှော့ချရန် | User တစ်ဦး နောက် ရက် ၃၀ အတွင်း cancel လုပ်မည့် probability | ညစဉ် top 5% ကို save offer ပို့ခြင်း | Binary classification |
| Fraud ဆုံးရှုံးမှု လျှော့ရန် | Payment တစ်ခု fraud ဖြစ်မည့် probability | 100 ms အတွင်း approve/review/block | Binary classification |
| Shelf ပြည့်နေစေရန် | Store တစ်ခု၏ လာမည့်အပတ် တစ်နေ့စာ အရောင်း unit | Store တစ်ခုစီ၏ order quantity | Forecasting |
| သင့်တော်သော item ပြရန် | (user, item) pair ၏ relevance score | Feed ထဲရှိ item အစဉ် | Ranking |

ဒုတိယကော်လံသည် အဂရုစိုက်ဆုံး ဖြစ်သည်။ "Churn predict လုပ်ရန်" သည် horizon, entity, action သုံးခုလုံးကို ဖွင့်ထားသည်။ "ဤ user သည် နောက် ရက် ၃၀ အတွင်း cancel လုပ်မလား predict လုပ်ပြီး ယနေ့ည၏ job က offer ရမည့်သူကို ရွေးနိုင်ရန်" ဟူသော ဖော်ပြချက်က သုံးခုလုံးကို ပိတ်ပေးသည်။

### ML ကို မသုံးသင့်သည့် အခြေအနေများ

Rule #1 အရ machine learning မပါဘဲ product launch လုပ်ရန် မကြောက်ရပါ။ Machine Learning (စက်သင်ယူမှု — data မှ pattern ကို သင်ယူသည့် နည်း) သည် data လိုအပ်ပြီး ရိုးရှင်းသော heuristic က လမ်းတစ်ဝက်အထိ ခေါ်ဆောင်သွားနိုင်သည်။ အောက်ပါ အခြေအနေများတွင် ML မသုံးသင့်ပါ —

- Rule အတိုတစ်ခုက ပန်းတိုင်ရောက်ပြီး မှန်ကန်နေဆဲ ဖြစ်လျှင် — rule သည် run ရ၊ test လုပ်ရ၊ ရှင်းပြရ ပိုသက်သာသည်။
- Label မရှိ၊ လက်တွေ့ကျကျ စုဆောင်းနည်းလည်း မရှိလျှင်။
- Prediction ပေါ်တွင် မည်သူမျှ မလုပ်ဆောင်လျှင် — prediction ပိုကောင်းလည်း ဘာမျှ မပြောင်းလဲပါ။
- Prediction အချိန်တွင် ရှိသော data ထဲ signal မပါလျှင်။
- Error တစ်ခုကို လက်မခံနိုင်ဘဲ output ကို စစ်ရန် လူမရှိလျှင်။
- System တည်ဆောက်၍ run ရသည့် ကုန်ကျစရိတ်သည် ပိုကောင်းသော decision ၏ တန်ဖိုးထက် များလျှင်။

Rule အရှည်ကြီး ဖြစ်လာပြီး ကြွပ်ဆတ်လာသောအခါ ML က တန်လာသည်။ Rule #3 အရ ရှုပ်ထွေးသော heuristic ထက် learned model က update နှင့် maintain လုပ်ရ ပိုလွယ်သည်။

### Metric သုံးလွှာ

ML system ကို လွှာသုံးလွှာဖြင့် တိုင်းတာပြီး ကန့်သတ်ချက် တစ်စု ထပ်ထည့်ရသည် —

| လွှာ | တိုင်းတာနိုင်သည့် အချိန် | Churn ဥပမာ |
|---|---|---|
| Offline metric | Launch မတိုင်မီ၊ held-out past data ပေါ်တွင် | Offer threshold ရှိ F1၊ top 5% ၏ precision |
| Online metric | Launch အတွင်း၊ live traffic ပေါ်တွင် | Offer acceptance rate၊ score ရသော user အချိုး |
| Business metric | Launch ပြီး ရက်သတ္တပတ်များအကြာ၊ experiment ဖြင့် | Treated group နှင့် holdout group ၏ 30-day churn rate |
| Guardrail metric | အချိန်ပြည့် | Saved user တစ်ဦး၏ offer cost၊ unsubscribe rate၊ p99 latency |

**Figure 1 — Metric လွှာများ၏ ဆက်စပ်ပုံ**

```mermaid
flowchart LR
    A["Offline metric<br/>held-out data"] --> B["Online metric<br/>live traffic"]
    B --> C["Business metric<br/>experiment result"]
    G["Guardrails<br/>မဆိုးရမည့် ကန့်သတ်ချက်"] -.-> B
    G -.-> C
```

**ပုံရှင်းလင်းချက် (Figure 1):** Offline metric သည် launch မတိုင်မီ စစ်ဆေးသည့် ပထမ တံခါး ဖြစ်သည်။ Online metric သည် live traffic ပေါ်တွင် system အလုပ်လုပ်ပုံကို တိုင်းသည်။ Business metric သည် experiment ဖြင့်သာ သက်သေပြနိုင်သော နောက်ဆုံး ပန်းတိုင် ဖြစ်သည်။ Guardrail များသည် လွှာနှစ်ခုလုံးကို ဘေးမှ စောင့်ကြည့်ပြီး ဆိုးရွားလာလျှင် ရပ်တန့်စေသည်။ လွှာများ မကြာခဏ ကွဲလွဲကြသည် — offline metric သည် အတိတ် data ကို အမှတ်ပေးပြီး ထိုအတိတ်ထဲတွင် model မပါခဲ့ပါ။

Decision နှင့် ကိုက်ညီသော offline metric ကို ရွေးရမည်။ Job က user top 5% ကိုသာ ဆက်သွယ်လျှင် top 5% ၏ precision ကို တိုင်းရမည်။ AUC သည် မသုံးမည့် threshold များအပါအဝင် threshold အားလုံးပေါ်တွင် ပျမ်းမျှယူသောကြောင့် ဤ decision အတွက် မကိုက်ညီပါ။ Rule #2 အရ metric ကို system မဆုံးဖြတ်မီ အရင် design လုပ်ရမည်။

### Baseline များ

Metric တန်ဖိုးတစ်ခုတည်းက အဓိပ္ပာယ် မရှိပါ။ F1 0.56 သည် အကောင်းဆုံး alternative က 0.30 ရလျှင် ကောင်းပြီး rule တစ်ခုက 0.60 ရလျှင် ဆိုးသည်။ Model တိုင်းကို baseline သုံးမျိုးနှင့် နှိုင်းယှဉ်ရမည် —

- **Trivial baseline** — အမြဲ majority class predict လုပ်ခြင်း သို့မဟုတ် training mean predict လုပ်ခြင်း။
- **Heuristic baseline** — domain knowledge မှ rule၊ သို့မဟုတ် training data ပေါ်တွင် fit လုပ်ထားသော feature တစ်ခုတည်း၏ threshold။
- **Current system** — ယနေ့ decision ချနေသည့် အရာ — spreadsheet ဖြင့် လူတစ်ဦး ဖြစ်လျှင်ပင်။

Lift ၏ ဖော်မြူလာ — `lift = model_score − best_baseline_score` (higher-is-better metric အတွက်)။ `model_score` သည် model ၏ metric တန်ဖိုး၊ `best_baseline_score` သည် အားအကြီးဆုံး baseline ၏ တန်ဖိုး ဖြစ်သည်။ အားအနည်းဆုံး baseline နှင့် မဟုတ်ဘဲ အားအကြီးဆုံးနှင့် နှိုင်းရမည်။ Minimum lift ကို ရလဒ် မကြည့်မီ သတ်မှတ်ထားရမည်ဖြစ်ပြီး system အပို၏ ကုန်ကျစရိတ်ကို ပေးနိုင်လောက်အောင် ကြီးရမည်။ Trivial baseline သည် များသောအားဖြင့် အားနည်းသည်။ Heuristic baseline သည် ကျော်ရန် ခက်သော ပြိုင်ဘက် ဖြစ်သည်။

### Data နှင့် label လိုအပ်ချက်များ

Training မစမီ အောက်ပါ မေးခွန်းများကို ဖြေရမည် —

- **Label source** — မည်သည့် table သို့မဟုတ် event က label ကို သတ်မှတ်သနည်း၊ မည်သူ ပိုင်သနည်း။
- **Label delay** — Prediction ပြီး မည်မျှကြာမှ အမှန်တကယ် outcome ရောက်လာသနည်း။ Fraud chargeback သည် payment ပြီး ရက်သတ္တပတ်များအကြာမှ ရောက်နိုင်သည်။ Churn label သည် ရက် ၃၀ horizon အဆုံးတွင် ရောက်သည်။
- **Label quality** — မည်သူ label ပေးသနည်း၊ မည်မျှ မကြာခဏ မှားသနည်း။
- **Availability at prediction time** — Feature တိုင်း prediction အချိန်တွင် ရှိသလား။ Outcome ပြီးမှ system က ရေးသော feature သည် label ကို training ထဲ leak လုပ်သည်။
- **Volume per class** — Positive example မည်မျှရှိသနည်း။ Positive ၂၀၀ သာ ရှိလျှင် simple model များသာ သုံးနိုင်သည်။
- **Time split** — နောက်ဆုံးကာလကို hold out လုပ်ရမည်။ [Time series module](../17_time_series/explanation.md) တွင် ထိုအကြောင်းရင်းဖြင့် data ကို အချိန်ဖြင့် ခွဲခဲ့သည်။

### Latency, throughput နှင့် cost budget

Serving design တိုင်းကို ကိန်းသုံးလုံးက ဘောင်ခတ်သည် —

- **Latency budget** — p99 latency သည် request ၁၀၀ တွင် ၉၉ ခု အောက်ရောက်မည့် အချိန် ဖြစ်သည်။ Payment check တစ်ခုက 50 ms လိုနိုင်သည်။ Nightly report သည် နာရီပိုင်း ကြာနိုင်သည်။
- **Peak throughput** — System ကို အလုပ်အများဆုံး မိနစ်အတွက် size လုပ်ရမည်၊ နေ့စဉ်ပျမ်းမျှအတွက် မဟုတ်ပါ။ Peak QPS (queries per second) သည် ပျမ်းမျှထက် အဆများစွာ မြင့်တတ်သည်။
- **Cost budget** — Dollars per day သို့မဟုတ် dollars per 1000 predictions အဖြစ် ဖော်ပြပြီး design များကို နှိုင်းယှဉ်နိုင်ရမည်။

**Little's law** က ပထမနှစ်ခုကို ချိတ်ဆက်သည် — `L = λ × W`။ ဤတွင် `L` သည် တစ်ပြိုင်နက် လုပ်ဆောင်ဆဲ request အရေအတွက်၊ `λ` သည် throughput (requests per second)၊ `W` သည် latency (seconds) ဖြစ်သည်။ 400 requests/second နှင့် 50 ms (0.050 s) တွင် `L = 400 × 0.050 = 20` — မည်သည့်အခိုက်တွင်မဆို request 20 ခု လုပ်ဆောင်ဆဲ ဖြစ်သည်။

### Batch inference နှင့် online inference

Prediction ပေးဝေသည့် အခြေခံနည်း နှစ်မျိုး ရှိသည် —

- **Batch inference** — Schedule ချထားသော job က entity တိုင်းကို score လုပ်ပြီး table သို့မဟုတ် key-value store ထဲ ရေးသည်။ Application သည် request အချိန်တွင် သိမ်းထားသော score ကို ဖတ်သည်။
- **Online inference** — Application သည် feature များကို model service သို့ request အချိန်တွင် ပို့ပြီး score ကို စောင့်သည်။

Batch ၏ ကုန်ကျစရိတ် ဖော်မြူလာ (lab ၏ ဈေးနှုန်းများဖြင့်) —

```text
predictions = entities × runs_per_day
batch_cost  = predictions / 1e6 × 0.40 + requests_per_day / 1e6 × 0.25
```

`entities` သည် score လုပ်ရမည့် entity အရေအတွက်၊ `runs_per_day` သည် တစ်နေ့ job အကြိမ်ရေ၊ 0.40 သည် prediction သန်းတစ်သန်း၏ batch ဈေး (dollar)၊ 0.25 သည် lookup သန်းတစ်သန်း၏ ဈေး ဖြစ်သည်။ Online ၏ ဖော်မြူလာ —

```text
replicas    = max(2, ceil(peak_qps / 200))
online_cost = replicas × 0.50 × 24
```

`replicas` သည် server instance အရေအတွက်၊ `peak_qps` သည် အလုပ်အများဆုံး requests per second၊ 200 သည် replica တစ်ခု ကိုင်နိုင်သော QPS၊ 0.50 သည် replica တစ်ခု၏ တစ်နာရီ ဈေး (dollar)၊ 2 သည် availability အတွက် အနည်းဆုံး replica ဖြစ်သည်။ Batch job တစ်ခုက တစ်နာရီ ကြာလျှင် staleness limit တစ်နာရီအောက်ကို မည်သည့်ဈေးဖြင့်မျှ မမီနိုင်ပါ — refresh interval သည် `max_staleness_hours − batch_job_hours` ဖြစ်သောကြောင့် ဖြစ်သည်။ Hybrid design သည် အဖြစ်များသည် — nightly batch က known user များကို score လုပ်ပြီး online path က user အသစ်များနှင့် fresh data လိုသော request များကို score လုပ်သည်။

![ML system design — problem မှ deployed model အထိ](../../images/ch20_system_design.svg)

*Figure — Business goal မှ task framing, metric, baseline, serving mode, rollout နှင့် monitoring အထိ design ဆုံးဖြတ်ချက်များ၏ အစဉ်။*

### Deployment pattern များ

Model အသစ်သည် user များထံ အဆင့်ဆင့် ရောက်သည် —

1. **Shadow** — Model အသစ်က live traffic ၏ မိတ္တူကို ရသည်။ System က prediction များကို log မှတ်ပြီး ဘယ်တော့မှ မသုံးပါ။ Latency, error rate, prediction distribution ကို current model နှင့် နှိုင်းယှဉ်သည်။
2. **Canary** — Model အသစ်က traffic ၏ အစိတ်အပိုင်း အနည်းငယ် (များသောအားဖြင့် 1–5%) အတွက် အမှန်တကယ် decision ချသည်။ အဆင့်လိုက် ချဲ့ပြီး guardrail ကျိုးလျှင် rollback လုပ်သည်။
3. **A/B test** — User များကို random ခွဲပြီး model တစ်ခုစီ ပြသည်။ Business metric ကို statistical test ဖြင့် တိုင်းသည်။ ကွာခြားချက် မြင်နိုင်ရန် traffic လုံလောက်မှုနှင့် အချိန် လုံလောက်မှု လိုသည်။

အဆင့်တိုင်းတွင် မိနစ်ပိုင်းအတွင်း ပြီးသော rollback လိုသည်။ Model version အဟောင်းကို deploy ထားပြီး configuration ဖြင့် traffic ပြောင်းရမည်။

**Figure 2 — Rollout အဆင့်များနှင့် rollback**

```mermaid
flowchart TD
    S["Shadow — traffic မိတ္တူ<br/>prediction log သာ"] -->|"disagreement rate<br/>guardrail အတွင်း"| C["Canary — traffic 1–5%<br/>အဆင့်လိုက် ချဲ့"]
    C -->|"guardrail မကျိုး"| A["A/B test — random split<br/>business metric တိုင်း"]
    A -->|"ကွာခြားချက် သက်သေပြ"| F["Full rollout"]
    C -->|"guardrail ကျိုး"| R["Rollback — configuration ဖြင့်<br/>version အဟောင်းသို့ မိနစ်ပိုင်းအတွင်း"]
    A -->|"ရလဒ် မကောင်း"| R
```

**ပုံရှင်းလင်းချက် (Figure 2):** Shadow အဆင့်သည် user ကို ထိခိုက်မှု မရှိဘဲ model အသစ်၏ အပြုအမူကို စစ်ဆေးပေးသည်။ Canary အဆင့်တွင် traffic အနည်းငယ်သာ စွန့်စားရသည်။ A/B test က business အကျိုးသက်ရောက်မှုကို သက်သေပြမှ full rollout လုပ်သည်။ မည်သည့်အဆင့်တွင်မဆို guardrail ကျိုးလျှင် rollback လမ်းကြောင်း ဖွင့်ထားပြီးသား ဖြစ်ရမည်။ Version အဟောင်းကို deploy ထားခြင်းက rollback ကို မိနစ်ပိုင်းအတွင်း ပြီးစေသည်။

### Feedback loop များ

Model ၏ decision များက မိမိ၏ နောက် version ကို သင်မည့် data ကို ပြောင်းလဲစေလျှင် feedback loop ရှိသည်။ Sculley et al. က direct နှင့် hidden feedback loop များကို technical debt ၏ အဓိက အရင်းအမြစ်များအဖြစ် စာရင်းပြုသည်။ အဖြစ်များသော case သုံးခု —

- **Intervention က label ကို ဖုံးကွယ်သည်** — Churn model က offer ပို့ပြီး offer က user အချို့ကို ထိန်းထားသည်။ လာမည့်လတွင် high-risk user များသည် loyal ပုံပေါက်နေပြီး retrain လုပ်သော model က ၎င်းတို့၏ feature များသည် churn ကို မခန့်မှန်းဟု သင်ယူမိသည်။
- **Block လုပ်ထားသော action တွင် outcome မရှိ** — Fraud model က payment ကို block လိုက်သဖြင့် ထို payment တွင် chargeback label ဘယ်တော့မှ မရပါ။ Retrain လုပ်သော model များသည် blocked region မှ fraud example နည်းသွားသည်။
- **Exposure က feedback ကို ကန့်သတ်သည်** — Ranking model က top item များကိုသာ ပြသဖြင့် ထို item များသာ click စုဆောင်းရသည်။

ဖြေရှင်းနည်းများသည် အကြံတစ်ခုတည်း မျှဝေသည် — model မလွှမ်းမိုးခဲ့သော data အချို့ကို ထိန်းထားပါ။ Intervention လုံးဝ မရသော random holdout group အသေး ထားပါ။ Traffic အနည်းငယ်ကို random decision ပေးပါ။ Example တိုင်းတွင် score နှင့် decision ကို log မှတ်ပြီး နောင် training က influenced data နှင့် clean data ကို ခွဲခြားနိုင်စေပါ။

### Failure mode နှင့် safe default

System ၏ အစိတ်အပိုင်းတိုင်း တစ်နေ့နေ့ ပျက်စီးမည်။ Failure တစ်ခုစီ၏ default action ကို incident အတွင်း မဟုတ်ဘဲ design အတွင်း ဆုံးဖြတ်ရမည် —

| Failure | Plan မရှိလျှင် ဖြစ်မည့်အရာ | Safe default |
|---|---|---|
| Model service timeout | Request fail ဖြစ်သည် | Heuristic baseline သုံးသည် |
| Nightly batch job fail | Score ပျောက် သို့မဟုတ် ဟောင်းသွားသည် | နောက်ဆုံးကောင်းသော score ကို ကန့်သတ်ကာလအတွင်း သုံးပြီး နောက် rule သုံးသည် |
| Feature missing သို့မဟုတ် range ပြင်ပ | Model က input ဆိုးကို score လုပ်သည် | မှတ်တမ်းတင်ထားသော default တန်ဖိုးသုံးပြီး event log မှတ်သည် |
| History မရှိသော entity အသစ် | Score မရှိပါ | Rule သို့မဟုတ် population average သုံးသည် |
| Score distribution ရုတ်တရက် ရွှေ့ | အမှား decision များ scale ဖြင့် ဖြစ်သည် | Automatic action ရပ်ပြီး လူတစ်ဦးကို alert ပေးသည် |

Metric အပိုင်းမှ heuristic baseline သည် failure အများစု၏ default လည်း ဖြစ်သောကြောင့် ၎င်းကို အရင် တည်ဆောက်ရမည်။ Lab ၏ circuit breaker သည် ဤနိယာမကို implement လုပ်သည် — service timeout ဖြစ်လျှင် fallback၊ ဆက်တိုက် ပျက်လျှင် breaker open လုပ်ပြီး service ကို ခဏ မခေါ်တော့ပါ။

### Design document

Design document သည် အထက်ပါ ဆုံးဖြတ်ချက်အားလုံးကို training မစမီ တစ်နေရာတည်းတွင် မှတ်တမ်းတင်သည်။ Checklist item တစ်ခုစီတွင် key, weight, blocking flag, message နှင့် check function ရှိသည်။ Blocking item ၏ weight သည် 2 ဖြစ်သည်။ Item ခြောက်ခုက review ကို ပိတ်ဆို့သည် — decision၊ business metric၊ heuristic/current baseline၊ no leakage၊ shadow/canary + rollback၊ failure တိုင်းအတွက် default။ Score ၏ ဖော်မြူလာ —

```text
score = passed_items_weight_sum / total_weight
```

Verdict သည် score 0.85 ရောက်ပြီး blocking item တစ်ခုမျှ မကျမှသာ "ready for review" ဖြစ်သည်။ `check_serving_fit` သည် cost model ကို ပြန်သုံးပြီး document ထဲမှ workload ကိန်းများဖြင့် ရွေးထားသော mode ကို ဈေးတွက်သည် — staleness limit 3 မိနစ်ဖြင့် "batch" ဟု ရေးထားသော document သည် ဤ check ကျမည်။

### Build It, Use It နှင့် Ship It — အနှစ်ချုပ်

Source ၏ Build It သည် tool သုံးခု တည်ဆောက်သည် — serving cost model (`Workload`, `CostModel`, `batch_plan`, `online_plan`, `choose_serving`)၊ baseline comparator (`compare_to_baselines`, `fit_rule`) နှင့် design checker (`review_design_doc`)။ Demo ၏ nightly churn workload တွင် batch $0.91/day (lookup ဈေး မပါသော ရေတွက်ပုံ)၊ online $24.00/day ဖြစ်ပြီး batch ရွေးသည်။ Feed ranking (2-hour freshness) တွင် batch $48.50/day၊ online $24.00/day ဖြစ်ပြီး online ရွေးသည်။ Baseline နှိုင်းယှဉ်ချက်တွင် model F1 0.564 သည် fitted rule (days_idle > 12.8688) ၏ 0.500 ကို +0.064 ဖြင့် ကျော်သည် — model သည် မိမိနေရာကို ရထိုက်သည်။ Feature အားနည်းလျှင် rule နိုင်နိုင်ပြီး ထိုအခါ rule သည် deploy လုပ်သင့်သော system ဖြစ်သည်။

Use It တွင် production tool များနှင့် ချိတ်ဆက်သည် — scikit-learn ၏ `DummyClassifier(strategy="most_frequent")` သည် majority baseline၊ `strategy="stratified"` သည် base-rate baseline ဖြစ်သည်။ Heuristic baseline ကို scikit-learn မပေးပါ — domain မှ လာရမည်။ Batch job ကို Airflow/Dagster က run ပြီး score ကို Redis/DynamoDB တွင် သိမ်းသည်။ Online serving ကို KServe, BentoML, NVIDIA Triton, TorchServe က လုပ်သည်။ Canary ကို Argo Rollouts၊ A/B test ကို GrowthBook/Statsig က လုပ်သည်။ Ship It သည် design document ကို blocking gap များ အရင်ဖော်ပြီး အပိုင်းလိုက် review လုပ်သည့် skill ကို ထုတ်ပေးသည်။

## နည်းလမ်း နှိုင်းယှဉ်ချက်

Serving mode နှစ်မျိုးနှင့် rollout pattern သုံးမျိုးကို နှိုင်းယှဉ်ပါမည် —

| နည်းလမ်း | အသုံးချမှု | အားသာချက် | အားနည်းချက် |
|---|---|---|---|
| Batch inference | Nightly churn score၊ report၊ entity များပြီး request နည်းသော workload | Request latency သည် key-value read တစ်ခု (ms အနည်းငယ်)။ Entity တစ်ခုလျှင် ဈေးသက်သာသည်။ Job ပျက်လျှင် score အဟောင်း ဆက်ဖတ်နိုင်သည် | Freshness သည် နောက်ဆုံး run အထိသာ။ Entity အသစ်တွင် score မရှိ။ Staleness limit တိုလျှင် run များလျှော့၍ မရပါ |
| Online inference | Fraud check (100 ms အတွင်း)၊ feed ranking၊ entity အသစ်များသော workload | Request ၏ data ကို တိုက်ရိုက်သုံးသည်။ Entity အသစ်ကို ပထမ request တွင် score လုပ်နိုင်သည် | Peak QPS အတွက် replica ငှားရပြီး peak အကြား idle ကုန်ကျသည်။ Service ပျက်လျှင် request fail/timeout ဖြစ်သည် |
| Shadow rollout | Model အသစ်၏ ပထမ အဆင့် | User ထိခိုက်မှု လုံးဝ မရှိ။ Latency/distribution နှိုင်းယှဉ်နိုင်သည် | Business အကျိုးကို မတိုင်းနိုင်ပါ။ Traffic မိတ္တူ infrastructure လိုသည် |
| Canary rollout | Shadow ပြီး ဒုတိယ အဆင့် | Risk ကို traffic 1–5% တွင် ကန့်သတ်သည်။ Rollback မြန်သည် | Guardrail စောင့်ကြည့်မှု အမြဲလိုသည်။ Traffic နည်းလျှင် signal နှေးသည် |
| A/B test | Business metric သက်သေပြရန် | Causal effect ကို statistical test ဖြင့် တိုင်းနိုင်သည် | Traffic နှင့် အချိန် များများလိုသည်။ Randomization မှားလျှင် အဖြေလွဲသည် |

Lab ၏ ကုန်ကျစရိတ် တွက်ချက်ချက်အရ 5M entities နှင့် 2M lookups/day တွင် batch နှင့် online ၏ cost crossover သည် 12 runs/day ဖြစ်သည် — 11 runs တွင် batch $22.50 သည် online $24.00 အောက် ငယ်ပြီး 12 runs တွင် batch $24.50 သည် ကျော်သွားသည်။ Staleness limit တိုလာလျှင် runs များလာပြီး online ဘက် အသာရလာသည်။

## AI နှင့် ဆက်စပ်မှု (AI Connection)

ဤ module ၏ design ဆုံးဖြတ်ချက်များသည် ယနေ့ ဉာဏ်ရည်တု (Artificial Intelligence) system တိုင်းတွင် တိုက်ရိုက် အသုံးဝင်သည်။ LLM application တစ်ခု၏ design document တွင်လည်း prediction (ဘာ generate လုပ်မည်)၊ decision (မည်သည့် action ကို trigger လုပ်မည်)၊ metric သုံးလွှာ (offline eval score, online acceptance rate, business outcome) နှင့် guardrail (toxicity rate, p99 latency, cost per request) သတ်မှတ်ရသည်။ LLM evaluation ၏ offline benchmark သည် online metric နှင့် မကြာခဏ ကွဲလွဲခြင်းသည် ဤ module ၏ "လွှာများ ကွဲလွဲတတ်သည်" နိယာမပင် ဖြစ်သည်။ Agent tool calling တွင် tool timeout အတွက် fallback နှင့် circuit breaker သည် lab ၏ exercise 4 အတိုင်း လိုအပ်သည်။ Embedding/RAG system များ၏ index refresh သည် batch inference ၏ staleness trade-off အတိုင်း ဖြစ်ပြီး၊ model version အသစ်ကို shadow mode ဖြင့် eval dataset ပေါ်တွင် အရင် run ခြင်းသည် shadow deployment ၏ တိုက်ရိုက် အသုံးချမှု ဖြစ်သည်။ Model monitoring ([Module 21](../21_monitoring_and_drift/explanation.md)) သည် ဤ design ၏ monitoring အပိုင်းကို ဆက်လက် နက်ရှိုင်းစေသည်။

## လက်တွေ့ဥပမာ

အောက်ပါ snippet သည် source ၏ ဈေးနှုန်းများဖြင့် batch နှင့် online serving ကို ဈေးတွက်ပြီး Little's law ကို သက်သေပြသည် —

```python
import math

# prices from the lesson (round exercise numbers, not vendor quotes)
batch_dollars_per_million = 0.40
lookup_dollars_per_million = 0.25
replica_dollars_per_hour = 0.50
replica_qps = 200.0
min_replicas = 2

def batch_cost(entities, runs_per_day, requests_per_day):
    predictions = entities * runs_per_day
    return predictions / 1e6 * batch_dollars_per_million + requests_per_day / 1e6 * lookup_dollars_per_million

def online_cost(peak_qps):
    replicas = max(min_replicas, math.ceil(peak_qps / replica_qps))
    return replicas * replica_dollars_per_hour * 24.0

nightly_batch = batch_cost(2_000_000, 1.0, 1_000_000)
nightly_online = online_cost(40.0)
print(f"nightly churn: batch ${nightly_batch:.2f}/day, online ${nightly_online:.2f}/day")
print("choose:", "batch" if nightly_batch < nightly_online else "online")

feed_batch = batch_cost(5_000_000, 24.0, 2_000_000)
feed_online = online_cost(120.0)
print(f"feed ranking (24 runs/day): batch ${feed_batch:.2f}/day, online ${feed_online:.2f}/day")
print("choose:", "batch" if feed_batch < feed_online else "online")

# Little's law: requests in progress = throughput x latency (seconds)
in_progress = 400 * 0.050
print(f"Little's law: 400 QPS x 50 ms -> {in_progress:.0f} requests in progress")
```

တကယ် run ရလဒ် —

```text
nightly churn: batch $1.05/day, online $24.00/day
choose: batch
feed ranking (24 runs/day): batch $48.50/day, online $24.00/day
choose: online
Little's law: 400 QPS x 50 ms -> 20 requests in progress
```

Nightly churn workload တွင် batch သည် online ထက် အဆ ၂၀ ကျော် သက်သာသည်။ Feed ranking တွင်မူ freshness limit ကြောင့် တစ်နေ့ ၂၄ ကြိမ် run ရသဖြင့် batch ဈေး $48.50 အထိ တက်ပြီး online $24.00 က အသာရသည်။ Serving mode ရွေးချယ်မှုသည် workload ၏ entity အရေအတွက်၊ run အကြိမ်ရေနှင့် peak traffic ပေါ်တွင် မူတည်ကြောင်း ဤရလဒ်က ပြသသည်။

## သတိထားရမည့်အချက်များ

- **Decision မသတ်မှတ်ဘဲ model မသင်ရ** — prediction ကို မည်သူက မည်သို့ သုံးမည်ကို မဆုံးဖြတ်ဘဲ သင်ထားသော model သည် AUC မည်မျှမြင့်မြင့် အသုံးမဝင်ပါ။ ဇာတ်လမ်းအစ၏ AUC 0.91 model သည် သက်သေ ဖြစ်သည်။
- **Label leakage** — cancellation reason ပါသော table မှ label ယူခြင်းကဲ့သို့ outcome ပြီးမှ ရေးသော feature သည် training ထဲ အဖြေ ကူးထည့်သည်။ Feature တိုင်း prediction အချိန်တွင် ရှိကြောင်း စစ်ရမည်။
- **Metric ရွေးမှားခြင်း** — top 5% ကိုသာ ဆက်သွယ်မည့် job အတွက် AUC သုံးခြင်းသည် မသုံးမည့် threshold များကိုပါ အမှတ်ပေးနေခြင်း ဖြစ်သည်။ Decision နှင့် ကိုက်ညီသော metric (top 5% precision) ရွေးရမည်။
- **Trivial baseline နှင့်သာ နှိုင်းခြင်း** — majority baseline ကို ကျော်ခြင်းသည် အောင်မြင်မှု မဟုတ်ပါ။ Heuristic rule နှင့် current system ကိုပါ ကျော်မှ deploy ထိုက်သည်။
- **Average QPS ဖြင့် size လုပ်ခြင်း** — peak မိနစ်အတွက် size မလုပ်လျှင် အလုပ်အများဆုံးအချိန်တွင် system ပြိုမည်။ Peak သည် average ထက် အဆများစွာ မြင့်တတ်သည်။
- **Feedback loop ကို မေ့ခြင်း** — offer ပို့ထားသော user များ၏ label ကို clean data ဟု ယူဆပြီး retrain လုပ်လျှင် model သည် မိမိ intervention ၏ အကျိုးကို ပြန်ဖျက်သင်ယူမိသည်။ Random holdout ထားရမည်။
- **Rollback မပြင်ဆင်ထားခြင်း** — version အဟောင်းကို deploy မထားလျှင် canary ကျိုးချိန်တွင် ပြန်ပြောင်းရန် နာရီပိုင်း ကြာနိုင်သည်။ Configuration ဖြင့် မိနစ်ပိုင်းအတွင်း ပြောင်းနိုင်ရမည်။
- **Simulated ကိန်းများကို အမှန်တကယ် ဈေးဟု မယူဆရ** — lab ၏ ဈေးနှုန်းများသည် လေ့ကျင့်ခန်းအတွက် ကိန်းလုံးများသာ ဖြစ်ပြီး vendor quote မဟုတ်ပါ။

## မိမိကိုယ်ကို စစ်ဆေးခြင်း

1. **မေးခွန်း — Business goal ကို ML task အဖြစ် ပြောင်းရန် မေးခွန်း လေးခုမှာ အဘယ်နည်း။** အဖြေ — ဘာကို မည်သည့် entity အတွက် predict လုပ်မည်၊ မည်သည့် decision က သုံးမည်၊ မည်သည့်အချိန်တွင် လိုပြီး ထိုအချိန်တွင် မည်သည့် data ရှိမည်၊ decision ပိုကောင်းလာကြောင်း မည်သို့ တိုင်းမည်။
2. **မေးခွန်း — 400 QPS နှင့် 50 ms latency တွင် တစ်ပြိုင်နက် လုပ်ဆောင်ဆဲ request မည်မျှရှိသနည်း။** အဖြေ — Little's law အရ `L = λ × W = 400 × 0.050 = 20` ခု။
3. **မေးခွန်း — Model ၏ lift ကို မည်သည့် baseline နှင့် နှိုင်းတွက်ရသနည်း။** အဖြေ — အားအကြီးဆုံး baseline နှင့်။ Trivial baseline သည် များသောအားဖြင့် အားနည်းပြီး heuristic rule သည် ကျော်ရန် ခက်သော ပြိုင်ဘက် ဖြစ်သည်။
4. **မေးခွန်း — Churn model ၏ offer က high-risk user များကို ထိန်းထားသောအခါ retrain တွင် ဘာပြဿနာ ဖြစ်သနည်း။** အဖြေ — Intervention က label ကို ဖုံးကွယ်သော feedback loop ဖြစ်သည်။ High-risk user များ loyal ပုံပေါက်လာပြီး model က ၎င်းတို့၏ feature များ churn ကို မခန့်မှန်းဟု မှားယွင်းစွာ သင်ယူမိသည်။ Random holdout group ဖြင့် ဖြေရှင်းသည်။

## Technical review notes

- SOURCE.md ၏ ဈေးနှုန်းများ ($0.40/M batch, $0.25/M lookup, $0.50/h replica, 200 QPS/replica, min 2 replicas)၊ workload ကိန်းများ (2M entities, 40/120 peak QPS, 5M entities, 24 runs/day)၊ F1 ကိန်းများ (0.564, 0.500, 0.232, 0.000, lift +0.064)၊ threshold 0.85 နှင့် blocking weight 2 ကို မူရင်းအတိုင်း ထိန်းထားသည်။
- SOURCE demo ၏ nightly batch $0.91/day သည် lookup cost မပါသော ရေတွက်ပုံ ဖြစ်ပြီး lab ၏ $1.05/day သည် 1M lookups/day × $0.25/M = $0.25 ထည့်ထားသည် ($0.80 + $0.25 = $1.05)။ နှစ်ခုလုံး မှန်ကန်ပြီး ရေတွက်ပုံ ကွဲခြင်းကို ဤနေရာတွင် မှတ်တမ်းတင်သည်။ Feed ၏ $48.50 နှင့် online $24.00 ကို ကိုယ်တိုင် တွက်စစ်ပြီး မှန်ကန်သည်။ Crossover 12 runs/day ကို lab run ဖြင့် အတည်ပြုသည် (11 runs $22.50 < $24.00 < 12 runs $24.50)။
- သမိုင်းအချက်များ — Sculley et al. NeurIPS 2015, Breck et al. IEEE Big Data 2017 (ML Test Score, tests 28), Kohavi/Tang/Xu 2020 (Cambridge University Press), Google Rules of ML (#1, #2, #3) သည် SOURCE ၏ Further Reading ပါ အချက်များအတိုင်း ဖြစ်သည်။
- Lab ၏ latency နှင့် traffic အားလုံးသည် simulated ဖြစ်ပြီး real service measurement မဟုတ်ပါ။ Percentile သည် nearest-rank နည်း (`ceil(q/100 × n)`) ဖြစ်သည် — interpolation နည်းနှင့် အနည်းငယ် ကွာနိုင်သည်။ Lab ၏ exercise အစဉ်သည် lab.py အတိုင်း (1 latency budget, 2 batch vs online, 3 shadow, 4 circuit breaker) ဖြစ်ပြီး MODULE_SPEC ၏ ဖော်ပြအစဉ်နှင့် ကွဲသည် — lab.py ကို အမှန်တကယ် အခြေခံထားသည်။
- လက်တွေ့ဥပမာ snippet ကို သီးခြား run ၍ ရလဒ်ကို ကူးထည့်ထားသည်။ Lab output အားလုံးသည် `python3 modules/20_ml_system_design/lab.py` ၏ အမှန်တကယ် ရလဒ် ဖြစ်သည်။