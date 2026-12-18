# Module 06 — အဖြေများ

ဤ ဖိုင်တွင် လေ့ကျင့်ခန်း တစ်ခုစီ၏ အဖြေ၊ ရှင်းလင်းချက်နှင့် မျှော်လင့်ရလဒ်ကို
ဖော်ပြထားသည်။ Code အားလုံးကို temp directory အတွင်းတွင် run သည့် အတွက်
ကိုယ်ပိုင် ဖိုင်များကို မထိခိုက်စေပါ။

## Exercise 1 — ဖိုင် တစ်ခုလုံး ရေးခြင်းနှင့် ဖတ်ခြင်း

```python
from pathlib import Path
import tempfile

with tempfile.TemporaryDirectory() as tmp:
    path = Path(tmp) / "notes.txt"
    with open(path, "w", encoding="utf-8") as handle:
        written = handle.write("alpha\nbeta\ngamma\n")
    with open(path, "r", encoding="utf-8") as handle:
        content = handle.read()
    print(written)
    print(content, end="")
    print(path.stat().st_size)

    assert written == 17
    assert content == "alpha\nbeta\ngamma\n"
    assert path.stat().st_size == 17
```

မျှော်လင့်ရလဒ် —

```text
17
alpha
beta
gamma
17
```

ရှင်းလင်းချက် — `write()` သည် ရေးလိုက်သည့် စာလုံး အရေအတွက်ကို ပြန်ပေးသည်။
`"alpha\nbeta\ngamma\n"` တွင် စာလုံး ၅ + ၄ + ၅ နှင့် newline သုံးခု ပါဝင်သည့်
အတွက် ၁၇ ဖြစ်သည်။ UTF-8 တွင် အင်္ဂလိပ် စာလုံး တစ်လုံးလျှင် တစ် byte ဖြစ်သည့်
အတွက် ဖိုင် အရွယ်အစားသည်လည်း ၁၇ byte ဖြစ်သည်။ `print(content, end="")` က
content ထဲတွင် newline ပါပြီးသား ဖြစ်သည့် အတွက် ပို၍ newline မထည့်ရန်
`end=""` ကို သုံးသည်။

## Exercise 2 — လိုင်းအလိုက် ဖတ်ခြင်း

```python
from pathlib import Path
import tempfile

with tempfile.TemporaryDirectory() as tmp:
    path = Path(tmp) / "stock.txt"
    path.write_text("red 3\nblue 5\ngreen 7\n", encoding="utf-8")

    with open(path, "r", encoding="utf-8") as handle:
        for number, line in enumerate(handle, 1):
            print(f"{number}: {line.strip()}")

    with open(path, "r", encoding="utf-8") as handle:
        rows = handle.readlines()
    total = sum(int(row.split()[1]) for row in rows)
    print(len(rows), total)

assert [row.strip() for row in rows] == ["red 3", "blue 5", "green 7"]
assert len(rows) == 3
assert total == 15
```

မျှော်လင့်ရလဒ် —

```text
1: red 3
2: blue 5
3: green 7
3 15
```

ရှင်းလင်းချက် — `enumerate(handle, 1)` သည် လိုင်း တစ်လိုင်းစီကို ဖတ်သည့် အခါ
နံပါတ် ၁ မှ စ၍ ပေးသည်။ `line.strip()` က အဆုံးရှိ `\n` ကို ဖယ်ရှားသည်။
`readlines()` သည် လိုင်းအားလုံးကို list အဖြစ် ဖတ်ပြီး လိုင်း တစ်ခုစီတွင် `\n`
ပါနေဆဲ ဖြစ်သည်။ `row.split()[1]` က ဒုတိယ ကော်လံကို ယူပြီး `int()` က
စာသားမှ ဂဏန်းသို့ ပြောင်းသည်။ ပေါင်းလဒ်မှာ ၃ + ၅ + ၇ = ၁၅ ဖြစ်သည်။

## Exercise 3 — Append၊ `w+` နှင့် binary

```python
from pathlib import Path
import tempfile

with tempfile.TemporaryDirectory() as tmp:
    root = Path(tmp)
    path = root / "journal.txt"

    with open(path, "w", encoding="utf-8") as handle:
        handle.write("first\n")
    with open(path, "a", encoding="utf-8") as handle:
        handle.write("second\n")
    with open(path, "r", encoding="utf-8") as handle:
        print(handle.read(), end="")

    with open(path, "w+", encoding="utf-8") as handle:
        handle.write("alpha\nbeta\n")
        handle.seek(0)
        print(handle.read(), end="")
        print(handle.tell())

    binary = root / "sample.bin"
    with open(binary, "wb") as handle:
        handle.write(b"\x00\x01\x02\x03\x04")
    with open(binary, "rb") as handle:
        print(list(handle.read()))

    assert path.read_text(encoding="utf-8") == "alpha\nbeta\n"
    assert binary.read_bytes() == b"\x00\x01\x02\x03\x04"
```

