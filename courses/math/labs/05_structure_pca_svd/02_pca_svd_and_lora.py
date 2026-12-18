"""Module 05 lab 02 — PCA projection နှင့် SVD rank: လေ့ကျင့်ခန်း → အဖြေ → quiz စစ်ဆေးချက်။

run: python3 labs/05_structure_pca_svd/02_pca_svd_and_lora.py

ဤ lab သည် PCA projection၊ explained variance ratio၊ SVD rank-1 reconstruction နှင့်
low-rank (LoRA) parameter ချုံ့မှုကို ကိန်းများဖြင့် စစ်သည်။
"""

import math

# --- ပိုင်း ၁ — လေ့ကျင့်ခန်း ---


def exercise_1() -> bool:
    r"""data ကို PC1 ပေါ်သို့ project ၍ explained variance ratio ကို တွက်ပါ။"""
    # covariance ကို တည်ဆောက်၍ power iteration ဖြင့် PC1 ရှာသည်; ratio $= \lambda_1 / trace$
    # -> PC1 = [0.683617, 0.729841]; λ1 = 14.139989; ratio ≈ 99.23% (> 80%)
    data = [(1, 2), (3, 4), (5, 7), (7, 8)]
    n = len(data)
    xs = [p[0] for p in data]
    ys = [p[1] for p in data]
    mx = sum(xs) / n
    my = sum(ys) / n
    cxx = sum((x - mx) ** 2 for x in xs) / (n - 1)
    cyy = sum((y - my) ** 2 for y in ys) / (n - 1)
    cxy = sum((x - mx) * (y - my) for x, y in data) / (n - 1)
    C = [[cxx, cxy], [cxy, cyy]]
    v = [1.0, 0.0]
    for _ in range(200):
        w = [C[i][0] * v[0] + C[i][1] * v[1] for i in range(2)]
        nrm = math.hypot(w[0], w[1])
        v = [x / nrm for x in w]
    cv = [C[i][0] * v[0] + C[i][1] * v[1] for i in range(2)]
    lam1 = v[0] * cv[0] + v[1] * cv[1]
    total = cxx + cyy
    ratio = lam1 / total
    scores = [(x - mx) * v[0] + (y - my) * v[1] for x, y in data]
    pv = sum((s - sum(scores) / n) ** 2 for s in scores) / (n - 1)
    print(f"exercise 1: PC1 = [{v[0]:.6f}, {v[1]:.6f}]; λ1 = {lam1:.6f}, total = {total:.6f}")
    print(f"           ratio = {ratio * 100:.2f}% of total (> 80%); projected var = {pv:.6f}")
    return ratio > 0.80 and abs(lam1 - pv) < 1e-9


def exercise_2() -> bool:
    r"""$A = u v^{T}$ (rank 1) အတွက် singular value တစ်ခုသာ ရှိကြောင်း စစ်ပါ။"""
    # $u = [1, 2]$, $v = [3, 1]$ → $A = [[3, 1], [6, 2]]$; $\det A = 0$
    # -> σ1 = √50 ≈ 7.071068; σ2 = 0; reconstruction error ≈ 9.93e-16
    u = [1.0, 2.0]
    vv = [3.0, 1.0]
    A = [[u[i] * vv[j] for j in range(2)] for i in range(2)]
    det = A[0][0] * A[1][1] - A[0][1] * A[1][0]
    AtA = [[sum(A[k][i] * A[k][j] for k in range(2)) for j in range(2)] for i in range(2)]
    w = [1.0, 0.0]
    for _ in range(200):
        z = [AtA[i][0] * w[0] + AtA[i][1] * w[1] for i in range(2)]
        nrm = math.hypot(z[0], z[1])
        w = [x / nrm for x in z]
    AtAw = [AtA[i][0] * w[0] + AtA[i][1] * w[1] for i in range(2)]
    sigma1 = math.sqrt(max(w[0] * AtAw[0] + w[1] * AtAw[1], 0.0))
    Aw = [A[i][0] * w[0] + A[i][1] * w[1] for i in range(2)]
    rec = [[sigma1 * (Aw[i] / sigma1) * w[j] for j in range(2)] for i in range(2)]
    err = math.sqrt(sum((A[i][j] - rec[i][j]) ** 2 for i in range(2) for j in range(2)))
    print(f"exercise 2: A = [[{A[0][0]:.1f}, {A[0][1]:.1f}], [{A[1][0]:.1f}, {A[1][1]:.1f}]]; det = {det} (rank 1)")
    print(f"           σ1 = {sigma1:.6f} (= √50), σ2 = 0; reconstruction error = {err:.2e}")
    return abs(det) < 1e-12 and abs(sigma1 - math.sqrt(50)) < 1e-6 and err < 1e-9


