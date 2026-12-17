# Module 16 — Anomaly Detection (Anomaly Detection — ပုံမှန်မဟုတ်သည်ကိုရှာခြင်း)

> Source lesson — [anomaly-detection](https://aiengineeringfromscratch.com/learn/ml-fundamentals/anomaly-detection)။ Type — Build။ Lab — exercise ၄ ခု။

## ရည်ရွယ်ချက်

ဤ module သည် Anomaly Detection (ပုံမှန်မဟုတ်သော ဒေတာကို ရှာဖွေခြင်း) ကို သုညမှ တည်ဆောက်တတ်စေရန် ဖြစ်သည်။ Anomaly label မရှိဘဲ "normal ဆိုသည်မှာ အဘယ်နည်း" ကို model လုပ်ပြီး သွေဖည်မှုကို flag လုပ်သည့် ချဉ်းကပ်မှုကို နားလည်စေရမည်။ ဤ module ပြီးလျှင် —

- Point, contextual, collective anomaly သုံးမျိုးကို ခွဲခြားနိုင်ရမည်။
- Z-score နှင့် IQR detector များကို implement လုပ်ပြီး ၎င်းတို့၏ ကန့်သတ်ချက်များကို ရှင်းပြနိုင်ရမည်။
- Isolation Forest ကို random tree များဖြင့် သုညမှ တည်ဆောက်နိုင်ရမည်။
- Local Outlier Factor (LOF) ၏ local density နှိုင်းယှဉ်မှုကို တွက်ချက်နိုင်ရမည်။
- Rolling window ဖြင့် time-series spike detection ပြုလုပ်နိုင်ရမည်။

ဤ course ၏ သမိုင်းအချက်များနှင့် သင်္ချာဖော်မြူလာများကို စစ်ဆေးထားသည်။ သို့သော် library version နှင့် API များသည် ပြောင်းလဲနိုင်သဖြင့် run မီ မိမိ version ၏ official documentation ကို စစ်ပါ။

## လိုအပ်ချက်

- [Module 04 — KNN and Distances](../04_knn_and_distances/explanation.md) — Euclidean distance, k-nearest neighbors (LOF ၏ အခြေခံ)
- [Module 06 — Decision Trees and Random Forests](../06_decision_trees/explanation.md) — tree တည်ဆောက်ပုံ (Isolation Forest ၏ အခြေခံ)
- [Module 09 — Unsupervised Learning](../09_unsupervised_learning/explanation.md) — label မပါဘဲ သင်ယူခြင်း
- [Module 15 — Handling Imbalanced Data](../15_imbalanced_data/explanation.md) — precision, recall, AUPRC (evaluation အတွက်)
- Python — list, function, `random.Random(seed)`, `statistics` module

## ပါဝင်သည့် အကြောင်းအရာ

Source lesson ၏ ခေါင်းစဉ်များကို အောက်ပါအတိုင်း ဖုံးအုပ်ထားသည် —

| Source ခေါင်းစဉ် | ဤ module တွင် တွေ့ရသည့်နေရာ |
|---|---|
| Learning Objectives | ဤ README ၏ ရည်ရွယ်ချက် |
| The Problem | explanation — ဇာတ်လမ်းအစ |
| Types of Anomalies | explanation — အခြေခံသဘောတရား၊ Figure 1 |
| The Unsupervised Framing | explanation — အခြေခံသဘောတရား |
| Supervised vs Unsupervised: The Tradeoff | explanation — နည်းလမ်း နှိုင်းယှဉ်ချက် |
| Z-Score Method | explanation — အခြေခံသဘောတရား၊ Lab exercise 1 |
| IQR Method | explanation — အခြေခံသဘောတရား၊ Lab exercise 1 |
| Isolation Forest | explanation — အခြေခံသဘောတရား၊ Figure 2၊ Lab exercise 2 |
| Local Outlier Factor (LOF) | explanation — အခြေခံသဘောတရား၊ Lab exercise 3 |
| Comparison | explanation — နည်းလမ်း နှိုင်းယှဉ်ချက် |
| Evaluation Challenges | explanation — သတိထားရမည့်အချက်များ |
| Anomaly Detection Pipeline | explanation — Figure 3 |
| Build It (Z-score, IQR, Isolation Forest, Demo Scenarios) | explanation — လက်တွေ့ဥပမာ၊ lab.py |
| Use It (sklearn contamination, One-Class SVM, Autoencoder, Ensemble, Production) | explanation — အခြေခံသဘောတရား၊ သတိထားရမည့်အချက်များ |
| Ship It (Choosing a Threshold, Scaling to Production) | explanation — သတိထားရမည့်အချက်များ |
| Exercises (threshold tuning, multivariate, LOF, streaming, real-world eval) | explanation — လက်တွေ့ဥပမာ၊ exercise.md |
| Key Terms | vocabulary.md |
| Further Reading | explanation — နောက်ဆုံးအပိုင်း |

## Lab exercise များ

| # | Exercise | တစ်လိုင်း ရည်ရွယ်ချက် |
|---|---|---|
| 1 | `zscore_and_iqr_outliers` | Z-score (abs(z) > 3) နှင့် IQR (1.5 factor) နှစ်မျိုးလုံးက injected outlier များ ဖမ်းမိကြောင်း စစ်ခြင်း |
| 2 | `isolation_forest_tiny` | Random isolation tree ၅၀ ခု၏ path length ဖြင့် anomaly score တွက်ပြီး anomaly များ normal အားလုံးထက် မြင့်ကြောင်း စစ်ခြင်း |
| 3 | `lof_from_scratch` | k=3 local reachability density ဖြင့် LOF တွက်ပြီး local outlier ၏ score မြင့်ကြောင်း စစ်ခြင်း |
| 4 | `rolling_window_detection` | Rolling mean/std window ဖြင့် injected spike ကို false alarm မရှိဘဲ ဖမ်းမိကြောင်း စစ်ခြင်း |

## ဖိုင်စာရင်း

- `README.md` — ဤဖိုင်
- `explanation.md` — သီအိုရီ၊ ပုံများ၊ လက်တွေ့ဥပမာ
- `exercise.md` — exercise ၄ ခု၏ လိုအပ်ချက်များ
- `solution.md` — အဖြေ code နှင့် တကယ် run ရလဒ်
- `lab.py` — standard library သာ သုံးသော lab
- `vocabulary.md` — ဝေါဟာရဇယား
- `quiz.md` — ရွေးချယ်ဖြေ မေးခွန်း ၆ ခု
- `SOURCE.md` — မူရင်း English lesson (ပြင်ခွင့်မရှိသော provenance ဖိုင်)

## Lab ကို run ခြင်း

Course root (`courses/ml`) မှ —

```bash
python3 modules/16_anomaly_detection/lab.py
```

မျှော်မှန်းရလဒ် — exercise တိုင်း၏ `[OK]` လိုင်း ၄ ကြောင်း၊ ထို့နောက် —

```text
[PASS] All 4/4 exercises passed successfully.
```

## Source

မူရင်း lesson — [Anomaly Detection](https://aiengineeringfromscratch.com/learn/ml-fundamentals/anomaly-detection) (aiengineeringfromscratch.com)။ အပြည့်အစုံကို [`SOURCE.md`](SOURCE.md) တွင် ဖတ်နိုင်သည်။
