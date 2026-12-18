"""Module 08 — complex numbers, DFT and graphs: လေ့ကျင့်ခန်း → အဖြေ → quiz — run: python3 labs/08_waves_graphs_random/01_complex_dft_and_graphs.py"""

import cmath
import math
from collections import deque

# --- ပိုင်း ၁ — လေ့ကျင့်ခန်း ---


def exercise_1() -> bool:
    """Complex number နှစ်ခုကို မြှောက်၍ ရလဒ်ကို စစ်ပါ။"""
    # z = 3 + 4j နှင့် w = 1 - 2j ကို မြှောက်ပါ။ ရလဒ်သည် 11 - 2j ဖြစ်ရမည်။
    # -> (11-2j)
    z = 3 + 4j
    w = 1 - 2j
    prod = z * w
    print(f"exercise 1: (3+4j)*(1-2j) = {prod}")
    return abs(prod - (11 - 2j)) < 1e-12


def dft(x):
    """DFT — X[k] = sum_n x[n] * exp(-2*pi*i*k*n/N)"""
    n = len(x)
    return [sum(x[j] * cmath.exp(-2j * math.pi * k * j / n) for j in range(n)) for k in range(n)]


def exercise_2() -> bool:
    """8-point DFT ကို တွက်၍ peak နေရာကို ရှာပါ။"""
    # x[n] = cos(2*pi*2*n/8) ၏ |X[k]| သည် k = 2 နှင့် k = 6 တွင် 4.0 ဖြစ်ရမည်။
    # -> [0.0, 0.0, 4.0, 0.0, 0.0, 0.0, 4.0, 0.0]
    n = 8
    x = [math.cos(2 * math.pi * 2 * j / n) for j in range(n)]
    mags = [abs(v) for v in dft(x)]
    print(f"exercise 2: |X[k]| = {[round(m, 3) for m in mags]}")
    return abs(mags[2] - 4.0) < 1e-9 and abs(mags[6] - 4.0) < 1e-9


def bfs_layers(graph, start):
    """BFS — unweighted graph တွင် edge အနည်းဆုံး အကွာအဝေး (layer) ကို ပေးသည်။"""
    layers = {start: 0}
    q = deque([start])
    while q:
        u = q.popleft()
        for v in graph[u]:
            if v not in layers:
                layers[v] = layers[u] + 1
                q.append(v)
    return layers


GRAPH = {
    "A": ["B", "C"],
    "B": ["A", "D", "E"],
    "C": ["A", "E"],
    "D": ["B", "F"],
    "E": ["B", "C", "G"],
    "F": ["D"],
    "G": ["E"],
}


def exercise_3() -> bool:
    """Node ၇ ခုရှိသော graph ပေါ်တွင် A မှ BFS layer များကို ရှာပါ။"""
    # -> {'A': 0, 'B': 1, 'C': 1, 'D': 2, 'E': 2, 'F': 3, 'G': 3}
    layers = bfs_layers(GRAPH, "A")
    print(f"exercise 3: BFS layers = {layers}")
    expected = {"A": 0, "B": 1, "C": 1, "D": 2, "E": 2, "F": 3, "G": 3}
    return layers == expected


# --- ပိုင်း ၂ — အဖြေ ---


def answer_1() -> bool:
    """Complex မြှောက်ခြင်းကို အဆင့်ဆင့် တွက်ပြပါ။"""
    a, b, c, d = 3, 4, 1, -2
    real = a * c - b * d
    imag = a * d + b * c
    print(f"answer 1: real = {a}*{c} - {b}*{d} = {real}; imag = {a}*({d}) + {b}*{c} = {imag}")
    z = complex(a, b)
    w = complex(c, d)
    prod = z * w
    r, theta = abs(z), cmath.phase(z)
    print(f"answer 1: |z| = {r:.0f}, arg(z) = {theta:.6f} rad; |z*w| = {abs(prod):.6f} = |z||w|")
    print(f"answer 1: e^(i*pi) + 1 = {cmath.exp(1j * math.pi) + 1}")
    ok = abs(prod - complex(real, imag)) < 1e-12
    ok = ok and abs(abs(prod) - abs(z) * abs(w)) < 1e-12
    return ok and abs(cmath.exp(1j * math.pi) + 1) < 1e-12


