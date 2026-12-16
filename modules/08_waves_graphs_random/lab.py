#!/usr/bin/env python3
"""Lab 08 — Waves, Graphs & Randomness: complex arithmetic, DFT, BFS/DFS, random-walk scaling."""
import cmath
import math
import random
from collections import deque


def exercise_1():
    z = 3 + 4j
    w = 1 - 2j
    prod = z * w
    assert abs(prod - (11 - 2j)) < 1e-12
    assert z.conjugate() == 3 - 4j
    assert abs(abs(z) - 5.0) < 1e-12
    q = z / w
    assert abs(q * w - z) < 1e-12
    assert abs(cmath.exp(1j * math.pi) + 1) < 1e-12
    # polar form: z = r e^{iθ}; magnitude multiplies, argument adds
    r, theta = abs(z), cmath.phase(z)
    assert abs(r * cmath.exp(1j * theta) - z) < 1e-12
    assert abs(abs(prod) - abs(z) * abs(w)) < 1e-12
    assert abs(cmath.phase(prod) - (cmath.phase(z) + cmath.phase(w))) < 1e-12
    print(f"(3+4j)*(1−2j) = {prod}; conjugate = {z.conjugate()}; |3+4j| = {abs(z)}")
    print(f"z/w = {q}; e^{{iπ}} + 1 = {cmath.exp(1j*math.pi)+1}")
    print(f"polar: |z| = {r}, arg(z) = {theta:.6f} rad; |z·w| = {abs(prod):.6f} = |z||w|")
    print("[OK] exercise_1 — complex_arithmetic: i² = −1; |z|; conjugate; Euler e^{iπ} = −1")


def dft(x):
    n = len(x)
    return [sum(x[j] * cmath.exp(-2j * math.pi * k * j / n) for j in range(n)) for k in range(n)]


def exercise_2():
    n = 8
    x = [math.cos(2 * math.pi * 2 * j / n) for j in range(n)]
    X = dft(x)
    mags = [abs(v) for v in X]
    assert abs(mags[2] - 4.0) < 1e-9 and abs(mags[6] - 4.0) < 1e-9
    for k in [0, 1, 3, 4, 5, 7]:
        assert mags[k] < 1e-9
    energy_t = sum(v * v for v in x)
    energy_f = sum(m * m for m in mags) / n
    assert abs(energy_t - energy_f) < 1e-12
    assert abs(energy_t - 4.0) < 1e-12
    # inverse DFT round trip
    inv = [sum(X[k] * cmath.exp(2j * math.pi * k * j / n) for k in range(n)) / n for j in range(n)]
    assert all(abs(inv[j] - x[j]) < 1e-12 for j in range(n))
    print(f"magnitudes |X[k]| = {[round(m, 6) for m in mags]} → peaks at k=2 and k=6 with value 4")
    print(f"Parseval: Σ|x|² = {energy_t:.6f}, (1/N) Σ|X|² = {energy_f:.6f}; inverse DFT restores x")
    print("[OK] exercise_2 — dft_peak: a pure tone lands on one conjugate-symmetric pair of bins")


def bfs_layers(graph, start):
    layers = {start: 0}
    q = deque([start])
    while q:
        u = q.popleft()
        for v in graph[u]:
            if v not in layers:
                layers[v] = layers[u] + 1
                q.append(v)
    return layers


def dfs(graph, start):
    seen = set()
    stack = [start]
    order = []
    while stack:
        u = stack.pop()
        if u in seen:
            continue
        seen.add(u)
        order.append(u)
        for v in graph[u]:
            if v not in seen:
                stack.append(v)
    return order


def exercise_3():
    graph = {
        "A": ["B", "C"],
        "B": ["A", "D", "E"],
        "C": ["A", "E"],
        "D": ["B", "F"],
        "E": ["B", "C", "G"],
        "F": ["D"],
        "G": ["E"],
    }
    expected = {"A": 0, "B": 1, "C": 1, "D": 2, "E": 2, "F": 3, "G": 3}
    layers = bfs_layers(graph, "A")
    assert layers == expected
    order = dfs(graph, "A")
    assert set(order) == set(graph) and order[0] == "A"
    assert len(order) == 7
    # adjacency matrix is symmetric, degree = row sum
    nodes = sorted(graph)
    A = [[1 if b in graph[a] else 0 for b in nodes] for a in nodes]
    assert all(A[i][j] == A[j][i] for i in range(7) for j in range(7))
    degrees = {a: len(graph[a]) for a in nodes}
    assert degrees["A"] == 2 and degrees["E"] == 3
    print(f"BFS layers from A: {layers}")
    print(f"DFS order (all 7 visited): {order}; degree(A) = 2, degree(E) = 3; adjacency symmetric ✓")
    print("[OK] exercise_3 — bfs_layers: BFS gives edge-count distance; DFS reaches every node")


def exercise_4():
    rng = random.Random(3)
    trials, steps = 2000, 400
    total_sq = 0
    sums = 0
    for _ in range(trials):
        pos = 0
        for _ in range(steps):
            pos += 1 if rng.random() < 0.5 else -1
        sums += pos
        total_sq += pos * pos
    msd = total_sq / trials
    assert abs(sums / trials) < 4.0                     # mean displacement ~ 0 (sd = √400 = 20 → se = 0.45)
    assert abs(msd - steps) <= 0.15 * steps             # E[S_n²] = n = 400 within 15%
    assert 0.90 < msd / steps < 1.15
    print(f"1D random walk: {trials} trials × {steps} steps → mean S_n = {sums/trials:.3f} (expect 0), mean S_n² = {msd:.2f} (expect 400, ratio {msd/steps:.4f})")
    print("[OK] exercise_4 — random_walk_scaling: E[S_n²] = n; displacement grows like √n")


def main():
    exercise_1()
    exercise_2()
    exercise_3()
    exercise_4()
    print("[PASS] All 4/4 exercises passed successfully.")


if __name__ == "__main__":
    main()
