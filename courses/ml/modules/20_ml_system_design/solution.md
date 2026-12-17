# Module 20 — Solutions

အောက်ပါ အဖြေများသည် `lab.py` ၏ logic ကို အတိုချုပ် ပြန်ဖော်ထားခြင်း ဖြစ်သည်။ Run ရလဒ် `text` block များသည် `python3 modules/20_ml_system_design/lab.py` ကို ကိုယ်တိုင် run ၍ ရရှိသော အမှန်တကယ် output ဖြစ်သည်။ Latency နှင့် traffic အားလုံးသည် simulated ဖြစ်သည်။

## Exercise 1 — latency_budget_tradeoff

```python
import math
import random

def percentile(sorted_values, q):
    """Nearest-rank percentile: the smallest value at or above q percent of samples."""
    if not sorted_values:
        raise ValueError("empty sample")
    k = max(1, math.ceil(q / 100.0 * len(sorted_values)))
    return sorted_values[k - 1]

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
chosen = [row for row in table if row[3]]
best = max(chosen, key=lambda r: r[1])  # most complex model that still fits
```

**အဘယ်ကြောင့် ဤနည်းဖြင့် ရေးသနည်း** — Mean latency တစ်ခုတည်းက system ၏ အမြီးပိုင်း (tail) အပြုအမူကို မဖော်ပြပါ။ User အတွေ့အကြုံကို ဆုံးဖြတ်သည်မှာ p95/p99 ဖြစ်သဖြင့် sample 2000 ခုကို sort ပြီး nearest-rank percentile တွက်ရသည်။ `k = max(1, ceil(q/100 × n))` က q ရာခိုင်နှုန်းအထိ ရှိသော အနိမ့်ဆုံး rank ကို ပေးသည်။ Latency ကို 0.1 ms အောက် မဆင်းစေခြင်းက negative ဖြစ်နိုင်သော Gaussian tail ကို ရုပ်ပိုင်းအရ မဖြစ်နိုင်သည့် တန်ဖိုး မဖြစ်စေရန် ဖြစ်သည်။ Budget အတွင်း ဝင်သော model များထဲမှ complexity အမြင့်ဆုံးကို ရွေးခြင်းက latency constraint ကို လေးစားလျက် accuracy အခွင့်အလမ်း အများဆုံး ယူခြင်း ဖြစ်သည်။ Large ensemble ၏ p95 153.34 ms သည် mean 90 ms ထက် များစွာ ကြီးသည် — tail ကြောင့် budget ကျော်ခြင်း ဖြစ်သည်။

တကယ် run ရလဒ် —

```text
  small rule + tiny model  mean   8.0 ms   p95  14.79 ms   fits budget 100 ms
  medium model             mean  30.0 ms   p95  49.66 ms   fits budget 100 ms
  large ensemble           mean  90.0 ms   p95 153.34 ms   OVER budget 100 ms
  choice under budget: medium model (largest model whose p95 fits)
[OK] exercise_1 — latency_budget_tradeoff: complexity table vs p95 budget feasibility
```

## Exercise 2 — batch_vs_online_scoring

```python
import math

def batch_cost_per_day(entities, runs_per_day, price_per_million=0.40,
                       requests_per_day=1_000_000, lookup_per_million=0.25):
    predictions = entities * runs_per_day
    return predictions / 1e6 * price_per_million + requests_per_day / 1e6 * lookup_per_million

def online_cost_per_day(peak_qps, replica_qps=200.0, dollars_per_hour=0.50, min_replicas=2):
    replicas = max(min_replicas, math.ceil(peak_qps / replica_qps))
    return replicas * dollars_per_hour * 24.0

nightly_batch = batch_cost_per_day(2_000_000, 1.0)
nightly_online = online_cost_per_day(40.0)
feed_batch = batch_cost_per_day(5_000_000, 24.0, requests_per_day=2_000_000)
feed_online = online_cost_per_day(120.0)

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
```

