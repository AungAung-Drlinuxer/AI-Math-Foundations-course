#!/usr/bin/env python3
"""Lab 10 — Feature Engineering: encoding/scaling, leakage, binning, imputation.

Standard library only. Deterministic via random.Random(42).
Run: python3 modules/10_feature_engineering/lab.py
"""
import math
import random


def one_hot_encode(values):
    categories = sorted(set(values))
    cat_to_idx = {cat: i for i, cat in enumerate(categories)}
    encoded = []
    for v in values:
        row = [0] * len(categories)
        row[cat_to_idx[v]] = 1
        encoded.append(row)
    return encoded, categories


def min_max_scale(values, min_val=None, max_val=None):
    if min_val is None:
        min_val = min(values)
    if max_val is None:
        max_val = max(values)
    if max_val == min_val:
        return [0.0] * len(values)
    return [(v - min_val) / (max_val - min_val) for v in values]


def standardize(values, mean=None, std=None):
    n = len(values)
    if mean is None:
        mean = sum(values) / n
    if std is None:
        variance = sum((v - mean) ** 2 for v in values) / n
        std = math.sqrt(variance) if variance > 0 else 1.0
    return [(v - mean) / std for v in values]


def quantile_bins(values, n_bins=4):
    """Equal-frequency bins: each bin gets ~len(values)/n_bins points."""
    n = len(values)
    ranked = sorted(range(n), key=lambda i: values[i])
    bins = [0] * n
    for rank, idx in enumerate(ranked):
        bins[idx] = min(rank * n_bins // n, n_bins - 1)
    return bins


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


def exercise_1():
    colors = ["red", "blue", "green", "red", "blue"]
    encoded, categories = one_hot_encode(colors)
    assert categories == ["blue", "green", "red"], "categories must be sorted"
    assert encoded[0] == [0, 0, 1], "red must map to [0,0,1] under sorted categories"
    assert all(sum(row) == 1 for row in encoded), "exactly one hot bit per row"

    values = [10.0, 20.0, 30.0, 40.0, 50.0]
    scaled = min_max_scale(values)
    expected = [0.0, 0.25, 0.5, 0.75, 1.0]
    assert all(abs(a - b) < 1e-12 for a, b in zip(scaled, expected)), (
        "min-max of 10..50 step 10 must be 0, .25, .5, .75, 1"
    )

    z = standardize(values)
    mean_z = sum(z) / len(z)
    var_z = sum(v * v for v in z) / len(z)
    assert abs(mean_z) < 1e-12, "standardized mean must be 0"
    assert abs(var_z - 1.0) < 1e-12, "standardized variance must be 1"
    # hand check: mean=30, population std=sqrt(200)
    assert abs(z[0] - (10.0 - 30.0) / math.sqrt(200.0)) < 1e-12

    print(f"  one-hot categories: {categories}, red -> {encoded[0]}")
    print(f"  min-max: {scaled}")
    print(f"  z-scores: {[round(v, 4) for v in z]} (mean={mean_z:.1f}, std=1.0)")
    print("[OK] exercise_1 — onehot_and_scaling: one-hot bits and hand-computed scaling values verified")


def exercise_2():
    # Category 'rare' appears once; its single target value is an outlier.
    cats = ["common"] * 8 + ["rare"]
    targets = [0.0] * 8 + [100.0]
    global_mean = sum(targets) / len(targets)

    # Naive target encoding: each row's own target is inside its category mean.
    stats = {}
    for c, t in zip(cats, targets):
        s, n = stats.get(c, (0.0, 0))
        stats[c] = (s + t, n + 1)
    naive_map = {c: s / n for c, (s, n) in stats.items()}
    naive = [naive_map[c] for c in cats]

    # Leave-fold target encoding: 3 folds; category stats come only from
    # the rows OUTSIDE the row's own fold.
    n = len(cats)
    fold_of = [i % 3 for i in range(n)]
    fold_stats = {}
    for i, (c, t) in enumerate(zip(cats, targets)):
        s, cnt = fold_stats.get(fold_of[i], {}).get(c, (0.0, 0))
        fold_stats.setdefault(fold_of[i], {})[c] = (s + t, cnt + 1)
    total_stats = {}
    for c, (s, cnt) in stats.items():
        total_stats[c] = (s, cnt)
    leave_fold = []
    for i, c in enumerate(cats):
        f = fold_of[i]
        fs, fc = fold_stats.get(f, {}).get(c, (0.0, 0))
        ts, tc = total_stats.get(c, (0.0, 0))
        out_s, out_c = ts - fs, tc - fc
        leave_fold.append(out_s / out_c if out_c > 0 else global_mean)

    # The rare row (index 8, fold 2) must NOT see its own 100.0 target.
    assert abs(naive[8] - 100.0) < 1e-12, "naive encoding leaks the row's own target"
    assert abs(leave_fold[8] - global_mean) < 1e-12, (
        "leave-fold must fall back to global mean when no out-of-fold data exists"
    )
    assert abs(naive[8] - leave_fold[8]) > 50.0, "leakage demo difference must be large"
    # Common rows barely change: out-of-fold mean stays near 0.
    assert max(abs(v) for v in leave_fold[:8]) < 30.0

    print(f"  global mean: {global_mean:.4f}")
    print(f"  naive encoding of rare row: {naive[8]:.4f} (own target leaked)")
    print(f"  leave-fold encoding of rare row: {leave_fold[8]:.4f} (safe fallback)")
    print("[OK] exercise_2 — target_encoding_leakage: naive leaks own target, leave-fold does not")


def exercise_3():
    rng = random.Random(42)
    ages = [round(rng.uniform(18, 80), 1) for _ in range(40)]
    bins = quantile_bins(ages, n_bins=4)
    counts = [bins.count(b) for b in range(4)]
    assert counts == [10, 10, 10, 10], f"quantile bins must be balanced, got {counts}"
    # ordering preserved: any value in a higher bin must be >= values in lower bins
    for lo in range(3):
        hi_vals = [ages[i] for i in range(40) if bins[i] == lo + 1]
        lo_vals = [ages[i] for i in range(40) if bins[i] == lo]
        assert min(hi_vals) >= max(lo_vals), "bins must respect value ordering"

    # Feature cross: bin(age) x city -> combined categorical key, then one-hot.
    cities = ["yangon", "mandalay"] * 20
    crossed = [f"agebin{b}_{c}" for b, c in zip(bins, cities)]
    enc, cats = one_hot_encode(crossed)
    assert len(cats) == 8, "4 age bins x 2 cities must give 8 crossed categories"
    assert len(enc[0]) == 8 and all(sum(row) == 1 for row in enc)

    print(f"  age range: [{min(ages)}, {max(ages)}], quantile bin counts: {counts}")
    print(f"  crossed categories ({len(cats)}): {cats}")
    print("[OK] exercise_3 — binning_and_interactions: balanced quantile bins and 8-way feature cross")


def exercise_4():
    observed = [10.0, 12.0, 14.0, 16.0, 100.0]
    values = observed + [None, None, None]
    true_mean_observed = sum(observed) / len(observed)  # 30.4

    mean_filled, mean_fill = impute_mean(values)
    assert abs(mean_fill - true_mean_observed) < 1e-12
    assert abs(sum(mean_filled) / len(mean_filled) - true_mean_observed) < 1e-12, (
        "mean imputation must preserve the downstream mean"
    )

    median_filled, median_fill = impute_median(values)
    assert median_fill == 14.0, "median of observed values must be 14"
    median_mean = sum(median_filled) / len(median_filled)
    assert median_mean < true_mean_observed, (
        "median imputation shifts the downstream mean when data is skewed"
    )

    constant_filled = [v if v is not None else 0.0 for v in values]
    constant_mean = sum(constant_filled) / len(constant_filled)
    assert abs(constant_mean - sum(observed) / len(values)) < 1e-12

    indicator = [0 if v is not None else 1 for v in values]
    assert indicator == [0, 0, 0, 0, 0, 1, 1, 1]

    print(f"  observed mean={true_mean_observed:.2f}, median={median_fill:.2f}")
    print(f"  downstream mean after mean fill:   {sum(mean_filled)/len(mean_filled):.4f}")
    print(f"  downstream mean after median fill: {median_mean:.4f}")
    print(f"  downstream mean after constant 0:  {constant_mean:.4f}")
    print("[OK] exercise_4 — missing_value_strategies: mean fill preserves mean; median/constant shift it")


def main():
    exercise_1()
    exercise_2()
    exercise_3()
    exercise_4()
    print("[PASS] All 4/4 exercises passed successfully.")


if __name__ == "__main__":
    main()
