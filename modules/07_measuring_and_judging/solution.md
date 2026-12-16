# Module 07 — Solutions

အောက်ပါ output များသည် `python3 modules/07_measuring_and_judging/lab.py` ၏ တကယ် run ရလဒ်များ ဖြစ်သည်။

## Exercise 1 — distance_metrics

```python
x, y = (1, 2), (4, 6)
l1 = sum(abs(a - b) for a, b in zip(x, y))
l2 = math.sqrt(sum((a - b) ** 2 for a, b in zip(x, y)))
linf = max(abs(a - b) for a, b in zip(x, y))
cos = dot(x, y) / (norm(x) * norm(y))
assert l1 == 7 and abs(l2 - 5.0) < 1e-12 and linf == 4
assert abs(cos - 0.99228) < 1e-3
```

Run ရလဒ် —

```
x=(1, 2), y=(4, 6): L1 = 7, L2 = 5.0, L∞ = 4, cosine = 0.992278
scaled by 2: L1 = 14, L2 = 10.0 (homogeneous); cosine unchanged = 0.992278
```

## Exercise 2 — correlation_pearson_spearman

```python
xs = [1, 2, 3, 4, 5]
lin = [2 * v + 1 for v in xs]
assert abs(pearson(xs, lin) - 1.0) < 1e-12
cube = [v ** 3 for v in xs]
r_p = pearson(xs, cube)
r_s = pearson(ranks(xs), ranks(cube))
assert abs(r_s - 1.0) < 1e-12
assert abs(r_p - 0.943118) < 1e-5
```

Run ရလဒ် —

```
y = 2x + 1: Pearson = 1.000000
y = x³: Pearson = 0.943118 (linear only 0.943), Spearman = 1.000000 (perfectly monotone)
```

## Exercise 3 — spread_and_zscore

```python
d = [2, 4, 4, 4, 5, 5, 7, 9]
n = len(d)
m = sum(d) / n
pvar = sum((v - m) ** 2 for v in d) / n
svar = sum((v - m) ** 2 for v in d) / (n - 1)
z = [(v - m) / math.sqrt(pvar) for v in d]
assert abs(m - 5.0) < 1e-12 and abs(pvar - 4.0) < 1e-12
assert abs(svar - 4.571428571428571) < 1e-9
assert abs(sum(z)) < 1e-12
```

Run ရလဒ် —

```
data = [2, 4, 4, 4, 5, 5, 7, 9]: mean = 5.0, median = 4.5, pop var = 4.0 (sd 2.0), sample var = 4.571429
z-scores = [-1.5, -0.5, -0.5, -0.5, 0.0, 0.0, 1.0, 2.0]; Σz = 0.00e+00, mean(z²) = 1.0
```

## Exercise 4 — convexity_and_jensen

```python
def f(x): return x * x
def g(x): return x ** 3
assert f(1) - 2 * f(0) + f(-1) > 0
assert g(0) - 2 * g(-1) + g(-2) < 0
xs = [1.0, 3.0]
assert f(sum(xs) / len(xs)) <= sum(f(v) for v in xs) / len(xs)
```

Run ရလဒ် —

```
f(x)=x²: second difference at 0 → 2 > 0 (convex); g(x)=x³: second difference at −1 → −6 < 0 (not convex)
Jensen for x² on [1, 3]: f(mean) = 4.0 ≤ mean(f) = 5.0
```