**အဘယ်ကြောင့် ဤနည်းဖြင့် ရေးသနည်း** — Batch ၏ ဈေးသည် prediction အရေအတွက်နှင့် lookup အရေအတွက် နှစ်ခုပေါင်း ဖြစ်သည် — score လုပ်ရုံဖြင့် မပြီးဘဲ application က ဖတ်ရသည့် lookup cost ကိုပါ ထည့်တွက်ရမည်။ Online ၏ ဈေးသည် peak QPS အတွက် ငှားထားရသော replica အရေအတွက် × နာရီဈေး × 24 ဖြစ်သည် — traffic နည်းသည့် အချိန်များတွင်လည်း replica များ ဆက်ငှားနေရသဖြင့် idle cost ပါသည်။ `ceil` ဖြင့် replica ရေတွက်ခြင်းက capacity မလောက်သည့် အခြေအနေ မဖြစ်စေရန် ဖြစ်ပြီး `max(2, ...)` က availability အတွက် အနည်းဆုံး နှစ်ခု ထားသည်။ Crossover loop သည် sign change (အနုတ်မှ အပေါင်းသို့) ကို ရှာခြင်း ဖြစ်သဖြင့် ပထမဆုံး ကျော်သည့် runs/day ကို တိကျစွာ ပေးသည်။ 11 runs တွင် $22.50၊ 12 runs တွင် $24.50 ဖြစ်ပြီး $24.00 ကို အတိအကျ ကြားတွင် ဖြတ်သည်။

တကယ် run ရလဒ် —

```text
  nightly churn (2M entities, 1 run/day): batch $1.05/day, online $24.00/day -> batch
  feed ranking (5M entities, 24 runs/day): batch $48.50/day, online $24.00/day -> online
  crossover at 12 runs/day: 11 runs $22.50 < online $24.00 < 12 runs $24.50
  simulated request latency p95: batch lookup 5.83 ms, online scoring 70.96 ms (batch wins latency, loses freshness)
[OK] exercise_2 — batch_vs_online_scoring: cost crossover and latency trade-off verified
```

## Exercise 3 — shadow_deploy_compare

```python
import random

rng = random.Random(42)
n = 2000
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
promote = rate <= 0.20
```

**အဘယ်ကြောင့် ဤနည်းဖြင့် ရေးသနည်း** — Shadow deployment တွင် model အသစ်သည် traffic မိတ္တူကိုသာ ရပြီး decision မချပါ။ ထို့ကြောင့် user ထိခိုက်မှု လုံးဝ မရှိဘဲ old/new prediction ကွဲလွဲမှုကို တိုင်းနိုင်သည်။ Disagreement rate သည် count မဟုတ်ဘဲ share (`disagreements / n`) ဖြစ်ရမည် — traffic ပမာဏ မတူသော run များကို နှိုင်းယှဉ်နိုင်စေရန် ဖြစ်သည်။ Rate 0.132 သည် policy ၏ 0.20 အောက် ဖြစ်သဖြင့် canary သို့ တိုးမြှင့်ခွင့် ရသည်။ Rate မြင့်လွန်းလျှင် model အသစ်သည် အပြုအမူ အလွန်ကွဲပြားနေသဖြင့် shadow တွင် ဆိုင်းငံ့ပြီး စစ်ဆေးရမည်။ Positive rate နှစ်ခု (0.302 နှင့် 0.397) ကို သီးခြား တွက်ခြင်းက threshold ရွှေ့မှုကြောင့် positive အချိုး မည်မျှ ပြောင်းသည်ကို မြင်စေသည်။ ပထမ row 5 ခုကို သီးခြား ပြန်တွက်စစ်ခြင်းက log မှတ်သည့် logic ကိုယ်တိုင် မှန်ကြောင်း သက်သေပြသည်။

တကယ် run ရလဒ် —

```text
  shadow log: 2000 requests, disagreements 264, rate 0.132
  old positive rate 0.302, new positive rate 0.397
  promotion policy (rate <= 0.20): promote to canary
[OK] exercise_3 — shadow_deploy_compare: disagreement rate computed from the shadow log
```

## Exercise 4 — fallback_and_circuit_breaker

```python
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
```

Request loop ၏ အဓိက logic —

```python
for t in range(30):
    degraded = 5 <= t <= 14
    latency = max(1.0, rng.gauss(160.0 if degraded else 35.0, 15.0 if degraded else 8.0))
    if breaker.state == "open" and t - breaker.opened_at < breaker.cooldown:
        source = "fallback (breaker open)"   # service ကို မခေါ်တော့ပါ
        ok = True                            # heuristic baseline ချက်ချင်း ဖြေသည်
    elif latency > timeout_ms:
        source = "fallback (timeout)"
        ok = False
        breaker.record(False, t)
    else:
        source = "model"
        ok = True
        breaker.record(True, t)
```

