# Solutions — Module 14: Hyperparameter Tuning

အောက်ပါအဖြေများသည် `lab.py` ၏ logic ကို ပြန်လည်ဖော်ပြထားခြင်း ဖြစ်သည်။ Output အားလုံးသည် course root (`courses/ml`) မှ `python3 modules/14_hyperparameter_tuning/lab.py` ဖြင့် တကယ် run ရရှိသော ရလဒ်များ ဖြစ်သည်။

## Exercise 1 — grid_search_tiny

Grid search သည် combination တိုင်းကို evaluate လုပ်သဖြင့် exhaustive ဖြစ်သည်။ 4 × 2 = 8 ကြိမ်ဖြင့် space အပြည့် ဖုံးအုပ်နိုင်သောကြောင့် ဤသေးငယ်သည့် ပြဿနာတွင် grid သည် သင့်တော်သည်။ k-Nearest Neighbors ကို သုညမှ ရေးထားပြီး tie-break ကို `(distance, label, index)` ဖြင့် deterministic လုပ်ထားသည်။

```python
def exercise_1():
    rng = random.Random(42)
    xs, ys = make_blobs(rng, n_per_class=30, spread=1.0)
    ks = [1, 3, 5, 7]
    metrics = ["euclid", "manhattan"]
    results = []
    print("exercise_1 — grid search: k x metric, 3-fold CV accuracy")
    for k in ks:
        for metric in metrics:
            score = cv_accuracy(xs, ys, k, metric)
            results.append(((k, metric), score))
            print(f"  k={k}, metric={metric:<9}: CV accuracy={score:.4f}")
    n_evals = len(results)
    assert n_evals == 8, f"grid must evaluate 4 x 2 = 8 combos, got {n_evals}"
    best_params, best_score = max(results, key=lambda r: r[1])
    assert all(s <= best_score + 1e-12 for _, s in results), "best combo is not the maximum"
    assert best_score > 0.75, f"best CV accuracy too low: {best_score}"
    print(f"  best combo: k={best_params[0]}, metric={best_params[1]} (CV accuracy={best_score:.4f})")
    print("[OK] exercise_1 — grid_search_tiny: exhaustive grid finds the verified best combination")
```

**အဘယ်ကြောင့် ဤနည်းလမ်းက မှန်ကန်သည် —** Combination အားလုံးကို စမ်းသပ်ပြီးဖြစ်၍ ရွေးထုတ်သော best သည် grid အတွင်း အမြင့်ဆုံး ဖြစ်ကြောင်း သေချာသည်။ Metric နှစ်ခု၏ score များသည် ဤ data တွင် ဆင်တူနေခြင်းက metric သည် low-importance dimension ဖြစ်ကြောင်း ပြသသည် — ဤအချက်သည် Exercise 2 ၏ random search နှိုင်းယှဉ်ချက်အတွက် အခြေခံ ဖြစ်သည်။

တကယ် run ရလဒ် —

```text
exercise_1 — grid search: k x metric, 3-fold CV accuracy
  k=1, metric=euclid   : CV accuracy=0.8500
  k=1, metric=manhattan: CV accuracy=0.8500
  k=3, metric=euclid   : CV accuracy=0.9167
  k=3, metric=manhattan: CV accuracy=0.9167
  k=5, metric=euclid   : CV accuracy=0.9333
  k=5, metric=manhattan: CV accuracy=0.9333
  k=7, metric=euclid   : CV accuracy=0.9000
  k=7, metric=manhattan: CV accuracy=0.9167
  best combo: k=5, metric=euclid (CV accuracy=0.9333)
[OK] exercise_1 — grid_search_tiny: exhaustive grid finds the verified best combination
```

## Exercise 2 — random_search_budget

Random search သည် budget တူညီလျှင် အရေးကြီးသော dimension ကို ပိုသိပ်သည်းစွာ ဖုံးအုပ်သည်။ Grid သည် k value ၄ ခုသာ စမ်းသော်လည်း random search သည် k ၆ မျိုး (1, 2, 4, 5, 7, 9) ကို တွေ့ထိသည်။ Metric dimension တွင်မူ sample အားလုံး euclid ဖြစ်နေခြင်းက metric ၏ အရေးပါမှု နည်းကြောင်း ထပ်မံ အတည်ပြုသည်။

