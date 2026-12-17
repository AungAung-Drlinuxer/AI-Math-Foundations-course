# Module 09 — Unsupervised Learning

## ဇာတ်လမ်းအစ

ဆေးရုံတစ်ရုံ၏ data engineer တစ်ဦးသည် လူနာမှတ်တမ်း သန်းချီကို လက်ခံရရှိသည်။ မှတ်တမ်းတိုင်းတွင် သွေးဖိအား၊ သွေးတွင်းသကြားဓာတ်၊ ကိုယ်အလေးချိန်၊ အသက် အစရှိသည့် ကိန်းဂဏန်းများ ပါဝင်သည်။ သို့သော် မည်သည့်မှတ်တမ်းတွင်မှ "ဤလူနာသည် မည်သည့်ရောဂါအုပ်စုတွင် ပါဝင်သည်" ဟူသော label ကို မည်သူကမှ ရေးမထားပါ။ ဆရာဝန်တစ်ဦးချင်းက မှတ်တမ်းတိုင်းကို လက်ဖြင့် tag လုပ်ရန် နှစ်ပေါင်းများစွာ ကြာမည် ဖြစ်သည်။ ထိုအခါ data engineer သည် label မပါဘဲ လူနာများကို ဆင်တူရာ အုပ်စုခွဲပေးသည့် algorithm ကို အသုံးပြုသည်။ ရလဒ်အနေဖြင့် အုပ်စုသုံးခု ပေါ်လာသည် — အသက်ကြီး၍ သွေးဖိအားမြင့်သော အုပ်စု၊ လူငယ်ကျန်းမာသော အုပ်စု၊ ကိုယ်အလေးချိန်လွန်ကဲသော အုပ်စု။ ဆရာဝန်များက ထိုအုပ်စုများကို ကြည့်ပြီးမှ အမည်တပ်ကြသည်။ ဤသည်မှာ Unsupervised Learning (ကြီးကြပ်မှုမလိုသော သင်ယူမှု) ဖြစ်သည် — label မပါသော data မှ structure ကို algorithm ကိုယ်တိုင် ရှာဖွေခြင်း ဖြစ်သည်။

ယခင် module များတွင် supervised learning သည် input နှင့် correct output အတွဲကို သင်ယူခဲ့သည်။ Unsupervised learning တွင်မူ အဖြေစာအုပ် မပါဘဲ pattern များကို ကိုယ်တိုင်ဖော်ထုတ်ရသည်။ အခက်အခဲမှာ label မရှိသဖြင့် "မှန်သည်/မှားသည်" ကို တိုက်ရိုက်တိုင်းတာ၍ မရခြင်း ဖြစ်သည်။ ထို့ကြောင့် cluster quality ကို တိုင်းသည့် သီးခြားကိရိယာများ — inertia၊ silhouette score — လိုအပ်သည်။

## သမိုင်းနောက်ခံ

K-Means ၏ အဓိက algorithm ကို Stuart Lloyd က 1957 ခုနှစ်တွင် Bell Labs ၌ signal quantization ပြဿနာအတွက် တီထွင်ခဲ့ပြီး 1982 ခုနှစ်တွင်မှ စာတမ်းအဖြစ် ပုံနှိပ်ထုတ်ဝေခဲ့သည်။ "k-means" ဟူသော အမည်ကို James MacQueen က 1967 ခုနှစ် စာတမ်းတွင် စတင်သုံးနှုန်းခဲ့သည်။ DBSCAN ကို Martin Ester, Hans-Peter Kriegel, Jörg Sander, Xiaowei Xu တို့က 1996 ခုနှစ် KDD conference တွင် တင်ပြခဲ့သည် — ဤအချက်သည် SOURCE.md ၏ Further Reading တွင် ကိုးကားထားသော စာတမ်း ဖြစ်သည်။ PCA ၏ အခြေခံကို Karl Pearson က 1901 ခုနှစ်တွင် ချပြခဲ့ပြီး Harold Hotelling က 1933 ခုနှစ်တွင် ခေတ်သစ်ပုံစံဖြင့် တိုးတက်စေခဲ့သည်။ EM algorithm ၏ ယေဘုယျပုံစံကို Dempster, Laird, Rubin တို့က 1977 ခုနှစ်တွင် စနစ်တကျ တင်ပြခဲ့သည်။ ယနေ့တွင် ဤနည်းလမ်းများသည် customer segmentation၊ anomaly detection၊ embedding visualization၊ recommendation system များ၏ အခြေခံအုတ်မြစ်များ ဖြစ်နေသည်။

