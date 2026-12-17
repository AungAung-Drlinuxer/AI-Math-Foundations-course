# Module 21 — Solutions

အောက်ပါ output များသည် `python3 modules/21_monitoring_and_drift/lab.py` ၏ တကယ် run ရလဒ်များ ဖြစ်သည်။
Exercise 1–3 snippet များသည် သီးသန့် run ၍ ရသည်။ Exercise 4 snippet သည် `lab.py` မှ helper များကို
import လုပ်သဖြင့် module folder (`modules/21_monitoring_and_drift/`) အတွင်းမှ run ရမည်။

## Exercise 1 — psi_drift_score

Reference decile bin ခွဲပြီး share နှစ်ခု၏ `(a - e) * ln(a / e)` ကို ပေါင်းခြင်း ဖြစ်သည်။ Clipping က
bin အလွတ်၏ infinite log ကို တားသည်။ PSI သည် symmetric ဖြစ်သဖြင့် reference/current လဲလှယ်လျှင်
တန်ဖိုး မပြောင်းပါ။

```python
import bisect
import math
import random

def quantile_edges(reference, bins=10):
    ordered = sorted(reference)
    n = len(ordered)
    edges = [ordered[min(n - 1, (n * i) // bins)] for i in range(1, bins)]
    return sorted(set(edges))

def bin_shares(values, edges):
    counts = [0] * (len(edges) + 1)
    for v in values:
        counts[bisect.bisect_right(edges, v)] += 1
    total = sum(counts)
    return [c / total for c in counts]

def psi_from_fractions(expected, actual, eps=1e-4):
    total = 0.0
    for e, a in zip(expected, actual):
        e, a = max(e, eps), max(a, eps)
        total += (a - e) * math.log(a / e)
    return total

def psi(reference, current, bins=10):
    edges = quantile_edges(reference, bins)
    return psi_from_fractions(bin_shares(reference, edges), bin_shares(current, edges))

def psi_band(value):
    if value > 0.25:
        return "significant"
    if value >= 0.1:
        return "moderate"
    return "stable"

rng = random.Random(42)
reference = [rng.gauss(100.0, 20.0) for _ in range(1000)]
same = [rng.gauss(100.0, 20.0) for _ in range(500)]
mild = [rng.gauss(106.0, 20.0) for _ in range(500)]
shifted = [rng.gauss(118.0, 24.0) for _ in range(500)]
psi_same, psi_mild, psi_shift = psi(reference, same), psi(reference, mild), psi(reference, shifted)
psi_mod = psi_from_fractions([0.5, 0.5], [0.7, 0.3])
psi_hand = psi_from_fractions([0.5, 0.5], [0.8, 0.2])
far = [rng.gauss(160.0, 20.0) for _ in range(500)]
psi_far = psi(reference, far)

assert abs(psi_hand - (0.3 * math.log(1.6) + 0.3 * math.log(2.5))) < 1e-12
assert psi_band(psi_same) == "stable" and psi_same < psi_mild < psi_shift
assert psi_shift > 0.25 and psi_band(psi_shift) == "significant"
assert 0.1 <= psi_mod <= 0.25 and psi_band(psi_mod) == "moderate"
assert psi_band(psi_far) == "significant"

print(f"PSI clean window  = {psi_same:.4f} ({psi_band(psi_same)})")
print(f"PSI mean 100->106 = {psi_mild:.4f} ({psi_band(psi_mild)})")
print(f"PSI mean 100->118 = {psi_shift:.4f} ({psi_band(psi_shift)})")
print(f"PSI [0.7,0.3] vs [0.5,0.5] = {psi_mod:.4f} ({psi_band(psi_mod)})")
print(f"PSI mean 100->160 = {psi_far:.4f} ({psi_band(psi_far)})")
print(f"hand PSI [0.5,0.5] vs [0.8,0.2] = {psi_hand:.6f} = 0.3*ln(1.6) + 0.3*ln(2.5)")
```

တကယ် run ရလဒ် (lab မှ) —

```text
PSI clean window  = 0.0341 (stable)
PSI mean 100->106 = 0.0878 (stable)
PSI mean 100->118 = 0.7051 (significant)
PSI [0.7,0.3] vs [0.5,0.5] = 0.1695 (moderate)
PSI mean 100->160 = 6.3548 (significant)
hand PSI [0.5,0.5] vs [0.8,0.2] = 0.415888 = 0.3*ln(1.6) + 0.3*ln(2.5)
[OK] exercise_1 — psi_drift_score: decile-bin PSI, bands and hand check
```

