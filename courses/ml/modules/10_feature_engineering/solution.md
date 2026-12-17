# Module 10 — Solutions

အောက်ပါ အဖြေ code များသည် `lab.py` ၏ logic ကို ထင်ဟပ်သည်။ Run ရလဒ်များသည် course root မှ `python3 modules/10_feature_engineering/lab.py` ကို တကယ် run ခဲ့သော output ဖြစ်သည်။

## Exercise 1 — onehot_and_scaling

```python
def one_hot_encode(values):
    categories = sorted(set(values))
    cat_to_idx = {cat: i for i, cat in enumerate(categories)}
    encoded = []
    for v in values:
        row = [0] * len(categories)
        row[cat_to_idx[v]] = 1
        encoded.append(row)
    return encoded, categories


def min_max_scale(values):
    min_val, max_val = min(values), max(values)
    if max_val == min_val:
        return [0.0] * len(values)
    return [(v - min_val) / (max_val - min_val) for v in values]


def standardize(values):
    n = len(values)
    mean = sum(values) / n
    variance = sum((v - mean) ** 2 for v in values) / n
    std = math.sqrt(variance) if variance > 0 else 1.0
    return [(v - mean) / std for v in values]
```

**အဘယ်ကြောင့် အလုပ်လုပ်သနည်း** — Sorted categories ကြောင့် column အစဉ် deterministic ဖြစ်ပြီး red သည် index 2 တွင် ရှိသည်။ Min-max တွင် 10..50 ကို 40 ဖြင့် စားသဖြင့် အဆင့် 0.25 စီ တိုးသည်။ Standardization တွင် mean 30၊ population variance 200 ဖြစ်သဖြင့် z₀ = −20/√200 = −1.4142 ဖြစ်သည်။ Mean နုတ်ထားသဖြင့် z ၏ mean = 0၊ std ဖြင့် စားထားသဖြင့် variance = 1 ဖြစ်သည်။

```text
  one-hot categories: ['blue', 'green', 'red'], red -> [0, 0, 1]
  min-max: [0.0, 0.25, 0.5, 0.75, 1.0]
  z-scores: [-1.4142, -0.7071, 0.0, 0.7071, 1.4142] (mean=0.0, std=1.0)
[OK] exercise_1 — onehot_and_scaling: one-hot bits and hand-computed scaling values verified
```

## Exercise 2 — target_encoding_leakage

```python
cats = ["common"] * 8 + ["rare"]
targets = [0.0] * 8 + [100.0]
global_mean = sum(targets) / len(targets)

# Naive: own target is inside the category mean
stats = {}
for c, t in zip(cats, targets):
    s, n = stats.get(c, (0.0, 0))
    stats[c] = (s + t, n + 1)
naive_map = {c: s / n for c, (s, n) in stats.items()}
naive = [naive_map[c] for c in cats]

# Leave-fold: statistics only from rows OUTSIDE the row's own fold
fold_of = [i % 3 for i in range(len(cats))]
fold_stats = {}
for i, (c, t) in enumerate(zip(cats, targets)):
    s, cnt = fold_stats.get(fold_of[i], {}).get(c, (0.0, 0))
    fold_stats.setdefault(fold_of[i], {})[c] = (s + t, cnt + 1)
leave_fold = []
for i, c in enumerate(cats):
    fs, fc = fold_stats.get(fold_of[i], {}).get(c, (0.0, 0))
    ts, tc = stats.get(c, (0.0, 0))
    out_s, out_c = ts - fs, tc - fc
    leave_fold.append(out_s / out_c if out_c > 0 else global_mean)
```

**အဘယ်ကြောင့် အလုပ်လုပ်သနည်း** — Rare category တွင် row တစ်ခုတည်း ရှိသဖြင့် naive mean သည် ထို row ၏ target 100.0 အတိအကျ ဖြစ်သည် — model သည် feature ထဲမှ အဖြေကို တိုက်ရိုက် ဖတ်နိုင်သွားသည်။ Leave-fold တွင် rare row ၏ fold အပြင်ဘက်၌ rare data မရှိသဖြင့် global mean 11.1111 သို့ fallback လုပ်သည်။ ဤကွာခြားချက် 88.89 သည် leakage ၏ ပမာဏကို ပြသည်။ Common row များတွင်မူ out-of-fold mean သည် 0 အနီး၌သာ ရှိနေသည်။

