# Module 03 — Solutions

အောက်ပါ output များသည် `python3 modules/03_uncertainty_and_evidence/lab.py` ၏ တကယ် run ရလဒ်များ ဖြစ်သည်။

## Exercise 1 — categorical_expectation

```python
p = [0.2, 0.5, 0.3]
assert abs(sum(p) - 1.0) < 1e-12
values = [0, 1, 2]
mean = sum(x * pi for x, pi in zip(values, p))
second = sum(x * x * pi for x, pi in zip(values, p))
var = second - mean * mean
assert abs(mean - 1.1) < 1e-12
assert abs(second - 1.7) < 1e-12
assert abs(var - 0.49) < 1e-12
lam = 3.0
pmf = [math.exp(-lam) * lam ** k / math.factorial(k) for k in range(0, 30)]
assert abs(sum(pmf) - 1.0) < 1e-9
```

Run ရလဒ် —

```
categorical: sum = 1.0, E[X] = 1.1, E[X²] = 1.7, Var = 0.48999999999999977
Poisson(3): Σ pmf = 1.0000000000, mean = 3.000000, var = 3.000000
```

## Exercise 2 — bayes_posterior

```python
prior, sens, spec = 0.01, 0.95, 0.95
fpr = 1 - spec
p_pos = sens * prior + fpr * (1 - prior)
post = sens * prior / p_pos
assert abs(p_pos - 0.059) < 1e-12
assert abs(post - 0.16101694915254236) < 1e-9
print(f"P(+) = {p_pos:.4f}, P(disease | +) = {post:.6f} (≈ 0.1610)")
```

Run ရလဒ် —

```
P(+) = 0.0590, P(disease | +) = 0.161017 (≈ 0.1610)
```

## Exercise 3 — monty_hall_enumeration

```python
wins_stay = wins_switch = total = 0
for car in range(3):
    for choice in range(3):
        goat_doors = [d for d in range(3) if d != choice and d != car]
        open_door = goat_doors[0] if goat_doors else (choice + 1) % 3
        switch = [d for d in range(3) if d != choice and d != open_door][0]
        total += 1
        wins_stay += (choice == car)
        wins_switch += (switch == car)
assert total == 9 and wins_stay == 3 and wins_switch == 6
assert abs(wins_switch / total - 2 / 3) < 1e-12
```

Run ရလဒ် —

```
(car, choice) pairs = 9; stay wins = 3/9 = 1/3; switch wins = 6/9 = 2/3
```

## Exercise 4 — inverse_cdf_sampling

```python
rng = random.Random(42)
n = 4000
samples = [-math.log(1 - rng.random()) for _ in range(n)]
mean = sum(samples) / n
second = sum(s * s for s in samples) / n
var = second - mean * mean
assert abs(mean - 1.0) < 0.1 and abs(var - 1.0) < 0.2
p_gt2 = sum(1 for s in samples if s > 2) / n
assert abs(p_gt2 - math.exp(-2)) < 0.03
```

Run ရလဒ် —

```
exponential(1) via −ln(1 − u): n = 4000, mean = 1.0122, var = 1.0564 (true 1.0)
Monte Carlo P(X > 2) = 0.1288 (true e^-2 = 0.1353)
```
