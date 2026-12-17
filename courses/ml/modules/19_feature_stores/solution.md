# Module 19 — Solutions

အောက်ပါ အဖြေများသည် `lab.py` ၏ logic ကို အတိုချုပ် ပြန်ဖော်ထားခြင်း ဖြစ်သည်။ Run ရလဒ် `text` block များသည် `python3 modules/19_feature_stores/lab.py` ကို ကိုယ်တိုင် run ၍ ရရှိသော အမှန်တကယ် output ဖြစ်သည်။

## Exercise 1 — point_in_time_join

```python
import bisect
from collections import defaultdict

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
```

**အဘယ်ကြောင့် ဤနည်းဖြင့် ရေးသနည်း** — Entity တစ်ခုစီ၏ row များကို day ဖြင့် တစ်ကြိမ်သာ sort လုပ်ပြီး day စာရင်းကို index အဖြစ် ထားသည်။ `bisect_right(days, label.day)` သည် label day ထက် ကြီးသော ပထမနေရာကို ပြန်သဖြင့် `- 1` နှုတ်လျှင် label day အထိ (at or before) နောက်ဆုံး row ရသည်။ ဤ binary search ကြောင့် label တစ်ခုစီအတွက် ရှာဖွေမှုသည် O(log n) ဖြစ်သည်။ TTL check က ဟောင်းလွန်းသော row ကို missing အဖြစ် ပြောင်းသည်။ Naive join သည် entity key သက်သက်ဖြင့် နောက်ဆုံး row ကို ပြန်သောကြောင့် day 28 row (future) ကို day 16 label အတွက် ပေးမိသည် — ဤသည်မှာ time travel leak ဖြစ်သည်။

တကယ် run ရလဒ် —

```text
  hand example: PIT selects day 14 (value 3), naive selects day 28 (future)
  bulk check: 180 labels, PIT future rows = 0, naive future rows = 180
[OK] exercise_1 — point_in_time_join selects only past rows; naive join leaks the future
```

## Exercise 2 — feature_versioning

```python
import hashlib
from dataclasses import dataclass

@dataclass(frozen=True)
class FeatureDefinition:
    name: str
    entity: str
    aggregate: str
    window_days: object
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
        return self._defs[(reference, max(versions))]
```

**အဘယ်ကြောင့် ဤနည်းဖြင့် ရေးသနည်း** — Definition ၏ field အားလုံးကို string တစ်ခုအဖြစ် ပေါင်းပြီး SHA-256 hash တွက်ခြင်းက definition ပြောင်းလဲမှုတိုင်းကို fingerprint ပြောင်းလဲမှုအဖြစ် ဖော်ပြသည်။ `(name, version)` key ဖြင့် သိမ်းခြင်းက version အဟောင်းကို မဖျက်ဘဲ ထားနိုင်စေသည် — model အဟောင်းများသည် `spend_30d@1` ဖြင့် မိမိတို့ လေ့လာခဲ့သည့် definition ကို ဆက်ဖတ်နိုင်သည်။ Name+version တူပြီး definition မတူသော registration ကို ငြင်းပယ်ခြင်းက "version တစ်ခုတွင် အဓိပ္ပာယ် တစ်ခုတည်း" ဟူသော အာမခံချက်ကို ထိန်းသိမ်းသည်။ Backfill သည် input တူလျှင် output တူရမည် (idempotent) — retry တစ်ခုက history ကို မပြောင်းလဲစေရန် ဖြစ်သည်။

တကယ် run ရလဒ် —

```text
  spend_30d@1 hash 02331c8a2690 (window 30), spend_30d@2 hash b49588502908 (window 7)
  backfill idempotent over 14 rows; v1 and v2 values differ as expected
[OK] exercise_2 — feature_versioning: hash changes with the definition, backfill is idempotent
```

## Exercise 3 — training_serving_skew

