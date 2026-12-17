"""Module 19 lab — Feature Stores and Training-Serving Skew.

Standard library only. Deterministic: random.Random(42).
Run from the course root:  python3 modules/19_feature_stores/lab.py
"""

import bisect
import hashlib
import random
from collections import defaultdict
from dataclasses import dataclass, field


# ---------------------------------------------------------------- data model

@dataclass(frozen=True)
class Event:
    entity: str
    day: int
    amount: float


@dataclass(frozen=True)
class FeatureDefinition:
    name: str
    entity: str
    aggregate: str
    window_days: object  # int or None
    default: float
    version: int = 1

    def ref(self):
        return f"{self.name}@{self.version}"

    def fingerprint(self):
        payload = (
            f"{self.name}|{self.entity}|{self.aggregate}|"
            f"{self.window_days}|{self.default}|{self.version}"
        )
        return hashlib.sha256(payload.encode("utf-8")).hexdigest()[:12]

    def compute(self, events, as_of):
        visible = [e for e in events if e.day <= as_of]
        if self.window_days is not None:
            visible = [e for e in visible if e.day > as_of - self.window_days]
        if self.aggregate == "count":
            return float(len(visible))
        if self.aggregate == "sum":
            return round(sum(e.amount for e in visible), 2)
        if self.aggregate == "days_since_last":
            return float(as_of - max(e.day for e in visible)) if visible else self.default
        raise ValueError(f"unknown aggregate {self.aggregate!r}")


class FeatureRegistry:
    def __init__(self):
        self._defs = {}

    def register(self, definition):
        key = (definition.name, definition.version)
        if key in self._defs and self._defs[key] != definition:
            raise ValueError(f"{definition.ref()} already registered with a different definition")
        self._defs[key] = definition

    def resolve(self, reference):
        if "@" in reference:
            name, _, ver = reference.partition("@")
            if not ver:
                raise ValueError(f"reference {reference!r} has '@' but no version number")
            return self._defs[(name, int(ver))]
        versions = [v for (n, v) in self._defs if n == reference]
        if not versions:
            raise KeyError(reference)
        return self._defs[(reference, max(versions))]

    def compute(self, reference, events, as_of):
        d = self.resolve(reference)
        return {d.ref(): d.compute(events, as_of)}


@dataclass(frozen=True)
class FeatureRow:
    entity: str
    day: int
    values: dict = field(compare=False)


@dataclass(frozen=True)
class LabelRow:
    entity: str
    day: int
    label: int


def group_events(events):
    by_entity = defaultdict(list)
    for e in events:
        by_entity[e.entity].append(e)
    return by_entity


def backfill(registry, refs, events, days):
    rows = []
    for entity, entity_events in sorted(group_events(events).items()):
        for day in days:
            values = {}
            for ref in refs:
                values.update(registry.compute(ref, entity_events, day))
            rows.append(FeatureRow(entity, day, values))
    return rows


def point_in_time_join(labels, rows, ttl_days=None):
    by_entity = defaultdict(list)
    for row in rows:
        by_entity[row.entity].append(row)
    days_index = {}
    for entity, entity_rows in by_entity.items():
        entity_rows.sort(key=lambda r: r.day)
        days_index[entity] = [r.day for r in entity_rows]
    joined = []
    for label in labels:
        days = days_index.get(label.entity, [])
        pos = bisect.bisect_right(days, label.day) - 1
        match = by_entity[label.entity][pos] if pos >= 0 else None
        if match is not None and ttl_days is not None and label.day - match.day > ttl_days:
            match = None
        joined.append((label, match))
    return joined


def naive_latest_join(labels, rows):
    latest = {}
    for row in rows:
        if row.entity not in latest or row.day > latest[row.entity].day:
            latest[row.entity] = row
    return [(label, latest.get(label.entity)) for label in labels]


class OnlineStore:
    def __init__(self, ttl_days):
        self.ttl_days = ttl_days
        self._latest = {}

    def write(self, row):
        current = self._latest.get(row.entity)
        if current is None or row.day >= current.day:
            self._latest[row.entity] = row

    def read(self, entity, now):
        row = self._latest.get(entity)
        if row is None or row.day > now or now - row.day > self.ttl_days:
            return None
        return dict(row.values)


def materialize(rows, store, job_day):
    for row in rows:
        if row.day <= job_day:
            store.write(row)


def detect_skew(training, serving, features, tolerance=1e-6, max_mismatch_rate=0.01):
    if set(training) != set(serving):
        raise ValueError("keys differ between the two views: log and compare the same requests")
    if not training:
        raise ValueError("no requests to compare")
    keys = sorted(training)
    reports = []
    for feature in features:
        diffs = [abs(training[k][feature] - serving[k][feature]) for k in keys]
        mismatches = sum(1 for d in diffs if d > tolerance)
        rate = mismatches / len(keys)
        mean_diff = sum(diffs) / len(keys)
        reports.append((feature, rate, mean_diff, rate > max_mismatch_rate))
    return reports


