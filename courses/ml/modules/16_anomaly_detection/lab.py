#!/usr/bin/env python3
"""Lab 16 — Anomaly Detection: Z-score/IQR, Isolation Forest, LOF, rolling-window detector.

Standard library only. Deterministic via random.Random(42).
Run from the course root:  python3 modules/16_anomaly_detection/lab.py
"""
import math
import random
import statistics


def exercise_1():
    """zscore_and_iqr_outliers — both methods flag exactly the two injected outliers."""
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

    assert z_flags == injected, f"Z-score must flag exactly {injected}, got {z_flags}"
    assert iqr_flags == injected, f"IQR must flag exactly {injected}, got {iqr_flags}"
    print(f"mean={mean:.3f}, std={std:.3f}; Z-score flags={sorted(z_flags)}")
    print(f"Q1={q1:.3f}, Q3={q3:.3f}, IQR={iqr:.3f}, bounds=[{lower:.3f}, {upper:.3f}]")
    print(f"IQR flags={sorted(iqr_flags)}")
    print("[OK] exercise_1 — zscore_and_iqr_outliers: both methods catch the injected anomalies")


def exercise_2():
    """isolation_forest_tiny — random isolation trees; anomalies get shorter paths, higher scores."""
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

    normal_scores = scores[:20]
    anomaly_scores = scores[20:]
    assert min(anomaly_scores) > max(normal_scores), \
        "every anomaly must score above every normal point"
    assert all(s > 0.6 for s in anomaly_scores), "far anomalies should score near 1"
    print(f"trees={n_trees}, max_depth={max_depth}, c(n)={c:.4f}")
    print(f"normal scores: min={min(normal_scores):.4f}, max={max(normal_scores):.4f}")
    print(f"anomaly scores: {[round(s, 4) for s in anomaly_scores]}")
    print("[OK] exercise_2 — isolation_forest_tiny: anomalies rank above all normal points")


def exercise_3():
    """lof_from_scratch — k=3 local reachability density; the local outlier scores highest."""
    points = [(0.0, 0.0), (0.2, 0.0), (0.0, 0.2), (0.2, 0.2),
              (-0.2, 0.0), (0.0, -0.2), (2.0, 0.0)]
    outlier_idx = 6
    k = 3

    def dist(a, b):
        return math.sqrt((a[0] - b[0]) ** 2 + (a[1] - b[1]) ** 2)

    n = len(points)
    d = [[dist(points[i], points[j]) for j in range(n)] for i in range(n)]
    knn = []
    kdist = []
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
    assert lof[outlier_idx] > 2.0, "local outlier must have LOF well above 1"
    assert lof[outlier_idx] > max(core), "local outlier must outrank every core point"
    assert all(0.5 < v < 1.5 for v in core), "dense-cluster points should have LOF near 1"
    print(f"k={k}; LOF scores: {[round(v, 4) for v in lof]}")
    print(f"outlier index {outlier_idx}: LOF={lof[outlier_idx]:.4f}; core max={max(core):.4f}")
    print("[OK] exercise_3 — lof_from_scratch: local outlier detected via density ratio")


def exercise_4():
    """rolling_window_detection — window mean/std flags the injected spike, nothing else."""
    rng = random.Random(42)
    series = [100.0 + rng.uniform(-1.0, 1.0) for _ in range(60)]
    spike_idx = 40
    series[spike_idx] = 160.0
    window = 10

    flags = []
    for t in range(window, len(series)):
        past = series[t - window:t]  # current point excluded: no self-masking
        mu = statistics.mean(past)
        sigma = max(statistics.pstdev(past), 0.5)  # floor: tiny windows must not over-flag
        if abs(series[t] - mu) > 4.0 * sigma:
            flags.append(t)

    assert spike_idx in flags, "the injected spike must be detected"
    assert flags == [spike_idx], f"only the spike may be flagged, got {flags}"
    print(f"series length={len(series)}, window={window}, spike at t={spike_idx} (value 160.0)")
    print(f"flagged indices: {flags}")
    print("[OK] exercise_4 — rolling_window_detection: spike detected with zero false alarms")


def main():
    exercise_1()
    exercise_2()
    exercise_3()
    exercise_4()
    print("[PASS] All 4/4 exercises passed successfully.")


if __name__ == "__main__":
    main()
