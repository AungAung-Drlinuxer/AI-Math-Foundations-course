#!/usr/bin/env python3
"""Lab 09 — Unsupervised Learning: K-Means, inertia/elbow, PCA power iteration.

Standard library only. Deterministic via random.Random(42).
Run: python3 modules/09_unsupervised_learning/lab.py
"""
import math
import random


def euclidean_distance(a, b):
    return math.sqrt(sum((ai - bi) ** 2 for ai, bi in zip(a, b)))


def make_blobs(centers, n_per_cluster, spread, rng):
    data = []
    true_labels = []
    for label, (cx, cy) in enumerate(centers):
        for _ in range(n_per_cluster):
            data.append([cx + rng.gauss(0, spread), cy + rng.gauss(0, spread)])
            true_labels.append(label)
    return data, true_labels


def kmeans(data, k, rng, max_iterations=100):
    """Lloyd's algorithm: assign to nearest centroid, recompute, repeat."""
    n_features = len(data[0])
    centroids = [list(p) for p in rng.sample(data, k)]
    history = []
    assignments = []
    for _ in range(max_iterations):
        clusters = [[] for _ in range(k)]
        assignments = []
        for point in data:
            distances = [euclidean_distance(point, c) for c in centroids]
            nearest = distances.index(min(distances))
            clusters[nearest].append(point)
            assignments.append(nearest)
        inertia = sum(
            euclidean_distance(p, centroids[c]) ** 2
            for p, c in zip(data, assignments)
        )
        history.append((list(assignments), inertia))
        new_centroids = []
        for ci, cluster in enumerate(clusters):
            if not cluster:
                new_centroids.append(list(centroids[ci]))
                continue
            new_centroids.append([
                sum(p[j] for p in cluster) / len(cluster)
                for j in range(n_features)
            ])
        if all(
            euclidean_distance(old, new) < 1e-6
            for old, new in zip(centroids, new_centroids)
        ):
            centroids = new_centroids
            break
        centroids = new_centroids
    return assignments, centroids, history


def compute_inertia(data, assignments, centroids):
    return sum(
        euclidean_distance(p, centroids[c]) ** 2
        for p, c in zip(data, assignments)
    )


def covariance_2d(data):
    n = len(data)
    mx = sum(p[0] for p in data) / n
    my = sum(p[1] for p in data) / n
    centered = [[p[0] - mx, p[1] - my] for p in data]
    sxx = sum(p[0] * p[0] for p in centered) / n
    syy = sum(p[1] * p[1] for p in centered) / n
    sxy = sum(p[0] * p[1] for p in centered) / n
    return centered, [[sxx, sxy], [sxy, syy]]


def power_iteration(cov, iterations=200):
    v = [1.0, 0.0]
    for _ in range(iterations):
        w = [
            cov[0][0] * v[0] + cov[0][1] * v[1],
            cov[1][0] * v[0] + cov[1][1] * v[1],
        ]
        norm = math.sqrt(w[0] * w[0] + w[1] * w[1])
        v = [w[0] / norm, w[1] / norm]
    eigenvalue = (
        v[0] * (cov[0][0] * v[0] + cov[0][1] * v[1])
        + v[1] * (cov[1][0] * v[0] + cov[1][1] * v[1])
    )
    return v, eigenvalue


def exercise_1():
    rng = random.Random(42)
    centers = [[2.0, 2.0], [8.0, 3.0], [5.0, 8.0]]
    data, true_labels = make_blobs(centers, n_per_cluster=40, spread=0.6, rng=rng)
    assignments, centroids, history = kmeans(data, k=3, rng=random.Random(42))

    inertias = [h[1] for h in history]
    assert all(
        later <= earlier + 1e-9 for earlier, later in zip(inertias, inertias[1:])
    ), "inertia must never increase during Lloyd iterations"
    assert history[-1][0] == history[-2][0], "final assignments must be stable"

    label_to_cluster = {}
    for t, a in zip(true_labels, assignments):
        label_to_cluster.setdefault(t, set()).add(a)
    assert all(len(s) == 1 for s in label_to_cluster.values()), (
        "each true blob must land in exactly one cluster"
    )
    found = {next(iter(s)) for s in label_to_cluster.values()}
    assert len(found) == 3, "three distinct clusters must be recovered"

    print(f"  points={len(data)}, iterations={len(history)}")
    print(f"  centroids: {[[round(c, 2) for c in cent] for cent in centroids]}")
    print(f"  inertia: {inertias[0]:.2f} -> {inertias[-1]:.2f}")
    print("[OK] exercise_1 — kmeans_from_scratch: Lloyd converges, assignments stable, 3 blobs recovered")


