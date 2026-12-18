"""Module 05 lab 01 — covariance နှင့် eigenvalue: လေ့ကျင့်ခန်း → အဖြေ → quiz စစ်ဆေးချက်။

run: python3 labs/05_structure_pca_svd/01_covariance_and_eigen.py

ဤ lab သည် mean centering၊ covariance matrix၊ power iteration၊ eigenvalue နှင့်
explained variance ratio ကို ကိန်းများဖြင့် စစ်သည်။
"""

import math

# --- ပိုင်း ၁ — လေ့ကျင့်ခန်း ---


def exercise_1() -> bool:
    r"""data $= [(1,2), (3,4), (5,7), (7,8)]$ ၏ mean နှင့် covariance matrix ကို တွက်ပါ။"""
    # $C[a][b] = \sum (X_i[a] - mean_a)(X_i[b] - mean_b) / (n - 1)$
    # -> mean = (4.0, 5.25); C = [[6.6667, 7.0], [7.0, 7.5833]]; correlation ≈ 0.984495
    data = [(1, 2), (3, 4), (5, 7), (7, 8)]
    n = len(data)
    xs = [p[0] for p in data]
    ys = [p[1] for p in data]
    mx = sum(xs) / n
    my = sum(ys) / n
    cxx = sum((x - mx) ** 2 for x in xs) / (n - 1)
    cyy = sum((y - my) ** 2 for y in ys) / (n - 1)
    cxy = sum((x - mx) * (y - my) for x, y in data) / (n - 1)
    corr = cxy / math.sqrt(cxx * cyy)
    print(f"exercise 1: mean = ({mx}, {my}); cov = [[{cxx:.4f}, {cxy:.4f}], [{cxy:.4f}, {cyy:.4f}]]")
    print(f"           correlation = {corr:.6f}; diag > 0 = {cxx > 0 and cyy > 0}")
    return (abs(mx - 4.0) < 1e-12 and abs(my - 5.25) < 1e-12 and abs(cxx - 20 / 3) < 1e-12
            and abs(cyy - 22.75 / 3) < 1e-12 and abs(cxy - 7.0) < 1e-12 and abs(corr - 0.984495) < 1e-5)


def exercise_2() -> bool:
    r"""$A = [[4, 1], [1, 3]]$ ၏ top eigenpair ကို power iteration ဖြင့် ရှာပါ။"""
    # $v \leftarrow A v / \|A v\|$ ကို ထပ်လုပ်ပြီး $\lambda = v^{T} A v$ ကို တွက်သည်
    # -> λ = 4.618034 = (7 + √5) / 2; v = [0.850651, 0.525731]
    A = [[4.0, 1.0], [1.0, 3.0]]
    v = [1.0, 0.0]
    for _ in range(200):
        w = [A[i][0] * v[0] + A[i][1] * v[1] for i in range(2)]
        nrm = math.hypot(w[0], w[1])
        v = [x / nrm for x in w]
    av = [A[i][0] * v[0] + A[i][1] * v[1] for i in range(2)]
    lam = v[0] * av[0] + v[1] * av[1]
    exact = (7 + math.sqrt(5)) / 2
    print(f"exercise 2: dominant eigenvalue = {lam:.6f} (exact (7+√5)/2 = {exact:.6f})")
    print(f"           v = [{v[0]:.6f}, {v[1]:.6f}]; A v = [{av[0]:.6f}, {av[1]:.6f}]")
    return abs(lam - exact) < 1e-6 and abs(math.hypot(v[0], v[1]) - 1.0) < 1e-12


def exercise_3() -> bool:
    r"""$C = [[2.5, 1.5], [1.5, 1.5]]$ ၏ eigenvalue များကို quadratic formula ဖြင့် ရှာပါ။"""
    # $\lambda = (trace \pm \sqrt{trace^{2} - 4 \det}) / 2$; $\lambda_1 + \lambda_2 = trace$
    # -> λ1 = 3.581139; λ2 = 0.418861; λ1 + λ2 = 4.0 = trace
    C = [[2.5, 1.5], [1.5, 1.5]]
    tr = C[0][0] + C[1][1]
    det = C[0][0] * C[1][1] - C[0][1] * C[1][0]
    disc = math.sqrt(tr * tr - 4 * det)
    l1 = (tr + disc) / 2
    l2 = (tr - disc) / 2
    print(f"exercise 3: trace = {tr}, det = {det}, discriminant = {disc:.6f}")
    print(f"           λ1 = {l1:.6f}, λ2 = {l2:.6f}; λ1 + λ2 = {l1 + l2:.6f} = trace")
    return abs((l1 + l2) - tr) < 1e-12 and abs(l1 * l2 - det) < 1e-12 and abs(l1 - 3.581139) < 1e-6


