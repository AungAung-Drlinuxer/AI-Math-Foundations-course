# Module 11 — Solutions

အောက်ပါ output များသည် `python3 modules/11_feature_selection/lab.py` ကို course root မှ run ရသည့် တကယ် run ရလဒ်များ ဖြစ်သည်။ Snippet တိုင်းသည် `lab.py` ၏ logic ကို ကိုယ်တိုင်ပါဝင်အောင် ပြထားခြင်း ဖြစ်သည်။

## Exercise 1 — variance_filter

Column တစ်ခုချင်းစီ၏ population variance ကို တွက်ပြီး threshold 0.01 အောက် column ကို ဖယ်သည်။ `constant_col` သည် sample ၁% ခန့်တွင်သာ 0.05 ဖြစ်သဖြင့် variance ≈ 0.000021 သာ ရှိသည်။ Variance threshold သည် target ကို မကြည့်ဘဲ near-constant column ကို ကုန်ကျစရိတ် သုညနီးပါးဖြင့် ဖယ်နိုင်သည်။

```python
def mean(xs):
    return sum(xs) / len(xs)

def variance(xs):
    m = mean(xs)
    return sum((v - m) ** 2 for v in xs) / len(xs)

def column(X, j):
    return [row[j] for row in X]

def variance_filter(X, threshold=0.01):
    kept, dropped, variances = [], [], []
    for j in range(len(X[0])):
        v = variance(column(X, j))
        variances.append(v)
        (kept if v > threshold else dropped).append(j)
    return kept, dropped, variances
```

တကယ် run ရလဒ် —

```text
  variance(signal_a) = 0.961701
  variance(signal_b) = 0.979709
  variance(duplicate_a) = 0.970233
  variance(constant_col) = 0.000021
  variance(noise_a) = 0.231113
  variance(noise_b) = 0.282879
  kept columns: ['signal_a', 'signal_b', 'duplicate_a', 'noise_a', 'noise_b']
  dropped columns: ['constant_col']
[OK] exercise_1 — variance_filter: near-constant column dropped, others kept
```

Noise column နှစ်ခု၏ variance သည် 0.23 နှင့် 0.28 ရှိသဖြင့် ဤ filter က မဖယ်နိုင်။ ဤအချက်က variance threshold သည် လိုအပ်ချက် ဖြစ်သော်လည်း လုံလောက်ချက် မဟုတ်ကြောင်း ပြသည်။

## Exercise 2 — correlation_filter

Pearson correlation matrix ကို တည်ဆောက်ပြီး |r| ≥ 0.9 pair တိုင်းမှ နောက်ကျသော column ကို ဖယ်သည်။ `duplicate_a = signal_a + N(0, 0.05)` ဖြစ်သဖြင့် r ≈ 0.9987 ရရှိပြီး duplicate သာ ဖယ်ခံရသည်။ Threshold ကို 0.999999 တိုးလိုက်လျှင် မည်သည့် column မျှ မဖယ်တော့ — threshold သည် redundancy ကို မည်မျှ တင်းကျပ်စွာ အဓိပ္ပာယ်ဖွင့်သည်ကို သတ်မှတ်ပေးသည်။

```python
import math

def pearson(x, y):
    mx, my = mean(x), mean(y)
    cov = sum((a - mx) * (b - my) for a, b in zip(x, y))
    sx = math.sqrt(sum((a - mx) ** 2 for a in x))
    sy = math.sqrt(sum((b - my) ** 2 for b in y))
    if sx == 0.0 or sy == 0.0:
        return 0.0
    return cov / (sx * sy)

def correlation_filter(X, threshold=0.9):
    d = len(X[0])
    corr = [[pearson(column(X, i), column(X, j)) for j in range(d)] for i in range(d)]
    dropped = set()
    for i in range(d):
        if i in dropped:
            continue
        for j in range(i + 1, d):
            if j not in dropped and abs(corr[i][j]) >= threshold:
                dropped.add(j)
    kept = [j for j in range(d) if j not in dropped]
    return kept, sorted(dropped), corr
```

တကယ် run ရလဒ် —

```text
  pearson(signal_a, duplicate_a) = 0.9987
  pearson(signal_a, noise_a)     = -0.1710
  kept columns: ['signal_a', 'signal_b', 'constant_col', 'noise_a', 'noise_b']
[OK] exercise_2 — correlation_filter: redundant pair removed at |r| >= 0.9
```

ဖယ်ပြီးသား column ကို ထပ်မနှိုင်းခြင်းဖြင့် chain effect (A က B ကို ဖယ်၊ B က C ကို ထပ်ဖယ်) ကို ရှောင်သည်။ Signal column နှစ်ခုလုံး ကျန်ကြောင်းနှင့် ကျန် pair အားလုံး |r| < 0.9 ဖြစ်ကြောင်း assert ဖြင့် စစ်ထားသည်။

## Exercise 3 — forward_selection