def exercise_2():
    rng = random.Random(42)
    centers = [[2.0, 2.0], [8.0, 3.0], [5.0, 8.0]]
    data, _ = make_blobs(centers, n_per_cluster=40, spread=0.6, rng=rng)

    inertias = []
    for k in range(1, 7):
        assignments, centroids, _ = kmeans(data, k=k, rng=random.Random(42))
        inertia = compute_inertia(data, assignments, centroids)
        inertias.append(inertia)
        print(f"  K={k}: inertia={inertia:.2f}")

    assert all(
        later < earlier for earlier, later in zip(inertias, inertias[1:])
    ), "inertia must strictly decrease as K grows"

    drops = [a - b for a, b in zip(inertias, inertias[1:])]
    curvature = [drops[i] - drops[i + 1] for i in range(len(drops) - 1)]
    elbow_k = curvature.index(max(curvature)) + 2
    assert elbow_k == 3, f"elbow must be at K=3 for 3 well-separated blobs, got {elbow_k}"
    print(f"  drops: {[round(d, 2) for d in drops]}")
    print(f"  elbow detected at K={elbow_k}")
    print("[OK] exercise_2 — inertia_and_k_choice: inertia decreases with K, elbow at K=3")


def exercise_3():
    rng = random.Random(42)
    data = []
    for _ in range(200):
        t = rng.gauss(0, 3)
        data.append([t + rng.gauss(0, 0.3), 2 * t + rng.gauss(0, 0.3)])
    centered, cov = covariance_2d(data)
    v, eigenvalue = power_iteration(cov)

    direction = [1 / math.sqrt(5), 2 / math.sqrt(5)]
    alignment = abs(v[0] * direction[0] + v[1] * direction[1])
    assert alignment > 0.99, f"top eigenvector must align with (1,2), got {alignment:.4f}"

    cv = [
        cov[0][0] * v[0] + cov[0][1] * v[1],
        cov[1][0] * v[0] + cov[1][1] * v[1],
    ]
    residual = math.sqrt(sum((cv[i] - eigenvalue * v[i]) ** 2 for i in range(2)))
    assert residual < 1e-6, "Cv must equal lambda*v at convergence"

    print(f"  covariance: {[[round(c, 3) for c in row] for row in cov]}")
    print(f"  top eigenvector: [{v[0]:.4f}, {v[1]:.4f}], eigenvalue={eigenvalue:.4f}")
    print(f"  alignment with (1,2)/sqrt(5): {alignment:.4f}")
    print("[OK] exercise_3 — pca_power_iteration: top eigenvector found, Cv = lambda*v verified")


def exercise_4():
    rng = random.Random(42)
    data = []
    for _ in range(200):
        t = rng.gauss(0, 3)
        data.append([t + rng.gauss(0, 0.3), 2 * t + rng.gauss(0, 0.3)])
    centered, cov = covariance_2d(data)
    v, eigenvalue = power_iteration(cov)

    total_variance = sum(p[0] ** 2 + p[1] ** 2 for p in centered)
    projections = [p[0] * v[0] + p[1] * v[1] for p in centered]
    retained = sum(t * t for t in projections) / total_variance
    assert retained >= 0.90, f"1D projection must retain >= 90% variance, got {retained:.4f}"

    trace = cov[0][0] + cov[1][1]
    eigen_ratio = eigenvalue / trace
    assert abs(retained - eigen_ratio) < 1e-6, (
        "retained variance must equal lambda_1 / (lambda_1 + lambda_2)"
    )
    print(f"  total variance={total_variance:.2f}, retained={retained * 100:.2f}%")
    print(f"  eigenvalue ratio check: {eigen_ratio:.6f}")
    print("[OK] exercise_4 — variance_explained: 1D projection retains >= 90% variance on correlated data")


def main():
    exercise_1()
    exercise_2()
    exercise_3()
    exercise_4()
    print("[PASS] All 4/4 exercises passed successfully.")


if __name__ == "__main__":
    main()
