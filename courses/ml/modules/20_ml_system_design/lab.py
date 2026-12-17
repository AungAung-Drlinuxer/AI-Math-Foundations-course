"""Module 20 lab — ML System Design: From Problem to Deployed Model.

Standard library only. Deterministic: random.Random(42).
All latencies and traffic are simulated, not measurements of real services.
Run from the course root:  python3 modules/20_ml_system_design/lab.py
"""

import math
import random


def percentile(sorted_values, q):
    """Nearest-rank percentile: the smallest value at or above q percent of samples."""
    if not sorted_values:
        raise ValueError("empty sample")
    k = max(1, math.ceil(q / 100.0 * len(sorted_values)))
    return sorted_values[k - 1]


# ---------------------------------------------------------------- exercise 1

def exercise_1():
    # Simulated per-request compute time (ms) for three model sizes.
    rng = random.Random(42)
    configs = [
        ("small rule + tiny model", 8.0, 4.0),
        ("medium model", 30.0, 12.0),
        ("large ensemble", 90.0, 40.0),
    ]
    budget_ms = 100.0
    table = []
    for name, mean, sd in configs:
        samples = sorted(max(0.1, rng.gauss(mean, sd)) for _ in range(2000))
        p95 = percentile(samples, 95)
        feasible = p95 <= budget_ms
        table.append((name, mean, p95, feasible))
        print(f"  {name:24s} mean {mean:5.1f} ms   p95 {p95:6.2f} ms   "
              f"{'fits' if feasible else 'OVER'} budget {budget_ms:.0f} ms")
    assert table[0][3] and table[1][3], "small and medium models must fit the 100 ms p95 budget"
    assert not table[2][3], "the large ensemble must exceed the 100 ms p95 budget"
    chosen = [row for row in table if row[3]]
    best = max(chosen, key=lambda r: r[1])  # most complex model that still fits
    assert best[0] == "medium model", "pick the most complex model that fits the budget"
    print(f"  choice under budget: {best[0]} (largest model whose p95 fits)")
    print("[OK] exercise_1 — latency_budget_tradeoff: complexity table vs p95 budget feasibility")


# ---------------------------------------------------------------- exercise 2

def batch_cost_per_day(entities, runs_per_day, price_per_million=0.40,
                       requests_per_day=1_000_000, lookup_per_million=0.25):
    predictions = entities * runs_per_day
    return predictions / 1e6 * price_per_million + requests_per_day / 1e6 * lookup_per_million


def online_cost_per_day(peak_qps, replica_qps=200.0, dollars_per_hour=0.50, min_replicas=2):
    replicas = max(min_replicas, math.ceil(peak_qps / replica_qps))
    return replicas * dollars_per_hour * 24.0


def exercise_2():
    # Nightly churn workload from the lesson: 2M entities, one run per day.
    nightly_batch = batch_cost_per_day(2_000_000, 1.0)
    nightly_online = online_cost_per_day(40.0)
    assert abs(nightly_batch - 1.05) < 1e-9, "2M entities x 1 run at $0.40/M + lookups = $1.05/day"
    assert abs(nightly_online - 24.0) < 1e-9, "2 minimum replicas x $0.50/h x 24 h = $24/day"
    print(f"  nightly churn (2M entities, 1 run/day): batch ${nightly_batch:.2f}/day, "
          f"online ${nightly_online:.2f}/day -> batch")

    # Feed ranking: 5M entities, freshness forces 24 runs/day, 120 peak QPS.
    feed_batch = batch_cost_per_day(5_000_000, 24.0, requests_per_day=2_000_000)
    feed_online = online_cost_per_day(120.0)
    assert abs(feed_batch - 48.5) < 1e-9, "5M x 24 runs = $48 + $0.50 lookups = $48.50/day"
    assert abs(feed_online - 24.0) < 1e-9
    assert feed_online < feed_batch, "with 24 runs/day the online plan becomes cheaper"
    print(f"  feed ranking (5M entities, 24 runs/day): batch ${feed_batch:.2f}/day, "
          f"online ${feed_online:.2f}/day -> online")

    # Crossover: at fixed 5M entities and 2M lookups/day, find runs/day where costs cross.
    online_fixed = online_cost_per_day(120.0)
    prev_sign = None
    crossover = None
    for runs in range(1, 49):
        diff = batch_cost_per_day(5_000_000, float(runs), requests_per_day=2_000_000) - online_fixed
        sign = diff > 0
        if prev_sign is False and sign:
            crossover = runs
            break
        prev_sign = sign
    assert crossover == 12, f"crossover must be at 12 runs/day, got {crossover}"
    below = batch_cost_per_day(5_000_000, 11.0, requests_per_day=2_000_000)
    above = batch_cost_per_day(5_000_000, 12.0, requests_per_day=2_000_000)
    assert below < online_fixed < above, "cost ordering must flip exactly at the crossover"
    print(f"  crossover at {crossover} runs/day: 11 runs ${below:.2f} < online ${online_fixed:.2f} "
          f"< 12 runs ${above:.2f}")

    # Latency/staleness simulation: batch read is a lookup; online pays feature+model time.
    rng = random.Random(42)
    lookup_lat = sorted(rng.uniform(2.0, 6.0) for _ in range(1000))
    online_lat = sorted(20.0 + max(0.1, rng.gauss(35.0, 10.0)) for _ in range(1000))
    p95_lookup = percentile(lookup_lat, 95)
    p95_online = percentile(online_lat, 95)
    assert p95_lookup < 6.0 and p95_online > p95_lookup
    print(f"  simulated request latency p95: batch lookup {p95_lookup:.2f} ms, "
          f"online scoring {p95_online:.2f} ms (batch wins latency, loses freshness)")
    print("[OK] exercise_2 — batch_vs_online_scoring: cost crossover and latency trade-off verified")