def exercise_3() -> bool:
    r"""$d = 1024$ weight matrix ကို rank $r = 8$ LoRA ဖြင့် ကိုယ်စားပြုလျှင် ရာခိုင်နှုန်းကို တွက်ပါ။"""
    # $\Delta W = B A$ ဖြစ်ပြီး parameter အရေအတွက်သည် $2 d r$ ဖြစ်သည်
    # -> 2 * 1024 * 8 = 16384; 16384 / 1048576 ≈ 1.5625%
    d = 1024
    r = 8
    orig = d * d
    lora = 2 * d * r
    pct = 100.0 * lora / orig
    print(f"exercise 3: original params = {orig}; LoRA params (2 d r) = {lora}")
    print(f"           fraction = {pct:.4f}% (d = {d}, r = {r})")
    return lora == 16384 and abs(pct - 1.5625) < 1e-9


# --- ပိုင်း ၂ — အဖြေ ---


def answer_1() -> bool:
    r"""PC1 ပေါ်သို့ projection နှင့် score များ၏ variance ကို အဆင့်လိုက် ပြပါ။"""
    # score $s = (x - \bar{x}) v_1 + (y - \bar{y}) v_2$; $Var(s) = \lambda_1$
    # -> scores = [-4.422834, -1.595918, 1.960839, 4.057913]; projected var = 14.139989
    data = [(1, 2), (3, 4), (5, 7), (7, 8)]
    n = len(data)
    xs = [p[0] for p in data]
    ys = [p[1] for p in data]
    mx = sum(xs) / n
    my = sum(ys) / n
    cxx = sum((x - mx) ** 2 for x in xs) / (n - 1)
    cyy = sum((y - my) ** 2 for y in ys) / (n - 1)
    cxy = sum((x - mx) * (y - my) for x, y in data) / (n - 1)
    C = [[cxx, cxy], [cxy, cyy]]
    v = [1.0, 0.0]
    for _ in range(200):
        w = [C[i][0] * v[0] + C[i][1] * v[1] for i in range(2)]
        nrm = math.hypot(w[0], w[1])
        v = [x / nrm for x in w]
    scores = [(x - mx) * v[0] + (y - my) * v[1] for x, y in data]
    sm = sum(scores) / n
    pv = sum((s - sm) ** 2 for s in scores) / (n - 1)
    print(f"answer 1: centered + PC1 scores = {[round(s, 4) for s in scores]}")
    print(f"answer 1: score mean = {sm:.2e} (≈ 0); projected variance = {pv:.6f} = λ1")
    return abs(sm) < 1e-9 and abs(pv - 14.139989) < 1e-4 and abs(scores[0] - (-4.422834)) < 1e-5


def answer_2() -> bool:
    r"""$A = u v^{T}$ အတွက် $A^{T} A$ ကို တွက်ပြီး singular value တစ်ခုတည်းသာ ရှိကြောင်း ပြပါ။"""
    # $A^{T} A$ ၏ trace သည် $\sigma_1^{2}$ ဖြစ်ပြီး $\det(A^{T} A) = 0$ ဖြစ်သဖြင့် $\sigma_2 = 0$
    # -> A^T A = [[45, 15], [15, 5]]; trace = 50; σ1 = √50; det = 0
    u = [1.0, 2.0]
    vv = [3.0, 1.0]
    A = [[u[i] * vv[j] for j in range(2)] for i in range(2)]
    AtA = [[sum(A[k][i] * A[k][j] for k in range(2)) for j in range(2)] for i in range(2)]
    det_AtA = AtA[0][0] * AtA[1][1] - AtA[0][1] * AtA[1][0]
    tr = AtA[0][0] + AtA[1][1]
    print(f"answer 2: A^T A = [[{AtA[0][0]:.1f}, {AtA[0][1]:.1f}], [{AtA[1][0]:.1f}, {AtA[1][1]:.1f}]]")
    print(f"answer 2: trace = {tr:.1f} = σ1^2 → σ1 = {math.sqrt(tr):.6f}; det = {det_AtA} → σ2 = 0")
    return abs(det_AtA) < 1e-9 and abs(math.sqrt(tr) - math.sqrt(50)) < 1e-9


