"""Module 12 — Model Evaluation lab.

Standard library only. Deterministic via random.Random(42).
Run from the course root:  python3 modules/12_model_evaluation/lab.py
"""

import math
import random


# ------------------------------------------------------------ exercise 1 --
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


def exercise_1():
    # Hand-built case: 10 samples, TP=4 TN=3 FP=1 FN=2.
    y_true = [1, 1, 1, 1, 1, 1, 0, 0, 0, 0]
    y_pred = [1, 1, 1, 1, 0, 0, 1, 0, 0, 0]
    tp, tn, fp, fn = confusion_counts(y_true, y_pred)
    assert (tp, tn, fp, fn) == (4, 3, 1, 2), f"counts wrong: {(tp, tn, fp, fn)}"
    acc, prec, rec, f1 = accuracy(y_true, y_pred), precision(y_true, y_pred), recall(y_true, y_pred), f1_score(y_true, y_pred)
    print(f"  confusion: TP={tp} TN={tn} FP={fp} FN={fn}")
    print(f"  accuracy={acc:.4f} precision={prec:.4f} recall={rec:.4f} f1={f1:.4f}")
    assert abs(acc - 0.7) < 1e-12
    assert abs(prec - 0.8) < 1e-12
    assert abs(rec - 4.0 / 6.0) < 1e-12
    assert abs(f1 - 0.8 * (4.0 / 6.0) * 2 / (0.8 + 4.0 / 6.0)) < 1e-12
    assert abs(f1 - 8.0 / 11.0) < 1e-12, "hand-computed F1 = 8/11"
    # all-negative classifier on imbalanced data: accuracy lies, recall is 0
    y_imb = [0] * 99 + [1]
    always0 = [0] * 100
    assert abs(accuracy(y_imb, always0) - 0.99) < 1e-12
    assert recall(y_imb, always0) == 0.0
    print(f"  always-negative on 99:1 data: accuracy={accuracy(y_imb, always0):.4f}, recall={recall(y_imb, always0):.4f}")
    print("[OK] exercise_1 — confusion_metrics_full: accuracy/precision/recall/F1 match hand values")


# ------------------------------------------------------------ exercise 2 --
def roc_auc_rank(y_true, y_scores):
    """Rank-based AUC (Mann-Whitney U): fraction of pos/neg pairs ranked correctly.

    Ties count 0.5. Equivalent to trapezoidal area under the ROC curve.
    """
    pairs = sorted(zip(y_scores, y_true))
    # assign average ranks to tied scores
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
    """Threshold sweep -> (fpr_list, tpr_list); trapezoidal AUC as a cross-check."""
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


def exercise_2():
    y = [1, 1, 0, 0]
    perfect = roc_auc_rank(y, [0.9, 0.8, 0.4, 0.1])
    inverted = roc_auc_rank(y, [0.1, 0.2, 0.7, 0.9])
    assert abs(perfect - 1.0) < 1e-12, f"perfect AUC must be 1.0, got {perfect}"
    assert abs(inverted - 0.0) < 1e-12, f"inverted AUC must be 0.0, got {inverted}"
    # constant scores: every pair ties -> AUC = 0.5
    tied = roc_auc_rank(y, [0.5, 0.5, 0.5, 0.5])
    assert abs(tied - 0.5) < 1e-12
    # random scorer on larger data: AUC near 0.5
    rng = random.Random(42)
    y_big = [1] * 200 + [0] * 200
    s_big = [rng.random() for _ in y_big]
    random_auc = roc_auc_rank(y_big, s_big)
    assert 0.4 <= random_auc <= 0.6, f"random AUC should be ~0.5, got {random_auc}"
    # cross-check rank formula against threshold-sweep trapezoid on the big data
    _, sweep_auc = roc_curve_sweep(y_big, s_big)
    assert abs(random_auc - sweep_auc) < 1e-9, "rank AUC and sweep AUC must agree"
    print(f"  AUC perfect={perfect:.4f} inverted={inverted:.4f} tied={tied:.4f}")
    print(f"  AUC random(400 samples)={random_auc:.4f} (sweep cross-check {sweep_auc:.4f})")
    print("[OK] exercise_2 — roc_auc_from_scratch: perfect=1.0, random~0.5, inverted=0.0")