Feature သုညမှ စ၍ အဆင့်တိုင်းတွင် 3-fold CV accuracy ကို အများဆုံး တိုးစေသော feature ကို ထည့်သည်။ Score တိုးမှု 0.01 အောက် ရောက်လျှင် ရပ်သည်။ Greedy ဖြစ်သဖြင့် `signal_a` အစား ၎င်း၏ near-copy `duplicate_a` ကို ရွေးသည် — redundant pair ထဲမှ မည်သည့်တစ်ခုမဆို အချက်အလက် တူညီစွာ သယ်ဆောင်သဖြင့် ဤရွေးချယ်မှုသည် မှန်ကန်သည်။ အရေးကြီးသည်မှာ noise/constant column မပါလာခြင်း ဖြစ်သည်။

```python
def forward_selection(X, y, min_gain=0.01, k=3):
    selected = []
    current = cv_accuracy(X, y, selected, k=k)   # majority-class baseline
    trace = [(list(selected), current)]
    while len(selected) < len(X[0]):
        best_j, best_score = None, current
        for j in range(len(X[0])):
            if j in selected:
                continue
            score = cv_accuracy(X, y, selected + [j], k=k)
            if score > best_score + 1e-12:
                best_j, best_score = j, score
        if best_j is None or best_score - current < min_gain:
            break
        selected.append(best_j)
        current = best_score
        trace.append((list(selected), current))
    return selected, current, trace
```

တကယ် run ရလဒ် —

```text
  selected=[]  cv_accuracy=0.5000
  selected=['duplicate_a']  cv_accuracy=0.7583
  selected=['duplicate_a', 'signal_b']  cv_accuracy=0.9417
  full-feature cv_accuracy = 0.8917
[OK] exercise_3 — forward_selection: greedy CV search keeps only signal features
```

Feature ၂ ခုတည်း၏ CV score 0.9417 သည် feature ၆ ခုလုံး၏ 0.8917 ထက် ပိုကောင်းသည်။ Noise feature များသည် centroid ကို လမ်းကြောင်းလွဲစေသဖြင့် feature လျော့ခြင်းက generalization ကို တိုးစေသည် — ဤသည်မှာ feature selection ၏ အဓိက အကျိုး ဖြစ်သည်။

## Exercise 4 — permutation_importance

Train/validation 80/20 split ပြီး nearest centroid fit လုပ်သည်။ Validation column တစ်ခုချင်းစီကို ၁၀ ကြိမ် shuffle ပြီး baseline accuracy မှ drop ၏ ပျမ်းမျှကို importance အဖြစ် သတ်မှတ်သည်။ Duplicate ကို အရင် ဖယ်ထားခြင်းသည် မရှိမဖြစ် ဖြစ်သည် — copy နှစ်ခု ရှိနေလျှင် တစ်ခု shuffle လုပ်သော်လည်း ကျန်တစ်ခုက အစားထိုးပေးသဖြင့် importance နှစ်ခုလုံး သုညနီးပါး ပေါ်မည်။

```python
def permutation_importance(X, y, n_repeats=10, seed=42):
    rng = random.Random(seed)
    idx = list(range(len(X)))
    rng.shuffle(idx)
    cut = int(len(idx) * 0.8)
    tr, va = idx[:cut], idx[cut:]
    Xtr, ytr = [X[i] for i in tr], [y[i] for i in tr]
    Xva, yva = [X[i] for i in va], [y[i] for i in va]
    model = NearestCentroid().fit(Xtr, ytr)

    def acc(rows):
        return sum(1 for row, t in zip(rows, yva) if model.predict(row) == t) / len(rows)

    baseline = acc(Xva)
    importances = []
    for j in range(len(X[0])):
        drops = []
        for rep in range(n_repeats):
            shuffled = [row[:] for row in Xva]
            colvals = column(Xva, j)
            rng.shuffle(colvals)
            for i in range(len(shuffled)):
                shuffled[i][j] = colvals[i]
            drops.append(baseline - acc(shuffled))
        importances.append(mean(drops))
    return baseline, importances
```

Exercise အစတွင် `correlation_filter(X_full, threshold=0.9)` ဖြင့် duplicate ကို ဖယ်ပြီးမှ အထက်ပါ function ကို ခေါ်သည်။ တကယ် run ရလဒ် —

```text
  baseline validation accuracy = 0.8750
  importance(signal_a) = 0.2458
  importance(signal_b) = 0.2083
  importance(constant_col) = 0.0000
  importance(noise_a) = -0.0125
  importance(noise_b) = 0.0125
[OK] exercise_4 — permutation_importance: signal features outrank noise features
```

`noise_a` ၏ importance သည် အနုတ် (−0.0125) ဖြစ်သည် — shuffle လုပ်ခြင်းက accuracy ကို အနည်းငယ် တိုးစေခြင်း ဖြစ်ပြီး ၎င်းသည် random variation သက်သက် ဖြစ်သည်။ Noise feature ၏ importance သည် သုညဝန်းကျင်တွင် အပေါင်း/အနုတ် နှစ်ဖက်လုံး ဖြစ်နိုင်ကြောင်း ဤရလဒ်က ပြသည်။ `[PASS] All 4/4 exercises passed successfully.` သည် lab ၏ နောက်ဆုံးလိုင်း ဖြစ်သည်။