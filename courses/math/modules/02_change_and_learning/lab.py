#!/usr/bin/env python3
"""Lab 02 — Change & Learning: derivatives, a tiny autograd graph, descent, momentum."""
import math


def exercise_1():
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
    print("[OK] exercise_1 — numeric_derivative: central difference matches calculus")


def exercise_2():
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

        __rmul__ = __mul__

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
    u = x * 2 + 1          # u = 2x + 1
    L = u * u              # L = u²
    L.backward()
    assert L.data == 49.0 and abs(u.data - 7.0) < 1e-12
    assert abs(x.grad - 28.0) < 1e-9
    print(f"forward: u = {u.data}, L = {L.data};  backward: dL/dx = {x.grad} (= 4u)")
    print("[OK] exercise_2 — chain_rule_graph: reverse-mode autodiff on a two-op graph")


def exercise_3():
    def f(x):
        return (x - 3.0) ** 2

    def grad(x):
        return 2 * (x - 3.0)

    x, lr = 0.0, 0.1
    history = []
    for step in range(60):
        x -= lr * grad(x)
        if step in (0, 4, 9, 19, 39, 59):
            history.append((step + 1, round(x, 6), round(f(x), 6)))
    assert abs(x - 3.0) < 1e-3
    print("steps (step, x, f(x)):", history)
    print(f"after 60 steps x = {x:.10f}")
    print("[OK] exercise_3 — descent_to_minimum: θ ← θ − η∇f reaches x = 3")


def exercise_4():
    beta, lr, grad = 0.9, 0.1, 2.0
    theta, v = 0.0, 0.0
    trace = []
    for step in range(2):
        v = beta * v + grad
        theta -= lr * v
        trace.append((step + 1, round(v, 6), round(theta, 6)))
    assert abs(trace[0][1] - 2.0) < 1e-12 and abs(trace[0][2] + 0.2) < 1e-12
    assert abs(trace[1][1] - 3.8) < 1e-12 and abs(trace[1][2] + 0.58) < 1e-12
    print("(step, velocity, theta):", trace)
    print("[OK] exercise_4 — momentum_step: two hand-checked steps of v ← βv + g")


def main():
    exercise_1()
    exercise_2()
    exercise_3()
    exercise_4()
    print("[PASS] All 4/4 exercises passed successfully.")


if __name__ == "__main__":
    main()