# ------------------------------------------------------------ exercise 3 --
def stratified_kfold(y, k=5, seed=42):
    """Per-class shuffle, then round-robin deal into k folds."""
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


def exercise_3():
    rng = random.Random(42)
    # imbalanced labels: 90 class-0, 10 class-1
    y = [0] * 90 + [1] * 10
    rng.shuffle(y)
    k = 5
    splits = stratified_kfold(y, k=k)
    assert len(splits) == k
    seen = []
    for f, (train, val) in enumerate(splits):
        assert len(val) == 20, f"fold {f} size {len(val)} != 20"
        assert not (set(train) & set(val)), "train/test overlap"
        assert len(train) + len(val) == len(y)
        n_pos_val = sum(y[i] for i in val)
        assert n_pos_val == 2, f"fold {f} minority count {n_pos_val} != 2 (stratification)"
        seen.extend(val)
        print(f"  fold {f}: train={len(train)} val={len(val)} val_positives={n_pos_val}")
    assert sorted(seen) == list(range(len(y))), "each point must validate exactly once"
    # non-stratified random split can concentrate the minority: show the contrast
    idx = list(range(len(y)))
    rng2 = random.Random(42)
    rng2.shuffle(idx)
    naive_counts = [sum(y[i] for i in idx[f * 20:(f + 1) * 20]) for f in range(k)]
    print(f"  naive random fold positive counts: {naive_counts}")
    print("[OK] exercise_3 — kfold_cv: stratified folds equal-sized, balanced, no overlap")


# ------------------------------------------------------------ exercise 4 --
def pr_auc(y_true, y_scores):
    """Average precision: sum over thresholds of (R_n - R_{n-1}) * P_n."""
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


def exercise_4():
    rng = random.Random(42)
    n_neg, n_pos = 990, 10  # 1% positives: heavily imbalanced
    y = [0] * n_neg + [1] * n_pos
    # weak-but-real signal: positives score a bit higher on average,
    # with heavy overlap so many negatives still outrank many positives
    scores = [rng.gauss(0.0, 1.0) for _ in range(n_neg)] + \
             [rng.gauss(1.0, 1.0) for _ in range(n_pos)]
    roc = roc_auc_rank(y, scores)
    pr = pr_auc(y, scores)
    baseline_pr = n_pos / len(y)
    print(f"  positives: {n_pos}/{len(y)} ({baseline_pr:.3%})")
    print(f"  ROC-AUC = {roc:.4f}")
    print(f"  PR-AUC  = {pr:.4f} (random baseline = {baseline_pr:.4f})")
    assert roc > 0.75, f"ROC-AUC should look decent, got {roc:.4f}"
    assert pr < 0.3, f"PR-AUC should expose the weakness, got {pr:.4f}"
    assert roc - pr > 0.4, "ROC vs PR contrast must be large on imbalanced data"
    assert pr > baseline_pr, "model should still beat the random PR baseline"
    # perfect separation: both metrics reach 1.0
    y_small = [0] * 90 + [1] * 10
    s_perfect = [0.1] * 90 + [0.9] * 10
    assert abs(roc_auc_rank(y_small, s_perfect) - 1.0) < 1e-12
    assert abs(pr_auc(y_small, s_perfect) - 1.0) < 1e-12
    print("[OK] exercise_4 — pr_vs_roc_imbalance: ROC-AUC high while PR-AUC stays low")


def main():
    exercise_1()
    exercise_2()
    exercise_3()
    exercise_4()
    print("[PASS] All 4/4 exercises passed successfully.")


if __name__ == "__main__":
    main()