# Module 20 — Vocabulary

ဤ module တွင် သုံးထားသည့် technical term များကို English အတိုင်းထားပြီး မြန်မာလို အတိုချုပ် ရှင်းပြထားသည်။ တွေ့ရသည့်နေရာကို ညာဘက်ကော်လံတွင် ဖော်ပြထားသည်။

| Term | မြန်မာ ရှင်းလင်းချက် | တွေ့ရသည့်နေရာ |
|---|---|---|
| **ML system design** | Model မသင်မီ prediction, decision, metric, serving, rollout, failure တို့ကို ကြိုတင်ဆုံးဖြတ်သည့် အလေ့အထ။ | Module 20 · ဇာတ်လမ်းအစ |
| **Offline metric** | Launch မတိုင်မီ held-out past data ပေါ်တွင် တိုင်းသည့် metric။ ဥပမာ F1, AUC။ | Module 20 · Metric သုံးလွှာ |
| **Online metric** | Live traffic ပေါ်တွင် system အလုပ်လုပ်ပုံကို တိုင်းသည့် metric။ ဥပမာ acceptance rate။ | Module 20 · Metric သုံးလွှာ |
| **Business metric** | Experiment ဖြင့်သာ သက်သေပြနိုင်သော နောက်ဆုံး ပန်းတိုင်။ ဥပမာ churn rate ကျဆင်းမှု။ | Module 20 · Metric သုံးလွှာ |
| **Guardrail metric** | မဆိုးရမည့် ကန့်သတ်ချက်။ ကျိုးလျှင် rollout ရပ်တန့်စေသည်။ ဥပမာ p99 latency, cost။ | Module 20 · Metric သုံးလွှာ |
| **Baseline** | Model ကို နှိုင်းယှဉ်ရမည့် အခြေခံ အဖြေ — trivial, heuristic, current system သုံးမျိုး။ | Module 20 · Baseline များ |
| **Lift** | Model score နှင့် အားအကြီးဆုံး baseline score ၏ ကွာခြားချက်။ Minimum lift ကို ရလဒ်မကြည့်မီ သတ်မှတ်ရမည်။ | Module 20 · Baseline များ |
| **p99 latency** | Request ၁၀၀ တွင် ၉၉ ခု အောက်ရောက်မည့် အချိန်။ Latency budget ၏ စံတိုင်းတာမှု။ | Module 20 · Latency, throughput နှင့် cost budget |
| **QPS (queries per second)** | တစ်စက္ကန့်အတွင်း ဖြေဆိုရသည့် request အရေအတွက်။ Peak QPS ဖြင့် system size လုပ်ရမည်။ | Module 20 · Latency, throughput နှင့် cost budget |
| **Little's law** | `L = λ × W` — တစ်ပြိုင်နက် လုပ်ဆောင်ဆဲ request = throughput × latency (seconds)။ | Module 20 · Latency, throughput နှင့် cost budget |
| **Batch inference** | Schedule ချထားသော job က entity တိုင်းကို score လုပ်ပြီး store ထဲ ရေးသည့် နည်း။ Request အချိန်တွင် ဖတ်ရုံသာ။ | Module 20 · Batch inference နှင့် online inference |
| **Online inference** | Request အချိန်တွင် feature များကို model service သို့ ပို့ပြီး score စောင့်သည့် နည်း။ | Module 20 · Batch inference နှင့် online inference |
| **Staleness** | သိမ်းထားသော score ၏ သက်တမ်း။ Freshness limit တိုလျှင် batch run များလာပြီး ဈေးတက်သည်။ | Module 20 · Batch inference နှင့် online inference |
| **Cost crossover** | Batch နှင့် online ၏ နေ့စဉ်ကုန်ကျစရိတ် တူညီသွားသည့် runs/day အမှတ်။ Lab တွင် 12 runs/day။ | Module 20 · Exercise 2 |
| **Shadow deployment** | Model အသစ်က traffic မိတ္တူကို ရပြီး prediction log သာ မှတ်သည့် အဆင့်။ User ထိခိုက်မှု မရှိပါ။ | Module 20 · Deployment pattern များ |
| **Canary deployment** | Model အသစ်က traffic 1–5% အတွက် အမှန်တကယ် decision ချသည့် အဆင့်။ Guardrail ကျိုးလျှင် rollback။ | Module 20 · Deployment pattern များ |
| **A/B test** | User များကို random ခွဲပြီး model တစ်ခုစီ ပြကာ business metric ကို statistical test ဖြင့် တိုင်းခြင်း။ | Module 20 · Deployment pattern များ |
| **Rollback** | Model version အဟောင်းသို့ configuration ဖြင့် မိနစ်ပိုင်းအတွင်း ပြန်ပြောင်းခြင်း။ | Module 20 · Deployment pattern များ |
| **Feedback loop** | Model ၏ decision က မိမိ နောက် version သင်မည့် data ကို ပြောင်းလဲစေခြင်း။ Random holdout ဖြင့် ဖြေရှင်းသည်။ | Module 20 · Feedback loop များ |
| **Circuit breaker** | ဆက်တိုက် failure ရောက်လျှင် service ခေါ်ဆိုမှုကို ခဏ ရပ်တန့်ပြီး cooldown ပြီးမှ စမ်းသပ်သည့် pattern။ | Module 20 · Exercise 4 |
| **Fallback** | Model service ပျက်လျှင် သုံးသည့် safe default။ များသောအားဖြင့် heuristic baseline ဖြစ်သည်။ | Module 20 · Failure mode နှင့် safe default |
| **Design document** | ဆုံးဖြတ်ချက်အားလုံးကို training မစမီ တစ်နေရာတည်းတွင် မှတ်တမ်းတင်သည့် စာရွက်။ Checklist ဖြင့် scoring လုပ်သည်။ | Module 20 · Design document |

ဝေါဟာရများကို `WRITING_RULES.md` ၏ သတ်မှတ်ချက်နှင့်အညီ သုံးထားသည်။