# --- ပိုင်း ၂ — အဖြေ ---


def answer_1() -> bool:
    r"""Mean centering နှင့် covariance ကို ပေါင်းလဒ်များဖြင့် အဆင့်လိုက် ပြပါ။"""
    # $\sum (x - \bar{x})^{2} = 20$; $\sum (y - \bar{y})^{2} = 22.75$; $\sum (x-\bar{x})(y-\bar{y}) = 21$
    # -> var(x) = 6.6667; var(y) = 7.5833; cov = 7.0
    data = [(1, 2), (3, 4), (5, 7), (7, 8)]
    n = len(data)
    xs = [p[0] for p in data]
    ys = [p[1] for p in data]
    mx = sum(xs) / n
    my = sum(ys) / n
    sc = [(x - mx, y - my) for x, y in data]
    sxx = sum(a * a for a, b in sc)
    syy = sum(b * b for a, b in sc)
    sxy = sum(a * b for a, b in sc)
    print(f"answer 1: centered rows = {[(round(a, 2), round(b, 2)) for a, b in sc]}")
    print(f"answer 1: sum dx^2 = {sxx}; sum dy^2 = {syy}; sum dx dy = {sxy}")
    print(f"answer 1: var(x) = {sxx / (n - 1):.4f}, var(y) = {syy / (n - 1):.4f}, cov = {sxy / (n - 1):.4f}")
    return abs(sxx - 20.0) < 1e-12 and abs(syy - 22.75) < 1e-12 and abs(sxy - 21.0) < 1e-12


def answer_2() -> bool:
    r"""Power iteration ၏ ပထမ သုံးဆင့်ကို ပြပြီး $A v = \lambda v$ ကို စစ်ပါ။"""
    # iteration တစ်ခုချင်းစီတွင် $\lambda \approx v^{T} A v$ သည် exact value သို့ ချဉ်းကပ်သည်
    # -> step 1 λ ≈ 4.411765; converged λ = 4.618034; residual ≈ 0
    A = [[4.0, 1.0], [1.0, 3.0]]
    v = [1.0, 0.0]
    for step in range(1, 4):
        w = [A[i][0] * v[0] + A[i][1] * v[1] for i in range(2)]
        nrm = math.hypot(w[0], w[1])
        v = [x / nrm for x in w]
        av = [A[i][0] * v[0] + A[i][1] * v[1] for i in range(2)]
        lam = v[0] * av[0] + v[1] * av[1]
        print(f"answer 2: step {step}: v = [{v[0]:.6f}, {v[1]:.6f}], λ ≈ {lam:.6f}")
    for _ in range(200):
        w = [A[i][0] * v[0] + A[i][1] * v[1] for i in range(2)]
        nrm = math.hypot(w[0], w[1])
        v = [x / nrm for x in w]
    av = [A[i][0] * v[0] + A[i][1] * v[1] for i in range(2)]
    lam = v[0] * av[0] + v[1] * av[1]
    residual = math.hypot(av[0] - lam * v[0], av[1] - lam * v[1])
    print(f"answer 2: converged λ = {lam:.6f}, residual |A v - λ v| = {residual:.2e}")
    return abs(lam - (7 + math.sqrt(5)) / 2) < 1e-6 and residual < 1e-9