**Figure 1 — Clustering နည်းလမ်း ရွေးချယ်မှု လမ်းကြောင်း**

```mermaid
flowchart LR
    A[Raw Data] --> B{Choose Method}
    B --> C[K-Means]
    B --> D[DBSCAN]
    B --> E[Hierarchical]
    B --> F[GMM]
    C --> G[Flat, spherical clusters]
    D --> H[Arbitrary shapes, noise detection]
    E --> I[Tree of nested clusters]
    F --> J[Soft assignments, elliptical clusters]
```

**ပုံရှင်းလင်းချက် (Figure 1):** Data ၏ ပုံသဏ္ဌာန်နှင့် လိုအပ်ချက်ပေါ်မူတည်၍ နည်းလမ်းရွေးရသည်။ K သိထားပြီး cluster များ လုံးဝန်းပါက K-Means သည် အမြန်ဆုံး ဖြစ်သည်။ ပုံသဏ္ဌာန် မမှန်သော cluster များနှင့် outlier ရှာဖွေမှု လိုပါက DBSCAN ကို ရွေးရမည်။ Nested cluster များ၏ သစ်ပုံလို ဆက်နွယ်မှုကို ကြည့်လိုပါက Hierarchical၊ point တစ်ခုချင်း၏ membership probability လိုပါက GMM ကို သုံးရမည်။

## အခြေခံသဘောတရား

### Clustering — ဆင်တူသည်များကို အုပ်စုဖွဲ့ခြင်း

Clustering သည် data point တိုင်းကို အုပ်စု (cluster) တစ်ခုသို့ သတ်မှတ်ပေးခြင်း ဖြစ်သည်။ တူညီသောအုပ်စုအတွင်းရှိ point များသည် အခြားအုပ်စုရှိ point များထက် ပို၍ ဆင်တူရမည်။ "ဆင်တူသည်" ၏ အဓိပ္ပာယ်ကို distance metric က သတ်မှတ်သည် — ဤ module တွင် Euclidean distance ကို သုံးသည်။

![K-Means cluster သုံးခုနှင့် centroid များ](../../images/ch09_kmeans_clusters.svg)

*Figure — K-Means သည် blob သုံးခုကို centroid သုံးခုဖြင့် ခွဲခြားပုံ။*

### K-Means — အသုံးအများဆုံး နည်းလမ်း

K-Means သည် data ကို cluster အရေအတွက် K အတိအကျ ခွဲသည်။ Cluster တိုင်းတွင် centroid (အလေးချိန်ဗဟိုချက်) ရှိပြီး point တိုင်းသည် အနီးဆုံး centroid ၏ cluster တွင် ပါဝင်သည်။ Lloyd's algorithm ၏ အဆင့်များ —

1. Data ထဲမှ point K ခုကို ကျပန်းရွေး၍ initial centroid အဖြစ်ထားသည်
2. Point တိုင်းကို အနီးဆုံး centroid သို့ assign လုပ်သည်
3. Centroid တိုင်းကို မိမိ cluster အတွင်းရှိ point များ၏ mean အဖြစ် ပြန်တွက်သည်
4. Assignment မပြောင်းတော့သည်အထိ အဆင့် 2–3 ကို ထပ်သည်

