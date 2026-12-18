#!/usr/bin/env python3
"""Module 14 lab — Streamlit widget logic ကို standard library ဖြင့် စမ်းသပ်ခြင်း။

streamlit install မလုပ်ထားလည်း run နိုင်ရန် ဤ lab သည် script ၏ အလုပ်လုပ်ပုံ
(အပေါ်မှ အောက်သို့ တစ်ကြိမ်ချင်း run ခြင်း၊ widget တန်ဖိုး ထိန်းသိမ်းခြင်း၊
cache ဖြင့် ပြန်လည်တွက်ချက်မှု ရှောင်ခြင်း) ကို pure Python class ဖြင့်
ပြန်လည် တည်ဆောက်ထားသည်။
"""

import csv
import io

OPTIONS = ["Python", "Java", "C++", "JavaScript"]

CSV_TEXT = (
    ",Name,Age,City\r\n"
    "0,John,28,New York\r\n"
    "1,Jane,24,Los Angeles\r\n"
    "2,Jake,35,Chicago\r\n"
    "3,Jill,40,Houston\r\n"
)


def text_input(label, state, key):
    """text_input ၏ တန်ဖိုးကို ပြန်ပေးသည် — မရိုက်ရသေးလျှင် စာသားအလွတ် ဖြစ်သည်။"""
    return state.get(key, "")


def clamp_slider(value, low, high, step=1):
    """slider ၏ ကန့်သတ်ချက် — အနည်းဆုံး/အများဆုံး အတွင်း ဖိပြီး step သို့ ချိန်သည်။"""
    if step <= 0:
        raise ValueError("step must be positive")
    bounded = min(max(value, low), high)
    snapped = low + round((bounded - low) / step) * step
    result = min(max(snapped, low), high)
    if isinstance(result, float) and result.is_integer() and isinstance(low, int) and isinstance(high, int):
        return int(result)
    return result


def selectbox(label, options, state, key):
    """selectbox ၏ ရွေးချယ်မှု — မမှန်ကန်လျှင် ပထမ option သို့ ပြန်ကျသည်။"""
    if not options:
        raise ValueError("selectbox needs at least one option")
    choice = state.get(key)
    if choice in options:
        return choice, True
    return options[0], False


def load_rows(text):
    """file_uploader ဖြင့် ရရှိသည့် CSV ကို row စာရင်းအဖြစ် ဖတ်သည်။"""
    return list(csv.DictReader(io.StringIO(text)))


def column_mean(rows, column):
    values = [float(row[column]) for row in rows]
    if not values:
        return 0.0
    return sum(values) / len(values)


class Script:
    """Streamlit script ၏ run သံသရာကို အတုယူသည့် class။"""

    def __init__(self):
        self.runs = 0
        self.state = {}

    def run(self, changes=None):
        """အပေါ်မှ အောက်သို့ တစ်ကြိမ် run သည်။ widget တန်ဖိုးသည် state တွင် ကျန်သည်။"""
        self.runs += 1
        for key, value in (changes or {}).items():
            self.state[key] = value

        rendered = []
        rendered.append(f"Your age is {clamp_slider(self.state.get('age', 25), 0, 100)}.")
        chosen, _ = selectbox("language", OPTIONS, self.state, "language")
        rendered.append(f"You selected {chosen}.")
        name = text_input("name", self.state, "name")
        if name:
            rendered.append(f"Hello, {name}")
        return rendered


class CachedLoader:
    """st.cache_data ကဲ့သို့ function ၏ ရလဒ်ကို သိမ်းထားသည်။"""

    def __init__(self):
        self.calls = 0

    def load(self, rows):
        if not hasattr(self, "_store"):
            self._store = {}
        key = len(rows)
        if key not in self._store:
            self.calls += 1
            self._store[key] = {
                "rows": rows,
                "mean_age": column_mean(rows, "Age"),
            }
        return self._store[key]


def exercise_1():
    """EX_1 — widget ၏ default တန်ဖိုးများ။"""
    assert text_input("name", {}, "name") == "", "text_input default"
    assert text_input("name", {"name": "Aung"}, "name") == "Aung", "text_input value"
    assert clamp_slider(25, 0, 100) == 25, "slider default"
    choice, valid = selectbox("language", OPTIONS, {"language": "Python"}, "language")
    assert choice == "Python" and valid is True, choice
    print("[OK] EX_1 text_input သည် စာသားအလွတ်ဖြင့် စတင်သည်၊ slider နှင့် selectbox သည် သတ်မှတ်တန်ဖိုးကို ပြန်ပေးသည်။")


