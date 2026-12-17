# Module 12 — Solutions

အောက်ပါ output များသည် `python3 modules/12_model_evaluation/lab.py` ကို course root မှ run ရသည့် တကယ် run ရလဒ်များ ဖြစ်သည်။

## Exercise 1 — confusion_metrics_full

Confusion matrix ၏ ဆဲလ် လေးခုကို ရေတွက်ပြီး metric လေးခု ဆင်းသက်သည်။ Denominator သုည ဖြစ်လျှင် 0.0 ပြန်သော guard သည် positive ခန့်မှန်းချက် လုံးဝ မရှိသော always-negative case တွင် crash မဖြစ်အောင် ကာကွယ်သည်။

```python
def confusion_counts(y_true, y_pred):
    tp = sum(1 for t, p in zip(y_true, y_pred) if t == 1 and p == 1)
    tn = sum(1 for t, p in zip(y_true, y_pred) if t == 0 and p == 0)
    fp = sum(1 for t, p in zip(y_true, y_pred) if t == 0 and p == 1)
    fn = sum(1 for t, p in zip(y_true, y_pred) if t == 1 and p == 0)
    return tp, tn, fp, fn

def accuracy(y_true, y_pred):
    tp, tn, fp, fn = confusion_counts(y_true, y_pred)
    total = tp + tn + fp + fn
    return (tp + tn) / total if total else 0.0

def precision(y_true, y_pred):
    tp, tn, fp, fn = confusion_counts(y_true, y_pred)
    return tp / (tp + fp) if (tp + fp) else 0.0

def recall(y_true, y_pred):
    tp, tn, fp, fn = confusion_counts(y_true, y_pred)
    return tp / (tp + fn) if (tp + fn) else 0.0

def f1_score(y_true, y_pred):
    p, r = precision(y_true, y_pred), recall(y_true, y_pred)
    return 2 * p * r / (p + r) if (p + r) else 0.0

y_true = [1, 1, 1, 1, 1, 1, 0, 0, 0, 0]
y_pred = [1, 1, 1, 1, 0, 0, 1, 0, 0, 0]
tp, tn, fp, fn = confusion_counts(y_true, y_pred)
assert (tp, tn, fp, fn) == (4, 3, 1, 2)
assert abs(accuracy(y_true, y_pred) - 0.7) < 1e-12
assert abs(precision(y_true, y_pred) - 0.8) < 1e-12
assert abs(recall(y_true, y_pred) - 4.0 / 6.0) < 1e-12
assert abs(f1_score(y_true, y_pred) - 8.0 / 11.0) < 1e-12
y_imb = [0] * 99 + [1]
always0 = [0] * 100
assert abs(accuracy(y_imb, always0) - 0.99) < 1e-12
assert recall(y_imb, always0) == 0.0
```

တကယ် run ရလဒ် —

```text
  confusion: TP=4 TN=3 FP=1 FN=2
  accuracy=0.7000 precision=0.8000 recall=0.6667 f1=0.7273
  always-negative on 99:1 data: accuracy=0.9900, recall=0.0000
[OK] exercise_1 — confusion_metrics_full: accuracy/precision/recall/F1 match hand values
```

လက်တွက် — precision = 4/5 = 0.8၊ recall = 4/6 ≈ 0.6667၊ F1 = 2·0.8·(2/3)/(0.8+2/3) = 8/11 ≈ 0.7273။ Always-negative model ၏ accuracy 0.99 သည် recall 0.0 နှင့် တွဲဖတ်မှသာ အဓိပ္ပာယ်ပေါ်သည် — ဤသည်မှာ imbalance တွင် accuracy တစ်ခုတည်း မယုံရသည့် အကြောင်းရင်း ဖြစ်သည်။

## Exercise 2 — roc_auc_from_scratch