Objective function ကို inertia ဟုခေါ်သည် —

```math
J = \sum_{i=1}^{n} \lVert x_i - \mu_{c(i)} \rVert^2
```

ဤတွင် `x_i` သည် data point i၊ `c(i)` သည် ၎င်း၏ cluster assignment၊ `μ_{c(i)}` သည် ထို cluster ၏ centroid၊ `n` သည် point အရေအတွက် ဖြစ်သည်။ Inertia နိမ့်လေ cluster ကျစ်လျစ်လေ ဖြစ်သည်။ K-Means သည် inertia ကို လျှော့ချသော်လည်း local minimum သာ ရနိုင်သဖြင့် initialization ကွဲလျှင် ရလဒ်ကွဲနိုင်သည်။

**Figure 2 — Lloyd's algorithm ၏ သံသရာ**

```mermaid
flowchart TD
    A[Seed K centroids from data] --> B[Assign each point to nearest centroid]
    B --> C[Recompute centroid = mean of assigned points]
    C --> D{Assignments changed}
    D -- Yes --> B
    D -- No --> E[Return assignments + centroids]
```

**ပုံရှင်းလင်းချက် (Figure 2):** Assign နှင့် recompute နှစ်ဆင့်သည် တစ်လှည့်စီ ပြန်လည်လုပ်ဆောင်သည်။ Assignment မပြောင်းတော့သည့်အခါ centroid များလည်း မရွှေ့တော့သဖြင့် algorithm ရပ်တန့်သည်။ Iteration တိုင်းတွင် inertia သည် မတိုးဘဲ ကျဆင်းသွားသည်ကို lab ၏ exercise_1 တွင် တိုက်ရိုက်စစ်ဆေးထားသည်။

### Choosing K — K ကို ရွေးချယ်ခြင်း

**Elbow method:** K = 1, 2, 3, … အတွက် K-Means ကို run ပြီး inertia vs K ကို ကြည့်သည်။ Cluster ထပ်တိုးသော်လည်း inertia သိသိသာသာ မကျတော့သည့် "တတောင်ဆစ်" နေရာကို ရွေးသည်။

**Silhouette score:** Point တစ်ခုချင်းအတွက် `a` သည် မိမိ cluster အတွင်းရှိ အခြား point များနှင့် ပျမ်းမျှအကွာအဝေး၊ `b` သည် အနီးဆုံးအခြား cluster ရှိ point များနှင့် ပျမ်းမျှအကွာအဝေး ဖြစ်သည်။ Silhouette coefficient မှာ —

```math
s(i) = \frac{b(i) - a(i)}{\max(a(i), b(i))}
```

တန်ဖိုးသည် -1 (cluster မှား) မှ +1 (cluster ကောင်း) အတွင်း ရှိသည်။ Point အားလုံး၏ ပျမ်းမျှသည် global score ဖြစ်သည်။

### DBSCAN — Density-Based Clustering

K-Means သည် cluster များ လုံးဝန်းသည်ဟု ယူဆပြီး K ကို ကြိုရွေးရသည်။ DBSCAN တွင် ထိုယူဆချက် နှစ်ခုလုံး မလိုပါ။ သိပ်သည်းသော ဒေသများကို cluster အဖြစ် ရှာဖွေသည်။ Parameter နှစ်ခု — `eps` သည် neighborhood ၏ အချင်းဝက်၊ `min_samples` သည် dense region ဖြစ်ရန် လိုအပ်သော အနည်းဆုံး point အရေအတွက် ဖြစ်သည်။ Point သုံးမျိုး —

- **Core point** — eps အကွာအဝေးအတွင်း point အနည်းဆုံး min_samples ရှိသည်
- **Border point** — core point တစ်ခု၏ eps အတွင်း ရှိသော်လည်း core မဟုတ်ပါ
- **Noise point** — core လည်းမဟုတ် border လည်းမဟုတ်သော outlier

