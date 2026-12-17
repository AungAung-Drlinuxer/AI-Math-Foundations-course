#!/usr/bin/env python3
"""Module 04 — Async JavaScript lab (standard library only, offline, deterministic).

Exercise 1: event loop order — call stack, microtask queue, task queue (lists)
Exercise 2: Promise states and .then chaining (simulated Promise object)
Exercise 3: Promise combinators — all / allSettled / race / any policies
Exercise 4: retry with exponential backoff — delay schedule and success

Run: python3 modules/04_async_javascript/lab.py
"""


def exercise_1() -> None:
    """Event loop ၏ အစဉ်ကို list ဖြင့် simulate လုပ်သည်။"""
    order = []
    microtasks = []
    tasks = []

    # synchronous code သည် call stack ပေါ်တွင် ချက်ချင်း run သည်
    order.append("sync start")
    tasks.append("timeout task")                      # setTimeout(fn, 0)
    microtasks.append("promise then")                 # Promise.resolve().then(fn)
    microtasks.append("queueMicrotask")
    order.append("sync end")

    # stack အလွတ်ဖြစ်လျှင် microtask အားလုံးကို အရင် ကုန်အောင် run သည်
    while microtasks:
        order.append(microtasks.pop(0))
    # ထို့နောက် task တစ်ခု run သည်
    if tasks:
        current = tasks.pop(0)
        order.append(current)
        # task အတွင်းမှ microtask ထပ်ထည့်လျှင် နောက် task မတိုင်မီ run ရမည်
        microtasks.append("microtask inside task")
        tasks.append("second task")
    while microtasks:
        order.append(microtasks.pop(0))
    if tasks:
        order.append(tasks.pop(0))

    expected = [
        "sync start",
        "sync end",
        "promise then",
        "queueMicrotask",
        "timeout task",
        "microtask inside task",
        "second task",
    ]
    assert order == expected, f"order mismatch: {order}"
    for line in order:
        print(f"  {line}")
    print("[OK] exercise_1 — event loop order passed")


class SimPromise:
    """Promise ၏ state machine ကို ရိုးရှင်းစွာ simulate လုပ်သည်။"""

    def __init__(self, executor=None):
        self.state = "pending"
        self.value = None
        self.reason = None
        self.callbacks = []
        if executor is not None:
            executor(self.resolve, self.reject)

    def resolve(self, value):
        if self.state != "pending":
            return  # settled promise သည် နောက်ထပ် မပြောင်းရ
        self.state = "fulfilled"
        self.value = value
        for cb in self.callbacks:
            cb(self)
        self.callbacks = []

    def reject(self, reason):
        if self.state != "pending":
            return
        self.state = "rejected"
        self.reason = reason
        for cb in self.callbacks:
            cb(self)
        self.callbacks = []

    def then(self, on_fulfilled):
        out = SimPromise()

        def run(p):
            if p.state == "fulfilled":
                result = on_fulfilled(p.value)
                if isinstance(result, SimPromise):
                    result.then(out.resolve)
                    result.callbacks.append(lambda q: out.reject(q.reason) if q.state == "rejected" else None)
                else:
                    out.resolve(result)
            else:
                out.reject(p.reason)  # rejection သည် chain တစ်လျှောက် စီးဆင်းသည်

        if self.state == "pending":
            self.callbacks.append(run)
        else:
            run(self)
        return out

    def catch(self, on_rejected):
        out = SimPromise()

        def run(p):
            if p.state == "rejected":
                out.resolve(on_rejected(p.reason))
            else:
                out.resolve(p.value)

        if self.state == "pending":
            self.callbacks.append(run)
        else:
            run(self)
        return out