def answer_3() -> bool:
    r"""$A = [[3, 1], [1, 3]]$ ၏ rank-1 approximation error သည် $\sigma_2$ ဖြစ်ကြောင်း ပြပါ။"""
    # $A_1 = \sigma_1 u_1 v_1^{T}$; error $= \|A - A_1\|_F = \sigma_2$ (Eckart–Young)
    # -> σ1 = 4, σ2 = 2; A1 = [[2, 2], [2, 2]]; Frobenius error = 2
    A = [[3.0, 1.0], [1.0, 3.0]]
    d = math.sqrt(20.0 * 20.0 - 4 * (100.0 - 36.0))
    s1 = math.sqrt((20.0 + d) / 2)
    s2 = math.sqrt((20.0 - d) / 2)
    u1 = [1 / math.sqrt(2), 1 / math.sqrt(2)]
    A1 = [[s1 * u1[i] * u1[j] for j in range(2)] for i in range(2)]
    err = math.sqrt(sum((A[i][j] - A1[i][j]) ** 2 for i in range(2) for j in range(2)))
    print(f"answer 3: σ1 = {s1:.0f}, σ2 = {s2:.0f}; A1 = [[{A1[0][0]:.1f}, {A1[0][1]:.1f}], [{A1[1][0]:.1f}, {A1[1][1]:.1f}]]")
    print(f"answer 3: Frobenius error = {err:.6f} = σ2")
    return abs(err - s2) < 1e-9 and abs(err - 2.0) < 1e-9


# --- ပိုင်း ၃ — quiz စစ်ဆေးချက် ---


def quiz_1() -> bool:
    """Quiz 1 — Eckart–Young အရ rank-1 approximation ၏ error (module 05 quiz မေးခွန်း ၄)။"""
    print("quiz 1: Eckart–Young အရ rank-1 approximation ၏ error သည် ဘာနှင့် တူသနည်း။")
    print("  A) အကြီးဆုံး singular value    B) ဖြတ်ပစ်သည့် singular value များ၏ ပေါင်းလဒ်    C) trace    D) determinant")
    A = [[3.0, 1.0], [1.0, 3.0]]
    A1 = [[2.0, 2.0], [2.0, 2.0]]
    err = math.sqrt(sum((A[i][j] - A1[i][j]) ** 2 for i in range(2) for j in range(2)))
    print(f"  အဖြေ — B: rank-1 error = {err:.6f} = σ2 (ဖြတ်ပစ်သည့် singular value)")
    return abs(err - 2.0) < 1e-9


def quiz_2() -> bool:
    """Quiz 2 — PCA မစတင်မီ data ကို ဘာလုပ်ရသည် (module 05 quiz မေးခွန်း ၅)။"""
    print("quiz 2: PCA မစတင်မီ data ကို ဘာလုပ်ရသနည်း။")
    print("  A) feature တစ်ခုချင်း၏ mean နုတ်၍ center လုပ်ရသည်    B) normalize လုပ်ရသည်    C) shuffle လုပ်ရသည်    D) transpose လုပ်ရသည်")
    data = [(1, 2), (3, 4), (5, 7), (7, 8)]
    n = len(data)
    xs = [p[0] for p in data]
    ys = [p[1] for p in data]
    mx = sum(xs) / n
    my = sum(ys) / n

    def top(M):
        v = [1.0, 0.0]
        for _ in range(200):
            w = [M[i][0] * v[0] + M[i][1] * v[1] for i in range(2)]
            nrm = math.hypot(w[0], w[1])
            v = [x / nrm for x in w]
        return v

    cxx = sum((x - mx) ** 2 for x in xs) / (n - 1)
    cyy = sum((y - my) ** 2 for y in ys) / (n - 1)
    cxy = sum((x - mx) * (y - my) for x, y in data) / (n - 1)
    sxx = sum(x * x for x in xs) / (n - 1)
    syy = sum(y * y for y in ys) / (n - 1)
    sxy = sum(x * y for x, y in data) / (n - 1)
    vc = top([[cxx, cxy], [cxy, cyy]])
    vu = top([[sxx, sxy], [sxy, syy]])
    print(f"  အဖြေ — A: centered PC1 = [{vc[0]:.4f}, {vc[1]:.4f}]; uncentered = [{vu[0]:.4f}, {vu[1]:.4f}] — မတူညီ")
    print("           mean နုတ်ခြင်းသည် PCA ၏ ပထမအဆင့် ဖြစ်သည်")
    return abs(abs(vc[0]) - abs(vu[0])) > 1e-3


def quiz_3() -> bool:
    """Quiz 3 — d = 1024 layer တွင် rank r = 8 LoRA ၏ parameter ရာခိုင်နှုန်း (module 05 မှ ကိန်းအသစ်)။"""
    print("quiz 3: d = 1024 weight matrix ကို rank r = 8 LoRA ဖြင့် ကိုယ်စားပြုလျှင် parameter အရေအတွက်သည် မူရင်း၏ မည်မျှရာခိုင်နှုန်းနည်း။")
    print("  A) 0.78%    B) 1.5625%    C) 8%    D) 16%")
    d = 1024
    r = 8
    pct = 100.0 * (2 * d * r) / (d * d)
    print(f"  အဖြေ — B: 2 d r = {2 * d * r}, d^2 = {d * d}, ratio = {pct}%")
    return abs(pct - 1.5625) < 1e-9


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
