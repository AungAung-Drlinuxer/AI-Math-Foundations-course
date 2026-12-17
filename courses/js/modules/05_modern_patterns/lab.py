#!/usr/bin/env python3
"""Module 05 — Modern Patterns lab (standard library only, offline, deterministic).

Exercise 1: optional chaining (?.) and nullish coalescing (??) semantics
Exercise 2: fetch-style API client — response.ok check, JSON parse, fixture fallback
Exercise 3: debounce and throttle scheduling on a deterministic virtual clock
Exercise 4: shallow copy vs deep clone vs immutable update

Run: python3 modules/05_modern_patterns/lab.py
"""

import copy
import json


def exercise_1() -> None:
    """?. သည် None တွင် ရပ်ပြီး ?? သည် None မှသာ default သုံးကြောင်း စစ်သည်။"""

    def optional_get(obj, *keys):
        # JS ၏ obj?.a?.b — အဆင့်တစ်ခု None ဖြစ်လျှင် undefined (None) ပြန်သည်
        cur = obj
        for k in keys:
            if cur is None:
                return None
            if isinstance(cur, dict):
                cur = cur.get(k)
            elif isinstance(cur, list) and isinstance(k, int):
                cur = cur[k] if 0 <= k < len(cur) else None
            else:
                return None
        return cur

    def nullish(value, default):
        # ?? — null/undefined မှသာ default (0, "", False ကို မဖုံးရ)
        return default if value is None else value

    def logical_or(value, default):
        # || — falsy အားလုံးကို ဖုံးသည် (0, "", False ပါ)
        return default if not value else value

    user = {"profile": {"name": "Aung"}}
    assert optional_get(user, "profile", "name") == "Aung"
    assert optional_get({}, "profile", "name") is None
    assert optional_get(None, "profile") is None
    print("  ?. deep value = 'Aung'; missing branch = None (undefined)")

    assert nullish(0, 99) == 0
    assert nullish("", "fallback") == ""
    assert nullish(None, "fallback") == "fallback"
    assert logical_or(0, 99) == 99  # || ၏ အန္တရာယ် — 0 ကို ဖုံးသည်
    assert logical_or("", "fallback") == "fallback"
    print("  ?? keeps 0 and ''; || replaces them (0 || 99 = 99)")

    # API mapper — incomplete doc ကို ဘေးကင်းစွာ ပြောင်းခြင်း
    def map_book(doc):
        return {
            "title": nullish(optional_get(doc, "title"), "(untitled)"),
            "author": nullish(optional_get(doc, "author_name", 0), "(unknown author)"),
            "year": optional_get(doc, "first_publish_year"),
        }

    mapped = map_book({"title": "Draft Notes"})
    assert mapped == {"title": "Draft Notes", "author": "(unknown author)", "year": None}
    assert map_book(None)["title"] == "(untitled)"
    print(f"  mapper incomplete -> {json.dumps(mapped)}")
    print("[OK] exercise_1 — optional chaining and nullish coalescing passed")


def exercise_2() -> None:
    """fetch ၏ response.ok စည်းမျဉ်းနှင့် fixture fallback ကို simulate လုပ်သည်။"""
    fixture = {"numFound": 3, "docs": [{"title": "JavaScript", "author_name": ["David Flanagan"]}]}

    class SimResponse:
        def __init__(self, status, payload):
            self.status = status
            self._payload = payload

        @property
        def ok(self):
            return 200 <= self.status < 300  # fetch သည် 404 တွင် reject မလုပ်ပါ

        def json(self):
            return json.loads(self._payload)

    def search(fetch_fn, query):
        try:
            res = fetch_fn(f"https://openlibrary.org/search.json?q={query}")
            if not res.ok:
                raise RuntimeError(f"HTTP {res.status}")
            data = res.json()
            return {"source": "live", "numFound": data["numFound"], "docs": data["docs"]}
        except Exception as err:
            print(f"  network failed ({err}) -> local fixture")
            return {"source": "fixture", "numFound": fixture["numFound"], "docs": fixture["docs"]}

    live = search(lambda url: SimResponse(200, json.dumps(fixture)), "javascript")
    assert live["source"] == "live" and live["numFound"] == 3
    print(f"  live: source={live['source']} numFound={live['numFound']}")

    not_found = search(lambda url: SimResponse(404, "{}"), "javascript")
    assert not_found["source"] == "fixture"
    print(f"  404: response.ok False -> fallback source={not_found['source']}")

    def broken(url):
        raise ConnectionError("fetch failed")

    offline = search(broken, "javascript")
    assert offline["source"] == "fixture" and offline["docs"][0]["title"] == "JavaScript"
    print(f"  offline: source={offline['source']} docs[0].title={offline['docs'][0]['title']!r}")

    # AbortController — cancel လုပ်လျှင် AbortError ဖြစ်ရမည်
    aborted = {"flag": False}

    def abortable_fetch(url):
        if aborted["flag"]:
            raise RuntimeError("AbortError: The operation was aborted.")
        return SimResponse(200, json.dumps(fixture))

    aborted["flag"] = True
    cancelled = search(abortable_fetch, "javascript")
    assert cancelled["source"] == "fixture"
    print("  abort: cancelled request falls back to fixture")
    print("[OK] exercise_2 — fetch client with fallback passed")


