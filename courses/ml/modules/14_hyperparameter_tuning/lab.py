#!/usr/bin/env python3
"""Lab 14 — Hyperparameter Tuning: grid search, random search, early stopping, nested CV.

Standard library only. Deterministic: random.Random(42) (or fixed derived seeds).
Model: k-Nearest Neighbors classifier implemented from scratch; the tuned
hyperparameters are k and the distance metric.
"""
import math
import random


def make_blobs(rng, n_per_class=30, spread=1.0):
    """Two overlapping 2D Gaussian classes — small, embedded, no downloads."""
    xs, ys = [], []
    centers = [(0.0, 0.0), (2.0, 2.0)]
    for label, (cx, cy) in enumerate(centers):
        for _ in range(n_per_class):
            xs.append((cx + rng.gauss(0.0, spread), cy + rng.gauss(0.0, spread)))
            ys.append(label)
    return xs, ys


def dist(a, b, metric):
    if metric == "euclid":
        return math.sqrt((a[0] - b[0]) ** 2 + (a[1] - b[1]) ** 2)
    return abs(a[0] - b[0]) + abs(a[1] - b[1])  # manhattan


def knn_predict(x_train, y_train, point, k, metric):
    order = sorted(
        range(len(x_train)),
        key=lambda i: (dist(x_train[i], point, metric), y_train[i], i),
    )
    votes = {}
    for i in order[:k]:
        votes[y_train[i]] = votes.get(y_train[i], 0) + 1
    return max(sorted(votes), key=lambda c: votes[c])


def accuracy(x_train, y_train, x_test, y_test, k, metric):
    correct = sum(
        knn_predict(x_train, y_train, p, k, metric) == y
        for p, y in zip(x_test, y_test)
    )
    return correct / len(y_test)


def fold_split(n, n_folds, rng):
    idx = list(range(n))
    rng.shuffle(idx)
    return [idx[i::n_folds] for i in range(n_folds)]


def cv_accuracy(xs, ys, k, metric, n_folds=3, seed=42):
    rng = random.Random(seed)
    folds = fold_split(len(xs), n_folds, rng)
    scores = []
    for f in range(n_folds):
        test_idx = set(folds[f])
        xtr = [xs[i] for i in range(len(xs)) if i not in test_idx]
        ytr = [ys[i] for i in range(len(xs)) if i not in test_idx]
        xte = [xs[i] for i in folds[f]]
        yte = [ys[i] for i in folds[f]]
        scores.append(accuracy(xtr, ytr, xte, yte, k, metric))
    return sum(scores) / len(scores)


def exercise_1():
    """grid_search_tiny — exhaustive 4x2 grid with 3-fold CV; best combo verified."""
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
    # independent re-check: no combo may beat the reported best
    assert all(s <= best_score + 1e-12 for _, s in results), "best combo is not the maximum"
    assert best_score > 0.75, f"best CV accuracy too low: {best_score}"
    print(f"  best combo: k={best_params[0]}, metric={best_params[1]} (CV accuracy={best_score:.4f})")
    print("[OK] exercise_1 — grid_search_tiny: exhaustive grid finds the verified best combination")
    return xs, ys, best_score


def exercise_2():
    """random_search_budget — seeded random search, same budget, wider coverage."""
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


def exercise_3():
    """early_stopping_sim — patience-based stop on a hand-traceable loss sequence."""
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


def exercise_4():
    """nested_cv_leakage — tuning on test is optimistic; nested CV is honest."""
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
    # CV inside each outer training part for choosing k. Test folds never
    # participate in selection.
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


def main():
    exercise_1()
    exercise_2()
    exercise_3()
    exercise_4()
    print("[PASS] All 4/4 exercises passed successfully.")


if __name__ == "__main__":
    main()