```python
def exercise_2():
    rng_data = random.Random(42)
    xs, ys = make_blobs(rng_data, n_per_class=30, spread=1.0)
    budget = 8  # same budget as the 4x2 grid in exercise_1
    rng = random.Random(42)
    results = []
    print("exercise_2 — random search: same budget of 8 evaluations")
    for _ in range(budget):
        k = rng.randint(1, 9)
        metric = rng.choice(["euclid", "manhattan"])
        score = cv_accuracy(xs, ys, k, metric)
        results.append(((k, metric), score))
        print(f"  k={k}, metric={metric:<9}: CV accuracy={score:.4f}")
    assert len(results) == budget, "random search must use exactly the grid budget"
    grid_ks = {1, 3, 5, 7}
    random_ks = {p[0] for p, _ in results}
    assert len(random_ks) >= len(grid_ks), (
        f"random search must cover at least as many unique k values: {random_ks}"
    )
    grid_best = max(cv_accuracy(xs, ys, k, m) for k in [1, 3, 5, 7] for m in ["euclid", "manhattan"])
    rand_best_params, rand_best = max(results, key=lambda r: r[1])
    assert rand_best >= grid_best - 1e-12, (
        f"random search ({rand_best:.4f}) must be no worse than grid ({grid_best:.4f})"
    )
    print(f"  unique k values: grid={sorted(grid_ks)} vs random={sorted(random_ks)}")
    print(f"  best: k={rand_best_params[0]}, metric={rand_best_params[1]} (CV accuracy={rand_best:.4f}, grid best={grid_best:.4f})")
    print("[OK] exercise_2 — random_search_budget: equal budget, denser coverage of the important dimension")
```

**အဘယ်ကြောင့် ဤနည်းလမ်းက မှန်ကန်သည် —** Bergstra & Bengio (2012) ၏ low effective dimensionality သဘောတရားအရ အရေးကြီးသော dimension (k) တွင် unique value ပိုများခြင်းသည် optimum တွေ့ရန် အခွင့်အလမ်း ပိုမြင့်စေသည်။ Seed 42 ကြောင့် ရလဒ်သည် reproducible ဖြစ်ပြီး grid best (0.9333) ကို random search ကလည်း ရရှိသည်။

တကယ် run ရလဒ် —

```text
exercise_2 — random search: same budget of 8 evaluations
  k=2, metric=euclid   : CV accuracy=0.9167
  k=5, metric=euclid   : CV accuracy=0.9333
  k=4, metric=euclid   : CV accuracy=0.9333
  k=2, metric=euclid   : CV accuracy=0.9167
  k=7, metric=euclid   : CV accuracy=0.9000
  k=1, metric=euclid   : CV accuracy=0.8500
  k=4, metric=euclid   : CV accuracy=0.9333
  k=9, metric=euclid   : CV accuracy=0.9000
  unique k values: grid=[1, 3, 5, 7] vs random=[1, 2, 4, 5, 7, 9]
  best: k=5, metric=euclid (CV accuracy=0.9333, grid best=0.9333)
[OK] exercise_2 — random_search_budget: equal budget, denser coverage of the important dimension
```

## Exercise 3 — early_stopping_sim

Patience-based early stopping သည် validation loss တိုးတက်မှု မရှိသော epoch အရေအတွက်ကို ရေတွက်ပြီး patience ပြည့်လျှင် ရပ်သည်။ ဤ sequence တွင် epoch 3 (0.65) နောက်ပိုင်း တိုးတက်မှု လုံးဝ မရှိသဖြင့် epoch 4, 5, 6 သည် wait 1, 2, 3 ဖြစ်ပြီး epoch 6 တွင် ရပ်ရမည်။

