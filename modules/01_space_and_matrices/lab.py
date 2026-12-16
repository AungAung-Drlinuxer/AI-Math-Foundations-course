#!/usr/bin/env python3
"""Lab 01 — Space & Matrices: vectors, matrix products, a rotation, Ax = b."""
import math


def exercise_1():
    def add(a, b):
        return [x + y for x, y in zip(a, b)]

    def dot(a, b):
        return sum(x * y for x, y in zip(a, b))

    def project(a, b):
        scale = dot(a, b) / dot(b, b)
        return [scale * y for y in b]

    assert add([1, 2, 3], [4, 5, 6]) == [5, 7, 9]
    assert dot([1, 2, 3], [4, 5, 6]) == 32
    assert math.hypot(3, 4) == 5.0
    a, b = [3.0, 4.0], [1.0, 0.0]
    p = project(a, b)
    residual = [x - px for x, px in zip(a, p)]
    assert abs(dot(residual, b)) < 1e-12
    print(f"a+b = {add([1, 2, 3], [4, 5, 6])}, a·b = 32, |(3,4)| = 5.0")
    print(f"projection of (3,4) on (1,0) = {p}, residual = {residual}")
    print("[OK] exercise_1 — vector_ops: add, dot, norm and orthogonal projection")


def exercise_2():
    def matmul(A, B):
        n, k, m = len(A), len(B), len(B[0])
        return [[sum(A[i][t] * B[t][j] for t in range(k)) for j in range(m)] for i in range(n)]

    def transpose(A):
        return [list(row) for row in zip(*A)]

    A = [[1, 2, 3], [4, 5, 6]]
    B = [[7, 8], [9, 10], [11, 12]]
    C = matmul(A, B)
    assert C == [[58, 64], [139, 154]]
    T = transpose(A)
    assert (len(T), len(T[0])) == (3, 2)
    I = [[1, 0], [0, 1]]
    Sq = [[2, 3], [4, 5]]
    assert matmul(Sq, I) == Sq and matmul(I, Sq) == Sq
    print(f"A (2x3) x B (3x2) = {C}")
    print(f"transpose(A) shape = ({len(T)}, {len(T[0])}); A x I = A")
    print("[OK] exercise_2 — matrix_multiply: row-by-column product, transpose, identity")


def exercise_3():
    def apply(M, v):
        return [sum(M[i][j] * v[j] for j in range(len(v))) for i in range(len(M))]

    theta = math.pi / 2
    R = [[math.cos(theta), -math.sin(theta)], [math.sin(theta), math.cos(theta)]]
    out = apply(R, [1.0, 0.0])
    assert abs(out[0]) < 1e-12 and abs(out[1] - 1.0) < 1e-12
    p = apply(R, [3.0, 4.0])
    assert abs(math.hypot(*p) - 5.0) < 1e-12
    det = R[0][0] * R[1][1] - R[0][1] * R[1][0]
    assert abs(det - 1.0) < 1e-12
    print(f"R(90°)(1,0) = ({out[0]:.6f}, {out[1]:.6f}); |R(3,4)| = {math.hypot(*p):.6f}; det = {det:.6f}")
    print("[OK] exercise_3 — rotate_point: length and area are preserved (det = 1)")


def exercise_4():
    def solve(A, b):
        n = len(A)
        M = [row[:] + [b[i]] for i, row in enumerate(A)]
        for col in range(n):
            piv = max(range(col, n), key=lambda r: abs(M[r][col]))
            if abs(M[piv][col]) < 1e-12:
                raise ValueError("singular matrix")
            M[col], M[piv] = M[piv], M[col]
            for r in range(col + 1, n):
                factor = M[r][col] / M[col][col]
                for c in range(col, n + 1):
                    M[r][c] -= factor * M[col][c]
        x = [0.0] * n
        for r in range(n - 1, -1, -1):
            x[r] = (M[r][n] - sum(M[r][c] * x[c] for c in range(r + 1, n))) / M[r][r]
        return x

    A = [[2, 1, -1], [-3, -1, 2], [-2, 1, 2]]
    b = [8, -11, -3]
    x = solve(A, b)
    assert all(abs(v - want) < 1e-9 for v, want in zip(x, [2.0, 3.0, -1.0]))
    residual = [sum(A[i][j] * x[j] for j in range(3)) - b[i] for i in range(3)]
    assert all(abs(r) < 1e-9 for r in residual)
    print(f"A x = b  →  x = {[round(v, 6) for v in x]},  residual = {[round(r, 10) for r in residual]}")
    print("[OK] exercise_4 — solve_linear_system: pivoted elimination + back substitution")


def main():
    exercise_1()
    exercise_2()
    exercise_3()
    exercise_4()
    print("[PASS] All 4/4 exercises passed successfully.")


if __name__ == "__main__":
    main()
