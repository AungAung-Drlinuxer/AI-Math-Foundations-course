# Module 08 — Solutions

အောက်ပါ output များသည် `python3 modules/08_waves_graphs_random/lab.py` ၏ တကယ် run ရလဒ်များ ဖြစ်သည်။

## Exercise 1 — complex_arithmetic

```python
z, w = 3 + 4j, 1 - 2j
assert abs(z * w - (11 - 2j)) < 1e-12
assert z.conjugate() == 3 - 4j
assert abs(abs(z) - 5.0) < 1e-12
assert abs(cmath.exp(1j * math.pi) + 1) < 1e-12
```

Run ရလဒ် —

```
(3+4j)*(1−2j) = (11-2j); conjugate = (3-4j); |3+4j| = 5.0
z/w = (-1+2j); e^{iπ} + 1 = 1.2246467991473532e-16j
polar: |z| = 5.0, arg(z) = 0.927295 rad; |z·w| = 11.180340 = |z||w|
```

## Exercise 2 — dft_peak

```python
N = 8
x = [math.cos(2 * math.pi * 2 * n / N) for n in range(N)]
X = [sum(x[n] * cmath.exp(-2j * math.pi * k * n / N) for n in range(N)) for k in range(N)]
mags = [abs(v) for v in X]
assert abs(mags[2] - 4.0) < 1e-9 and abs(mags[6] - 4.0) < 1e-9
assert abs(sum(v * v for v in x) - sum(m * m for m in mags) / N) < 1e-12
```

Run ရလဒ် —

```
magnitudes |X[k]| = [0.0, 0.0, 4.0, 0.0, 0.0, 0.0, 4.0, 0.0] → peaks at k=2 and k=6 with value 4
Parseval: Σ|x|² = 4.000000, (1/N) Σ|X|² = 4.000000; inverse DFT restores x
```

## Exercise 3 — bfs_layers

```python
expected = {"A": 0, "B": 1, "C": 1, "D": 2, "E": 2, "F": 3, "G": 3}
assert bfs_layers(graph, "A") == expected
order = dfs(graph, "A")
assert set(order) == set(graph) and len(order) == 7
```

Run ရလဒ် —

```
BFS layers from A: {'A': 0, 'B': 1, 'C': 1, 'D': 2, 'E': 2, 'F': 3, 'G': 3}
DFS order (all 7 visited): ['A', 'C', 'E', 'G', 'B', 'D', 'F']; degree(A) = 2, degree(E) = 3; adjacency symmetric ✓
```

## Exercise 4 — random_walk_scaling

```python
rng = random.Random(3)
trials, steps = 2000, 400
total_sq = 0
for _ in range(trials):
    pos = 0
    for _ in range(steps):
        pos += 1 if rng.random() < 0.5 else -1
    total_sq += pos * pos
msd = total_sq / trials
assert abs(msd - steps) <= 0.15 * steps
```

Run ရလဒ် —

```
1D random walk: 2000 trials × 400 steps → mean S_n = -0.226 (expect 0), mean S_n² = 416.62 (expect 400, ratio 1.0415)
```
