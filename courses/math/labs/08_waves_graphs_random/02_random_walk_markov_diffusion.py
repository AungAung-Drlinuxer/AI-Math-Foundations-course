"""Module 08 — random walk, Markov chain and diffusion: လေ့ကျင့်ခန်း → အဖြေ → quiz — run: python3 labs/08_waves_graphs_random/02_random_walk_markov_diffusion.py"""

import math
import random
from collections import deque

# --- ပိုင်း ၁ — လေ့ကျင့်ခန်း ---


def exercise_1() -> bool:
    """1D random walk ကို simulate ၍ E[S_n^2] ကို စစ်ပါ။"""
    # ခြေလှမ်း 400 ပြီးနောက် mean S_n^2 သည် 400 ဝန်းကျင် (15% အတွင်း) ဖြစ်ရမည်။
    # -> mean S_n^2 about 400
    rng = random.Random(7)
    trials, steps = 2000, 400
    total_sq = 0
    for _ in range(trials):
        pos = 0
        for _ in range(steps):
            pos += 1 if rng.random() < 0.5 else -1
        total_sq += pos * pos
    msd = total_sq / trials
    print(f"exercise 1: mean S_n^2 = {msd:.2f} (expect {steps})")
    return abs(msd - steps) <= 0.15 * steps


def stationary_two_state(p11, p21):
    """pi P = pi ကို ဖြေ၍ stationary distribution pi_1 ကို ပေးသည်။"""
    pi1 = p21 / (p21 + 1 - p11)
    return pi1, 1 - pi1


def exercise_2() -> bool:
    """2-state Markov chain ၏ stationary distribution ကို ရှာပါ။"""
    # P = [[0.9, 0.1], [0.5, 0.5]] -> pi = [5/6, 1/6]
    # -> pi1 about 0.8333
    pi1, pi2 = stationary_two_state(0.9, 0.5)
    print(f"exercise 2: pi = [{pi1:.4f}, {pi2:.4f}]")
    return abs(pi1 - 5 / 6) < 1e-12


def exercise_3() -> bool:
    """Diffusion forward step တစ်ဆင့်ကို တွက်ပါ။"""
    # x_t = sqrt(1-beta) x_(t-1) + sqrt(beta) eps; beta = 0.02, x_0 = 1.0, eps = 0.5
    # -> x_1 about 1.0607
    beta, x0, eps = 0.02, 1.0, 0.5
    x1 = math.sqrt(1 - beta) * x0 + math.sqrt(beta) * eps
    print(f"exercise 3: x_1 = {x1:.4f} (expect about 1.0607)")
    return abs(x1 - 1.0607) < 1e-3


# --- ပိုင်း ၂ — အဖြေ ---


def answer_1() -> bool:
    """E[S_n] = 0 နှင့် E[S_n^2] = n ကို တွက်ထုတ်၍ simulation ဖြင့် စစ်ပါ။"""
    steps = 400
    e_s = 0
    var = steps * 1
    print(f"answer 1: E[X_i] = 0, Var(X_i) = 1 -> E[S_n] = {e_s}, E[S_n^2] = n = {var}")
    print(f"answer 1: sd(S_n) = sqrt(n) = {math.sqrt(steps):.0f}")
    rng = random.Random(7)
    trials = 2000
    tot = 0
    tot_sq = 0
    for _ in range(trials):
        pos = 0
        for _ in range(steps):
            pos += 1 if rng.random() < 0.5 else -1
        tot += pos
        tot_sq += pos * pos
    mean = tot / trials
    msd = tot_sq / trials
    print(f"answer 1: simulation mean S_n = {mean:.3f}, mean S_n^2 = {msd:.2f}, ratio = {msd / steps:.4f}")
    return abs(mean) < 4 and abs(msd - steps) <= 0.15 * steps


def answer_2() -> bool:
    """pi P = pi ကို algebra ဖြင့် ဖြေပါ။"""
    p11, p21 = 0.9, 0.5
    pi1, pi2 = stationary_two_state(p11, p21)
    # pi P ကို ပြန်စစ်သည်
    new1 = pi1 * 0.9 + pi2 * 0.5
    new2 = pi1 * 0.1 + pi2 * 0.5
    print(f"answer 2: pi_1 p11 + pi_2 p21 = pi_1 -> {p21} pi_2 = {1 - p11:.1f} pi_1")
    print(f"answer 2: pi = [{pi1:.4f}, {pi2:.4f}]; pi P = [{new1:.4f}, {new2:.4f}]")
    return abs(new1 - pi1) < 1e-9 and abs(new2 - pi2) < 1e-9