def answer_2() -> bool:
    """DFT ကို လက်ဖြင့် စုစည်း၍ X[2] ကို ရှာပါ။"""
    n = 8
    x = [math.cos(2 * math.pi * 2 * j / n) for j in range(n)]
    print(f"answer 2: x[n] = {[round(v, 3) for v in x]}")
    acc = 0j
    for j in range(n):
        acc += x[j] * cmath.exp(-2j * math.pi * 2 * j / n)
    print(f"answer 2: X[2] = sum_n x[n] exp(-2*pi*i*n/4) = {acc}")
    mags = [abs(v) for v in dft(x)]
    energy_t = sum(v * v for v in x)
    energy_f = sum(m * m for m in mags) / n
    print(f"answer 2: Parseval energy: time = {energy_t}, freq = {energy_f}")
    return abs(acc.real - 4) < 1e-9 and abs(energy_t - energy_f) < 1e-12


def answer_3() -> bool:
    """BFS layer များကို အလွှာလိုက် လိုက်၍ degree နှင့် symmetry ကို စစ်ပါ။"""
    layers = bfs_layers(GRAPH, "A")
    degrees = {a: len(GRAPH[a]) for a in GRAPH}
    nodes = sorted(GRAPH)
    A = [[1 if b in GRAPH[a] else 0 for b in nodes] for a in nodes]
    symmetric = all(A[i][j] == A[j][i] for i in range(len(A)) for j in range(len(A)))
    print(f"answer 3: BFS layers = {layers}")
    print(f"answer 3: max layer = {max(layers.values())}; degree(A) = {degrees['A']}, degree(E) = {degrees['E']}")
    print(f"answer 3: adjacency symmetric = {symmetric}")
    return max(layers.values()) == 3 and degrees["A"] == 2 and degrees["E"] == 3 and symmetric


# --- ပိုင်း ၃ — quiz ---


def quiz_1() -> bool:
    """Module 08 quiz.md — မေးခွန်း 1 (complex arithmetic)။"""
    print("quiz 1: (3+4j)(1-2j) ၏ ရလဒ်မှာ ဘာနည်း။")
    print("  A) 11 - 2j   B) 3 - 8j   C) 11 + 2j   D) -5 + 10j")
    prod = (3 + 4j) * (1 - 2j)
    print(f"  တွက်ချက် — (3+4j)(1-2j) = {prod}")
    print("အဖြေ — A: 3 - 6j + 4j + 8 = 11 - 2j ဖြစ်သည်။")
    return abs(prod - (11 - 2j)) < 1e-12


def quiz_2() -> bool:
    """Module 08 quiz.md — မေးခွန်း 2 (DFT magnitude)။"""
    print("quiz 2: N = 8, x[n] = cos(2*pi*2*n/8) ၏ DFT magnitude သည် ဘယ်နေရာများတွင် ပေါ်သနည်း။")
    print("  A) k = 2 တစ်နေရာတည်း   B) k = 2 နှင့် k = 6   C) k = 0 နှင့် k = 4   D) နေရာတိုင်း")
    n = 8
    x = [math.cos(2 * math.pi * 2 * j / n) for j in range(n)]
    mags = [abs(v) for v in dft(x)]
    print(f"  တွက်ချက် — |X[k]| = {[round(m, 3) for m in mags]}")
    print("အဖြေ — B: k = 2 နှင့် k = 6 တွင် 4 စီ ပေါ်သည် (conjugate-symmetric pair)။")
    return abs(mags[2] - 4.0) < 1e-9 and abs(mags[6] - 4.0) < 1e-9


def quiz_3() -> bool:
    """Module 08 quiz.md — မေးခွန်း 3 (random walk standard deviation)။"""
    print("quiz 3: Random walk ခြေလှမ်း 400 ပြီးနောက် standard deviation သည် မည်မျှနည်း။")
    print("  A) 400   B) 20   C) 40   D) 200")
    n = 400
    sd = math.sqrt(n)
    print(f"  တွက်ချက် — sd = sqrt(E[S_n^2]) = sqrt({n}) = {sd:.0f}")
    print("အဖြေ — B: E[S_n^2] = n = 400 ဖြစ်သဖြင့် sd = 20 ဖြစ်သည်။")
    return abs(sd - 20) < 1e-12


if __name__ == "__main__":
    checks = [
        ("exercise_1", exercise_1), ("exercise_2", exercise_2), ("exercise_3", exercise_3),
        ("answer_1", answer_1), ("answer_2", answer_2), ("answer_3", answer_3),
        ("quiz_1", quiz_1), ("quiz_2", quiz_2), ("quiz_3", quiz_3),
    ]
    passed = 0
    for name, fn in checks:
        try:
            good = fn()
        except Exception as exc:  # a failing check must not stop the rest
            print(f"[FAIL] {name} — {type(exc).__name__}: {exc}")
            continue
        print(f"[{'OK' if good else 'FAIL'}] {name}")
        passed += 1 if good else 0
    print(f"[OK] {passed}/{len(checks)} checks passed.")