def exercise_2() -> None:
    """Promise states, resolve/reject, .then chaining ကို စစ်သည်။"""
    p = SimPromise()
    assert p.state == "pending"
    p.resolve(10)
    assert p.state == "fulfilled" and p.value == 10
    p.resolve(99)  # settled ပြီးသား — မပြောင်းရ
    assert p.value == 10
    print(f"  states: pending -> fulfilled value={p.value}; second resolve ignored")

    q = SimPromise(lambda res, rej: rej("boom"))
    assert q.state == "rejected" and q.reason == "boom"
    print(f"  rejected reason={q.reason!r}")

    chain = SimPromise(lambda res, rej: res(5)).then(lambda n: n * 2).then(lambda n: f"value={n}")
    assert chain.state == "fulfilled" and chain.value == "value=10"
    print(f"  chain 5 -> *2 -> label = {chain.value!r}")

    # rejection သည် intermediate .then များကို ကျော်ပြီး catch ထံ ရောက်ရမည်
    caught = (
        SimPromise(lambda res, rej: rej("fail"))
        .then(lambda v: v + 1)
        .catch(lambda reason: f"caught {reason}")
    )
    assert caught.value == "caught fail"
    print(f"  rejection skips .then -> catch = {caught.value!r}")
    print("[OK] exercise_2 — promise states and chaining passed")


def exercise_3() -> None:
    """Combinator ၄ မျိုး၏ policy ကို settled result များဖြင့် စစ်သည်။"""
    results = [
        {"status": "fulfilled", "value": "a"},
        {"status": "rejected", "reason": "bad"},
        {"status": "fulfilled", "value": "c"},
    ]

    def p_all(rs):
        for r in rs:
            if r["status"] == "rejected":
                return {"status": "rejected", "reason": r["reason"]}
        return {"status": "fulfilled", "value": [r["value"] for r in rs]}

    def p_all_settled(rs):
        return list(rs)  # မည်သည့်အခါမျှ reject မလုပ်

    def p_race(rs):
        return rs[0]  # ပထမဆုံး settle သည့် result

    def p_any(rs):
        for r in rs:
            if r["status"] == "fulfilled":
                return r
        return {"status": "rejected", "reason": "AggregateError", "errors": [r["reason"] for r in rs]}

    assert p_all(results)["status"] == "rejected"          # fail-fast
    assert p_all([results[0], results[2]])["value"] == ["a", "c"]
    settled = p_all_settled(results)
    assert len(settled) == 3 and settled[1]["status"] == "rejected"
    assert p_race(results)["value"] == "a"
    assert p_any(results)["value"] == "a"                  # ပထမ အောင်မြင်မှု
    all_bad = [{"status": "rejected", "reason": "x"}, {"status": "rejected", "reason": "y"}]
    agg = p_any(all_bad)
    assert agg["reason"] == "AggregateError" and agg["errors"] == ["x", "y"]
    print("  all: one rejection -> rejected (fail-fast)")
    print("  allSettled: 3 results kept (2 fulfilled, 1 rejected)")
    print("  race: first settled wins -> 'a'")
    print("  any: first success 'a'; all-fail -> AggregateError ['x', 'y']")
    print("[OK] exercise_3 — promise combinators passed")


def exercise_4() -> None:
    """Retry with exponential backoff — baseMs * 2^(attempt-1) schedule။"""
    waits = []

    def retry(fn, retries=3, base_ms=10):
        attempt = 0
        while True:
            attempt += 1
            try:
                return fn(attempt), attempt
            except RuntimeError:
                if attempt > retries:
                    raise
                wait = base_ms * 2 ** (attempt - 1)
                waits.append(wait)

    # ပထမ ၂ ကြိမ် ပျက်ပြီး တတိယကြိမ် အောင်မြင်သည့် fake task
    def flaky(attempt):
        if attempt <= 2:
            raise RuntimeError(f"transient failure (attempt {attempt})")
        return "ok"

    value, attempts = retry(flaky, retries=3, base_ms=10)
    assert value == "ok" and attempts == 3
    assert waits == [10, 20], waits  # exponential backoff schedule
    print(f"  flaky task: success on attempt {attempts}, backoff waits = {waits} ms")

    # retries ကုန်လျှင် error ပြန်ပစ်ရမည်
    def doomed(attempt):
        raise RuntimeError("always fails")

    try:
        retry(doomed, retries=1, base_ms=5)
        raise AssertionError("should have raised")
    except RuntimeError as err:
        print(f"  retries exhausted -> rethrown: {err}")
    print("[OK] exercise_4 — retry with backoff passed")


if __name__ == "__main__":
    exercise_1()
    exercise_2()
    exercise_3()
    exercise_4()
    print("[PASS] All 4/4 exercises passed successfully.")