```text
  global mean: 11.1111
  naive encoding of rare row: 100.0000 (own target leaked)
  leave-fold encoding of rare row: 11.1111 (safe fallback)
[OK] exercise_2 — target_encoding_leakage: naive leaks own target, leave-fold does not
```

## Exercise 3 — binning_and_interactions

```python
def quantile_bins(values, n_bins=4):
    n = len(values)
    ranked = sorted(range(n), key=lambda i: values[i])
    bins = [0] * n
    for rank, idx in enumerate(ranked):
        bins[idx] = min(rank * n_bins // n, n_bins - 1)
    return bins


rng = random.Random(42)
ages = [round(rng.uniform(18, 80), 1) for _ in range(40)]
bins = quantile_bins(ages, n_bins=4)
cities = ["yangon", "mandalay"] * 20
crossed = [f"agebin{b}_{c}" for b, c in zip(bins, cities)]
enc, cats = one_hot_encode(crossed)
```

**အဘယ်ကြောင့် အလုပ်လုပ်သနည်း** — Rank-based ခွဲခြင်းသည် bin တိုင်းတွင် point 10 စီ အာမခံသဖြင့် skewed data တွင်လည်း bin balance ရသည်။ Sort order ကို လိုက်နာသဖြင့် bin အစဉ်သည် value အစဉ်ကို မချိုးဖောက်ပါ။ Feature cross သည် age bin နှင့် city ၏ combination effect (ဥပမာ မြို့လယ်ရှိ လူငယ်အုပ်စု၏ သီးခြားအပြုအမူ) ကို model အား မြင်စေသည်။ Category 4 × 2 = 8 ဖြစ်သဖြင့် one-hot dimension 8 ရသည်။

```text
  age range: [18.4, 78.3], quantile bin counts: [10, 10, 10, 10]
  crossed categories (8): ['agebin0_mandalay', 'agebin0_yangon', 'agebin1_mandalay', 'agebin1_yangon', 'agebin2_mandalay', 'agebin2_yangon', 'agebin3_mandalay', 'agebin3_yangon']
[OK] exercise_3 — binning_and_interactions: balanced quantile bins and 8-way feature cross
```

## Exercise 4 — missing_value_strategies

```python
def impute_mean(values):
    present = [v for v in values if v is not None]
    mean = sum(present) / len(present)
    return [v if v is not None else mean for v in values], mean


def impute_median(values):
    present = sorted(v for v in values if v is not None)
    n = len(present)
    if n % 2 == 0:
        median = (present[n // 2 - 1] + present[n // 2]) / 2
    else:
        median = present[n // 2]
    return [v if v is not None else median for v in values], median
```

**အဘယ်ကြောင့် အလုပ်လုပ်သနည်း** — Mean ဖြင့် ဖြည့်လျှင် ဖြည့်တန်ဖိုးသည် ရှိပြီးသား mean နှင့် တူသဖြင့် downstream mean မပြောင်းပါ (30.4)။ Median 14 သည် outlier 100 ကြောင့် mean ထက် ငယ်သဖြင့် ဖြည့်ပြီးနောက် mean သည် (152 + 42)/8 = 24.25 သို့ ကျသည်။ Constant 0 ဖြည့်လျှင် (152 + 0)/8 = 19.0 ဖြစ်သည်။ ဤသည်မှာ imputation strategy ရွေးချယ်မှုသည် downstream statistics ကို တိုက်ရိုက် ပြောင်းလဲစေကြောင်း သက်သေ ဖြစ်သည်။ Indicator column က missing ဖြစ်ခဲ့သည့် အချက်ကို သီးခြား ထိန်းသိမ်းပေးသည်။

```text
  observed mean=30.40, median=14.00
  downstream mean after mean fill:   30.4000
  downstream mean after median fill: 24.2500
  downstream mean after constant 0:  19.0000
[OK] exercise_4 — missing_value_strategies: mean fill preserves mean; median/constant shift it
[PASS] All 4/4 exercises passed successfully.
```