```python
def exercise_3():
    # Hand trace: losses improve through epoch 3 (0.65), then never improve.
    # patience=3 -> epochs 4, 5, 6 give no improvement -> stop AFTER epoch 6.
    val_losses = [1.00, 0.80, 0.65, 0.66, 0.67, 0.68, 0.69, 0.70, 0.71, 0.72]
    patience = 3
    best_loss = float("inf")
    best_epoch = None
    wait = 0
    stop_epoch = None
    print("exercise_3 — early stopping simulation (patience=3)")
    for epoch, loss in enumerate(val_losses, start=1):
        if loss < best_loss - 1e-12:
            best_loss = loss
            best_epoch = epoch
            wait = 0
            status = "improved"
        else:
            wait += 1
            status = f"no improvement (wait={wait})"
        print(f"  epoch {epoch:>2}: val_loss={loss:.2f}  {status}")
        if wait >= patience:
            stop_epoch = epoch
            print(f"  patience exhausted -> stop at epoch {stop_epoch}")
            break
    assert best_epoch == 3, f"best epoch must be 3, got {best_epoch}"
    assert abs(best_loss - 0.65) < 1e-12, f"best loss must be 0.65, got {best_loss}"
    assert stop_epoch == 6, f"stop epoch must be 6 (hand trace), got {stop_epoch}"
    print(f"  best epoch={best_epoch} (loss={best_loss:.2f}), stopped at epoch {stop_epoch}, saved {len(val_losses)-stop_epoch} epochs")
    print("[OK] exercise_3 — early_stopping_sim: stop epoch matches the hand trace exactly")
```

**အဘယ်ကြောင့် ဤနည်းလမ်းက မှန်ကန်သည် —** Stop epoch သည် best epoch ထက် patience အတိအကျ နောက်ကျရမည် (3 + 3 = 6)။ `1e-12` tolerance သည် floating-point ဆင်တူတန်ဖိုးများကို တိုးတက်မှုအဖြစ် မှားယွင်း မရေတွက်စေပါ။ Best checkpoint (epoch 3) ကို သိမ်းထားခြင်းဖြင့် ရပ်ပြီးနောက် အကောင်းဆုံး model ကို ပြန်ယူနိုင်သည်။ ဤသည် n_estimators / epochs ကို hyperparameter အဖြစ် tune လုပ်မည့်အစား early stopping သုံးသင့်သည့် အကြောင်းရင်း ဖြစ်သည်။

တကယ် run ရလဒ် —

```text
exercise_3 — early stopping simulation (patience=3)
  epoch  1: val_loss=1.00  improved
  epoch  2: val_loss=0.80  improved
  epoch  3: val_loss=0.65  improved
  epoch  4: val_loss=0.66  no improvement (wait=1)
  epoch  5: val_loss=0.67  no improvement (wait=2)
  epoch  6: val_loss=0.68  no improvement (wait=3)
  patience exhausted -> stop at epoch 6
  best epoch=3 (loss=0.65), stopped at epoch 6, saved 4 epochs
[OK] exercise_3 — early_stopping_sim: stop epoch matches the hand trace exactly
```

## Exercise 4 — nested_cv_leakage

မှားယွင်း protocol သည် outer test fold ၏ score ကိုပင် k ရွေးချယ်ရာတွင် သုံးပြီး ထို score ကို estimate အဖြစ် report လုပ်သည် — test data သည် selection ထဲ စိမ့်ဝင်သွားပြီ ဖြစ်သည်။ Nested CV သည် outer fold တစ်ခုချင်းစီ၏ training part အတွင်း inner CV ဖြင့် k ရွေးသဖြင့် test fold သည် selection ကို ဘယ်တော့မှ မမြင်ရပါ။ Class များ ပြင်းထန်စွာ ထပ်နေသော data (spread=2.0) တွင် ဤ optimistic bias ကို ရှင်းလင်းစွာ မြင်ရသည်။