**အဘယ်ကြောင့် ဤနည်းဖြင့် ရေးသနည်း** — Timeout ဖြစ်သော request တိုင်းသည် 100 ms စောင့်ပြီးမှ fallback ရသဖြင့် latency budget ကို ဖျက်ဆီးသည်။ Circuit breaker သည် ဆက်တိုက် failure 3 ခု (threshold) ရောက်လျှင် open ဖြစ်ပြီး cooldown 5 ခုအတွင်း service ကို လုံးဝ မခေါ်တော့ပါ — fallback က ချက်ချင်း ဖြေသဖြင့် request တိုင်း latency နည်းနည်းဖြင့် အဖြေရသည်။ Cooldown ကျော်လျှင် half-open သို့ ကူးပြီး ခေါ်ဆိုမှု တစ်ခု စမ်းသပ်ခွင့် ပေးသည်။ ထိုစမ်းသပ်မှု အောင်မြင်လျှင် closed ပြန်ဖြစ်ပြီး counter သုညချသည်။ ပျက်လျှင် ချက်ချင်း open ပြန်ဖြစ်သည် — ပျက်နေသော service ကို ဆက်တိုက် မထိစေရန် ဖြစ်သည်။ ဤ design တွင် heuristic baseline သည် fallback ဖြစ်သဖြင့် baseline ကို အရင် တည်ဆောက်ရမည့် အကြောင်းရင်းကို လက်တွေ့ ပြသသည်။ Request 30 ခုလုံး အဖြေရပြီး failed request သုည ဖြစ်သည် — model 18 ခု၊ fallback 12 ခု (breaker open အတွင်း short-circuit 8 ခု)။

တကယ် run ရလဒ် (timeline အပြည့်) —

```text
  t= 0 latency   33.8 ms  model                      breaker=closed
  t= 1 latency   33.6 ms  model                      breaker=closed
  t= 2 latency   34.1 ms  model                      breaker=closed
  t= 3 latency   40.6 ms  model                      breaker=closed
  t= 4 latency   34.0 ms  model                      breaker=closed
  t= 5 latency  137.5 ms  fallback (timeout)         breaker=closed
  t= 6 latency  165.0 ms  fallback (timeout)         breaker=closed
  t= 7 latency  156.0 ms  fallback (timeout)         breaker=open
  t= 8 latency  156.7 ms  fallback (breaker open)    breaker=open
  t= 9 latency  161.7 ms  fallback (breaker open)    breaker=open
  t=10 latency  163.5 ms  fallback (breaker open)    breaker=open
  t=11 latency  177.5 ms  fallback (breaker open)    breaker=open
  t=12 latency  169.8 ms  fallback (timeout)         breaker=open
  t=13 latency  161.7 ms  fallback (breaker open)    breaker=open
  t=14 latency  148.9 ms  fallback (breaker open)    breaker=open
  t=15 latency   26.9 ms  fallback (breaker open)    breaker=open
  t=16 latency   37.0 ms  fallback (breaker open)    breaker=open
  t=17 latency   45.5 ms  model                      breaker=closed
  t=18 latency   35.3 ms  model                      breaker=closed
  t=19 latency   34.1 ms  model                      breaker=closed
  t=20 latency   39.3 ms  model                      breaker=closed
  t=21 latency   23.4 ms  model                      breaker=closed
  t=22 latency   32.5 ms  model                      breaker=closed
  t=23 latency   38.9 ms  model                      breaker=closed
  t=24 latency   42.0 ms  model                      breaker=closed
  t=25 latency   33.1 ms  model                      breaker=closed
  t=26 latency   38.0 ms  model                      breaker=closed
  t=27 latency   37.0 ms  model                      breaker=closed
  t=28 latency   41.3 ms  model                      breaker=closed
  t=29 latency   26.1 ms  model                      breaker=closed
  30 requests: 18 by model, 12 by fallback (8 short-circuited while open), zero failed requests
[OK] exercise_4 — fallback_and_circuit_breaker: timeouts fall back, breaker opens and recovers
```

t=7 တွင် failure သုံးခု ပြည့်၍ breaker open ဖြစ်သည်။ t=12 တွင် cooldown (t=7 + 5) ကျော်သဖြင့် half-open စမ်းသပ်ခွင့် ရသော်လည်း latency 169.8 ms သည် timeout ကျော်နေဆဲ ဖြစ်၍ open ပြန်ဖြစ်သည်။ t=17 တွင် cooldown ထပ်ကျော်ပြီး service ပြန်ကောင်းလာသဖြင့် (latency 45.5 ms) model ဖြင့် ဖြေကာ closed ပြန်ဖြစ်သည်။

Lab တစ်ခုလုံး၏ နောက်ဆုံးလိုင်း —

```text
[PASS] All 4/4 exercises passed successfully.
```