မျှော်လင့်ရလဒ် —

```text
first
second
alpha
beta
11
[0, 1, 2, 3, 4]
```

ရှင်းလင်းချက် — `w` ဖြင့် ဖိုင် ဖန်တီးပြီး `a` ဖြင့် ထပ်ထည့်သည့် အတွက် စာသား
နှစ်လိုင်း ရှိသည်။ `w+` သည် ဖိုင် ကို အဟောင်း မှ အစ ဖြတ်တောက်ပြီး ဖတ်/ရေး
နှစ်မျိုးလုံး ခွင့်ပြုသည်။ ရေးပြီးနောက် pointer သည် အဆုံးတွင် ရှိနေသည့် အတွက်
`seek(0)` ဖြင့် အစသို့ ပြန်ရွှေ့မှ ဖတ်နိုင်သည်။ မရွှေ့လျှင် `read()` သည်
string အလွတ်ကို ပြန်ပေးမည်။ `tell()` က ၁၁ ဟု ပြသည်မှာ `"alpha\nbeta\n"` ၏
အရှည် ဖြစ်သည်။ `rb` mode ဖြင့် ဖတ်သည့် အခါ byte string ရပြီး `list()` က
byte တန်ဖိုး ငါးခုကို ပြသည်။

## Exercise 4 — ဖိုင် ကူးယူခြင်းနှင့် စာရင်း ရေတွက်ခြင်း

```python
from pathlib import Path
import tempfile


def count_text_file(path):
    with open(path, "r", encoding="utf-8") as handle:
        rows = handle.readlines()
    return len(rows), sum(len(row.split()) for row in rows), sum(len(row) for row in rows)


with tempfile.TemporaryDirectory() as tmp:
    root = Path(tmp)
    source = root / "source.txt"
    target = root / "destination.txt"
    source.write_text(
        "Hello How are you?\nI am good\nKrish is my name\nWelcome to the course\n",
        encoding="utf-8",
    )
    with open(source, "r", encoding="utf-8") as reader:
        payload = reader.read()
    with open(target, "w", encoding="utf-8") as writer:
        writer.write(payload)

    lines, words, characters = count_text_file(target)
    print(lines, words, characters)

    assert target.read_text(encoding="utf-8") == payload
    assert (lines, words, characters) == (4, 15, 68)
```

မျှော်လင့်ရလဒ် —

```text
4 15 68
```

ရှင်းလင်းချက် — source ဖိုင် ကို `read()` ဖြင့် တစ်ခုလုံး ဖတ်ပြီး target ဖိုင်သို့
`write()` ဖြင့် အတိအကျ ရေးသည်။ `count_text_file` သည် `readlines()` ဖြင့်
လိုင်းအားလုံးကို ယူပြီး list ၏ အရှည်ကို လိုင်း အရေအတွက် အဖြစ် ပြန်ပေးသည်။
စာလုံး အရေအတွက်ကို လိုင်း တစ်ခုစီတွင် `split()` လုပ်ပြီး ရလာသည့် list ၏
အရှည်ကို ပေါင်းခြင်းဖြင့် ရသည်။ စာလုံးရေ သည် `len(row)` ကို ပေါင်းခြင်းဖြစ်ပြီး
newline များလည်း ပါဝင်သည်။ ထို အတွက် ရလဒ်သည် ၄၊ ၁၅ နှင့် ၆၈ ဖြစ်သည်။

## Exercise 5 — `pathlib` ဖြင့် directory ဖွဲ့စည်းမှု

```python
from pathlib import Path
import tempfile

with tempfile.TemporaryDirectory() as tmp:
    root = Path(tmp)
    year = root / "reports" / "2026"
    year.mkdir(parents=True, exist_ok=True)
    (root / "reports" / "archive").mkdir(exist_ok=True)

    first = year / "a.csv"
    first.write_text("x,y\n1,2\n", encoding="utf-8")
    (year / "b.csv").write_text("x,y\n3,4\n", encoding="utf-8")

    print(first.name)
    print(first.stem)
    print(first.suffix)
    print(first.parent.name)
    print(first.exists(), first.is_file())
    print(sorted(p.name for p in (root / "reports").rglob("*.csv")))
    print((root / "reports" / "archive").is_dir())

    assert first.name == "a.csv"
    assert first.stem == "a"
    assert first.suffix == ".csv"
    assert sorted(p.name for p in (root / "reports").rglob("*.csv")) == ["a.csv", "b.csv"]
```