Eps အတွင်းရှိ core point များကို cluster တစ်ခုတည်းအဖြစ် ဆက်သွယ်သည်။ Noise point များသည် မည်သည့် cluster တွင်မှ မပါဝင်ပါ။ အားသာချက် — ပုံသဏ္ဌာန်မျိုးစုံသော cluster၊ cluster အရေအတွက် အလိုအလျောက်သိခြင်း၊ outlier ဖော်ထုတ်ခြင်း။ အားနည်းချက် — သိပ်သည်းဆ မတူညီသော cluster များတွင် ခက်ခဲခြင်း။

### Hierarchical Clustering

Nested cluster များ၏ သစ်ပုံ (dendrogram) ကို တည်ဆောက်သည်။ Agglomerative (အောက်မှအထက်) နည်း — point တိုင်းကို cluster တစ်ခုအဖြစ် စတင်ပြီး အနီးဆုံး cluster နှစ်ခုကို ပေါင်းကာ cluster တစ်ခုတည်း ကျန်သည်အထိ ထပ်လုပ်သည်။ လိုချင်သော အဆင့်တွင် dendrogram ကို ဖြတ်၍ K cluster ရယူသည်။ Cluster နှစ်ခု၏ "နီးကပ်မှု" ကို တိုင်းသည့်နည်းများ — single linkage (အနည်းဆုံး point-pair အကွာအဝေး)၊ complete linkage (အများဆုံး)၊ average linkage (ပျမ်းမျှ)၊ Ward's method (within-cluster variance တိုးမှု အနည်းဆုံးဖြစ်စေသော merge)။

### Gaussian Mixture Models (GMM)

K-Means သည် hard assignment ပေးသည် — point တစ်ခုသည် cluster တစ်ခုတည်းတွင်သာ ပါသည်။ GMM သည် soft assignment ပေးသည် — cluster တိုင်းတွင် ပါဝင်နိုင်ခြေ (probability) ရှိသည်။ Data ကို Gaussian distribution K ခု၏ mixture မှ ထုတ်ယူသည်ဟု ယူဆပြီး Gaussian တစ်ခုချင်းတွင် mean နှင့် covariance ကိုယ်စီ ရှိသည်။ Expectation-Maximization (EM) algorithm —

- **E-step** — point တစ်ခုချင်းသည် Gaussian တစ်ခုချင်းတွင် ပါဝင်နိုင်ခြေ (responsibility) ကို တွက်သည်
- **M-step** — data ၏ likelihood အမြင့်ဆုံးဖြစ်အောင် mean, covariance, mixing weight ကို update လုပ်သည်

GMM သည် ဘဲဥပုံ cluster များကို model လုပ်နိုင်ပြီး ထပ်နေသော cluster များကို သဘာဝကျကျ ကိုင်တွယ်နိုင်သည်။

### When to Use Which — မည်သည့်အခါ မည်သည့်နည်းလမ်း သုံးမည်

Cluster ၏ ပုံသဏ္ဌာန် လုံးဝန်းပြီး K ကို သိထားလျှင် K-Means သည် ပထမရွေးချယ်မှု ဖြစ်သည်။ K မသိဘဲ ပုံသဏ္ဌာန်မျိုးစုံ ရောနှောနေပြီး noise ခွဲထုတ်လိုလျှင် DBSCAN ကို သုံးရမည်။ Nested အုပ်စုဖွဲ့စည်းပုံကို dendrogram ဖြင့် မြင်လိုပြီး data သေးငယ်လျှင် Hierarchical clustering သင့်တော်သည်။ Cluster များ ထပ်နေပြီး point တစ်ခု၏ အုပ်စုဝင်ဖြစ်မှု probability လိုအပ်လျှင် GMM ကို ရွေးရမည်။ အောက်ပါ နှိုင်းယှဉ်ဇယားတွင် အသေးစိတ် ဖော်ပြထားသည်။