Rank-based AUC သည် Mann–Whitney U statistic ဖြစ်သည် — positive sample များ၏ rank ပေါင်းလဒ်မှ အနည်းဆုံး ဖြစ်နိုင်သော ပေါင်းလဒ် `n_pos(n_pos+1)/2` ကို နုတ်ပြီး pair အရေအတွက် `n_pos · n_neg` ဖြင့် စားသည်။ Tied score များကို average rank ပေးခြင်းဖြင့် pair တစ်ခုကို 0.5 credit ရစေသည်။

```python
def roc_auc_rank(y_true, y_scores):
    pairs = sorted(zip(y_scores, y_true))
    ranks = {}
    i = 0
    while i < len(pairs):
        j = i
        while j + 1 < len(pairs) and pairs[j + 1][0] == pairs[i][0]:
            j += 1
        avg_rank = (i + 1 + j + 1) / 2.0
        for t in range(i, j + 1):
            ranks[t] = avg_rank
        i = j + 1
    n_pos = sum(y_true)
    n_neg = len(y_true) - n_pos
    if n_pos == 0 or n_neg == 0:
        return 0.0
    rank_sum_pos = sum(ranks[t] for t in range(len(pairs)) if pairs[t][1] == 1)
    return (rank_sum_pos - n_pos * (n_pos + 1) / 2.0) / (n_pos * n_neg)

def roc_curve_sweep(y_true, y_scores):
    thresholds = sorted(set(y_scores), reverse=True)
    n_pos = sum(y_true)
    n_neg = len(y_true) - n_pos
    fprs, tprs = [0.0], [0.0]
    for th in thresholds:
        tp = sum(1 for t, s in zip(y_true, y_scores) if t == 1 and s >= th)
        fp = sum(1 for t, s in zip(y_true, y_scores) if t == 0 and s >= th)
        tprs.append(tp / n_pos if n_pos else 0.0)
        fprs.append(fp / n_neg if n_neg else 0.0)
    area = 0.0
    pts = sorted(zip(fprs, tprs))
    for i in range(1, len(pts)):
        area += (pts[i][0] - pts[i - 1][0]) * (pts[i][1] + pts[i - 1][1]) / 2.0
    return pts, area
```

တကယ် run ရလဒ် —

```text
  AUC perfect=1.0000 inverted=0.0000 tied=0.5000
  AUC random(400 samples)=0.4596 (sweep cross-check 0.4596)
[OK] exercise_2 — roc_auc_from_scratch: perfect=1.0, random~0.5, inverted=0.0
```

Perfect score တွင် positive နှစ်ခုလုံးသည် negative နှစ်ခုလုံးထက် အဆင့်မြင့်သဖြင့် AUC = 1.0။ Inverted တွင် ပြောင်းပြန် ဖြစ်သဖြင့် 0.0။ Tied တွင် pair တိုင်း 0.5 credit ရသဖြင့် 0.5။ Random scorer ၏ 0.4596 သည် 0.5 ဝန်းကျင် finite-sample variation ဖြစ်ပြီး rank နည်းနှင့် sweep နည်း တူညီကြောင်း (ကွာခြားမှု < 1e-9) သက်သေပြသည်။

## Exercise 3 — kfold_cv

Class တစ်ခုချင်းစီ၏ index များကို သီးခြား shuffle ပြီး `t % k` ဖြင့် round-robin ဝေခြင်းသည် stratification ၏ အရိုးရှင်းဆုံး ပုံစံ ဖြစ်သည်။ Class-1 sample ၁၀ ခုကို fold ၅ ခုသို့ ဝေလျှင် fold တိုင်း ၂ ခုစီ ရသည်။

```python
import random

def stratified_kfold(y, k=5, seed=42):
    rng = random.Random(seed)
    by_class = {}
    for i, label in enumerate(y):
        by_class.setdefault(label, []).append(i)
    folds = [[] for _ in range(k)]
    for label in sorted(by_class):
        idx = by_class[label][:]
        rng.shuffle(idx)
        for t, i in enumerate(idx):
            folds[t % k].append(i)
    splits = []
    for f in range(k):
        val = sorted(folds[f])
        train = sorted(i for g in range(k) if g != f for i in folds[g])
        splits.append((train, val))
    return splits

rng = random.Random(42)
y = [0] * 90 + [1] * 10
rng.shuffle(y)
splits = stratified_kfold(y, k=5)
seen = []
for f, (train, val) in enumerate(splits):
    assert len(val) == 20
    assert not (set(train) & set(val))
    assert len(train) + len(val) == len(y)
    assert sum(y[i] for i in val) == 2
    seen.extend(val)
assert sorted(seen) == list(range(len(y)))
```

