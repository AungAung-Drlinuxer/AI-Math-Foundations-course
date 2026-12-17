#!/usr/bin/env python3
"""Lab 21 — Monitoring Models in Production: PSI, KS, delayed-label decay, retrain policy."""
import bisect
import math
import random
from collections import deque


# ---------- shared helpers (stdlib only) ----------

def quantile_edges(reference, bins=10):
    """Bin edges at the reference quantiles (SOURCE Step 1)."""
    ordered = sorted(reference)
    n = len(ordered)
    edges = [ordered[min(n - 1, (n * i) // bins)] for i in range(1, bins)]
    return sorted(set(edges))


def bin_shares(values, edges):
    """Share of values falling in each quantile bin (bisect_right, as in SOURCE)."""
    counts = [0] * (len(edges) + 1)
    for v in values:
        counts[bisect.bisect_right(edges, v)] += 1
    total = sum(counts)
    return [c / total for c in counts]


def psi_from_fractions(expected, actual, eps=1e-4):
    """PSI over bin shares, clipped so an empty bin cannot make the log infinite."""
    total = 0.0
    for e, a in zip(expected, actual):
        e, a = max(e, eps), max(a, eps)
        total += (a - e) * math.log(a / e)
    return total


def psi(reference, current, bins=10):
    edges = quantile_edges(reference, bins)
    return psi_from_fractions(bin_shares(reference, edges), bin_shares(current, edges))


def psi_band(value):
    """Convention bands from SOURCE: <0.1 stable, 0.1-0.25 moderate, >0.25 significant."""
    if value > 0.25:
        return "significant"
    if value >= 0.1:
        return "moderate"
    return "stable"


def ks_statistic(sample_a, sample_b):
    """Two-sample KS statistic: largest gap between the empirical CDFs (ties handled)."""
    a, b = sorted(sample_a), sorted(sample_b)
    n, m = len(a), len(b)
    i = j = 0
    d = 0.0
    while i < n and j < m:
        x = min(a[i], b[j])
        while i < n and a[i] <= x:
            i += 1
        while j < m and b[j] <= x:
            j += 1
        d = max(d, abs(i / n - j / m))
    return d


def ks_pvalue(sample_a, sample_b, d=None):
    """Asymptotic Kolmogorov-distribution p-value (SOURCE Step 2)."""
    if d is None:
        d = ks_statistic(sample_a, sample_b)
    n, m = len(sample_a), len(sample_b)
    lam = math.sqrt(n * m / (n + m)) * d
    total = 0.0
    for k in range(1, 101):
        total += (-1) ** (k - 1) * math.exp(-2.0 * k * k * lam * lam)
    return min(1.0, max(0.0, 2.0 * total))


def chi_square_test(reference_counts, current_counts):
    """2-row contingency chi-square with dof = k - 1 and Cramer's V (SOURCE Step 3)."""
    categories = [c for c in sorted(set(reference_counts) | set(current_counts))
                  if reference_counts.get(c, 0) + current_counts.get(c, 0) > 0]
    rows = [[reference_counts.get(c, 0) for c in categories],
            [current_counts.get(c, 0) for c in categories]]
    row_totals = [sum(r) for r in rows]
    grand = sum(row_totals)
    if len(categories) < 2 or 0 in row_totals:
        return {"chi2": 0.0, "dof": 0, "v": 0.0}
    statistic = 0.0
    for col, _ in enumerate(categories):
        col_total = rows[0][col] + rows[1][col]
        for r in range(2):
            expected = row_totals[r] * col_total / grand
            statistic += (rows[r][col] - expected) ** 2 / expected
    return {"chi2": statistic, "dof": len(categories) - 1,
            "v": math.sqrt(statistic / grand)}


# ---------- Exercise 1: Population Stability Index ----------

def exercise_1():
    rng = random.Random(42)
    reference = [rng.gauss(100.0, 20.0) for _ in range(1000)]
    same = [rng.gauss(100.0, 20.0) for _ in range(500)]
    mild = [rng.gauss(106.0, 20.0) for _ in range(500)]
    shifted = [rng.gauss(118.0, 24.0) for _ in range(500)]

    psi_same = psi(reference, same)
    psi_mild = psi(reference, mild)
    psi_shift = psi(reference, shifted)

    # Hand-computed PSI on two bins: shares 0.5/0.5 vs 0.8/0.2.
    hand = (0.8 - 0.5) * math.log(0.8 / 0.5) + (0.2 - 0.5) * math.log(0.2 / 0.5)
    hand_value = 0.3 * math.log(1.6) + 0.3 * math.log(2.5)
    psi_hand = psi_from_fractions([0.5, 0.5], [0.8, 0.2])
    assert abs(psi_hand - hand_value) < 1e-12, "PSI must match the hand computation"

    assert psi_band(psi_same) == "stable" and psi_same < 0.1, \
        f"clean window should be stable, got PSI {psi_same:.4f}"
    assert psi_same < psi_mild < psi_shift, "PSI must grow with the size of the shift"
    assert psi_shift > 0.25 and psi_band(psi_shift) == "significant", \
        f"mean shift 100->118 must be significant, got {psi_shift:.4f}"
    # Deterministic moderate-band example: shares [0.5, 0.5] vs [0.7, 0.3].
    psi_mod = psi_from_fractions([0.5, 0.5], [0.7, 0.3])
    assert 0.1 <= psi_mod <= 0.25 and psi_band(psi_mod) == "moderate", \
        f"[0.7, 0.3] vs [0.5, 0.5] should be moderate, got {psi_mod:.4f}"
    assert psi_band(0.30) == "significant" and psi_band(0.15) == "moderate"
    # PSI is symmetric: swapping reference and current gives the same value.
    assert abs(psi_from_fractions([0.5, 0.5], [0.8, 0.2])
               - psi_from_fractions([0.8, 0.2], [0.5, 0.5])) < 1e-12
    # A shift beyond every reference decile is significant (> 0.25).
    far = [rng.gauss(160.0, 20.0) for _ in range(500)]
    psi_far = psi(reference, far)
    assert psi_band(psi_far) == "significant", f"large shift must be significant, got {psi_far:.4f}"

    print(f"PSI clean window  = {psi_same:.4f} ({psi_band(psi_same)})")
    print(f"PSI mean 100->106 = {psi_mild:.4f} ({psi_band(psi_mild)})")
    print(f"PSI mean 100->118 = {psi_shift:.4f} ({psi_band(psi_shift)})")
    print(f"PSI [0.7,0.3] vs [0.5,0.5] = {psi_mod:.4f} ({psi_band(psi_mod)})")
    print(f"PSI mean 100->160 = {psi_far:.4f} ({psi_band(psi_far)})")
    print(f"hand PSI [0.5,0.5] vs [0.8,0.2] = {psi_hand:.6f} = 0.3*ln(1.6) + 0.3*ln(2.5)")
    print("[OK] exercise_1 — psi_drift_score: decile-bin PSI, bands and hand check")


# ---------- Exercise 2: two-sample KS statistic ----------

def exercise_2():
    # Hand example with ties: sorted union 1,2,3,4,5,7,8.
    a = [1, 2, 3, 4, 5]
    b = [2, 4, 5, 7, 8]
    d_hand = ks_statistic(a, b)
    assert abs(d_hand - 0.4) < 1e-12, f"hand-computed D must be 2/5, got {d_hand}"
    assert ks_statistic(a, a) == 0.0, "identical samples must give D = 0"
    assert ks_statistic([1, 2, 3], [10, 11, 12]) == 1.0, "disjoint samples must give D = 1"

    rng = random.Random(42)
    ref = [rng.gauss(100.0, 20.0) for _ in range(500)]
    cur_clean = [rng.gauss(100.0, 20.0) for _ in range(500)]
    cur_shift = [rng.gauss(118.0, 24.0) for _ in range(500)]

    d_clean = ks_statistic(ref, cur_clean)
    d_shift = ks_statistic(ref, cur_shift)
    p_clean = ks_pvalue(ref, cur_clean, d_clean)
    p_shift = ks_pvalue(ref, cur_shift, d_shift)

    # Clean samples can still give p ~ 0.05 by chance (this seed gives 0.0495);
    # the alert policy therefore uses a corrected alpha of 0.005, not 0.05.
    assert d_clean < 0.1 and p_clean > 0.005, "clean samples must look alike"
    assert d_shift > 0.25 and p_shift < 0.005, \
        f"shifted samples must give large D and tiny p, got D={d_shift:.3f}, p={p_shift:.2e}"

    print(f"hand D([1,2,3,4,5], [2,4,5,7,8]) = {d_hand:.3f} (gap at x=4: 0.8 - 0.4)")
    print(f"clean   D = {d_clean:.4f}, p = {p_clean:.4f}")
    print(f"shifted D = {d_shift:.4f}, p = {p_shift:.2e}")
    print("[OK] exercise_2 — ks_test_from_scratch: empirical-CDF walk, hand D = 0.4")


# ---------- Exercise 3: delayed labels and performance decay ----------

def make_stream(rng):
    """9000 payment events with two injected changes (SOURCE Step 6).

    Segments: 0-2999 reference, 3000-4999 covariate drift,
    5000-6499 back to normal, 6500-8999 concept drift (boundary 120 -> 105).
    Label = 1 (fraud) when amount > boundary.
    """
    events = []
    for i in range(9000):
        if 3000 <= i < 5000:
            amount = rng.gauss(118.0, 24.0)
        else:
            amount = rng.gauss(100.0, 20.0)
        boundary = 105.0 if i >= 6500 else 120.0
        label = 1 if amount > boundary else 0
        events.append((amount, label))
    return events


def exercise_3():
    rng = random.Random(42)
    events = make_stream(rng)
    # Model: threshold on amount, fitted on the first 2000 events (grid search).
    train = events[:2000]
    candidates = sorted({round(a, 1) for a, _ in train})
    best_t, best_acc = candidates[0], -1.0
    for t in candidates:
        acc = sum((1 if a > t else 0) == y for a, y in train) / len(train)
        if acc > best_acc:
            best_t, best_acc = t, acc
    threshold = best_t
    assert 115.0 <= threshold <= 125.0, f"fitted threshold should sit near 120, got {threshold}"

    size, step, label_delay = 500, 250, 500
    buf = deque(maxlen=size)
    labeled = deque(maxlen=size)  # (prediction, label) pairs, 500 events late
    records = []
    for i, (amount, label) in enumerate(events):
        pred = 1 if amount > threshold else 0
        buf.append((pred, label))
        if i >= label_delay:
            labeled.append((events[i - label_delay][1],
                            1 if events[i - label_delay][0] > threshold else 0))
        if i + 1 >= size and (i + 1 - size) % step == 0 and len(labeled) == size:
            acc = sum(p == y for y, p in labeled) / size
            records.append((i + 1, acc))

    pre = [acc for end, acc in records if end <= 3000]
    cov = [acc for end, acc in records if 3500 <= end <= 5000]
    drift_windows = [(end, acc) for end, acc in records
                     if end >= 7000 and acc < 0.85]
    assert min(pre) >= 0.88, f"reference-period accuracy must stay high, got {min(pre):.3f}"
    assert min(cov) >= 0.85, \
        f"covariate drift must not break accuracy, got {min(cov):.3f}"
    assert drift_windows, "concept drift must show up in delayed-label accuracy"
    first_drop = drift_windows[0][0]
    assert 7000 <= first_drop <= 7500, \
        f"accuracy drop should surface around window 7250-7500, got {first_drop}"

    print(f"fitted threshold = {threshold:.1f} (train accuracy {best_acc:.3f})")
    print(f"accuracy before event 3000: min = {min(pre):.3f}")
    print(f"accuracy during covariate drift (3500-5000): min = {min(cov):.3f}")
    for end, acc in records:
        if 7000 <= end <= 8000:
            print(f"window end {end}: delayed-label accuracy = {acc:.3f}")
    print(f"first window with accuracy < 0.85: end = {first_drop}")
    print("[OK] exercise_3 — performance_decay_sim: concept drift caught via delayed labels")


# ---------- Exercise 4: retraining trigger policy ----------

class DriftAlertPolicy:
    """Numeric-feature policy from SOURCE Step 5, with persistence k = 2."""

    def __init__(self, psi_drift=0.25, psi_warn=0.1, ks_drift=0.2, alpha=0.005, patience=2):
        self.psi_drift, self.psi_warn = psi_drift, psi_warn
        self.ks_drift, self.alpha, self.patience = ks_drift, alpha, patience
        self.streak = 0

    def level(self, metrics):
        if metrics["psi"] >= self.psi_drift or (
                metrics["ks"] >= self.ks_drift and metrics["ks_p"] < self.alpha):
            return "drift"
        return "warn" if metrics["psi"] >= self.psi_warn else "ok"

    def update(self, metrics):
        lvl = self.level(metrics)
        if lvl == "drift":
            self.streak += 1
        else:
            self.streak = 0
        if self.streak == self.patience:
            return "ALERT"
        return lvl


def retrain_decision(input_breach, outcome_breach):
    """Retrain only when drift AND decayed performance both breach."""
    return "retrain" if (input_breach and outcome_breach) else "watch"


def exercise_4():
    rng = random.Random(42)
    events = make_stream(rng)
    reference_amounts = [a for a, _ in events[:2000]]
    edges = quantile_edges(reference_amounts, 10)
    ref_shares = bin_shares(reference_amounts, edges)
    ref_channels = {"app": 0, "store": 0, "web": 0}
    # Channel mix per segment (SOURCE Step 6): 35/15/50 vs 60/10/30 percent.
    def channel_of(i, r):
        if 3000 <= i < 5000:
            return "app" if r < 0.60 else ("store" if r < 0.70 else "web")
        return "app" if r < 0.35 else ("store" if r < 0.50 else "web")
    for i in range(2000):
        ref_channels[channel_of(i, rng.random())] += 1

    threshold = 120.0  # boundary the model learned in the reference period
    size, step, label_delay = 500, 250, 500
    policy = DriftAlertPolicy()
    buf_amount, buf_channel = deque(maxlen=size), deque(maxlen=size)
    labeled = deque(maxlen=size)
    ref_acc = None
    alerts = []
    decisions = []
    for i, (amount, label) in enumerate(events):
        buf_amount.append(amount)
        buf_channel.append(channel_of(i, rng.random()))
        if i >= label_delay:
            old_amount, old_label = events[i - label_delay]
            labeled.append((old_label, 1 if old_amount > threshold else 0))
        if i + 1 >= size and (i + 1 - size) % step == 0 and len(labeled) == size:
            end = i + 1
            cur_shares = bin_shares(list(buf_amount), edges)
            psi_val = psi_from_fractions(ref_shares, cur_shares)
            cur_channels = {}
            for c in buf_channel:
                cur_channels[c] = cur_channels.get(c, 0) + 1
            chi = chi_square_test(ref_channels, cur_channels)
            d = ks_statistic(reference_amounts, list(buf_amount))
            p = ks_pvalue(reference_amounts, list(buf_amount), d)
            level = policy.update({"psi": psi_val, "ks": d, "ks_p": p})
            if level == "ALERT":
                alerts.append(end)
            acc = sum(pred == y for y, pred in labeled) / size
            if ref_acc is None:
                ref_acc = acc
            input_breach = psi_val > 0.25 or chi["v"] >= 0.1
            outcome_breach = acc < ref_acc - 0.05
            decisions.append((end, input_breach, outcome_breach,
                              retrain_decision(input_breach, outcome_breach)))

    # The alert fires inside the covariate-drift segment, after k = 2 windows.
    assert alerts and 3250 <= alerts[0] <= 4000, f"unexpected first alert: {alerts}"
    # No alert while inputs are clean (5000-6500) or during pure concept drift.
    assert not [e for e in alerts if 5500 <= e <= 6500], "clean period must not alert"
    assert not [e for e in alerts if e >= 6750], "concept drift must not fire input alerts"

    cov = [row for row in decisions if 3500 <= row[0] <= 5000]
    concept = [row for row in decisions if row[0] >= 7500]
    clean = [row for row in decisions if 5500 <= row[0] <= 6500]
    assert all(r[1] and not r[2] and r[3] == "watch" for r in cov), \
        "covariate drift alone must not trigger retraining"
    assert all(not r[1] and r[2] and r[3] == "watch" for r in concept), \
        "performance decay alone must not trigger the combined retrain rule"
    assert all(not r[1] and not r[2] and r[3] == "watch" for r in clean), \
        "clean windows must not trigger anything"
    # Truth table: only the both-breach case retrains.
    assert retrain_decision(True, True) == "retrain"
    assert retrain_decision(True, False) == "watch"
    assert retrain_decision(False, True) == "watch"
    assert retrain_decision(False, False) == "watch"

    print(f"input-drift ALERT windows: {alerts}")
    print("covariate segment (3500-5000): input breach = True, outcome breach = False -> watch")
    print("concept segment (>=7500): input breach = False, outcome breach = True -> watch (collect labels)")
    print("combined rule: retrain fires only when input drift AND performance decay both breach")
    print("[OK] exercise_4 — retraining_trigger_policy: drift+decay gate, persistence k=2")


def main():
    exercise_1()
    exercise_2()
    exercise_3()
    exercise_4()
    print("[PASS] All 4/4 exercises passed successfully.")


if __name__ == "__main__":
    main()