def exercise_2():
    """EX_2 — slider ၏ အနည်းဆုံး/အများဆုံး ကန့်သတ်ချက်နှင့် step ချိန်ညှိမှု။"""
    assert clamp_slider(150, 0, 100, 5) == 100, "upper bound"
    assert clamp_slider(-10, 0, 100, 5) == 0, "lower bound"
    assert clamp_slider(23, 0, 100, 5) == 25, "step snap"
    assert clamp_slider(22, 0, 100, 5) == 20, "step snap down"
    assert clamp_slider(1.5, 0.0, 10.0, 0.5) == 1.5, "float step"
    try:
        clamp_slider(5, 0, 10, 0)
    except ValueError:
        pass
    else:
        raise AssertionError("step 0 must raise ValueError")
    print("[OK] EX_2 slider သည် ကန့်သတ်ချက်အတွင်း ဖိပြီး step အတိုင်း ချိန်ညှိသည်၊ step 0 ကို ငြင်းပယ်သည်။")


def exercise_3():
    """EX_3 — selectbox ၏ ရွေးချယ်မှု စစ်ဆေးခြင်း။"""
    choice, valid = selectbox("language", OPTIONS, {"language": "Rust"}, "language")
    assert choice == "Python", choice
    assert valid is False, valid

    choice, valid = selectbox("language", OPTIONS, {}, "language")
    assert choice == "Python" and valid is False, choice

    choice, valid = selectbox("language", OPTIONS, {"language": "C++"}, "language")
    assert choice == "C++" and valid is True, choice

    try:
        selectbox("language", [], {}, "language")
    except ValueError:
        pass
    else:
        raise AssertionError("empty options must raise ValueError")
    print("[OK] EX_3 selectbox သည် option ပြင်ပတန်ဖိုးကို ပထမ option သို့ ပြန်ချပြီး မမှန်ကန်ကြောင်း အမှတ်အသားပြုသည်။")


def exercise_4():
    """EX_4 — script ကို အပေါ်မှ အောက်သို့ ပြန်လည် run ခြင်းနှင့် widget state။"""
    app = Script()
    first = app.run()
    assert app.runs == 1, app.runs
    assert first == ["Your age is 25.", "You selected Python."], first

    second = app.run({"age": 120, "language": "Java"})
    assert app.runs == 2, app.runs
    assert second == ["Your age is 100.", "You selected Java."], second

    third = app.run({"name": "Aung"})
    assert app.runs == 3, app.runs
    assert third == ["Your age is 100.", "You selected Java.", "Hello, Aung"], third
    assert app.state["language"] == "Java", app.state
    print("[OK] EX_4 run တစ်ကြိမ်စီတွင် script သည် အပေါ်မှ အောက်သို့ ပြန်လည် run ပြီး widget တန်ဖိုးသည် state တွင် ကျန်သည်။")


def exercise_5():
    """EX_5 — cache_data ဖြင့် ထပ်တူ တွက်ချက်မှုကို ရှောင်ခြင်း။"""
    rows = load_rows(CSV_TEXT)
    loader = CachedLoader()
    first = loader.load(rows)
    second = loader.load(rows)
    assert loader.calls == 1, loader.calls
    assert first is second, "cache must return the same object"
    assert first["mean_age"] == 31.75, first["mean_age"]

    loader.load(rows[:2])
    assert loader.calls == 2, loader.calls
    assert loader.load(rows[:2])["mean_age"] == 26.0, loader.load(rows[:2])
    print("[OK] EX_5 cache သည် ထပ်တူ input အတွက် function ကို တစ်ကြိမ်သာ ခေါ်ပြီး ပြောင်းလဲသည့် input အတွက် ထပ်ခေါ်သည်။")


def exercise_6():
    """EX_6 — file_uploader မှ CSV ဖတ်ခြင်းနှင့် chart အတွက် series ထုတ်ခြင်း။"""
    rows = load_rows(CSV_TEXT)
    assert len(rows) == 4, len(rows)
    assert rows[0]["Name"] == "John", rows[0]
    assert rows[3]["City"] == "Houston", rows[3]

    ages = [int(row["Age"]) for row in rows]
    assert ages == [28, 24, 35, 40], ages
    assert max(ages) == 40 and min(ages) == 24, ages
    assert column_mean(rows, "Age") == 31.75, column_mean(rows, "Age")

    cities = {}
    for row in rows:
        cities[row["City"]] = cities.get(row["City"], 0) + 1
    assert cities["Chicago"] == 1 and len(cities) == 4, cities

    empty = io.StringIO("")
    assert list(csv.DictReader(empty)) == [], "empty upload"
    print("[OK] EX_6 CSV 4 row ကို ဖတ်ပြီး chart series (Age) နှင့် အနှစ်ချုပ် တန်ဖိုးများ ထုတ်သည်။")


def main():
    exercise_1()
    exercise_2()
    exercise_3()
    exercise_4()
    exercise_5()
    exercise_6()
    print(f"[PASS] All 6/6 exercises passed successfully.")


if __name__ == "__main__":
    main()