def legacy_serving_features(events, as_of, window_days=30):
    """Second code path: window includes one extra day, new-user default is -1."""
    visible = [e for e in events if as_of - window_days <= e.day <= as_of]
    count = float(len(visible))
    idle = float(as_of - max(e.day for e in visible)) if visible else -1.0
    return count, idle


# ---------------------------------------------------------------- exercises

def exercise_1():
    # Hand example from the lesson: weekly rows, label at day 16.
    rows = [
        FeatureRow("u1", 7, {"purchases_30d@1": 4.0}),
        FeatureRow("u1", 14, {"purchases_30d@1": 3.0}),
        FeatureRow("u1", 21, {"purchases_30d@1": 1.0}),
        FeatureRow("u1", 28, {"purchases_30d@1": 0.0}),
    ]
    label = LabelRow("u1", 16, 1)
    pit = point_in_time_join([label], rows)
    naive = naive_latest_join([label], rows)
    assert pit[0][1] is not None and pit[0][1].day == 14, "PIT join must select the latest row at or before day 16"
    assert pit[0][1].values["purchases_30d@1"] == 3.0
    assert naive[0][1] is not None and naive[0][1].day == 28, "naive join copies the newest (future) row"
    print("  hand example: PIT selects day 14 (value 3), naive selects day 28 (future)")

    # Bulk check on generated data: no future row may enter a PIT join.
    rng = random.Random(42)
    events = []
    for u in range(60):
        for _ in range(rng.randint(3, 25)):
            events.append(Event(f"u{u}", rng.randint(1, 175), round(rng.uniform(5, 200), 2)))
    reg = FeatureRegistry()
    reg.register(FeatureDefinition("purchases_30d", "user", "count", 30, 0.0))
    days = list(range(7, 176, 7))
    rows = backfill(reg, ["purchases_30d@1"], events, days)
    labels = [LabelRow(f"u{u}", d, 0) for u in range(60) for d in (100, 120, 140)]
    pit = point_in_time_join(labels, rows, ttl_days=10)
    future = sum(1 for lab, m in pit if m is not None and m.day > lab.day)
    assert future == 0, f"PIT join leaked {future} future rows"
    naive = naive_latest_join(labels, rows)
    naive_future = sum(1 for lab, m in naive if m is not None and m.day > lab.day)
    assert naive_future > 0, "naive join should expose the time-travel leak"
    for lab, m in pit:
        if m is not None:
            assert lab.day - m.day <= 10, "TTL check must drop rows older than 10 days"
    print(f"  bulk check: {len(labels)} labels, PIT future rows = {future}, "
          f"naive future rows = {naive_future}")
    print("[OK] exercise_1 — point_in_time_join selects only past rows; naive join leaks the future")


def exercise_2():
    reg = FeatureRegistry()
    v1 = FeatureDefinition("spend_30d", "user", "sum", 30, 0.0, version=1)
    v2 = FeatureDefinition("spend_30d", "user", "sum", 7, 0.0, version=2)
    reg.register(v1)
    reg.register(v1)  # same definition twice is allowed
    reg.register(v2)
    assert v1.fingerprint() != v2.fingerprint(), "a definition change must change the version hash"
    try:
        reg.register(FeatureDefinition("spend_30d", "user", "sum", 14, 0.0, version=1))
        raise AssertionError("registry must reject a different definition with the same name+version")
    except ValueError:
        pass
    assert reg.resolve("spend_30d@1").window_days == 30
    assert reg.resolve("spend_30d").version == 2, "a bare name resolves to the latest version"
    try:
        reg.resolve("spend_30d@")
        raise AssertionError("'name@' without a version must raise ValueError")
    except ValueError:
        pass
    print(f"  spend_30d@1 hash {v1.fingerprint()} (window 30), "
          f"spend_30d@2 hash {v2.fingerprint()} (window 7)")

    rng = random.Random(42)
    events = [Event("u1", rng.randint(1, 100), round(rng.uniform(5, 100), 2)) for _ in range(20)]
    days = list(range(7, 101, 7))
    run_a = backfill(reg, ["spend_30d@1"], events, days)
    run_b = backfill(reg, ["spend_30d@1"], events, days)
    assert [(r.entity, r.day, r.values) for r in run_a] == [(r.entity, r.day, r.values) for r in run_b], \
        "backfill must be idempotent: two runs give identical rows"
    pinned = [r.values["spend_30d@1"] for r in run_a]
    latest = [r.values["spend_30d@2"] for r in backfill(reg, ["spend_30d"], events, days)]
    assert pinned != latest, "the two versions compute different values and must stay separate"
    print(f"  backfill idempotent over {len(run_a)} rows; v1 and v2 values differ as expected")
    print("[OK] exercise_2 — feature_versioning: hash changes with the definition, backfill is idempotent")