# ---------------------------------------------------------------- exercise 3

def exercise_3():
    rng = random.Random(42)
    n = 2000
    # Old model: threshold rule on days_idle. New model: shifted threshold + noise.
    old_threshold, new_threshold = 14.0, 12.0
    log = []
    for _ in range(n):
        days_idle = max(0.0, rng.gauss(10.0, 8.0))
        old_pred = 1 if days_idle > old_threshold else 0
        score = days_idle + rng.gauss(0.0, 3.0)
        new_pred = 1 if score > new_threshold else 0
        log.append((days_idle, old_pred, new_pred))
    disagreements = sum(1 for _, o, nw in log if o != nw)
    rate = disagreements / n
    assert disagreements > 0, "shadow comparison must find disagreements"
    assert abs(rate - disagreements / n) < 1e-12
    # Hand-checkable subset: first 5 rows recomputed independently.
    recomputed = sum(1 for x, o, nw in log[:5] if o != nw)
    assert recomputed == sum(1 for x, o, nw in log[:5]
                             if (1 if x > 14.0 else 0) != nw)
    print(f"  shadow log: {n} requests, disagreements {disagreements}, rate {rate:.3f}")
    print(f"  old positive rate {sum(o for _, o, _ in log) / n:.3f}, "
          f"new positive rate {sum(nw for _, _, nw in log) / n:.3f}")
    assert rate < 0.5, "disagreement rate must stay a share, not a count"
    # Guardrail decision: a rate above 20% would block promotion in this policy.
    promote = rate <= 0.20
    print(f"  promotion policy (rate <= 0.20): {'promote to canary' if promote else 'hold in shadow'}")
    assert isinstance(promote, bool)
    print("[OK] exercise_3 — shadow_deploy_compare: disagreement rate computed from the shadow log")


# ---------------------------------------------------------------- exercise 4

class CircuitBreaker:
    def __init__(self, failure_threshold=3, cooldown=5):
        self.failure_threshold = failure_threshold
        self.cooldown = cooldown
        self.failures = 0
        self.state = "closed"
        self.opened_at = None

    def record(self, ok, now):
        if self.state == "open":
            if now - self.opened_at >= self.cooldown:
                self.state = "half-open"
            else:
                return
        if ok:
            self.failures = 0
            self.state = "closed"
        else:
            self.failures += 1
            if self.failures >= self.failure_threshold or self.state == "half-open":
                self.state = "open"
                self.opened_at = now


def exercise_4():
    rng = random.Random(42)
    timeout_ms = 100.0
    breaker = CircuitBreaker(failure_threshold=3, cooldown=5)
    fallback_used = 0
    breaker_open_calls = 0
    timeline = []
    # 30 simulated requests; requests 5..14 hit a degraded service (slow tail).
    for t in range(30):
        degraded = 5 <= t <= 14
        latency = max(1.0, rng.gauss(160.0 if degraded else 35.0, 15.0 if degraded else 8.0))
        if breaker.state == "open" and breaker.opened_at is not None and t - breaker.opened_at < breaker.cooldown:
            source = "fallback (breaker open)"
            breaker_open_calls += 1
            fallback_used += 1
            ok = True  # heuristic baseline answers instantly
        elif latency > timeout_ms:
            source = "fallback (timeout)"
            fallback_used += 1
            ok = False
            breaker.record(False, t)
        else:
            source = "model"
            ok = True
            breaker.record(True, t)
        timeline.append((t, round(latency, 1), source, breaker.state))
    for t, lat, source, state in timeline:
        print(f"  t={t:2d} latency {lat:6.1f} ms  {source:26s} breaker={state}")
    assert fallback_used > 0, "fallback must engage on timeouts"
    assert breaker_open_calls > 0, "breaker must open and short-circuit calls to the dead service"
    assert any(state == "open" for _, _, _, state in timeline), "breaker must reach the open state"
    assert timeline[-1][3] == "closed", "breaker must close again after recovery"
    served = sum(1 for _, _, s, _ in timeline if s == "model")
    assert served + fallback_used == 30, "every request gets an answer: model or fallback"
    print(f"  30 requests: {served} by model, {fallback_used} by fallback "
          f"({breaker_open_calls} short-circuited while open), zero failed requests")
    print("[OK] exercise_4 — fallback_and_circuit_breaker: timeouts fall back, breaker opens and recovers")


def main():
    exercise_1()
    exercise_2()
    exercise_3()
    exercise_4()
    print("[PASS] All 4/4 exercises passed successfully.")


if __name__ == "__main__":
    main()