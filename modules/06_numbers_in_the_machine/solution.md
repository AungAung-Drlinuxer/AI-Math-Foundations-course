# Module 06 — Solutions

အောက်ပါ output များသည် `python3 modules/06_numbers_in_the_machine/lab.py` ၏ တကယ် run ရလဒ်များ ဖြစ်သည်။

## Exercise 1 — shape_rules

```python
def broadcast_shapes(a, b):
    n = max(len(a), len(b))
    a = (1,) * (n - len(a)) + tuple(a)
    b = (1,) * (n - len(b)) + tuple(b)
    out = []
    for x, y in zip(a, b):
        if x != y and x != 1 and y != 1:
            raise ValueError(f"cannot broadcast {a} and {b}")
        out.append(max(x, y))
    return tuple(out)
```

Run ရလဒ် —

```
broadcast (2,3) + (3,) → (2,3); (2,1) + (1,3) → (2,3); (4,1,5) + (1,3,5) → (4,3,5)
matmul (2,3) × (3,4) → (2,4); (5,2,3) × (3,4) → (5,2,4); (2,3) × (2,4) → error
rank/shape: () rank 0 · (5,) rank 1 · (2,3) rank 2 · (2,3,4) rank 3, 24 elements
```

## Exercise 2 — stable_softmax

```python
def stable_softmax(z):
    m = max(z)
    e = [math.exp(v - m) for v in z]
    s = sum(e)
    return [x / s for x in e]

p = stable_softmax([1000.0, 999.0, 998.0])
assert abs(sum(p) - 1.0) < 1e-12
assert abs(p[0] - 0.6652) < 1e-3 and abs(p[1] - 0.2447) < 1e-3 and abs(p[2] - 0.0900) < 1e-3
```

Run ရလဒ် —

```
naive softmax overflowed: True; stable softmax([1000, 999, 998]) = [0.665241, 0.244728, 0.090031]
sum = 1.000000000000 — distribution shares the same ordering as the logits, shifted so max = 1
```

## Exercise 3 — logsumexp_identity

```python
def logsumexp(z):
    m = max(z)
    return m + math.log(sum(math.exp(v - m) for v in z))

z = [1000.0, 999.0, 998.0]
lse = logsumexp(z)
assert abs(lse - (1000 + math.log(1 + math.exp(-1) + math.exp(-2)))) < 1e-9
logp = [v - lse for v in z]
assert abs(sum(math.exp(lp) for lp in logp) - 1.0) < 1e-12
```

Run ရလဒ် —

```
logsumexp([1000, 999, 998]) = 1000.407606 = 1000 + ln(1 + e⁻¹ + e⁻²) = 1000.407606
log-softmax = [-0.407606, -1.407606, -2.407606]; exp → [0.665241, 0.244728, 0.090031]
```

## Exercise 4 — kahan_sum

```python
total = 0.0
comp = 0.0
for _ in range(1_000_000):
    y = 0.1 - comp
    t = total + y
    comp = (t - total) - y
    total = t
assert abs(total - 100000.0) < 1e-12
```

Run ရလဒ် —

```
sum of 0.1 × 1000000: naive = 100000.00000133288 (error 1.333e-06)
Kahan = 100000.0 (error 0.000e+00); math.fsum = 100000.0 (error 0.000e+00)
```
