# Module 16 — Solutions (Anomaly Detection)

အောက်ပါ code များသည် [`lab.py`](lab.py) ၏ အလုပ်လုပ်သော အဖြေများ ဖြစ်သည်။ Output များသည် `python3 modules/16_anomaly_detection/lab.py` ကို ကိုယ်တိုင် run ၍ ရရှိသော တကယ့်ရလဒ်များ ဖြစ်သည်။

## Exercise 1 — zscore_and_iqr_outliers

**အဘယ်ကြောင့် ဤနည်း အလုပ်လုပ်သနည်း** — Outlier 200.0 နှင့် -150.0 သည် normal range (9–11) ထက် အဆများစွာ ဝေးသဖြင့် z-score 3.0 ကို လွယ်ကူစွာ ကျော်သည်။ IQR fence သည် percentile ပေါ်အခြေခံသဖြင့် outlier ကြောင့် mean/std ပျက်ခြင်း (masking) ကို မခံရပါ။ Bounded uniform noise သုံးထားသဖြင့် normal point မည်သည့်ခုမျှ fence မကျော် — hand-check တိကျသည်။

```python
import random
import statistics

rng = random.Random(42)
normal = [10.0 + rng.uniform(-1.0, 1.0) for _ in range(30)]
data = normal + [200.0, -150.0]
injected = {30, 31}

mean = statistics.mean(data)
std = statistics.pstdev(data)
z_flags = {i for i, x in enumerate(data) if abs((x - mean) / std) > 3.0}

q1, _, q3 = statistics.quantiles(data, n=4, method="inclusive")
iqr = q3 - q1
lower, upper = q1 - 1.5 * iqr, q3 + 1.5 * iqr
iqr_flags = {i for i, x in enumerate(data) if x < lower or x > upper}

assert z_flags == injected
assert iqr_flags == injected
```

တကယ် run ရလဒ် —

```text
mean=10.794, std=43.907; Z-score flags=[30, 31]
Q1=9.282, Q3=10.364, IQR=1.083, bounds=[7.658, 11.988]
IQR flags=[30, 31]
[OK] exercise_1 — zscore_and_iqr_outliers: both methods catch the injected anomalies
```

## Exercise 2 — isolation_forest_tiny

**အဘယ်ကြောင့် ဤနည်း အလုပ်လုပ်သနည်း** — Anomaly များသည် (0,0) ဝန်းကျင် dense cluster ထက် အလွန်ဝေးသဖြင့် random split တစ်ခု နှစ်ခုဖြင့် သီးခြား ဖြစ်သွားသည် — path length တိုသည်။ Normal point များသည် cluster အတွင်း ခွဲထုတ်ရန် split များစွာ လိုသည်။ Leaf တွင် unbuilt subtree ၏ မျှော်မှန်း path `c_factor(size)` ကို ပေါင်းထည့်ခြင်းသည် မူရင်း စာတမ်း၏ ခန့်မှန်းနည်း ဖြစ်သည်။ Score `2^(-avg/c(n))` တွင် path တိုလျှင် score 1 နီးလာသည်။

```python
import math
import random

rng = random.Random(42)
normals = [(rng.gauss(0.0, 1.0), rng.gauss(0.0, 1.0)) for _ in range(20)]
anomalies = [(10.0, 10.0), (-12.0, 8.0)]
data = normals + anomalies

def c_factor(n):
    if n <= 1:
        return 0.0
    if n == 2:
        return 1.0
    return 2.0 * (math.log(n - 1) + 0.5772156649) - 2.0 * (n - 1.0) / n

def build(points, depth, max_depth, trng):
    if depth >= max_depth or len(points) <= 1:
        return ("leaf", len(points))
    feat = trng.randrange(2)
    vals = [p[feat] for p in points]
    lo, hi = min(vals), max(vals)
    if lo == hi:
        return ("leaf", len(points))
    thr = trng.uniform(lo, hi)
    left = [p for p in points if p[feat] < thr]
    right = [p for p in points if p[feat] >= thr]
    return ("node", feat, thr,
            build(left, depth + 1, max_depth, trng),
            build(right, depth + 1, max_depth, trng))

def path_length(tree, x, depth=0):
    if tree[0] == "leaf":
        return depth + c_factor(tree[1])
    _, feat, thr, left, right = tree
    return path_length(left if x[feat] < thr else right, x, depth + 1)

n_trees = 50
sample_size = len(data)
max_depth = math.ceil(math.log2(sample_size))
trng = random.Random(42)
trees = [build(data, 0, max_depth, trng) for _ in range(n_trees)]
c = c_factor(sample_size)
scores = []
for x in data:
    avg = sum(path_length(t, x) for t in trees) / n_trees
    scores.append(2.0 ** (-avg / c))

assert min(scores[20:]) > max(scores[:20])
assert all(s > 0.6 for s in scores[20:])
```

