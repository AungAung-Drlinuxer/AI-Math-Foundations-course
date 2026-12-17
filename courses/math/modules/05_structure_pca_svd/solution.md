# Module 05 — Solutions

အောက်ပါ output များသည် `python3 modules/05_structure_pca_svd/lab.py` ၏ တကယ် run ရလဒ်များ ဖြစ်သည်။

## Exercise 1 — center_and_covariance

```python
data = [(1, 2), (3, 4), (5, 7), (7, 8)]
n = len(data)
xs = [p[0] for p in data]; ys = [p[1] for p in data]
mx, my = mean(xs), mean(ys)
cxx = sum((x - mx) ** 2 for x in xs) / (n - 1)
cyy = sum((y - my) ** 2 for y in ys) / (n - 1)
cxy = sum((x - mx) * (y - my) for x, y in data) / (n - 1)
assert abs(mx - 4.0) < 1e-12 and abs(my - 5.25) < 1e-12
assert abs(cxx - 20 / 3) < 1e-12 and abs(cyy - 22.75 / 3) < 1e-12 and abs(cxy - 7.0) < 1e-12
```

Run ရလဒ် —

```
mean = (4.0, 5.25); cov = [[6.6667, 7.0000], [7.0000, 7.5833]] (sym, diag > 0)
correlation = 0.984495 (strong positive)
```

## Exercise 2 — power_iteration

```python
A = [[4.0, 1.0], [1.0, 3.0]]
v = [1.0, 0.0]
for _ in range(200):
    w = matvec(A, v)
    norm = math.hypot(*w)
    v = [x / norm for x in w]
    lam = sum(v[i] * matvec(A, v)[i] for i in range(2))
exact = (7 + math.sqrt(5)) / 2
assert abs(lam - exact) < 1e-6
```

Run ရလဒ် —

```
dominant eigenvalue = 4.618034 (exact (7+√5)/2 = 4.618034), v = [0.850651, 0.525731]
trace check: λ1 + λ2 = 7.000000 = 7; A v = λ v ✓
```

## Exercise 3 — pca_projection

```python
C = [[cxx, cxy], [cxy, cyy]]
v = [1.0, 0.0]
for _ in range(200):
    w = matvec(C, v)
    norm = math.hypot(*w)
    v = [x / norm for x in w]
lam1 = sum(v[i] * matvec(C, v)[i] for i in range(2))
total = cxx + cyy
ratio = lam1 / total
assert ratio > 0.80
```

Run ရလဒ် —

```
PC1 direction = [0.683617, 0.729841] ; λ1 = 14.139989, total variance = 14.250000
projected variance = 14.139989 → 99.23% of total (> 80%)
```

## Exercise 4 — svd_rank_one

```python
u = [1.0, 2.0]
v = [3.0, 1.0]
A = [[u[i] * v[j] for j in range(2)] for i in range(2)]
assert abs(A[0][0] * A[1][1] - A[0][1] * A[1][0]) < 1e-12
# power iteration on AᵀA gives w (≈ v / ‖v‖) and σ1 = √50
sigma1 = math.sqrt(sum(w[i] * matvec(AtA, w)[i] for i in range(2)))
assert abs(sigma1 - math.sqrt(50)) < 1e-6
rec = [[sigma1 * (matvec(A, w)[i] / sigma1) * w[j] for j in range(2)] for i in range(2)]
err = math.sqrt(sum((A[i][j] - rec[i][j]) ** 2 for i in range(2) for j in range(2)))
assert err < 1e-9
```

Run ရလဒ် —

```
A = u vᵀ = [[3.0, 1.0], [6.0, 2.0]]; rank = 1 (det = 0); σ1 = 7.071068 (= √50), σ2 = 0
rank-1 reconstruction error = 9.93e-16 (exact)
```