### Anomaly Detection with Clustering

Clustering သည် anomaly detection ကို သဘာဝအလျောက် ထောက်ပံ့သည် — K-Means တွင် centroid အားလုံးနှင့် ဝေးသော point၊ DBSCAN တွင် noise point၊ GMM တွင် Gaussian အားလုံးအောက်၌ probability နိမ့်သော point တို့သည် anomaly ဖြစ်သည်။ Module 16 ([Anomaly Detection](../16_anomaly_detection/explanation.md)) တွင် ဤအယူအဆကို အသေးစိတ် ဆက်လက်လေ့လာမည်။

### Build It — သုညမှ တည်ဆောက်ခြင်း

SOURCE.md ၏ Build It အပိုင်းသည် အဆင့် ၅ ဆင့်ဖြင့် ဖွဲ့စည်းထားသည် — Step 1 တွင် K-Means (Lloyd)၊ Step 2 တွင် inertia/elbow/silhouette၊ Step 3 တွင် DBSCAN (region query နှင့် seed-set expansion)၊ Step 4 တွင် GMM (EM)၊ Step 5 တွင် `make_blobs`/`make_moons` test data generator များဖြင့် အားလုံးကို run သည်။ ဤ module ၏ lab.py သည် Step 1–2 ၏ logic ကို `random.Random(42)` ဖြင့် deterministic အောင် ပြန်ရေးထားပြီး PCA power iteration ကို ထပ်ဖြည့်ထားသည်။

### Use It နှင့် Ship It

scikit-learn တွင် `KMeans(n_clusters=3, random_state=42)`၊ `DBSCAN(eps=1.5, min_samples=5)`၊ `GaussianMixture(n_components=3)` တို့ဖြင့် တစ်ကြောင်းတည်း ခေါ်နိုင်သည်။ Library version များသည် numerical stability၊ K-Means++ initialization၊ sparse support ထပ်ပေါင်းပေးသော်လည်း အဓိက logic သည် အတူတူ ဖြစ်သည်။ Ship It အနေဖြင့် ဤ from-scratch code သည် အဆင့်မြင့် unsupervised method များ၏ အုတ်မြစ် ဖြစ်သည်။ SOURCE ၏ Exercises အပိုင်းက K-Means++ initialization၊ Ward linkage dendrogram၊ DBSCAN+GMM anomaly overlap pipeline သုံးခုကို အကြံပြုထားပြီး Key Terms ဇယားသည် centroid, inertia, silhouette, core point, EM, dendrogram, anomaly တို့၏ တိကျသော အဓိပ္ပာယ်ကို ဖွင့်ဆိုထားသည်။ Further Reading — Stanford CS229 notes၊ scikit-learn clustering guide၊ DBSCAN original paper (Ester et al., 1996)။

## နည်းလမ်း နှိုင်းယှဉ်ချက်

| Method | အသုံးချမှု (Best for) | အားသာချက် | အားနည်းချက် (Avoid when) |
|---|---|---|---|
| K-Means | Data ကြီး၊ လုံးဝန်း cluster၊ K သိထား | မြန်သည်၊ ရိုးရှင်းသည်၊ scale ကောင်းသည် | ပုံသဏ္ဌာန်မမှန် cluster၊ outlier ရှိနေလျှင် |
| DBSCAN | K မသိ၊ ပုံသဏ္ဌာန်မျိုးစုံ၊ outlier detection | Cluster အရေအတွက် အလိုအလျောက်၊ noise ခွဲထုတ်နိုင် | သိပ်သည်းဆကွဲ cluster၊ dimension အလွန်မြင့် |
| Hierarchical | Data ငယ်၊ dendrogram လို၊ K မသိ | Nested structure မြင်နိုင်၊ linkage ရွေးနိုင် | O(n²) memory — data ကြီးလျှင် မဖြစ်နိုင် |
| GMM | Cluster ထပ်နေ၊ soft assignment လို | Elliptical cluster၊ probability output | Data အလွန်ကြီး/dimension များလျှင် နှေး၊ EM local optimum |