```python
def legacy_serving_features(events, as_of, window_days=30):
    """Second code path: window includes one extra day, new-user default is -1."""
    visible = [e for e in events if as_of - window_days <= e.day <= as_of]
    count = float(len(visible))
    idle = float(as_of - max(e.day for e in visible)) if visible else -1.0
    return count, idle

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
```

**အဘယ်ကြောင့် ဤနည်းဖြင့် ရေးသနည်း** — Legacy path ၏ `as_of - window_days <= e.day` သည် registry definition ၏ `e.day > as_of - window_days` နှင့် တစ်ရက် ကွာသည်။ ထို့ပြင် user အသစ်အတွက် -1 သည် training ၏ 365 နှင့် ကွာသည်။ Skew check သည် key set တူညီမှုကို အရင် စစ်သည် — request ပျောက်နေလျှင် skew ကို ဖုံးကွယ်နိုင်သောကြောင့် ဖြစ်သည်။ Tolerance 1e-6 အောက် ကွာခြားချက်ကို floating-point noise ဟု သတ်မှတ်ပြီး၊ mismatch rate 1% ကျော်မှ flag ထုတ်ခြင်းက အသေးအဖွဲ ကွာခြားချက်ကြောင့် alert မလွန်ကဲစေရန် ဖြစ်သည်။ Fixed path သည် definition တစ်ခုတည်းကို snapshot တူညီစွာ ဖတ်သဖြင့် skew သုည ရသည် — ဤသည်မှာ Rule #32 ၏ code reuse နိယာမ သက်သေ ဖြစ်သည်။

တကယ် run ရလဒ် —

```text
  legacy path  purchases_30d@1                  mismatch  33.3%  mean |diff|    0.43  SKEW
  legacy path  days_since_last_purchase@1       mismatch  94.4%  mean |diff|   55.21  SKEW
  fixed path (one definition, same snapshots): mismatch 0.0% on every feature
[OK] exercise_3 — training_serving_skew: parity test catches the second code path
```

`days_since_last_purchase` ၏ mismatch 94.4% သည် အများစုမှာ stale snapshot ကြောင့် ဖြစ်ပြီး mean |diff| 55.21 ၏ ကြီးမားမှုသည် user အသစ်များ၏ -1 နှင့် 365 ကွာခြားချက်ကြောင့် ဖြစ်သည်။

## Exercise 4 — online_offline_consistency

```python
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
```

**အဘယ်ကြောင့် ဤနည်းဖြင့် ရေးသနည်း** — Online store သည် entity တစ်ခုလျှင် နောက်ဆုံး row တစ်ခုသာ ထားသဖြင့် read သည် O(1) ဖြစ်သည်။ Write တွင် `row.day >= current.day` စစ်ခြင်းက row အဟောင်းက row အသစ်ကို မဖုံးစေရန် ဖြစ်သည်။ Read ၏ condition သုံးခု — row မရှိခြင်း၊ row day သည် now ထက် နောက်ကျခြင်း (future)၊ TTL ကျော်ခြင်း — သည် offline PIT join ၏ စည်းမျဉ်းများနှင့် တစ်ထပ်တည်း တူညီသည်။ ထို့ကြောင့် materialize လုပ်ထားသော row များအတွက် online read နှင့် offline join သည် တန်ဖိုးတူရမည်။ Streaming aggregate တွင် window ထဲသို့ event ဝင်/ထွက် ပြုလုပ်ပြီး ပြန်ပေါင်းခြင်းသည် batch recomputation နှင့် တူရမည် — မတူလျှင် serving path တစ်ခုခု၏ window logic မှားနေသည်ဟု သံသယရှိရမည်။

တကယ် run ရလဒ် —

```text
  online vs offline parity on 120 (entity, day) reads: all values match
  TTL 10 days: read at day 160 returns missing (row is 20 days old)
  streaming vs batch aggregate over 175 days: 0 mismatches (tolerance 1e-6)
[OK] exercise_4 — online_offline_consistency: materialized values match the offline join
```

Lab တစ်ခုလုံး၏ နောက်ဆုံးလိုင်း —

```text
[PASS] All 4/4 exercises passed successfully.
```