Mean 100→118 (0.9 sd ရွေ့ခြင်း) သည် PSI 0.7 ခန့် ထွက်သဖြင့် significant band တွင် ကျသည်။
Mean 100→106 (0.3 sd) သည် 0.0878 သာ ရှိသေးသည် — drift အသေးကို ဖမ်းရန် window ပိုကြီးရန်
သို့မဟုတ် effect size threshold လျှော့ရန် လိုနိုင်သည်။

## Exercise 2 — ks_test_from_scratch

Sorted sample နှစ်ခုကို အတူလျှောက်ပြီး distinct value တိုင်းတွင် cumulative share နှိုင်းယှဉ်ခြင်း
ဖြစ်သည်။ Copy အားလုံးကို တစ်ပြိုင်နက် ကျော်သဖြင့် tie များ မှန်ကန်စွာ ကိုင်တွယ်နိုင်သည်။

```python
import math
import random

def ks_statistic(sample_a, sample_b):
    a, b = sorted(sample_a), sorted(sample_b)
    n, m = len(a), len(b)
    i = j = 0
    d = 0.0
    while i < n and j < m:
        x = min(a[i], b[j])
        while i < n and a[i] <= x:
            i += 1
        while j < m and b[j] <= x:
            j += 1
        d = max(d, abs(i / n - j / m))
    return d

def ks_pvalue(sample_a, sample_b, d=None):
    if d is None:
        d = ks_statistic(sample_a, sample_b)
    n, m = len(sample_a), len(sample_b)
    lam = math.sqrt(n * m / (n + m)) * d
    total = 0.0
    for k in range(1, 101):
        total += (-1) ** (k - 1) * math.exp(-2.0 * k * k * lam * lam)
    return min(1.0, max(0.0, 2.0 * total))

assert abs(ks_statistic([1, 2, 3, 4, 5], [2, 4, 5, 7, 8]) - 0.4) < 1e-12
assert ks_statistic([1, 2, 3], [1, 2, 3]) == 0.0
assert ks_statistic([1, 2, 3], [10, 11, 12]) == 1.0

rng = random.Random(42)
ref = [rng.gauss(100.0, 20.0) for _ in range(500)]
cur_clean = [rng.gauss(100.0, 20.0) for _ in range(500)]
cur_shift = [rng.gauss(118.0, 24.0) for _ in range(500)]
d_clean = ks_statistic(ref, cur_clean)
d_shift = ks_statistic(ref, cur_shift)
p_clean = ks_pvalue(ref, cur_clean, d_clean)
p_shift = ks_pvalue(ref, cur_shift, d_shift)
assert d_clean < 0.1 and p_clean > 0.005
assert d_shift > 0.25 and p_shift < 0.005

print(f"hand D([1,2,3,4,5], [2,4,5,7,8]) = {ks_statistic([1,2,3,4,5],[2,4,5,7,8]):.3f} (gap at x=4: 0.8 - 0.4)")
print(f"clean   D = {d_clean:.4f}, p = {p_clean:.4f}")
print(f"shifted D = {d_shift:.4f}, p = {p_shift:.2e}")
```

တကယ် run ရလဒ် (lab မှ) —

```text
hand D([1,2,3,4,5], [2,4,5,7,8]) = 0.400 (gap at x=4: 0.8 - 0.4)
clean   D = 0.0860, p = 0.0495
shifted D = 0.3360, p = 6.11e-25
[OK] exercise_2 — ks_test_from_scratch: empirical-CDF walk, hand D = 0.4
```

Hand example တွင် x = 4 ၌ `F_a = 4/5 = 0.8`, `F_b = 2/5 = 0.4` ဖြစ်သဖြင့် D = 0.4 ဖြစ်သည်။
Clean pair ၏ p = 0.0495 သည် 0.05 အောက် ရောက်နေသော်လည်း Bonferroni-corrected alpha 0.005 အထက်
ဖြစ်သဖြင့် alert မထုတ်ပါ — false alarm ကို policy က တားဆီးပုံ သက်သေ ဖြစ်သည်။

## Exercise 3 — performance_decay_sim

Label delay 500 events ကြောင့် outcome monitor သည် အမြဲ အတိတ်ကို ကြည့်နေသည်။ Concept drift
(event 6500) ၏ accuracy ကျဆင်းမှုသည် window 7500 တွင်မှ ပေါ်လာသည် — ပြောင်းလဲမှုနောက် 1000 events
အကြာ၊ ထိုအထဲမှ 500 မှာ label delay ဖြစ်သည်။