def exercise_3() -> None:
    """Debounce/throttle ကို virtual clock (tick list) ဖြင့် deterministic စစ်သည်။"""

    def debounce_schedule(events, wait, cancel_at=None):
        # events — (tick, value) စာရင်း။ activity ရပ်ပြီး wait tick ကြာမှ run သည်။
        # cancel_at — ထို tick တွင် pending call ကို ဖျက်သည် (unmount)။
        runs = []
        pending = None
        deadline = None
        ticks = sorted({t for t, _ in events} | {t + wait for t, _ in events}
                       | ({cancel_at} if cancel_at is not None else set()))
        by_tick = dict(events)
        for now in ticks:
            if cancel_at is not None and now == cancel_at:
                pending = None
                deadline = None
                continue
            if now in by_tick:
                pending = by_tick[now]
                deadline = now + wait  # timer ပြန်ရွှေ့သည်
            if deadline is not None and now >= deadline:
                runs.append((now, pending))
                pending = None
                deadline = None
        return runs

    def throttle_schedule(events, interval):
        # leading edge — ပထမ event ချက်ချင်း၊ interval မပြည့်မီ နောက်ထပ် မ run ရ
        runs = []
        last = None
        for now, value in events:
            if last is None or now - last >= interval:
                runs.append((now, value))
                last = now
        return runs

    keystrokes = [(0, "j"), (10, "ja"), (20, "jav"), (30, "java"), (40, "javascript")]
    debounced = debounce_schedule(keystrokes, 40)
    assert debounced == [(80, "javascript")], debounced
    print(f"  debounce: 5 keystrokes -> 1 run at tick {debounced[0][0]} value={debounced[0][1]!r}")

    # cancel — deadline မတိုင်မီ ဖျက်လျှင် မ run ရ
    cancelled = debounce_schedule(keystrokes, 40, cancel_at=60)
    assert cancelled == []
    print("  debounce cancel at tick 60 (before deadline 80) -> 0 runs")

    scroll = [(i * 10, i) for i in range(12)]
    throttled = throttle_schedule(scroll, 50)
    assert throttled == [(0, 0), (50, 5), (100, 10)], throttled
    print(f"  throttle: 12 events -> {len(throttled)} runs at ticks {[t for t, _ in throttled]}")
    print("[OK] exercise_3 — debounce and throttle scheduling passed")


def exercise_4() -> None:
    """Shallow copy, deep clone, immutable update ကို dict/copy ဖြင့် စစ်သည်။"""
    state = {"user": {"name": "Aung", "prefs": {"theme": "dark", "fontSize": 14}}, "tags": ["js", "mcp"]}

    # 1) shallow copy — spread ({...state}) နှင့်တူသည်၊ nested များ မျှသုံးနေဆဲ
    shallow = dict(state)
    shallow["user"]["prefs"]["theme"] = "light"
    assert state["user"]["prefs"]["theme"] == "light"  # မူရင်းပါ ပြောင်းသွားသည်
    print(f"  shallow: editing nested prefs changed original theme -> {state['user']['prefs']['theme']!r}")
    state["user"]["prefs"]["theme"] = "dark"  # ပြန်ထားသည်

    # 2) deep clone — structuredClone နှင့်တူသည် (copy.deepcopy)
    deep = copy.deepcopy(state)
    deep["user"]["prefs"]["theme"] = "light"
    deep["tags"].append("async")
    assert state["user"]["prefs"]["theme"] == "dark"
    assert state["tags"] == ["js", "mcp"]
    print(f"  deep: original theme={state['user']['prefs']['theme']!r} tags={state['tags']}")

    # 3) immutable update — ပြောင်းသည့် branch ကိုသာ အသစ်ဆောက်သည်
    nxt = {
        **state,
        "user": {**state["user"], "prefs": {**state["user"]["prefs"], "fontSize": 16}},
    }
    assert state["user"]["prefs"]["fontSize"] == 14
    assert nxt["user"]["prefs"]["fontSize"] == 16
    assert nxt["tags"] is state["tags"]  # မပြောင်းသည့် branch — reference မျှသုံးသည်
    print(f"  immutable: old fontSize=14 new fontSize=16; tags branch shared = {nxt['tags'] is state['tags']}")

    # 4) structuredClone ၏ ကန့်သတ်ချက် — function ကို clone မလုပ်နိုင် (DataCloneError)
    def clone_js(value):
        if callable(value):
            raise TypeError("DataCloneError: function could not be cloned")
        return copy.deepcopy(value)

    try:
        clone_js(lambda: 1)
        raise AssertionError("should have raised")
    except TypeError as err:
        print(f"  clone limit: {err}")
    print("[OK] exercise_4 — shallow vs deep clone and immutability passed")


if __name__ == "__main__":
    exercise_1()
    exercise_2()
    exercise_3()
    exercise_4()
    print("[PASS] All 4/4 exercises passed successfully.")