Dimensionality reduction ဘက်တွင်မူ PCA သည် variance အများဆုံး ဦးတည်ရာကို ရှာသည့် linear နည်းလမ်း ဖြစ်ပြီး eigen decomposition အစား power iteration ဖြင့် top eigenvector ကို တစ်ခုချင်း ထုတ်ယူနိုင်သည်။

## AI နှင့် ဆက်စပ်မှု (AI Connection)

ယနေ့ Machine Learning system များတွင် unsupervised learning သည် နေရာတိုင်း၌ ရှိသည်။ Embedding vector များကို clustering လုပ်ခြင်းဖြင့် RAG system ၏ document collection တွင် မည်သည့် topic အုပ်စုများ ရှိသည်ကို သိနိုင်ပြီး retrieval coverage ကို စစ်ဆေးနိုင်သည်။ LLM evaluation တွင် model output များကို embed လုပ်ပြီး cluster ခွဲကာ failure mode အုပ်စုများကို ဖော်ထုတ်သည်။ Feature store များတွင် PCA ကဲ့သို့ dimensionality reduction သည် high-dimensional feature များကို သိမ်းဆည်းစရိတ် လျှော့ချပေးသည်။ Model monitoring တွင်မူ production data ၏ cluster structure ပြောင်းလဲလာခြင်းသည် data drift ၏ လက္ခဏာ ဖြစ်သဖြင့် DBSCAN noise ratio တိုးလာမှုကို alert အဖြစ် သုံးနိုင်သည်။ Agent system များတွင်လည်း user request များကို cluster ခွဲ၍ မည်သည့် tool ကို မည်သည့် request အုပ်စုအတွက် ခေါ်သင့်သည်ကို routing logic အဖြစ် တည်ဆောက်နိုင်သည်။

## လက်တွေ့ဥပမာ

အောက်ပါ snippet သည် blob သုံးခုကို generate လုပ်ပြီး K-Means၊ inertia၊ silhouette ကို တွက်ပြသည်။ Lab ၏ exercise_1 နှင့် data generation တူညီသည်။

```python
import math
import random


def euclidean_distance(a, b):
    return math.sqrt(sum((ai - bi) ** 2 for ai, bi in zip(a, b)))


def kmeans(data, k, rng, max_iterations=100):
    centroids = [list(p) for p in rng.sample(data, k)]
    for _ in range(max_iterations):
        clusters = [[] for _ in range(k)]
        assignments = []
        for point in data:
            distances = [euclidean_distance(point, c) for c in centroids]
            nearest = distances.index(min(distances))
            clusters[nearest].append(point)
            assignments.append(nearest)
        new_centroids = []
        for ci, cluster in enumerate(clusters):
            if not cluster:
                new_centroids.append(list(centroids[ci]))
                continue
            new_centroids.append([
                sum(p[j] for p in cluster) / len(cluster)
                for j in range(len(data[0]))
            ])
        if all(euclidean_distance(o, n) < 1e-6
               for o, n in zip(centroids, new_centroids)):
            break
        centroids = new_centroids
    return assignments, centroids


def silhouette_score(data, assignments):
    clusters = {}
    for i, c in enumerate(assignments):
        clusters.setdefault(c, []).append(i)
    if len(clusters) < 2:
        return 0.0
    scores = []
    for i in range(len(data)):
        own = assignments[i]
        members = [j for j in clusters[own] if j != i]
        if not members:
            scores.append(0.0)
            continue
        a = sum(euclidean_distance(data[i], data[j]) for j in members) / len(members)
        b = min(
            sum(euclidean_distance(data[i], data[j]) for j in ms) / len(ms)
            for c, ms in clusters.items() if c != own
        )
        scores.append((b - a) / max(a, b) if max(a, b) > 0 else 0.0)
    return sum(scores) / len(scores)


rng = random.Random(42)
data = []
for cx, cy in [[2, 2], [8, 3], [5, 8]]:
    for _ in range(40):
        data.append([cx + rng.gauss(0, 0.6), cy + rng.gauss(0, 0.6)])

assignments, centroids = kmeans(data, k=3, rng=random.Random(42))
inertia = sum(euclidean_distance(p, centroids[c]) ** 2
              for p, c in zip(data, assignments))
print("Centroids:", [[round(c, 2) for c in cent] for cent in centroids])
print(f"Inertia: {inertia:.2f}")
print(f"Silhouette score: {silhouette_score(data, assignments):.4f}")
print("Cluster sizes:", [assignments.count(c) for c in range(3)])
```