```python
def exercise_4():
    rng = random.Random(42)
    xs, ys = make_blobs(rng, n_per_class=30, spread=2.0)  # heavily overlapping classes
    ks = [1, 3, 5, 7, 9, 11, 13, 15]

    # WRONG protocol: pick k by looking at the outer test folds, then report
    # that same test error. The test data leaked into the selection.
    outer_folds = fold_split(len(xs), 3, random.Random(7))
    wrong_scores = []
    for k in ks:
        fold_accs = []
        for f in range(3):
            test_idx = set(outer_folds[f])
            xtr = [xs[i] for i in range(len(xs)) if i not in test_idx]
            ytr = [ys[i] for i in range(len(xs)) if i not in test_idx]
            xte = [xs[i] for i in outer_folds[f]]
            yte = [ys[i] for i in outer_folds[f]]
            fold_accs.append(accuracy(xtr, ytr, xte, yte, k, "euclid"))
        wrong_scores.append((k, sum(fold_accs) / 3))
    wrong_k, wrong_est = max(wrong_scores, key=lambda r: r[1])

    # RIGHT protocol: nested CV — outer 3 folds for evaluation, inner 3-fold
    # CV inside each outer training part for choosing k.
    nested_scores = []
    chosen_ks = []
    for f in range(3):
        test_idx = set(outer_folds[f])
        xtr = [xs[i] for i in range(len(xs)) if i not in test_idx]
        ytr = [ys[i] for i in range(len(xs)) if i not in test_idx]
        xte = [xs[i] for i in outer_folds[f]]
        yte = [ys[i] for i in outer_folds[f]]
        inner = [(k, cv_accuracy(xtr, ytr, k, "euclid", n_folds=3, seed=100 + f)) for k in ks]
        best_k = max(inner, key=lambda r: r[1])[0]
        chosen_ks.append(best_k)
        nested_scores.append(accuracy(xtr, ytr, xte, yte, best_k, "euclid"))
    nested_est = sum(nested_scores) / len(nested_scores)

    print("exercise_4 — tuning on test vs nested CV (outer 3 x inner 3)")
    for k, s in wrong_scores:
        print(f"  k={k}: test-fold accuracy={s:.4f}  (used for selection in the WRONG protocol)")
    print(f"  WRONG: pick k={wrong_k} on test folds -> reported accuracy={wrong_est:.4f}")
    print(f"  RIGHT: nested CV picks k per outer fold {chosen_ks} -> accuracy={nested_est:.4f}")
    optimistic_bias = wrong_est - nested_est
    print(f"  optimistic bias of the wrong protocol = {optimistic_bias:.4f}")
    assert optimistic_bias > 0.0, (
        f"tuning on test must look optimistic: wrong={wrong_est:.4f}, nested={nested_est:.4f}"
    )
    assert 0.0 < nested_est < 1.0
    print("[OK] exercise_4 — nested_cv_leakage: selection on test inflates the estimate; nested CV removes the bias")
```

**အဘယ်ကြောင့် ဤနည်းလမ်းက မှန်ကန်သည် —** Candidate ၈ ခုထဲမှ test score အမြင့်ဆုံးကို ရွေးခြင်းသည် noise ၏ အမြင့်ဆုံးကို ရွေးခြင်း ဖြစ်နိုင်သဖြင့် estimate သည် အမြဲ optimistic ဖြစ်လေ့ရှိသည်။ Nested CV တွင် outer fold တစ်ခုချင်းစီသည် မိမိ၏ k ကို လွတ်လပ်စွာ ရွေးသည် ([7, 3, 13] — fold အလိုက် ကွဲပြားခြင်းက selection ၏ မတည်ငြိမ်မှုကို ပြသည်)။ Wrong estimate 0.8167 နှင့် nested estimate 0.7667 ၏ ကွာခြားချက် 0.0500 သည် selection bias ၏ တိုင်းတာရရှိသော ပမာဏ ဖြစ်သည်။

တကယ် run ရလဒ် —

```text
exercise_4 — tuning on test vs nested CV (outer 3 x inner 3)
  k=1: test-fold accuracy=0.7000  (used for selection in the WRONG protocol)
  k=3: test-fold accuracy=0.7500  (used for selection in the WRONG protocol)
  k=5: test-fold accuracy=0.7833  (used for selection in the WRONG protocol)
  k=7: test-fold accuracy=0.8000  (used for selection in the WRONG protocol)
  k=9: test-fold accuracy=0.8167  (used for selection in the WRONG protocol)
  k=11: test-fold accuracy=0.7833  (used for selection in the WRONG protocol)
  k=13: test-fold accuracy=0.8000  (used for selection in the WRONG protocol)
  k=15: test-fold accuracy=0.7833  (used for selection in the WRONG protocol)
  WRONG: pick k=9 on test folds -> reported accuracy=0.8167
  RIGHT: nested CV picks k per outer fold [7, 3, 13] -> accuracy=0.7667
  optimistic bias of the wrong protocol = 0.0500
[OK] exercise_4 — nested_cv_leakage: selection on test inflates the estimate; nested CV removes the bias
[PASS] All 4/4 exercises passed successfully.
```
