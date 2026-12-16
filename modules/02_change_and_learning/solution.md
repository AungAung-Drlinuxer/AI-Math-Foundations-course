# Module 02 — Solutions

အောက်ပါ output များသည် `python3 modules/02_change_and_learning/lab.py` ၏ တကယ် run ရလဒ်များ ဖြစ်သည်။

## Exercise 1 — numeric_derivative

```python
import math

def f_square(x):
    return x * x

def sigmoid(x):
    return 1.0 / (1.0 + math.exp(-x))

def central(f, x, h=1e-5):
    return (f(x + h) - f(x - h)) / (2 * h)

d_square = central(f_square, 3.0)
d_sig = central(sigmoid, 0.0)
assert abs(d_square - 6.0) < 1e-6
assert abs(d_sig - 0.25) < 1e-6
print(f"numeric d(x²)/dx at 3 = {d_square:.8f} (exact 6)")
print(f"numeric sigmoid'(0)   = {d_sig:.8f} (exact 0.25)")
```

Run ရလဒ် —

```
numeric d(x²)/dx at 3 = 6.00000000 (exact 6)
numeric sigmoid'(0)   = 0.25000000 (exact 0.25)
```

## Exercise 2 — chain_rule_graph

```python
class Value:
    def __init__(self, data):
        self.data = float(data)
        self.grad = 0.0
        self._prev = ()
        self._back = None

    def __add__(self, other):
        other = other if isinstance(other, Value) else Value(other)
        out = Value(self.data + other.data)

        def back():
            self.grad += out.grad
            other.grad += out.grad
        out._prev = (self, other)
        out._back = back
        return out

    def __mul__(self, other):
        other = other if isinstance(other, Value) else Value(other)
        out = Value(self.data * other.data)

        def back():
            self.grad += other.data * out.grad
            other.grad += self.data * out.grad
        out._prev = (self, other)
        out._back = back
        return out

    def backward(self):
        order, seen = [], set()
        def visit(v):
            if id(v) in seen:
                return
            seen.add(id(v))
            for p in v._prev:
                visit(p)
            order.append(v)
        visit(self)
        self.grad = 1.0
        for v in reversed(order):
            if v._back is not None:
                v._back()

x = Value(3.0)
u = x * 2 + 1
L = u * u
L.backward()
assert L.data == 49.0 and abs(u.data - 7.0) < 1e-12
assert abs(x.grad - 28.0) < 1e-9
print(f"forward: u = {u.data}, L = {L.data};  backward: dL/dx = {x.grad} (= 4u)")
```

Run ရလဒ် —

```
forward: u = 7.0, L = 49.0;  backward: dL/dx = 28.0 (= 4u)
```

## Exercise 3 — descent_to_minimum

```python
def f(x):
    return (x - 3.0) ** 2

def grad(x):
    return 2 * (x - 3.0)

x, lr = 0.0, 0.1
for step in range(60):
    x -= lr * grad(x)
assert abs(x - 3.0) < 1e-3
print(f"after 60 steps x = {x:.10f}")
```

Run ရလဒ် —

```
steps (step, x, f(x)): [(1, 0.6, 5.76), (5, 2.01696, 0.966368), (10, 2.677877, 0.103763), (20, 2.965412, 0.001196), (40, 2.999601, 0.0), (60, 2.999995, 0.0)]
after 60 steps x = 2.9999954025
```

## Exercise 4 — momentum_step

```python
beta, lr, grad = 0.9, 0.1, 2.0
theta, v = 0.0, 0.0
for step in range(2):
    v = beta * v + grad
    theta -= lr * v
    print(step + 1, round(v, 6), round(theta, 6))
assert abs(v - 3.8) < 1e-12 and abs(theta + 0.58) < 1e-12
```

Run ရလဒ် —

```
(step, velocity, theta): [(1, 2.0, -0.2), (2, 3.8, -0.58)]
```
