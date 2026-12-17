#!/usr/bin/env python3
"""Lab 04 — Information & Loss: entropy, cross-entropy vs KL, perplexity, softmax gradient."""
import math


def H_bits(ps):
    return -sum(p * math.log2(p) for p in ps if p > 0) + 0.0


def H_nats(ps):
    return -sum(p * math.log(p) for p in ps if p > 0) + 0.0


def exercise_1():
    assert abs(H_bits([0.5, 0.5]) - 1.0) < 1e-12
    assert abs(H_bits([0.25] * 4) - 2.0) < 1e-12
    assert abs(H_bits([0.125] * 8) - 3.0) < 1e-12
    assert abs(H_bits([1.0]) - 0.0) < 1e-12
    assert abs(H_bits([0.9, 0.1]) - 0.468996) < 1e-5
    assert H_bits([0.6, 0.4]) < H_bits([0.5, 0.5])
    print(f"H(fair coin) = {H_bits([0.5, 0.5]):.6f} bits; H(uniform 4) = {H_bits([0.25] * 4):.6f} bits")
    print(f"H(deterministic) = {H_bits([1.0]):.6f} bits; H(0.9, 0.1) = {H_bits([0.9, 0.1]):.6f} bits")
    print("[OK] exercise_1 — entropy_bits: H = −Σ p log₂ p; uniform n → log₂ n; certain → 0")


def exercise_2():
    p, q = [0.5, 0.25, 0.25], [0.4, 0.4, 0.2]
    ce = -sum(pi * math.log2(qi) for pi, qi in zip(p, q) if pi > 0) + 0.0
    h = H_bits(p)
    kl = sum(pi * math.log2(pi / qi) for pi, qi in zip(p, q) if pi > 0) + 0.0
    assert abs(ce - 1.5719280948873622) < 1e-9
    assert abs(h - 1.5) < 1e-12
    assert abs(kl - 0.07192809488736233) < 1e-9
    assert abs((ce - h) - kl) < 1e-12
    assert kl >= 0
    assert abs(ce - h) < 1e-12 or kl > 0          # KL > 0 when q ≠ p
    assert abs(sum(pi * math.log2(pi / pi) for pi in p) - 0.0) < 1e-12   # KL(p‖p) = 0
    print(f"p={p}, q={q}: H(p) = {h}, CE(p,q) = {ce:.6f}, KL = {kl:.6f}")
    print(f"CE − H = {ce - h:.6f} == KL = {kl:.6f} (tolerance 1e-12); KL ≥ 0 ✓")
    print("[OK] exercise_2 — cross_entropy_and_kl: CE(p,q) = H(p) + KL(p‖q)")


def exercise_3():
    assert abs(H_nats([0.5, 0.5]) - math.log(2)) < 1e-12
    assert abs(math.exp(H_nats([0.5, 0.5])) - 2.0) < 1e-12
    assert abs(math.exp(H_nats([0.25] * 4)) - 4.0) < 1e-12
    assert abs(math.exp(H_nats([1.0])) - 1.0) < 1e-12
    assert abs(2 ** H_bits([0.5, 0.5]) - 2.0) < 1e-12
    assert abs(2 ** H_bits([0.25] * 4) - 4.0) < 1e-12
    assert abs(2 ** H_bits([0.5, 0.25, 0.25]) - 2 ** 1.5) < 1e-12
    # perplexity of a uniform 8-way choice is 8
    assert abs(math.exp(H_nats([0.125] * 8)) - 8.0) < 1e-12
    print(f"exp(H_nats([0.5,0.5])) = {math.exp(H_nats([0.5, 0.5])):.6f}; exp(H_nats(uniform 4)) = {math.exp(H_nats([0.25] * 4)):.6f}")
    print(f"2^H_bits([0.5,0.25,0.25]) = {2 ** H_bits([0.5, 0.25, 0.25]):.6f}; perplexity(uniform 8) = {math.exp(H_nats([0.125] * 8)):.6f}")
    print("[OK] exercise_3 — perplexity: exp(H_nats) = 2^H_bits; uniform n → n")


def exercise_4():
    z = [2.0, 1.0, 0.1]
    y = [0, 1, 0]
    m = max(z)
    e = [math.exp(v - m) for v in z]
    s = sum(e)
    p = [x / s for x in e]
    grad = [pi - yi for pi, yi in zip(p, y)]
    assert abs(sum(p) - 1.0) < 1e-12
    assert abs(p[0] - 0.659) < 1e-3 and abs(p[1] - 0.242) < 1e-3 and abs(p[2] - 0.099) < 1e-3
    assert abs(grad[0] - 0.659) < 1e-3
    assert abs(grad[1] + 0.758) < 1e-3
    assert abs(grad[2] - 0.099) < 1e-3
    assert abs(sum(grad)) < 1e-12          # gradients of softmax + CE sum to zero
    nll = -math.log(p[1])
    assert abs(nll - 1.417030) < 1e-5
    print(f"softmax([2, 1, 0.1]) = {[round(x, 6) for x in p]}")
    print(f"grad p − y (y = [0,1,0]) = {[round(g, 6) for g in grad]}; sum = {sum(grad):.2e}")
    print(f"NLL = −log p[1] = {nll:.6f}")
    print("[OK] exercise_4 — softmax_gradient: ∂L/∂z = p − y")


def main():
    exercise_1()
    exercise_2()
    exercise_3()
    exercise_4()
    print("[PASS] All 4/4 exercises passed successfully.")


if __name__ == "__main__":
    main()