```python
import random
from collections import deque

def make_stream(rng):
    events = []
    for i in range(9000):
        if 3000 <= i < 5000:
            amount = rng.gauss(118.0, 24.0)
        else:
            amount = rng.gauss(100.0, 20.0)
        boundary = 105.0 if i >= 6500 else 120.0
        label = 1 if amount > boundary else 0
        events.append((amount, label))
    return events

rng = random.Random(42)
events = make_stream(rng)
train = events[:2000]
candidates = sorted({round(a, 1) for a, _ in train})
best_t, best_acc = candidates[0], -1.0
for t in candidates:
    acc = sum((1 if a > t else 0) == y for a, y in train) / len(train)
    if acc > best_acc:
        best_t, best_acc = t, acc
threshold = best_t
assert 115.0 <= threshold <= 125.0

size, step, label_delay = 500, 250, 500
labeled = deque(maxlen=size)
records = []
for i, (amount, label) in enumerate(events):
    if i >= label_delay:
        labeled.append((events[i - label_delay][1],
                        1 if events[i - label_delay][0] > threshold else 0))
    if i + 1 >= size and (i + 1 - size) % step == 0 and len(labeled) == size:
        acc = sum(p == y for y, p in labeled) / size
        records.append((i + 1, acc))

pre = [acc for end, acc in records if end <= 3000]
cov = [acc for end, acc in records if 3500 <= end <= 5000]
drift_windows = [(end, acc) for end, acc in records if end >= 7000 and acc < 0.85]
assert min(pre) >= 0.88
assert min(cov) >= 0.85
first_drop = drift_windows[0][0]
assert 7000 <= first_drop <= 7500

print(f"fitted threshold = {threshold:.1f} (train accuracy {best_acc:.3f})")
print(f"accuracy before event 3000: min = {min(pre):.3f}")
print(f"accuracy during covariate drift (3500-5000): min = {min(cov):.3f}")
for end, acc in records:
    if 7000 <= end <= 8000:
        print(f"window end {end}: delayed-label accuracy = {acc:.3f}")
print(f"first window with accuracy < 0.85: end = {first_drop}")
```

တကယ် run ရလဒ် (lab မှ) —

```text
fitted threshold = 119.9 (train accuracy 1.000)
accuracy before event 3000: min = 1.000
accuracy during covariate drift (3500-5000): min = 0.998
window end 7000: delayed-label accuracy = 0.998
window end 7250: delayed-label accuracy = 0.884
window end 7500: delayed-label accuracy = 0.756
window end 7750: delayed-label accuracy = 0.752
window end 8000: delayed-label accuracy = 0.774
first window with accuracy < 0.85: end = 7500
[OK] exercise_3 — performance_decay_sim: concept drift caught via delayed labels
```

Covariate drift ကာလတွင် accuracy 0.998 အထိသာ ကျသည် — label rule မပြောင်းသဖြင့် model မှန်ကန်နေဆဲ
ဖြစ်သည်။ Concept drift ကာလတွင်မူ input မပြောင်းသော်လည်း accuracy 0.75–0.77 သို့ ကျဆင်းသည်။
Input monitor တိတ်ဆိတ်နေချိန်တွင် outcome monitor ကသာ ဖမ်းမိခြင်း ဖြစ်သည်။

## Exercise 4 — retraining_trigger_policy

Policy သည် corrected alpha (0.005), effect size, persistence (k = 2) သုံးခုပေါင်းဖြင့် false alarm
လျှော့သည်။ Combined retrain rule သည် input drift နှင့် performance decay နှစ်ခုလုံး breach ဖြစ်မှသာ
fire သည် — တစ်ခုတည်းဖြင့် retrain မလုပ်ပါ။