တကယ် run ရလဒ် —

```text
Centroids: [[5.01, 8.16], [8.15, 3.03], [2.05, 1.99]]
Inertia: 79.82
Silhouette score: 0.8273
Cluster sizes: [40, 40, 40]
```

Centroid သုံးခုသည် မူရင်း center (2,2), (8,3), (5,8) အနီးတွင် ရှိပြီး cluster တိုင်းတွင် point 40 စီ ပါဝင်သည်။ Silhouette 0.8273 သည် cluster များ ကောင်းစွာ ခွဲခြားထားကြောင်း ပြသည်။

## သတိထားရမည့်အချက်များ

- **Initialization sensitivity** — K-Means သည် local minimum သို့သာ ရောက်နိုင်သဖြင့် seed ကွဲလျှင် ရလဒ်ကွဲသည်။ လက်တွေ့တွင် K-Means++ သို့မဟုတ် run အကြိမ်ကြိမ်၏ အကောင်းဆုံး inertia ကို ယူရမည်။
- **Scaling မလုပ်ခြင်း** — Feature တစ်ခု၏ scale ကြီးလျှင် distance ကို ၎င်းက လွှမ်းမိုးသွားသည်။ K-Means မ run မီ standardization လုပ်ရမည် ([Module 10](../10_feature_engineering/explanation.md))။
- **Inertia ကို quality အဖြစ် မှားယူခြင်း** — K တိုးလျှင် inertia အမြဲကျသည်။ Inertia နိမ့်ရုံဖြင့် cluster ကောင်းသည်ဟု မဆိုနိုင်ပါ — elbow သို့မဟုတ် silhouette နှင့် တွဲကြည့်ရမည်။
- **DBSCAN parameter ရွေးမှားခြင်း** — eps ငယ်လွန်းလျှင် အားလုံး noise ဖြစ်ပြီး ကြီးလွန်းလျှင် cluster အားလုံး ပေါင်းသွားသည်။ Data ၏ k-distance plot ဖြင့် eps ကို ရွေးသင့်သည်။
- **Label မရှိ၍ evaluation ခက်ခြင်း** — Ground truth မရှိသောကြောင့် silhouette ကဲ့သို့ internal metric သာ ရသည်။ Business အရ အဓိပ္ပာယ်ရှိမှုကို လူက စစ်ဆေးရမည်။
- **High dimension တွင် distance အဓိပ္ပာယ်ပျောက်ခြင်း** — Dimension မြင့်လျှင် point အားလုံး၏ အကွာအဝေး ဆင်တူလာသဖြင့် DBSCAN/K-Means ထိရောက်မှု ကျသည်။ PCA ကဲ့သို့ reduction ကို အရင်လုပ်သင့်သည်။

## မိမိကိုယ်ကို စစ်ဆေးခြင်း