မျှော်လင့်ရလဒ် —

```text
a.csv
a
.csv
2026
True True
['a.csv', 'b.csv']
True
```

ရှင်းလင်းချက် — `mkdir(parents=True, exist_ok=True)` သည် `reports` နှင့် `2026`
ဟူသည့် အလယ်အလတ် directory နှစ်ခုကို တစ်ခါတည်း ဖန်တီးပေးသည်။ `parents`
မပါလျှင် parent directory မရှိသည့် အခါ `FileNotFoundError` ဖြစ်သည်။ `exist_ok`
မပါလျှင် directory ရှိပြီးသား ဖြစ်သည့် အခါ `FileExistsError` ဖြစ်သည်။
`name` က ဖိုင် အမည် အပြည့်အစုံ၊ `stem` က extension မပါသည့် အပိုင်း၊ `suffix` က
extension ဖြစ်သည်။ `rglob("*.csv")` က parent directory အောက်ရှိ အဆင့်အားလုံးတွင်
`.csv` ဖိုင်များကို ရှာသည်။ `is_dir()` က directory ဟုတ်/မဟုတ် စစ်ဆေးသည်။

## Exercise 6 — Log ဖိုင် parse လုပ်ပြီး အနှစ်ချုပ်ခြင်း

```python
import csv
import json
from pathlib import Path
import tempfile

LOG = """\
2026-12-01 09:00:00 INFO service started
2026-12-01 09:01:10 WARNING disk 81 percent full
2026-12-01 09:02:35 ERROR upload failed for report.csv
2026-12-01 09:03:00 INFO health check ok
2026-12-01 09:04:42 ERROR retry limit reached
2026-12-01 09:05:15 WARNING slow query 2.4s
"""

with tempfile.TemporaryDirectory() as tmp:
    root = Path(tmp)
    log = root / "app.log"
    log.write_text(LOG, encoding="utf-8")

    levels = {}
    errors = []
    with open(log, "r", encoding="utf-8") as handle:
        for row in handle:
            parts = row.rstrip("\n").split(" ", 3)
            level, message = parts[2], parts[3]
            levels[level] = levels.get(level, 0) + 1
            if level == "ERROR":
                errors.append(message)

    summary = {"lines": sum(levels.values()), "levels": dict(sorted(levels.items())), "errors": errors}
    print(summary["levels"], len(errors))

    csv_path = root / "levels.csv"
    with open(csv_path, "w", encoding="utf-8", newline="") as handle:
        writer = csv.writer(handle)
        writer.writerow(["level", "count"])
        for level, count in sorted(levels.items()):
            writer.writerow([level, count])

    json_path = root / "summary.json"
    json_path.write_text(json.dumps(summary, indent=2, sort_keys=True), encoding="utf-8")

    with open(csv_path, "r", encoding="utf-8", newline="") as handle:
        rows = list(csv.reader(handle))
    restored = json.loads(json_path.read_text(encoding="utf-8"))
    print(len(rows))
    print(restored["errors"][0])

assert summary["levels"] == {"ERROR": 2, "INFO": 2, "WARNING": 2}
assert summary["lines"] == 6
assert rows[0] == ["level", "count"] and len(rows) == 4
assert restored == summary
```

မျှော်လင့်ရလဒ် —

```text
{'ERROR': 2, 'INFO': 2, 'WARNING': 2} 2
4
upload failed for report.csv
```

ရှင်းလင်းချက် — `split(" ", 3)` က လိုင်း တစ်လိုင်းကို အပိုင်း လေးပိုင်း အထိသာ
ခွဲသည်။ ထို အတွက် စတုတ္ထ အပိုင်းတွင် ကျန်ရှိသည့် စာသား အားလုံး (space များ
အပါအဝင်) ပါဝင်သည်။ `rstrip("\n")` က လိုင်း အဆုံးရှိ newline ကို ဖယ်ရှားသည်။
`levels.get(level, 0) + 1` သည် dict တွင် key မရှိသေးလျှင် ၀ မှ စတင် ရေတွက်သည်။
`dict(sorted(levels.items()))` က level အမည်များကို အက္ခရာ အစဉ်လိုက် စီသည်။
CSV တွင် ခေါင်းစဉ် လိုင်း အပါအဝင် လိုင်း ၄ လိုင်း ရှိသည်။ `json.dumps` ကို
`sort_keys=True` နှင့် သုံးသည့် အတွက် ဖိုင် ထဲရှိ key အစဉ်သည် run တိုင်း
တူညီသည်။ ပြန်ဖတ်သည့် အခါ `restored` သည် မူရင်း `summary` နှင့် တူညီကြောင်း
assert ဖြင့် စစ်ဆေးထားသည်။
