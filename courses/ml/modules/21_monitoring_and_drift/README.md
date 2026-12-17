# Module 21 — Monitoring Models in Production — Data Drift and Concept Drift (Model Monitoring — Data Drift နှင့် Concept Drift)

> Source lesson — [model-monitoring-and-drift](https://aiengineeringfromscratch.com/learn/ml-fundamentals/model-monitoring-and-drift)။ Type — Build။ Lab — ၄ exercise။
> မူရင်း English lesson အပြည့်အစုံကို [SOURCE.md](SOURCE.md) တွင် ဖတ်နိုင်သည် (provenance — ပြင်ဆင်ခွင့်မရှိပါ)။

## ရည်ရွယ်ချက်

Deploy လုပ်ထားသော model တစ်ခုသည် error message မပြဘဲ ပျက်စီးနိုင်သည်။ Service က HTTP 200 ပြန်နေသော်လည်း
ကမ္ဘာကြီးက training data နှင့် ဝေးရာသို့ ရွေ့သွားနိုင်သည်။ ဤ module သည် ထိုကွာဟချက်ကို မြင်နိုင်ရန်
monitoring signal လေးလွှာ (system health, inputs, predictions, outcomes) ကို ခွဲခြားသတ်မှတ်တတ်စေရန်၊
covariate drift, prior drift, concept drift သုံးမျိုးကို ခွဲခြားတတ်စေရန်၊ Population Stability Index (PSI),
two-sample Kolmogorov-Smirnov (KS) statistic နှင့် chi-square test တို့ကို သုညမှ implement လုပ်တတ်စေရန်၊
window size ၏ noise/delay trade-off ကို နားလည်စေရန်၊ false alarm နည်းသော alert policy ရေးဆွဲတတ်စေရန်၊
မည်သည့် drift က retraining လိုသည်၊ မည်သည့် drift က label အသစ်လိုသည်၊ မည်သည့် drift က အရေးယူရန်မလိုသည်ကို
ဆုံးဖြတ်တတ်စေရန် ဖြစ်သည်။

## လိုအပ်ချက်

- [Module 12 — Model Evaluation](../12_model_evaluation/explanation.md) — accuracy, precision, calibration
- [Module 16 — Anomaly Detection](../16_anomaly_detection/explanation.md) — distribution ပုံမှန်မဟုတ်မှုကို ရှာဖွေခြင်း
- [Module 20 — ML System Design](../20_ml_system_design/explanation.md) — shadow/canary deployment
- Python အခြေခံ — list, dict, `deque`, sorted order, function ရေးခြင်း

## ပါဝင်သည့် အကြောင်းအရာ

| အပိုင်း | အကြောင်းအရာ | အကျဉ်းချုပ် |
|---|---|---|
| The Problem | error မပြဘဲ ပျက်သော model | payment-risk model ဥပမာ၊ software monitoring နှင့် model monitoring ကွာခြားချက် |
| What to monitor | signal လေးလွှာ | system health, inputs, predictions, outcomes — အချိန်မီရနိုင်မှုနှင့် မေးခွန်းတစ်ခုစီ |
| Three kinds of drift | covariate, prior, concept | `P(x, y)` ၏ မည်သည့်အစိတ်အပိုင်း ပြောင်းသည်ကို ခွဲခြားခြင်း |
| Delayed labels | label နောက်ကျမှရောက်ခြင်း | ad click စက္ကန့်ပိုင်း၊ fraud chargeback ရက်သတ္တပတ်၊ loan default လ/နှစ် |
| Reference and current windows | နှိုင်းယှဉ်မည့် sample နှစ်ခု | fixed reference, sliding/tumbling current window, seasonality |
| Population Stability Index | PSI | decile bin, share clipping, 0.1/0.25 band များ |
| Kolmogorov-Smirnov statistic | KS `D` | empirical CDF ကွာဟချက်၊ p-value၊ effect size လိုအပ်ပုံ |
| Chi-square test | categorical feature | contingency table, expected count, dof = k − 1, Cramér's V |
| Alert thresholds and false alarms | alert policy | Bonferroni correction, effect size, persistence k = 2, warning/alert ခွဲခြားခြင်း |
| Retraining triggers | ပြန်သင်ယူမည့်အချိန် | schedule, drift, performance trigger နှင့် drift အမျိုးအစားအလိုက် အရေးယူပုံ |
| Build It (Steps 1–6) | သုညမှ တည်ဆောက်ခြင်း | quantile bin + PSI, KS + p-value, chi-square, window + monitor, alert policy, injected-drift stream |
| Use It | library များ | scipy, Evidently, NannyML (CBPE), TensorFlow Data Validation |
| Ship It | skill output | drift alert triage — မည်သည့်လွှာက fire သည်၊ မည်သည့် drift၊ မည်သည့် action |

## Lab exercise များ

| # | Exercise | တစ်လိုင်း ရည်ရွယ်ချက် |
|---|---|---|
| 1 | `psi_drift_score` | Decile-bin PSI ကို တွက်ပြီး stable/moderate/significant band များနှင့် hand-computed တန်ဖိုး စစ်ခြင်း |
| 2 | `ks_test_from_scratch` | Empirical CDF လျှောက်၍ two-sample KS `D` တွက်ပြီး hand-computed D = 0.4 စစ်ခြင်း |
| 3 | `performance_decay_sim` | Delayed label (500 events) ဖြင့် accuracy ကျဆင်းမှုကို မှန်ကန်သော window တွင် ဖမ်းမိကြောင်း စစ်ခြင်း |
| 4 | `retraining_trigger_policy` | Drift + performance decay နှစ်ခုလုံး breach ဖြစ်မှသာ retrain trigger fire ကြောင်း စစ်ခြင်း |

## ဖိုင်စာရင်း

| ဖိုင် | အလုပ်တာဝန် |
|---|---|
| `README.md` | ဤဖိုင် |
| `explanation.md` | အဓိက သင်ခန်းစာ — drift သုံးမျိုး၊ PSI/KS/chi-square၊ window၊ alert policy၊ retraining |
| `exercise.md` | Exercise ၄ ခု၏ လိုအပ်ချက်နှင့် အောင်မြင်မှုစစ်နည်း |
| `solution.md` | အဖြေ ၄ ခု (တကယ် run ရလဒ်နှင့်တကွ) |
| `lab.py` | Offline lab — standard library သာ |
| `vocabulary.md` | ဝေါဟာရဇယား |
| `quiz.md` | ရွေးချယ်ဖြေ မေးခွန်း ၆ ခု |
| `SOURCE.md` | မူရင်း English lesson (read-only) |

## Lab ကို run ခြင်း

Course root (`courses/ml`) မှ run ရမည် —

```bash
python3 modules/21_monitoring_and_drift/lab.py
```

Exercise တိုင်းအောင်မြင်လျှင် `[OK] exercise_N — ...` လိုင်း ထွက်မည်။ လေးခုလုံးအောင်မြင်လျှင် နောက်ဆုံးလိုင်းသည်
`[PASS] All 4/4 exercises passed successfully.` ဖြစ်မည်။ Network မလိုပါ၊ third-party library မလိုပါ။

## အရေးကြီး

ဤ course ၏ သမိုင်းအချက်များနှင့် သင်္ချာဖော်မြူလာများကို စစ်ဆေးထားသည်။ သို့သော် library version နှင့် API များသည် ပြောင်းလဲနိုင်သဖြင့် run မီ မိမိ version ၏ official documentation ကို စစ်ပါ။

Source lesson — <https://aiengineeringfromscratch.com/learn/ml-fundamentals/model-monitoring-and-drift> (မူရင်းအပြည့်အစုံ — [SOURCE.md](SOURCE.md))။
