#!/usr/bin/env python3
"""Lab 06 — Numbers in the Machine: tensor shapes, broadcasting, stable softmax, Kahan sum."""
import math
import sys


def broadcast_shapes(a, b):
    """NumPy broadcasting: right-align shapes, a dimension of 1 stretches to match."""
    n = max(len(a), len(b))
    a = (1,) * (n - len(a)) + tuple(a)
    b = (1,) * (n - len(b)) + tuple(b)
    out = []
    for x, y in zip(a, b):
        if x != y and x != 1 and y != 1:
            raise ValueError(f"cannot broadcast {a} and {b}")
        out.append(max(x, y))
    return tuple(out)


def matmul_shape(a, b):
    if a[-1] != b[-2]:
        raise ValueError(f"cannot multiply {a} by {b}")
    return a[:-1] + b[-2 + 1:]


def exercise_1():
    assert len(()) == 0                                  # rank 0 — scalar
    assert len((5,)) == 1                                # rank 1 — vector
    assert len((2, 3)) == 2                              # rank 2 — matrix
    assert len((2, 3, 4)) == 3                           # rank 3 — tensor
    assert broadcast_shapes((2, 3), (3,)) == (2, 3)      # right-aligned
    assert broadcast_shapes((2, 1), (1, 3)) == (2, 3)
    assert broadcast_shapes((4, 1, 5), (1, 3, 5)) == (4, 3, 5)
    assert broadcast_shapes((), (2, 3)) == (2, 3)        # scalar broadcasts
    assert matmul_shape((2, 3), (3, 4)) == (2, 4)
    assert matmul_shape((5, 2, 3), (3, 4)) == (5, 2, 4)  # batch of matrices
    assert 2 * 3 * 4 == 24                               # element count = product of shape
    try:
        broadcast_shapes((2, 3), (2, 4))
        raise AssertionError("should not broadcast")
    except ValueError:
        pass
    try:
        matmul_shape((2, 3), (4, 5))
        raise AssertionError("should not multiply")
    except ValueError:
        pass
    print("broadcast (2,3) + (3,) → (2,3); (2,1) + (1,3) → (2,3); (4,1,5) + (1,3,5) → (4,3,5)")
    print("matmul (2,3) × (3,4) → (2,4); (5,2,3) × (3,4) → (5,2,4); (2,3) × (2,4) → error")
    print("rank/shape: () rank 0 · (5,) rank 1 · (2,3) rank 2 · (2,3,4) rank 3, 24 elements")
    print("[OK] exercise_1 — shape_rules: right-aligned broadcasting and matmul shape rules")


def exercise_2():
    def naive_softmax(z):
        e = [math.exp(v) for v in z]
        s = sum(e)
        return [x / s for x in e]

    def stable_softmax(z):
        m = max(z)
        e = [math.exp(v - m) for v in z]
        s = sum(e)
        return [x / s for x in e]

    overflow = False
    try:
        naive_softmax([1000.0, 999.0, 998.0])
    except OverflowError:
        overflow = True
    assert overflow
    p = stable_softmax([1000.0, 999.0, 998.0])
    assert abs(sum(p) - 1.0) < 1e-12
    assert abs(p[0] - 0.6652) < 1e-3 and abs(p[1] - 0.2447) < 1e-3 and abs(p[2] - 0.0900) < 1e-3
    assert abs(p[0] - 0.6652409558) < 1e-9
    print(f"naive softmax overflowed: {overflow}; stable softmax([1000, 999, 998]) = {[round(x, 6) for x in p]}")
    print(f"sum = {sum(p):.12f} — distribution shares the same ordering as the logits, shifted so max = 1")
    print("[OK] exercise_2 — stable_softmax: subtract max before exp; sum = 1")


def exercise_3():
    def logsumexp(z):
        m = max(z)
        return m + math.log(sum(math.exp(v - m) for v in z))

    z = [1000.0, 999.0, 998.0]
    lse = logsumexp(z)
    closed = 1000 + math.log(1 + math.exp(-1) + math.exp(-2))
    assert abs(lse - closed) < 1e-9
    assert abs(lse - 1000.4076059644444) < 1e-9
    # log_softmax via logsumexp: log p_i = z_i − logsumexp(z)
    logp = [v - lse for v in z]
    probs = [math.exp(lp) for lp in logp]
    assert abs(sum(probs) - 1.0) < 1e-12
    assert abs(math.log(probs[0]) - (0 - math.log(1 + math.exp(-1) + math.exp(-2)))) < 1e-12
    # naive log(sum(exp(z))) would overflow
    try:
        math.log(sum(math.exp(v) for v in z))
        raise AssertionError("expected overflow")
    except OverflowError:
        pass
    print(f"logsumexp([1000, 999, 998]) = {lse:.6f} = 1000 + ln(1 + e⁻¹ + e⁻²) = {closed:.6f}")
    print(f"log-softmax = {[round(x, 6) for x in logp]}; exp → {[round(x, 6) for x in probs]}")
    print("[OK] exercise_3 — logsumexp_identity: log Σ exp(z) = m + log Σ exp(z − m)")


def exercise_4():
    n = 1_000_000
    naive = 0.0
    for _ in range(n):
        naive += 0.1
    total = 0.0
    comp = 0.0
    for _ in range(n):
        y = 0.1 - comp
        t = total + y
        comp = (t - total) - y
        total = t
    fsum = math.fsum([0.1] * n)
    naive_err = abs(naive - 100000.0)
    kahan_err = abs(total - 100000.0)
    exact_err = abs(fsum - 100000.0)
    assert naive_err > 1e-7
    assert kahan_err < naive_err / 100
    assert kahan_err < 1e-12
    assert exact_err < 1e-12
    print(f"sum of 0.1 × {n}: naive = {naive!r} (error {naive_err:.3e})")
    print(f"Kahan = {total!r} (error {kahan_err:.3e}); math.fsum = {fsum!r} (error {exact_err:.3e})")
    print("[OK] exercise_4 — kahan_sum: compensation keeps the lost low-order bits")


def main():
    exercise_1()
    exercise_2()
    exercise_3()
    exercise_4()
    print("[PASS] All 4/4 exercises passed successfully.")


if __name__ == "__main__":
    main()