တကယ် run ရလဒ် —

```text
  fold 0: train=80 val=20 val_positives=2
  fold 1: train=80 val=20 val_positives=2
  fold 2: train=80 val=20 val_positives=2
  fold 3: train=80 val=20 val_positives=2
  fold 4: train=80 val=20 val_positives=2
  naive random fold positive counts: [2, 1, 4, 2, 1]
[OK] exercise_3 — kfold_cv: stratified folds equal-sized, balanced, no overlap
```

Naive random split ၏ positive အရေအတွက် `[2, 1, 4, 2, 1]` သည် fold အလိုက် မညီမျှ — fold တစ်ခု၌ positive ၄ ခု ရှိပြီး အခြားတစ်ခု၌ ၁ ခုသာ ရှိသည်။ Stratified split က fold တိုင်း၌ ၂ ခုစီ တိတိကျကျ ထိန်းပေးသဖြင့် metric estimate ပိုတည်ငြိမ်သည်။

## Exercise 4 — pr_vs_roc_imbalance

Average precision သည် score မြင့်စဉ်ငယ်လိုက် ဖြတ်သန်းရင်း recall တိုးတိုင်း ထိုအမှတ်၏ precision ဖြင့် weight လုပ်၍ ပေါင်းခြင်း ဖြစ်သည်။ Recall သည် positive ဖြစ်မှသာ တိုးသဖြင့် negative ဖြတ်သန်းမှုများသည် precision ကိုသာ လျှော့ချသည်။

```python
def pr_auc(y_true, y_scores):
    order = sorted(range(len(y_scores)), key=lambda i: -y_scores[i])
    n_pos = sum(y_true)
    tp = fp = 0
    prev_recall = 0.0
    ap = 0.0
    for i in order:
        if y_true[i] == 1:
            tp += 1
        else:
            fp += 1
        prec = tp / (tp + fp)
        rec = tp / n_pos
        ap += (rec - prev_recall) * prec
        prev_recall = rec
    return ap

rng = random.Random(42)
n_neg, n_pos = 990, 10
y = [0] * n_neg + [1] * n_pos
scores = [rng.gauss(0.0, 1.0) for _ in range(n_neg)] + \
         [rng.gauss(1.0, 1.0) for _ in range(n_pos)]
roc = roc_auc_rank(y, scores)
pr = pr_auc(y, scores)
assert roc > 0.75
assert pr < 0.3
assert roc - pr > 0.4
assert pr > n_pos / len(y)
```

တကယ် run ရလဒ် —

```text
  positives: 10/1000 (1.000%)
  ROC-AUC = 0.7922
  PR-AUC  = 0.0465 (random baseline = 0.0100)
[OK] exercise_4 — pr_vs_roc_imbalance: ROC-AUC high while PR-AUC stays low
```

ROC-AUC 0.7922 သည် "သင့်တင့်သော model" ဟု ထင်ရသည်။ သို့သော် PR-AUC 0.0465 သည် random baseline 0.0100 ထက် ၄ ဆကျော်သာ ကောင်းပြီး precision သည် အလွန်နိမ့်ကြောင်း ပြသည် — positive ဟု ခန့်မှန်းသမျှထဲမှ 5% ခန့်သာ မှန်နိုင်သည်။ FPR ၏ denominator တွင် negative ၉၉၀ ပါဝင်သဖြင့် false positive များစွာသည် FPR ကို အနည်းငယ်သာ တိုးစေခြင်းက ROC ၏ optimism ကို ရှင်းပြသည်။ `[PASS] All 4/4 exercises passed successfully.` သည် lab ၏ နောက်ဆုံးလိုင်း ဖြစ်သည်။