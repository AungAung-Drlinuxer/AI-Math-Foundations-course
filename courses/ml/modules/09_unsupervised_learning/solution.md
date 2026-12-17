# Module 09 — Solutions

အောက်ပါ အဖြေ code များသည် `lab.py` ၏ logic ကို ထင်ဟပ်သည်။ Run ရလဒ်များသည် course root မှ `python3 modules/09_unsupervised_learning/lab.py` ကို တကယ် run ခဲ့သော output ဖြစ်သည်။

## Exercise 1 — kmeans_from_scratch

```python
def kmeans(data, k, rng, max_iterations=100):
    n_features = len(data[0])
    centroids = [list(p) for p in rng.sample(data, k)]
    history = []
    assignments = []
    for _ in range(max_iterations):
        clusters = [[] for _ in range(k)]
        assignments = []
        for point in data:
            distances = [euclidean_distance(point, c) for c in centroids]
            nearest = distances.index(min(distances))
            clusters[nearest].append(point)
            assignments.append(nearest)
        inertia = sum(
            euclidean_distance(p, centroids[c]) ** 2
            for p, c in zip(data, assignments)
        )
        history.append((list(assignments), inertia))
        new_centroids = []
        for ci, cluster in enumerate(clusters):
            if not cluster:
                new_centroids.append(list(centroids[ci]))
                continue
            new_centroids.append([
                sum(p[j] for p in cluster) / len(cluster)
                for j in range(n_features)
            ])
        if all(
            euclidean_distance(old, new) < 1e-6
            for old, new in zip(centroids, new_centroids)
        ):
            centroids = new_centroids
            break
        centroids = new_centroids
    return assignments, centroids, history
```

**အဘယ်ကြောင့် အလုပ်လုပ်သနည်း** — Assign အဆင့်သည် centroid ပုံသေထားလျှင် inertia ကို လျှော့ချပြီး recompute အဆင့်သည် mean ၏ ဂုဏ်သတ္တိအရ (squared distance ၏ minimizer သည် mean ဖြစ်သည်) inertia ကို ထပ်လျှော့ချသည်။ ထို့ကြောင့် inertia သည် iteration တိုင်းတွင် မတိုးဘဲ ကျဆင်းကာ assignment တည်ငြိမ်သွားသည်။ Blob သုံးခုသည် ကွဲပြားလှသဖြင့် cluster တစ်ခုချင်းသည် true blob တစ်ခုချင်းနှင့် အတိအကျ ကိုက်ညီသည်။

```text
  points=120, iterations=3
  centroids: [[5.01, 8.16], [8.15, 3.03], [2.05, 1.99]]
  inertia: 1531.38 -> 79.82
[OK] exercise_1 — kmeans_from_scratch: Lloyd converges, assignments stable, 3 blobs recovered
```

## Exercise 2 — inertia_and_k_choice

```python
inertias = []
for k in range(1, 7):
    assignments, centroids, _ = kmeans(data, k=k, rng=random.Random(42))
    inertia = compute_inertia(data, assignments, centroids)
    inertias.append(inertia)

drops = [a - b for a, b in zip(inertias, inertias[1:])]
curvature = [drops[i] - drops[i + 1] for i in range(len(drops) - 1)]
elbow_k = curvature.index(max(curvature)) + 2
assert elbow_k == 3
```

**အဘယ်ကြောင့် အလုပ်လုပ်သနည်း** — K တိုးလျှင် centroid ပိုများလာသဖြင့် squared distance ပေါင်းလဒ် အမြဲကျသည်။ သို့သော် true cluster အရေအတွက် (3) ကို ကျော်လွန်သောအခါ ကျဆင်းမှုသည် blob အတွင်း noise ခွဲခြင်းသာ ဖြစ်လာ၍ အလွန်သေးငယ်သွားသည်။ Drop ၏ ကျဆင်းမှု (ဒုတိယကွာခြားချက်) အများဆုံးနေရာသည် ထိုအကူးအပြောင်း — elbow — ဖြစ်သည်။