def exercise_3():
    rng = random.Random(42)
    events = []
    for u in range(40):
        for _ in range(rng.randint(2, 20)):
            events.append(Event(f"u{u}", rng.randint(1, 150), round(rng.uniform(5, 200), 2)))
    by_entity = group_events(events)
    reg = FeatureRegistry()
    reg.register(FeatureDefinition("purchases_30d", "user", "count", 30, 0.0))
    reg.register(FeatureDefinition("days_since_last_purchase", "user", "days_since_last", None, 365.0))
    refs = ["purchases_30d@1", "days_since_last_purchase@1"]
    days = list(range(7, 151, 7))
    rows = backfill(reg, refs, events, days)

    # Logged serving requests, days 141..150, including 10 new users with no history.
    requests = [(f"u{u}", d) for u in range(40) for d in (142, 146)]
    requests += [(f"new{u}", 145) for u in range(10)]
    labels = [LabelRow(e, d, 0) for e, d in requests]
    pit = dict(point_in_time_join(labels, rows))

    training, serving_legacy, serving_fixed = {}, {}, {}
    for lab, match in pit.items():
        key = (lab.entity, lab.day)
        base = match.values if match else {r: reg.resolve(r).default for r in refs}
        training[key] = dict(base)
        ee = by_entity.get(lab.entity, [])
        count, idle = legacy_serving_features(ee, lab.day)
        serving_legacy[key] = {"purchases_30d@1": count, "days_since_last_purchase@1": idle}
        serving_fixed[key] = dict(base)  # one definition, same snapshots

    feats = ["purchases_30d@1", "days_since_last_purchase@1"]
    legacy_reports = detect_skew(training, serving_legacy, feats)
    fixed_reports = detect_skew(training, serving_fixed, feats)
    for feature, rate, mean_diff, flagged in legacy_reports:
        print(f"  legacy path  {feature:32s} mismatch {rate:6.1%}  mean |diff| {mean_diff:7.2f}"
              f"  {'SKEW' if flagged else 'ok'}")
    assert any(flagged for _, _, _, flagged in legacy_reports), \
        "skew check must flag the second code path (extra window day, default -1 vs 365)"
    assert all(not flagged for _, _, _, flagged in fixed_reports), \
        "one definition with the same snapshots must show zero skew"
    assert all(rate == 0.0 for _, rate, _, _ in fixed_reports)
    print("  fixed path (one definition, same snapshots): mismatch 0.0% on every feature")
    print("[OK] exercise_3 — training_serving_skew: parity test catches the second code path")


def exercise_4():
    rng = random.Random(42)
    events = []
    for u in range(30):
        for _ in range(rng.randint(3, 20)):
            events.append(Event(f"u{u}", rng.randint(1, 140), round(rng.uniform(5, 200), 2)))
    reg = FeatureRegistry()
    reg.register(FeatureDefinition("purchases_30d", "user", "count", 30, 0.0))
    reg.register(FeatureDefinition("spend_30d", "user", "sum", 30, 0.0))
    refs = ["purchases_30d@1", "spend_30d@1"]
    days = list(range(7, 141, 7))
    rows = backfill(reg, refs, events, days)

    store = OnlineStore(ttl_days=10)
    materialize(rows, store, job_day=140)

    # Online read versus offline PIT join for the same entity and time.
    checked = 0
    for u in range(30):
        for now in (141, 143, 145, 150):
            lab = LabelRow(f"u{u}", now, 0)
            _, match = point_in_time_join([lab], rows, ttl_days=10)[0]
            online = store.read(f"u{u}", now)
            offline = match.values if match else None
            if offline is None:
                assert online is None, "expired offline value must also be missing online"
            else:
                assert online is not None
                for ref in refs:
                    assert abs(online[ref] - offline[ref]) < 1e-9, \
                        f"online/offline parity broken for {ref} at day {now}"
            checked += 1
    # TTL: with no new materialization, a day-160 read is 20 days old -> missing.
    assert store.read("u0", 160) is None, "a value older than the TTL must read as missing"
    print(f"  online vs offline parity on {checked} (entity, day) reads: all values match")
    print("  TTL 10 days: read at day 160 returns missing (row is 20 days old)")

    # Batch recomputation versus a streaming aggregate over the same window.
    by_entity = group_events(events)
    ee = sorted(by_entity["u0"], key=lambda e: e.day)
    stream_count, stream_sum = 0, 0.0
    active = []
    mismatches = 0
    for as_of in range(1, 176):
        for e in ee:
            if e.day == as_of:
                active.append(e)
                stream_count += 1
                stream_sum += e.amount
        active = [e for e in active if e.day > as_of - 30]
        stream_count = len(active)
        stream_sum = round(sum(e.amount for e in active), 2)
        batch_count = reg.resolve("purchases_30d@1").compute(ee, as_of)
        batch_sum = reg.resolve("spend_30d@1").compute(ee, as_of)
        if abs(stream_count - batch_count) > 1e-9 or abs(stream_sum - batch_sum) > 1e-6:
            mismatches += 1
    assert mismatches == 0, "streaming aggregate must equal batch recomputation on every day"
    print("  streaming vs batch aggregate over 175 days: 0 mismatches (tolerance 1e-6)")
    print("[OK] exercise_4 — online_offline_consistency: materialized values match the offline join")


def main():
    exercise_1()
    exercise_2()
    exercise_3()
    exercise_4()
    print("[PASS] All 4/4 exercises passed successfully.")


if __name__ == "__main__":
    main()