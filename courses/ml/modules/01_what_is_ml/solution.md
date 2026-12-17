# Module 01 — Solutions

အောက်ပါ အဖြေ code များသည် [lab.py](lab.py) ၏ logic ကို ထင်ဟပ်သည်။ Run ရလဒ်များသည် `python3 modules/01_what_is_ml/lab.py` ကို course root မှ run စဉ် တကယ် တွေ့ရှိခဲ့သော output များ ဖြစ်သည်။

## Exercise 1 — nearest_centroid_classifier

```python
def fit_centroids(X, y):
    classes = sorted(set(y))
    centroids = {}
    for c in classes:
        pts = [X[i] for i in range(len(X)) if y[i] == c]
        centroids[c] = (
            sum(p[0] for p in pts) / len(pts),
            sum(p[1] for p in pts) / len(pts),
        )
    return centroids


def predict_centroid(centroids, point):
    return min(centroids, key=lambda c: euclidean(centroids[c], point))
```

**အဘယ်ကြောင့် ဤနည်းအလုပ်လုပ်သနည်း** — Class တစ်ခု၏ point များသည် blob တစ်ခုအဖြစ် စုနေလျှင် ၎င်းတို့၏ mean သည် ထို blob ၏ ဗဟိုကို ကိုယ်စားပြုသည်။ Point အသစ်သည် မိမိနှင့် အနီးဆုံး ဗဟို၏ class ဖြစ်နိုင်ခြေ အများဆုံး ဖြစ်သည်။ Training ဆိုသည်မှာ mean တွက်ခြင်းသာ ဖြစ်သဖြင့် iteration မလိုပါ။ Euclidean distance သည် 2D plane ပေါ်ရှိ တိုက်ရိုက်အကွာအဝေး ဖြစ်သည်။ Baseline နှင့် နှိုင်းယှဉ်ခြင်းက model သည် pattern အစစ်ကို သင်ယူကြောင်း သက်သေထူသည်။

```text
--- Exercise 1: nearest_centroid_classifier ---
centroid class 0 = (1.060, 1.053)
centroid class 1 = (-0.940, -0.870)
test accuracy = 1.000  (random baseline = 0.625)
[OK] exercise_1 — nearest_centroid_classifier: centroids learned, known points correct, beats baseline
```

## Exercise 2 — train_test_split

```python
def stratified_train_test_split(y, test_size=0.2, seed=42):
    rng = random.Random(seed)
    by_class = {}
    for i, label in enumerate(y):
        by_class.setdefault(label, []).append(i)
    train_idx, test_idx = [], []
    for label in sorted(by_class):
        idx = by_class[label][:]
        rng.shuffle(idx)
        n_test = round(len(idx) * test_size)
        test_idx.extend(idx[:n_test])
        train_idx.extend(idx[n_test:])
    return sorted(train_idx), sorted(test_idx)
```

**အဘယ်ကြောင့် ဤနည်းအလုပ်လုပ်သနည်း** — Class တစ်ခုချင်းအလိုက် ခွဲခြင်း (stratification) က train နှင့် test နှစ်ခုလုံးတွင် class ratio တူညီစေသည်။ Shuffle မလုပ်ဘဲ ခွဲလျှင် class 0 အားလုံး train၊ class 1 အားလုံး test ဖြစ်သွားနိုင်ပြီး evaluation လုံးဝ မှားသွားမည်။ Index set နှစ်ခု disjoint ဖြစ်ခြင်းက leakage မရှိကြောင်း သက်သေ ဖြစ်သည်။ Seed တူလျှင် split တူခြင်းက experiment reproducible ဖြစ်စေသည်။

```text
--- Exercise 2: train_test_split ---
class 0: train = 80, test = 20 (ratio 0.20)
class 1: train = 80, test = 20 (ratio 0.20)
[OK] exercise_2 — train_test_split: 160/40 sizes, no overlap, class balance kept, deterministic
```

