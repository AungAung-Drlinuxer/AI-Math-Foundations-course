# Module 04 — Solutions

အောက်ပါ output များသည် `python3 modules/04_information_and_loss/lab.py` ၏ တကယ် run ရလဒ်များ ဖြစ်သည်။

## Exercise 1 — entropy_bits

```python
def H_bits(ps):
    return -sum(p * math.log2(p) for p in ps if p > 0) + 0.0

assert abs(H_bits([0.5, 0.5]) - 1.0) < 1e-12
assert abs(H_bits([0.25] * 4) - 2.0) < 1e-12
assert abs(H_bits([0.125] * 8) - 3.0) < 1e-12
assert abs(H_bits([1.0]) - 0.0) < 1e-12
assert abs(H_bits([0.9, 0.1]) - 0.468996) < 1e-5
```

Run ရလဒ် —

```
H(fair coin) = 1.000000 bits; H(uniform 4) = 2.000000 bits
H(deterministic) = 0.000000 bits; H(0.9, 0.1) = 0.468996 bits
```

## Exercise 2 — cross_entropy_and_kl

```python
p, q = [0.5, 0.25, 0.25], [0.4, 0.4, 0.2]
ce = -sum(pi * math.log2(qi) for pi, qi in zip(p, q) if pi > 0) + 0.0
h = H_bits(p)
kl = sum(pi * math.log2(pi / qi) for pi, qi in zip(p, q) if pi > 0) + 0.0
assert abs(ce - 1.5719280948873622) < 1e-9
assert abs(h - 1.5) < 1e-12
assert abs((ce - h) - kl) < 1e-12
assert kl >= 0
```

Run ရလဒ် —

```
p=[0.5, 0.25, 0.25], q=[0.4, 0.4, 0.2]: H(p) = 1.5, CE(p,q) = 1.571928, KL = 0.071928
CE − H = 0.071928 == KL = 0.071928 (tolerance 1e-12); KL ≥ 0 ✓
```

## Exercise 3 — perplexity

```python
def H_nats(ps):
    return -sum(p * math.log(p) for p in ps if p > 0) + 0.0

assert abs(math.exp(H_nats([0.5, 0.5])) - 2.0) < 1e-12
assert abs(math.exp(H_nats([0.25] * 4)) - 4.0) < 1e-12
assert abs(2 ** H_bits([0.5, 0.25, 0.25]) - 2 ** 1.5) < 1e-12
assert abs(math.exp(H_nats([0.125] * 8)) - 8.0) < 1e-12
```

Run ရလဒ် —

```
exp(H_nats([0.5,0.5])) = 2.000000; exp(H_nats(uniform 4)) = 4.000000
2^H_bits([0.5,0.25,0.25]) = 2.828427; perplexity(uniform 8) = 8.000000
```

## Exercise 4 — softmax_gradient

```python
z = [2.0, 1.0, 0.1]
y = [0, 1, 0]
m = max(z)
e = [math.exp(v - m) for v in z]
s = sum(e)
p = [x / s for x in e]
grad = [pi - yi for pi, yi in zip(p, y)]
assert abs(sum(p) - 1.0) < 1e-12
assert abs(p[0] - 0.659) < 1e-3 and abs(p[1] - 0.242) < 1e-3 and abs(p[2] - 0.099) < 1e-3
assert abs(grad[1] + 0.758) < 1e-3
assert abs(sum(grad)) < 1e-12
```

Run ရလဒ် —

```
softmax([2, 1, 0.1]) = [0.659001, 0.242433, 0.098566]
grad p − y (y = [0,1,0]) = [0.659001, -0.757567, 0.098566]; sum = 0.00e+00
NLL = −log p[1] = 1.417030
```
