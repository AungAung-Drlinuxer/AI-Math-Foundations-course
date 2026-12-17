# Module 09 — Unsupervised Learning (Unsupervised Learning — Clustering နှင့် Dimensionality Reduction)

> Source lesson — [unsupervised-learning](https://aiengineeringfromscratch.com/learn/ml-fundamentals/unsupervised-learning) (မူရင်း English lesson ကို [SOURCE.md](SOURCE.md) တွင် သိမ်းထားသည်)။
> Type — Build။ Lab — exercise ၄ ခု။

## ရည်ရွယ်ချက်

Label မပါသော data မှ structure ကို algorithm ကိုယ်တိုင် ရှာဖွေနိုင်သည့် Unsupervised Learning (ကြီးကြပ်သူမလိုသော သင်ယူမှု) ကို နားလည်စေရန် ဖြစ်သည်။ K-Means၊ DBSCAN၊ Gaussian Mixture Model တို့၏ clustering အပြုအမူကို နှိုင်းယှဉ်နိုင်ရမည်။ Inertia၊ elbow method၊ silhouette score ဖြင့် cluster အရည်အသွေးကို တိုင်းတာနိုင်ရမည်။ PCA ၏ power iteration ဖြင့် dimensionality reduction (အတိုင်းအတာ လျှော့ချခြင်း) ကို သုညမှ implement လုပ်နိုင်ရမည်။

ဤ course ၏ သမိုင်းအချက်များနှင့် သင်္ချာဖော်မြူလာများကို စစ်ဆေးထားသည်။ သို့သော် library version နှင့် API များသည် ပြောင်းလဲနိုင်သဖြင့် run မီ မိမိ version ၏ official documentation ကို စစ်ပါ။

## လိုအပ်ချက်

- Euclidean distance နှင့် norm ([Module 04](../04_knn_and_distances/explanation.md))
- Mean, variance, Gaussian distribution အခြေခံ
- Python function, list comprehension, `random.Random(seed)` အသုံးပြုတတ်ခြင်း

## ပါဝင်သည့် အကြောင်းအရာ

| Source heading | အကျဉ်းချုပ် |
|---|---|
| Learning Objectives | K-Means/DBSCAN/GMM implement လုပ်ခြင်း၊ silhouette/elbow၊ anomaly pipeline |
| The Problem | Label သည် ဈေးကြီးသည် — hospital records, user sessions, network logs |
| The Concept — Clustering | Similar အဓိပ္ပာယ်နှင့် group ခွဲခြင်း |
| K-Means: The Workhorse | Lloyd's algorithm၊ centroid၊ inertia |
| Choosing K | Elbow method၊ silhouette score `(b - a) / max(a, b)` |
| DBSCAN | eps, min_samples, core/border/noise point |
| Hierarchical Clustering | Agglomerative merge၊ single/complete/average linkage, Ward's method |
| Gaussian Mixture Models (GMM) | Soft assignment၊ EM algorithm (E-step, M-step) |
| When to Use Which | Method ရွေးချယ်မှု ဇယား |
| Anomaly Detection with Clustering | Centroid distance, noise point, low probability |
| Build It (Steps 1–5) | K-Means, elbow/silhouette, DBSCAN, GMM, test data generators |
| Use It | scikit-learn ၏ KMeans, DBSCAN, GaussianMixture |
| Ship It / Exercises / Key Terms | K-Means++ init, Ward linkage dendrogram, anomaly overlap |
| Further Reading | CS229 notes, scikit-learn clustering guide, Ester et al. (1996) |

## Lab exercise များ

| # | Exercise | တစ်လိုင်း ရည်ရွယ်ချက် |
|---|---|---|
| 1 | `kmeans_from_scratch` | Lloyd's algorithm ကို run ပြီး inertia ကျဆင်းမှုနှင့် cluster assignment တည်ငြိမ်မှု စစ်ခြင်း |
| 2 | `inertia_and_k_choice` | K တိုးလျှင် inertia ကျဆင်းကြောင်းနှင့် 3-blob data တွင် elbow at K=3 စစ်ခြင်း |
| 3 | `pca_power_iteration` | 2D covariance ၏ top eigenvector ကို power iteration ဖြင့်ရှာပြီး direction စစ်ခြင်း |
| 4 | `variance_explained` | Correlated data ကို 1D projection လုပ်လျှင် variance ≥ 90% ကျန်ကြောင်း စစ်ခြင်း |

## ဖိုင်စာရင်း

| ဖိုင် | အလုပ်တာဝန် |
|---|---|
| `README.md` | ဤဖိုင် |
| `explanation.md` | အဓိက သင်ခန်းစာ |
| `exercise.md` | Exercise ၄ ခု၏ လိုအပ်ချက်များ |
| `solution.md` | အဖြေ ၄ ခု (တကယ် run ရလဒ်နှင့်တကွ) |
| `lab.py` | Offline lab — standard library သာ |
| `vocabulary.md` | ဝေါဟာရဇယား |
| `quiz.md` | ရွေးချယ်ဖြေ မေးခွန်း ၆ ခု |
| `SOURCE.md` | မူရင်း English lesson (ပြင်ခွင့်မရှိ) |

## Lab ကို run ခြင်း

Course root (`courses/ml`) မှ run ရမည် —

```bash
python3 modules/09_unsupervised_learning/lab.py
```

မျှော်မှန်းရလဒ် — exercise ၄ ခု၏ `[OK]` လိုင်းများနှင့် နောက်ဆုံးတွင် —

```text
[PASS] All 4/4 exercises passed successfully.
```

Source URL — <https://aiengineeringfromscratch.com/learn/ml-fundamentals/unsupervised-learning> ([SOURCE.md](SOURCE.md) provenance)။
