# Module 04 — K-Nearest Neighbors and Distances (KNN နှင့် Distance Metrics)

> Source lesson — [knn-and-distances](https://aiengineeringfromscratch.com/learn/ml-fundamentals/knn-and-distances)။ Type — Build။ Lab — exercise ၄ ခု။

## ရည်ရွယ်ချက်

ဤ module သည် parameter သင်ယူခြင်း မရှိသော K-Nearest Neighbors (KNN — အနီးဆုံး အိမ်နီးချင်း K ခု၏ ဆန္ဒမဲဖြင့် ခန့်မှန်းသော algorithm) ကို သုညမှ တည်ဆောက်တတ်စေရန် ဖြစ်သည်။ Distance metric (အကွာအဝေး တိုင်းတာနည်း) ဖြစ်သော L2 (Euclidean), L1 (Manhattan), cosine, Minkowski တို့ကို နှိုင်းယှဉ်တတ်ခြင်း၊ K ရွေးချယ်မှု၏ bias-variance tradeoff ကို နားလည်ခြင်း၊ curse of dimensionality (dimension မြင့်လာလျှင် အကွာအဝေးများ တူညီလာခြင်း) ကို ရှင်းပြနိုင်ခြင်း၊ KD-tree နှင့် ball tree ၏ အခန်းကဏ္ဍကို သိရှိခြင်း၊ feature scaling မရှိလျှင် KNN မည်သို့ လမ်းလွဲကြောင်း လက်တွေ့ ပြသနိုင်ခြင်းတို့သည် ရည်မှန်းချက်များ ဖြစ်သည်။

ဤ course ၏ သမိုင်းအချက်များနှင့် သင်္ချာဖော်မြူလာများကို စစ်ဆေးထားသည်။ သို့သော် library version နှင့် API များသည် ပြောင်းလဲနိုင်သဖြင့် run မီ မိမိ version ၏ official documentation ကို စစ်ပါ။

## လိုအပ်ချက်

- [Module 01 — What Is Machine Learning](../01_what_is_ml/explanation.md) — train/test split, accuracy, overfitting
- Vector norm နှင့် dot product အခြေခံ (AI Math Foundations — Norms and Distances)
- Python list, sorting, `collections.Counter` အသုံးပြုတတ်ခြင်း

## ပါဝင်သည့် အကြောင်းအရာ

| အပိုင်း | Source heading | အကျဉ်းချုပ် |
|---|---|---|
| 1 | The Problem | Parameter မသင်ဘဲ data သိမ်းထားပြီး အိမ်နီးချင်းဖြင့် ခန့်မှန်းခြင်း |
| 2 | How KNN works | Distance တွက် → sort → K ခုရွေး → vote/average |
| 3 | Choosing K | K=1 overfitting, K=N underfitting, `K = √N` starting point |
| 4 | Distance metrics | L2, L1, cosine, Minkowski ဖော်မြူလာများနှင့် data type အလိုက် ရွေးချယ်မှု |
| 5 | Weighted KNN | Distance inverse weighting, ε guard |
| 6 | The curse of dimensionality | Distance convergence, volume explosion, corners dominate |
| 7 | KD-trees | Axis-aligned median split, O(log n) query, high-dim degradation |
| 8 | Ball trees | Nested hyperspheres, moderate dimensions (~50) အထိ ပိုကောင်း |
| 9 | Lazy learning vs eager learning | Training/prediction cost နှိုင်းယှဉ်ဇယား |
| 10 | KNN for regression | Neighbor values ၏ average/weighted average, extrapolation မရခြင်း |
| 11 | Build It (Step 1–4) | Distance functions, KNN classifier/regressor, KD-tree, feature scaling |
| 12 | Use It | Scikit-learn pipeline, FAISS/vector database |
| 13 | Exercises / Key Terms / Further Reading | တိုးချဲ့လေ့ကျင့်ခန်း၊ ဝေါဟာရ၊ Cover & Hart (1967) အပါအဝင် စာတမ်းများ |

## Lab exercise များ

| # | Exercise | တစ်လိုင်း ရည်ရွယ်ချက် |
|---|---|---|
| 1 | `distance_metrics` | Euclidean/Manhattan/cosine ကို fixed vector များပေါ်တွင် လက်တွက်တန်ဖိုးနှင့် စစ်ခြင်း |
| 2 | `knn_predict` | Tiny 2D set တွင် k=3 majority vote၊ tie handling နှင့် regression average စစ်ခြင်း |
| 3 | `k_sweep` | Noisy data တွင် k=1..7 sweep — k=1 train accuracy 1.0 နှင့် generalization စစ်ခြင်း |
| 4 | `standardize_effect` | Scale ကွာသော feature များတွင် standardization က neighbor စာရင်းနှင့် prediction ပြောင်းလဲကြောင်း စစ်ခြင်း |

## ဖိုင်စာရင်း

| ဖိုင် | အလုပ်တာဝန် |
|---|---|
| `README.md` | ဤဖိုင် — module အကျဉ်းချုပ် |
| `explanation.md` | အဓိက သင်ခန်းစာ — ဇာတ်လမ်း၊ သမိုင်း၊ သီအိုရီ၊ ဥပမာ၊ သတိပေးချက်များ |
| `exercise.md` | Exercise ၄ ခု၏ လိုအပ်ချက်နှင့် အောင်မြင်မှု စစ်ဆေးနည်း |
| `solution.md` | အဖြေ code နှင့် တကယ် run ရလဒ်များ |
| `lab.py` | Standard library သာသုံးသော offline lab |
| `vocabulary.md` | ဝေါဟာရဇယား |
| `quiz.md` | ရွေးချယ်ဖြေ မေးခွန်း ၆ ခု |
| `SOURCE.md` | မူရင်း English lesson (ပြင်ခွင့်မရှိသော provenance ဖိုင်) |

## Lab ကို run ခြင်း

Course root (`courses/ml`) မှ အောက်ပါ command ကို run ရမည် —

```bash
python3 modules/04_knn_and_distances/lab.py
```

Exercise ၄ ခုလုံး အောင်မြင်ပါက နောက်ဆုံးလိုင်းသည် အောက်ပါအတိုင်း ဖြစ်ရမည် —

```text
[PASS] All 4/4 exercises passed successfully.
```

## Source lesson

မူရင်း သင်ခန်းစာ — [aiengineeringfromscratch.com/learn/ml-fundamentals/knn-and-distances](https://aiengineeringfromscratch.com/learn/ml-fundamentals/knn-and-distances)။ ၎င်း၏ အပြည့်အစုံကို ဤ folder အတွင်းရှိ [SOURCE.md](SOURCE.md) တွင် သိမ်းဆည်းထားသည် (sha256 pinned, read-only)။