def answer_3() -> bool:
    """Forward step ကို အဆင့်ဆင့် ထပ်၍ signal ပျောက်သွားကြောင်း ပြပါ။"""
    beta = 0.02
    x1 = math.sqrt(1 - beta) * 1.0 + math.sqrt(beta) * 0.5
    print(f"answer 3: x_t = sqrt(1-beta) x_(t-1) + sqrt(beta) eps, beta = {beta}")
    print(f"answer 3: x_1 = sqrt({1 - beta:.2f})*1.0 + sqrt({beta})*0.5 = {x1:.4f}")
    rng = random.Random(1)
    runs = 500
    tot = 0
    for _ in range(runs):
        x = 1.0
        for _ in range(200):
            x = math.sqrt(1 - beta) * x + math.sqrt(beta) * rng.gauss(0, 1)
        tot += x * x
    msq = tot / runs
    print(f"answer 3: mean x^2 after 200 steps = {msq:.3f} (stationary variance about 1)")
    return abs(x1 - 1.0607) < 1e-3 and 0.7 < msq < 1.4


# --- ပိုင်း ၃ — quiz ---

GRAPH = {
    "A": ["B", "C"],
    "B": ["A", "D", "E"],
    "C": ["A", "E"],
    "D": ["B", "F"],
    "E": ["B", "C", "G"],
    "F": ["D"],
    "G": ["E"],
}


def bfs_layers(graph, start):
    layers = {start: 0}
    q = deque([start])
    while q:
        u = q.popleft()
        for v in graph[u]:
            if v not in layers:
                layers[v] = layers[u] + 1
                q.append(v)
    return layers


def quiz_1() -> bool:
    """Module 08 quiz.md — မေးခွန်း 4 (BFS အာမခံချက်)။"""
    print("quiz 1: BFS သည် မည်သည့်အရာကို အာမခံပေးသနည်း။")
    print("  A) အနက်ဆုံးလမ်းကြောင်း   B) unweighted shortest path   C) cycle မရှိကြောင်း   D) အမြန်ဆုံးဆင်းသက်မှု")
    dist = bfs_layers(GRAPH, "A")
    ok = all(dist[v] == min(dist[u] for u in GRAPH[v] if u in dist) + 1 for v in GRAPH if v != "A")
    print(f"  တွက်ချက် — BFS layers = {dist}; dist(A,G) = {dist['G']}; shortest-path property holds = {ok}")
    print("အဖြေ — B: BFS သည် edge အနည်းဆုံး unweighted shortest path ကို ပေးသည်။")
    return ok and dist["G"] == 3


def quiz_2() -> bool:
    """Module 08 quiz.md — မေးခွန်း 5 (FFT ကုန်ကျစရိတ်)။"""
    print("quiz 2: FFT ၏ ကုန်ကျစရိတ်သည် DFT နှင့် နှိုင်းယှဉ်လျှင် ဘာနည်း။")
    print("  A) O(N^2) တူတူ   B) O(N log N) — ပိုမြန်   C) O(N^3) — ပိုနှေး   D) O(log N)")
    n = 1024
    fft = n * math.log2(n)
    dft = n * n
    print(f"  တွက်ချက် — N = {n}: N log N = {fft:.0f}, N^2 = {dft:.0f}")
    print("အဖြေ — B: Cooley-Tukey algorithm သည် O(N log N) ဖြစ်သဖြင့် ပိုမြန်သည်။")
    return fft < dft


def quiz_3() -> bool:
    """Module 08 material — Markov chain stationary distribution (lab 1 ၏ မေးခွန်းများနှင့် မထပ်စေရန်)။"""
    print("quiz 3: P = [[0.9, 0.1], [0.5, 0.5]] ၏ stationary distribution pi_1 သည် မည်မျှနည်း။")
    print("  A) 1/2   B) 1/6   C) 5/6   D) 0.9")
    pi1, _ = stationary_two_state(0.9, 0.5)
    print(f"  တွက်ချက် — pi P = pi ကို ဖြေလျှင် pi_1 = {pi1:.4f} = 5/6")
    print("အဖြေ — C: pi_1 = 5/6, ဆိုလိုသည်မှာ 0.8333 ခန့် ဖြစ်သည်။")
    return abs(pi1 - 5 / 6) < 1e-12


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