```text
  K=1: inertia=1695.51
  K=2: inertia=844.04
  K=3: inertia=79.82
  K=4: inertia=67.32
  K=5: inertia=55.21
  K=6: inertia=45.87
  drops: [851.48, 764.22, 12.5, 12.11, 9.34]
  elbow detected at K=3
[OK] exercise_2 — inertia_and_k_choice: inertia decreases with K, elbow at K=3
```

## Exercise 3 — pca_power_iteration

```python
def covariance_2d(data):
    n = len(data)
    mx = sum(p[0] for p in data) / n
    my = sum(p[1] for p in data) / n
    centered = [[p[0] - mx, p[1] - my] for p in data]
    sxx = sum(p[0] * p[0] for p in centered) / n
    syy = sum(p[1] * p[1] for p in centered) / n
    sxy = sum(p[0] * p[1] for p in centered) / n
    return centered, [[sxx, sxy], [sxy, syy]]


def power_iteration(cov, iterations=200):
    v = [1.0, 0.0]
    for _ in range(iterations):
        w = [
            cov[0][0] * v[0] + cov[0][1] * v[1],
            cov[1][0] * v[0] + cov[1][1] * v[1],
        ]
        norm = math.sqrt(w[0] * w[0] + w[1] * w[1])
        v = [w[0] / norm, w[1] / norm]
    eigenvalue = (
        v[0] * (cov[0][0] * v[0] + cov[0][1] * v[1])
        + v[1] * (cov[1][0] * v[0] + cov[1][1] * v[1])
    )
    return v, eigenvalue
```

**အဘယ်ကြောင့် အလုပ်လုပ်သနည်း** — Starting vector ကို eigenvector basis ဖြင့် ဖြန့်ရေးလျှင် C ကို ထပ်ခါမြှောက်တိုင်း eigenvalue အကြီးဆုံး component သည် အခြား component များထက် အဆမတန် ကြီးထွားလာသည် (λ₁/λ₂ အချိုးဖြင့်)။ Normalize လုပ်ခြင်းက overflow ကို တားဆီးပြီး ဦးတည်ရာသာ ကျန်စေသည်။ Data ၏ y ≈ 2x correlation ကြောင့် λ₁ ≫ λ₂ ဖြစ်ကာ iteration အနည်းငယ်ဖြင့် (1,2)/√5 သို့ ချဉ်းကပ်သည်။

```text
  covariance: [[8.42, 16.79], [16.79, 33.925]]
  top eigenvector: [0.4445, 0.8958], eigenvalue=42.2561
  alignment with (1,2)/sqrt(5): 1.0000
[OK] exercise_3 — pca_power_iteration: top eigenvector found, Cv = lambda*v verified
```

## Exercise 4 — variance_explained

```python
total_variance = sum(p[0] ** 2 + p[1] ** 2 for p in centered)
projections = [p[0] * v[0] + p[1] * v[1] for p in centered]
retained = sum(t * t for t in projections) / total_variance
assert retained >= 0.90

trace = cov[0][0] + cov[1][1]
eigen_ratio = eigenvalue / trace
assert abs(retained - eigen_ratio) < 1e-6
```

**အဘယ်ကြောင့် အလုပ်လုပ်သနည်း** — Centered data ၏ total variance သည် covariance ၏ trace (λ₁ + λ₂) နှင့် ညီသည်။ Eigenvector ပေါ်သို့ projection ၏ variance သည် သက်ဆိုင်ရာ eigenvalue λ₁ ဖြစ်သည်။ ထို့ကြောင့် retained ratio = λ₁/(λ₁+λ₂) ဖြစ်ပြီး correlated data တွင် 0.9979 — 99.79% — ရှိသည်။ Dimension တစ်ဝက် ဖျက်လိုက်သော်လည်း သတင်းအချက်အလက် အများစု ကျန်ကြောင်း သက်သေ ဖြစ်သည်။

```text
  total variance=8468.98, retained=99.79%
  eigenvalue ratio check: 0.997903
[OK] exercise_4 — variance_explained: 1D projection retains >= 90% variance on correlated data
[PASS] All 4/4 exercises passed successfully.
```