တကယ် run ရလဒ် —

```text
trees=50, max_depth=5, c(n)=5.3344
normal scores: min=0.3705, max=0.5664
anomaly scores: [0.8039, 0.7772]
[OK] exercise_2 — isolation_forest_tiny: anomalies rank above all normal points
```

## Exercise 3 — lof_from_scratch

**အဘယ်ကြောင့် ဤနည်း အလုပ်လုပ်သနည်း** — Dense cluster ၏ point များသည် အချင်းချင်း 0.2–0.4 ခန့်သာ ဝေး၍ lrd မြင့်သည်။ Outlier (2.0, 0.0) သည် cluster မှ 1.8 ခန့် ဝေးသဖြင့် lrd နိမ့်သည်။ LOF သည် neighbor ၏ lrd ပျမ်းမျှကို မိမိ lrd ဖြင့် စားခြင်း ဖြစ်၍ outlier တွင် ≈ 6.85 ရသည် — "အိမ်နီးချင်းများထက် density ၇ ဆခန့် နည်းသည်" ဟု အဓိပ္ပာယ်ရသည်။ Reachability distance ၏ max() သည် neighbor ၏ k-distance အောက် မဆင်းစေဘဲ estimate ကို တည်ငြိမ်စေသည်။

```python
import math

points = [(0.0, 0.0), (0.2, 0.0), (0.0, 0.2), (0.2, 0.2),
          (-0.2, 0.0), (0.0, -0.2), (2.0, 0.0)]
outlier_idx = 6
k = 3

def dist(a, b):
    return math.sqrt((a[0] - b[0]) ** 2 + (a[1] - b[1]) ** 2)

n = len(points)
d = [[dist(points[i], points[j]) for j in range(n)] for i in range(n)]
knn, kdist = [], []
for i in range(n):
    order = sorted((j for j in range(n) if j != i), key=lambda j: d[i][j])
    knn.append(order[:k])
    kdist.append(d[i][order[k - 1]])

def reach_dist(a, b):
    return max(kdist[b], d[a][b])

lrd = []
for i in range(n):
    avg = sum(reach_dist(i, j) for j in knn[i]) / k
    lrd.append(1.0 / avg)

lof = [sum(lrd[j] for j in knn[i]) / k / lrd[i] for i in range(n)]
core = [lof[i] for i in range(n) if i != outlier_idx]
assert lof[outlier_idx] > 2.0
assert lof[outlier_idx] > max(core)
assert all(0.5 < v < 1.5 for v in core)
```

တကယ် run ရလဒ် —

```text
k=3; LOF scores: [1.1082, 0.9349, 0.9349, 1.0721, 0.9675, 0.9675, 6.8512]
outlier index 6: LOF=6.8512; core max=1.1082
[OK] exercise_3 — lof_from_scratch: local outlier detected via density ratio
```

## Exercise 4 — rolling_window_detection

**အဘယ်ကြောင့် ဤနည်း အလုပ်လုပ်သနည်း** — Window သည် လက်ရှိ point ကို မပါဝင်စေဘဲ အတိတ် ၁၀ ခုမှ mean/std တွက်သည် — spike ကိုယ်တိုင် statistics ကို ဖောင်းပွစေခြင်း (self-masking) မဖြစ်ပါ။ Series ၏ ပုံမှန်တန်ဖိုး 100 ± 1 ဖြစ်၍ window std ≈ 0.6 ခန့်သာ ရှိသည်။ Spike 160.0 သည် mean မှ 60 ခန့် ဝေးသဖြင့် 4σ (≈ 2.4) ကို အလွယ်တကူ ကျော်သည်။ Std floor 0.5 သည် window တစ်ခုလုံး တန်ဖိုးတူသည့် အခြေအနေတွင် sigma ≈ 0 ဖြစ်ပြီး အရာရာ flag ဖြစ်ခြင်းကို ကာကွယ်သည်။

```python
import random
import statistics

rng = random.Random(42)
series = [100.0 + rng.uniform(-1.0, 1.0) for _ in range(60)]
spike_idx = 40
series[spike_idx] = 160.0
window = 10

flags = []
for t in range(window, len(series)):
    past = series[t - window:t]  # current point excluded: no self-masking
    mu = statistics.mean(past)
    sigma = max(statistics.pstdev(past), 0.5)
    if abs(series[t] - mu) > 4.0 * sigma:
        flags.append(t)

assert spike_idx in flags
assert flags == [spike_idx]
```

တကယ် run ရလဒ် —

```text
series length=60, window=10, spike at t=40 (value 160.0)
flagged indices: [40]
[OK] exercise_4 — rolling_window_detection: spike detected with zero false alarms
[PASS] All 4/4 exercises passed successfully.
```