## Exercise 3 — accuracy_and_confusion

```python
def confusion_counts(y_true, y_pred, positive=1):
    tp = sum(t == positive and p == positive for t, p in zip(y_true, y_pred))
    fp = sum(t != positive and p == positive for t, p in zip(y_true, y_pred))
    fn = sum(t == positive and p != positive for t, p in zip(y_true, y_pred))
    tn = sum(t != positive and p != positive for t, p in zip(y_true, y_pred))
    return tp, fp, fn, tn


tp, fp, fn, tn = confusion_counts(y_true, y_pred)
accuracy = (tp + tn) / (tp + fp + fn + tn)
precision = tp / (tp + fp)
recall = tp / (tp + fn)
```

**အဘယ်ကြောင့် ဤနည်းအလုပ်လုပ်သနည်း** — Confusion matrix ၏ cell လေးခုသည် prediction နှင့် အမှန်တကယ် label ၏ ပေါင်းစပ်မှု လေးမျိုးကို ရေတွက်သည်။ Accuracy သည် မှန်ကန်သော ခန့်မှန်းမှု အချိုး ဖြစ်သည်။ Precision သည် "positive ဟု ခန့်မှန်းခဲ့သမျှထဲမှ မှန်သည့်အချိုး" ဖြစ်ပြီး recall သည် "အမှန်တကယ် positive များထဲမှ ဖမ်းမိသည့်အချိုး" ဖြစ်သည်။ ဤဥပမာတွင် accuracy 0.85 သည် ကောင်းပုံရသော်လည်း recall 0.667 သာ ရှိခြင်းက positive ၃ ပုံ ၁ ပုံ လွတ်နေကြောင်း ဖော်ပြသည် — metric တစ်ခုတည်းကို မကြည့်သင့်သည့် သက်သေ ဖြစ်သည်။

```text
--- Exercise 3: accuracy_and_confusion ---
confusion matrix: TP=40, FP=10, FN=20, TN=130
accuracy = 0.8500, precision = 0.8000, recall = 0.6667
[OK] exercise_3 — accuracy_and_confusion: hand matrix verified, accuracy/precision/recall exact
```

## Exercise 4 — overfitting_demo

```python
def knn1_predict(X_train, y_train, point):
    best_i = min(range(len(X_train)), key=lambda i: euclidean(X_train[i], point))
    return y_train[best_i]


train_preds = [knn1_predict(X_train, y_train, p) for p in X_train]
train_acc = sum(p == t for p, t in zip(train_preds, y_train)) / len(y_train)
test_preds = [knn1_predict(X_train, y_train, p) for p in X_test]
test_acc = sum(p == t for p, t in zip(test_preds, y_test)) / len(y_test)
gap = train_acc - test_acc
```

**အဘယ်ကြောင့် ဤနည်းအလုပ်လုပ်သနည်း** — 1-NN တွင် training point တစ်ခုကို predict လုပ်လျှင် အနီးဆုံး point သည် ၎င်းကိုယ်တိုင် (distance 0) ဖြစ်သဖြင့် train accuracy သည် အမြဲ 1.0 ဖြစ်သည်။ ဤဂဏန်းသည် သင်ယူမှု၏ သက်သေ မဟုတ်ပါ။ Noisy test data တွင်မူ အနီးဆုံး training point သည် noise ကြောင့် class မှားနေနိုင်ပြီး accuracy ကျဆင်းသည်။ Gap သည် memorization နှင့် generalization ကွာဟချက်ကို တိုင်းတာသည်။

```text
--- Exercise 4: overfitting_demo (1-NN) ---
1-NN train accuracy = 1.000
1-NN test accuracy  = 0.875
generalization gap  = 0.125
[OK] exercise_4 — overfitting_demo: train acc 1.0 vs lower noisy test acc, gap printed
[PASS] All 4/4 exercises passed successfully.
```