1. Lloyd's algorithm ၏ အဆင့်နှစ်ခုကို အစဉ်လိုက် ဖော်ပြပါ။ — အဖြေ: (က) point တိုင်းကို အနီးဆုံး centroid သို့ assign လုပ်ခြင်း၊ (ခ) centroid တိုင်းကို မိမိ cluster ၏ mean အဖြစ် ပြန်တွက်ခြင်း။ Assignment မပြောင်းတော့သည်အထိ ထပ်လုပ်သည်။
2. Silhouette score တွင် a နှင့် b သည် အသီးသီး မည်သည့်အရာကို တိုင်းတာသနည်း ဟူသည်ကို ရှင်းပြပါ။ — အဖြေ: a သည် မိမိ cluster အတွင်း ပျမ်းမျှအကွာအဝေး (ကျစ်လျစ်မှု)၊ b သည် အနီးဆုံးအခြား cluster နှင့် ပျမ်းမျှအကွာအဝေး (ခွဲခြားမှု)။ s = (b − a)/max(a, b) ဖြစ်သည်။
3. DBSCAN ၏ noise point ဆိုသည်ကို ဖွင့်ဆိုပါ။ — အဖြေ: eps အတွင်း neighbor အရေအတွက် min_samples မပြည့်၍ core မဟုတ်၊ မည်သည့် core point ၏ eps အတွင်းမှ မရှိ၍ border လည်း မဟုတ်သော point ဖြစ်သည်။ Label -1 ရသည်။
4. PCA ၏ power iteration သည် မည်သည့်အရာကို ရှာဖွေသနည်း ဟူသည်ကို ဖြေပါ။ — အဖြေ: Covariance matrix ၏ eigenvalue အကြီးဆုံးနှင့် သက်ဆိုင်သော eigenvector (variance အများဆုံး ဦးတည်ရာ)။ v ← Cv/‖Cv‖ ကို ထပ်ခါလုပ်ခြင်းဖြင့် ချဉ်းကပ်သည်။

## Technical review notes

- K-Means (Lloyd)၊ silhouette `(b - a) / max(a, b)`၊ DBSCAN core/border/noise အဓိပ္ပာယ်၊ EM E-step/M-step တို့ကို SOURCE.md ၏ Build It code နှင့် တိုက်ဆိုင်စစ်ဆေးထားသည်။ Inertia ၏ သင်္ကေတဖော်မြူလာ `J = Σ‖x_i − μ_{c(i)}‖²` ကို SOURCE ၏ စကားလုံးဖော်ပြချက် (sum of squared distances to assigned centroid) နှင့် ကိုက်ညီအောင် စံသင်္ကေတဖြင့် ရေးထားသည်။
- SOURCE.md ၏ code သည် module-level `random.seed()` ကို သုံးသော်လည်း ဤ course ၏ lab စည်းမျဉ်းအရ `random.Random(42)` instance ကိုသာ သုံးထားသည် — algorithm semantics မပြောင်းပါ။
- သမိုင်းအချက်များ — Lloyd (1957/1982), MacQueen (1967), Pearson (1901), Hotelling (1933), Dempster–Laird–Rubin (1977) တို့သည် well-established အချက်များ ဖြစ်သော်လည်း SOURCE.md တွင် Ester et al. (1996) တစ်ခုသာ ပါသဖြင့် ကျန်အချက်များကို အသိအမှတ်ပြုထားသည့် သမိုင်းမှတ်တမ်းအရ ထည့်ထားသည်။
- Lab plan သည် brief အတိုင်း K-Means/inertia/PCA power iteration/variance explained ဖြစ်ပြီး SOURCE ၏ DBSCAN/GMM code ကို explanation တွင် သဘောတရားအပြည့် ဖုံးအုပ်ထားသည်။ Silhouette snippet ၏ output (0.8273) သည် တကယ် run ရလဒ် ဖြစ်သည်။
- Elbow detection ကို drop-of-drops (ဒုတိယကွာခြားချက်) အများဆုံးနေရာဖြင့် သတ်မှတ်ထားသည် — heuristic ဖြစ်ပြီး data ပေါ်မူတည်၍ ပြောင်းနိုင်သည်။