def answer_3() -> bool:
    r"""$C = [[2.5, 1.5], [1.5, 1.5]]$ ၏ eigenvector နှင့် explained variance ratio ကို တွက်ပါ။"""
    # eigenvector ကို $v \propto [b, \lambda_1 - a]$ မှ ရသည်; ratio $= \lambda_1 / trace$
    # -> v1 = [0.811242, 0.584710]; ratio = 0.8953
    C = [[2.5, 1.5], [1.5, 1.5]]
    tr = C[0][0] + C[1][1]
    det = C[0][0] * C[1][1] - C[0][1] * C[1][0]
    l1 = (tr + math.sqrt(tr * tr - 4 * det)) / 2
    raw = [C[0][1], l1 - C[0][0]]
    nrm = math.hypot(raw[0], raw[1])
    v1 = [raw[0] / nrm, raw[1] / nrm]
    ratio = l1 / tr
    print(f"answer 3: v1 ∝ [{C[0][1]}, {l1 - C[0][0]:.6f}] → normalized [{v1[0]:.6f}, {v1[1]:.6f}]")
    print(f"answer 3: λ1 = {l1:.6f}, explained variance ratio = {ratio:.4f}")
    return abs(ratio - 0.8953) < 1e-4 and abs(v1[0] - 0.811242) < 1e-5


# --- ပိုင်း ၃ — quiz စစ်ဆေးချက် ---


def quiz_1() -> bool:
    """Quiz 1 — C = [[4, 0], [0, 1]] ၏ PC1 explained variance ratio (module 05 quiz မေးခွန်း ၁)။"""
    print("quiz 1: C = [[4, 0], [0, 1]] အတွက် PC1 ၏ explained variance ratio သည် မည်မျှနည်း။")
    print("  A) 0.2    B) 0.4    C) 0.8    D) 1.0")
    C = [[4.0, 0.0], [0.0, 1.0]]
    tr = C[0][0] + C[1][1]
    l1 = max(C[0][0], C[1][1])
    ratio = l1 / tr
    print(f"  အဖြေ — C: λ1 = {l1:.0f}, trace = {tr:.0f}, ratio = {l1:.0f}/{tr:.0f} = {ratio:.4f}")
    return abs(ratio - 0.8) < 1e-12


def quiz_2() -> bool:
    """Quiz 2 — trace(C) = 10၊ λ1 = 7 ဖြစ်လျှင် ကျန် eigenvalue ပေါင်းလဒ် (module 05 quiz မေးခွန်း ၂)။"""
    print("quiz 2: trace(C) = 10၊ λ1 = 7 ဖြစ်လျှင် ကျန် eigenvalue များ၏ ပေါင်းလဒ်မှာ ဘာနည်း။")
    print("  A) 3    B) 7    C) 10    D) 17")
    tr = 10.0
    l1 = 7.0
    rest = tr - l1
    print(f"  အဖြေ — A: eigenvalue ပေါင်းလဒ် = trace ဖြစ်သဖြင့် {tr:.0f} - {l1:.0f} = {rest:.0f}")
    return abs(rest - 3.0) < 1e-12


def quiz_3() -> bool:
    """Quiz 3 — A = [[3, 1], [1, 3]] ၏ singular values (module 05 quiz မေးခွန်း ၃)။"""
    print("quiz 3: A = [[3, 1], [1, 3]] ၏ singular values များမှာ ဘာနည်း။")
    print("  A) 3 နှင့် 1    B) 4 နှင့် 2    C) 16 နှင့် 4    D) 2 နှင့် 1")
    A = [[3.0, 1.0], [1.0, 3.0]]
    AtA = [[A[0][0] * A[0][0] + A[1][0] * A[1][0], A[0][0] * A[0][1] + A[1][0] * A[1][1]],
           [A[0][1] * A[0][0] + A[1][1] * A[1][0], A[0][1] * A[0][1] + A[1][1] * A[1][1]]]
    tr = AtA[0][0] + AtA[1][1]
    det = AtA[0][0] * AtA[1][1] - AtA[0][1] * AtA[1][0]
    d = math.sqrt(tr * tr - 4 * det)
    s1 = math.sqrt((tr + d) / 2)
    s2 = math.sqrt((tr - d) / 2)
    print(f"  အဖြေ — B: A^T A ၏ eigenvalue = {(tr + d) / 2:.0f} နှင့် {(tr - d) / 2:.0f}; σ = {s1:.0f}, {s2:.0f}")
    return abs(s1 - 4.0) < 1e-9 and abs(s2 - 2.0) < 1e-9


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