```python
import random
from collections import deque
# lab.py မှ helper များ — quantile_edges, bin_shares, psi_from_fractions,
# ks_statistic, ks_pvalue, chi_square_test, make_stream (အထက် exercise များနှင့် တူညီ)
from lab import (quantile_edges, bin_shares, psi_from_fractions, ks_statistic,
                 ks_pvalue, chi_square_test, make_stream)

class DriftAlertPolicy:
    def __init__(self, psi_drift=0.25, psi_warn=0.1, ks_drift=0.2, alpha=0.005, patience=2):
        self.psi_drift, self.psi_warn = psi_drift, psi_warn
        self.ks_drift, self.alpha, self.patience = ks_drift, alpha, patience
        self.streak = 0

    def level(self, metrics):
        if metrics["psi"] >= self.psi_drift or (
                metrics["ks"] >= self.ks_drift and metrics["ks_p"] < self.alpha):
            return "drift"
        return "warn" if metrics["psi"] >= self.psi_warn else "ok"

    def update(self, metrics):
        lvl = self.level(metrics)
        if lvl == "drift":
            self.streak += 1
        else:
            self.streak = 0
        if self.streak == self.patience:
            return "ALERT"
        return lvl

def retrain_decision(input_breach, outcome_breach):
    return "retrain" if (input_breach and outcome_breach) else "watch"

rng = random.Random(42)
events = make_stream(rng)
reference_amounts = [a for a, _ in events[:2000]]
edges = quantile_edges(reference_amounts, 10)
ref_shares = bin_shares(reference_amounts, edges)
ref_channels = {"app": 0, "store": 0, "web": 0}

def channel_of(i, r):
    if 3000 <= i < 5000:
        return "app" if r < 0.60 else ("store" if r < 0.70 else "web")
    return "app" if r < 0.35 else ("store" if r < 0.50 else "web")

for i in range(2000):
    ref_channels[channel_of(i, rng.random())] += 1

threshold = 120.0
size, step, label_delay = 500, 250, 500
policy = DriftAlertPolicy()
buf_amount, buf_channel = deque(maxlen=size), deque(maxlen=size)
labeled = deque(maxlen=size)
ref_acc = None
alerts, decisions = [], []
for i, (amount, label) in enumerate(events):
    buf_amount.append(amount)
    buf_channel.append(channel_of(i, rng.random()))
    if i >= label_delay:
        old_amount, old_label = events[i - label_delay]
        labeled.append((old_label, 1 if old_amount > threshold else 0))
    if i + 1 >= size and (i + 1 - size) % step == 0 and len(labeled) == size:
        end = i + 1
        psi_val = psi_from_fractions(ref_shares, bin_shares(list(buf_amount), edges))
        cur_channels = {}
        for c in buf_channel:
            cur_channels[c] = cur_channels.get(c, 0) + 1
        chi = chi_square_test(ref_channels, cur_channels)
        d = ks_statistic(reference_amounts, list(buf_amount))
        p = ks_pvalue(reference_amounts, list(buf_amount), d)
        if policy.update({"psi": psi_val, "ks": d, "ks_p": p}) == "ALERT":
            alerts.append(end)
        acc = sum(pred == y for y, pred in labeled) / size
        if ref_acc is None:
            ref_acc = acc
        input_breach = psi_val > 0.25 or chi["v"] >= 0.1
        outcome_breach = acc < ref_acc - 0.05
        decisions.append((end, input_breach, outcome_breach,
                          retrain_decision(input_breach, outcome_breach)))

assert alerts and 3250 <= alerts[0] <= 4000
assert not [e for e in alerts if 5500 <= e <= 6500]
assert not [e for e in alerts if e >= 6750]
cov = [r for r in decisions if 3500 <= r[0] <= 5000]
concept = [r for r in decisions if r[0] >= 7500]
assert all(r[1] and not r[2] and r[3] == "watch" for r in cov)
assert all(not r[1] and r[2] and r[3] == "watch" for r in concept)
assert retrain_decision(True, True) == "retrain"
assert retrain_decision(True, False) == "watch"
assert retrain_decision(False, True) == "watch"
assert retrain_decision(False, False) == "watch"

print(f"input-drift ALERT windows: {alerts}")
print("covariate segment (3500-5000): input breach = True, outcome breach = False -> watch")
print("concept segment (>=7500): input breach = False, outcome breach = True -> watch (collect labels)")
print("combined rule: retrain fires only when input drift AND performance decay both breach")
```

တကယ် run ရလဒ် (lab မှ) —

```text
input-drift ALERT windows: [3500]
covariate segment (3500-5000): input breach = True, outcome breach = False -> watch
concept segment (>=7500): input breach = False, outcome breach = True -> watch (collect labels)
combined rule: retrain fires only when input drift AND performance decay both breach
[OK] exercise_4 — retraining_trigger_policy: drift+decay gate, persistence k=2
```

Covariate drift segment တွင် input alert သည် window 3500 (persistence k = 2 ပြည့်သော window) တွင်
fire သည်။ Accuracy တည်ငြိမ်သဖြင့် retrain မလုပ်ဘဲ ဆက်စောင့်သည်။ Concept drift segment တွင် input
monitor တိတ်ဆိတ်ပြီး accuracyသာ ကျသဖြင့် label အသစ်စုရန် watch အဖြစ် ထားသည်။ ဤသည်မှာ မူရင်း
lesson ၏ retraining ဇယားနှင့် ကိုက်ညီသော ဆုံးဖြတ်ချက် ဖြစ်သည်။
