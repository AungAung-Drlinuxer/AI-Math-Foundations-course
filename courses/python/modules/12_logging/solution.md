# Module 12 — လေ့ကျင့်ခန်း အဖြေများ

## Exercise 1 — level ဖြင့် စစ်ထုတ်ခြင်း

```python
import io
import logging

stream = io.StringIO()
handler = logging.StreamHandler(stream)
handler.setFormatter(logging.Formatter("%(levelname)s"))

logger = logging.getLogger("answer.levels")
logger.handlers.clear()
logger.propagate = False
logger.setLevel(logging.WARNING)
logger.addHandler(handler)

logger.debug("debug message")
logger.info("info message")
logger.warning("warning message")
logger.error("error message")
logger.critical("critical message")

print(stream.getvalue().splitlines())
# → ['WARNING', 'ERROR', 'CRITICAL']
```

Logger ၏ level သည် `WARNING` ဖြစ်သောကြောင့် `DEBUG` နှင့် `INFO` သည်
handler သို့ မရောက်ပါ။ `handlers.clear()` က ယခင် စမ်းသပ်မှုမှ
ကျန်ရှိသည့် handler ကို ဖယ်ရှားသည်။ `propagate = False` က record ကို
root logger သို့ မပို့စေရန် တားဆီးသည်။ ထို နှစ်ကြောင်း မပါလျှင်
စာသား တစ်ကြောင်းကို နှစ်ကြိမ် တွေ့ရနိုင်သည်။

## Exercise 2 — `format` နှင့် `datefmt`

```python
import logging
import time

formatter = logging.Formatter(
    "%(asctime)s|%(name)s|%(levelname)s|%(message)s",
    datefmt="%Y-%m-%d %H:%M:%S",
)
formatter.converter = time.gmtime

record = logging.LogRecord(
    "app.db", logging.INFO, "db.py", 42,
    "row inserted: %s", ("id=7",), None,
)
record.created = 1700000000.0

print(formatter.format(record))
# → 2023-11-14 22:13:20|app.db|INFO|row inserted: id=7
```

`LogRecord` ၏ argument များမှာ အမည်၊ level၊ ဖိုင် အမည်၊ လိုင်း နံပါတ်၊
စာသား၊ စာသား အတွက် argument tuple နှင့် exception information ဖြစ်သည်။
`created` ကို ပုံသေ တန်ဖိုး ထည့်ထားသောကြောင့် ရလဒ် သည် run တစ်ခုနှင့်
တစ်ကြိမ် မတူညီခြင်း မရှိပါ။ `formatter.converter = time.gmtime` က
အချိန်ကို UTC ဖြင့် တွက်စေသည်။ မထည့်လျှင် စက်၏ local time ကို
အသုံးပြုမည် ဖြစ်သောကြောင့် စက် တစ်ခုနှင့် တစ်ခု ရလဒ် ကွာနိုင်သည်။

## Exercise 3 — `FileHandler` နှင့် handler level

```python
import logging
import os
import tempfile

with tempfile.TemporaryDirectory() as tmp:
    path = os.path.join(tmp, "run.log")
    handler = logging.FileHandler(path, encoding="utf-8")
    handler.setLevel(logging.WARNING)
    handler.setFormatter(logging.Formatter("%(levelname)s|%(message)s"))

    logger = logging.getLogger("answer.file")
    logger.handlers.clear()
    logger.propagate = False
    logger.setLevel(logging.DEBUG)
    logger.addHandler(handler)

    logger.info("starting")
    logger.warning("disk 91% full")
    logger.error("write failed")
    handler.close()

    with open(path, encoding="utf-8") as fp:
        lines = fp.read().splitlines()

    print(len(lines))          # → 2
    print(lines)               # → ['WARNING|disk 91% full', 'ERROR|write failed']
    print(handler.level)       # → 30
```

`TemporaryDirectory` သည် block မှ ထွက်သည်နှင့် ဖိုင် အားလုံးကို
ဖျက်ပစ်သည်။ ထို့ကြောင့် disk ပေါ်တွင် log ဖိုင် မကျန်ရှိပါ။
Logger ၏ level က `DEBUG` ဖြစ်သောကြောင့် record သုံးခု ဖန်တီးခံရပြီး
handler ၏ level က `WARNING` ဖြစ်သောကြောင့် နှစ်ခုသာ ရေးခံရသည်။
`print(handler.level)` သည် ကိန်း တန်ဖိုး 30 ကို ထုတ်သည်။

## Exercise 4 — `RotatingFileHandler`

```python
import logging
import os
import tempfile
from logging.handlers import RotatingFileHandler

with tempfile.TemporaryDirectory() as tmp:
    path = os.path.join(tmp, "rotate.log")
    handler = RotatingFileHandler(path, maxBytes=250, backupCount=2, encoding="utf-8")
    handler.setFormatter(logging.Formatter("%(message)s"))

    logger = logging.getLogger("answer.rotate")
    logger.handlers.clear()
    logger.propagate = False
    logger.setLevel(logging.INFO)
    logger.addHandler(handler)

    for i in range(1, 9):
        logger.info("record %02d " % i + "x" * 40)
    handler.close()

    files = [n for n in os.listdir(tmp) if n.startswith("rotate.log")]
    print(len(files))          # → 2
```

Record တစ်ခုစီသည် ဘိုက် ၅၀ ခန့် ရှိသည်။ `maxBytes=250` ဖြစ်သောကြောင့်
record ငါးခုခန့် ရေးပြီးနောက် ဖိုင် လှည့်သည်။ ရလဒ်မှာ `rotate.log`
နှင့် `rotate.log.1` ဟူသည့် ဖိုင် နှစ်ခု ဖြစ်သည်။ `backupCount=2`
ဖြစ်သောကြောင့် ဖိုင် သုံးခု ထက် မကျော်နိုင်ပါ။ ဖိုင် အမည်ကို
မထုတ်ဘဲ အရေအတွက်ကိုသာ ထုတ်ခြင်းသည် output ကို run တိုင်း
တူညီစေရန် ဖြစ်သည်။

## Exercise 5 — Propagation

```python
import io
import logging

stream = io.StringIO()
handler = logging.StreamHandler(stream)
handler.setFormatter(logging.Formatter("%(name)s|%(message)s"))

parent = logging.getLogger("answer.shop")
parent.handlers.clear()
parent.propagate = False
parent.setLevel(logging.DEBUG)
parent.addHandler(handler)

child = logging.getLogger("answer.shop.cart")
child.handlers.clear()
child.setLevel(logging.DEBUG)
child.propagate = True
child.info("item added")
print(len(stream.getvalue().splitlines()))     # → 1

child.propagate = False
child.addHandler(logging.NullHandler())
child.warning("coupon rejected")
print(len(stream.getvalue().splitlines()))     # → 1
```

`propagate = True` ဖြစ်စဉ် child ၏ record သည် parent ၏ handler သို့
ရောက်သည်။ `propagate = False` ပြောင်းပြီးနောက် မ ရောက်တော့ပါ။
ဒုတိယ အကြိမ်တွင် `NullHandler` ထည့်ထားခြင်းသည် "last resort"
handler က standard error သို့ ရေးခြင်းကို တားဆီးရန် ဖြစ်သည်။
`NullHandler` သည် record ကို လက်ခံပြီး ဘာ မှ မ ရေးပါ။

## Exercise 6 — logger နှစ်ခု တူညီသည့် ဖိုင်

```python
import logging
import os
import tempfile

with tempfile.TemporaryDirectory() as tmp:
    path = os.path.join(tmp, "multi.log")
    handler = logging.FileHandler(path, encoding="utf-8")
    handler.setFormatter(logging.Formatter("%(name)s|%(levelname)s|%(message)s"))

    api = logging.getLogger("api")
    worker = logging.getLogger("worker")
    for logger in (api, worker):
        logger.handlers.clear()
        logger.propagate = False
        logger.setLevel(logging.DEBUG)
        logger.addHandler(handler)

    api.info("request ok")
    worker.error("job failed")
    handler.close()

    with open(path, encoding="utf-8") as fp:
        lines = fp.read().splitlines()

    print(len(lines))          # → 2
    print([tuple(line.split("|")) for line in lines])
    # → [('api', 'INFO', 'request ok'), ('worker', 'ERROR', 'job failed')]
```

Handler object တစ်ခုတည်းကို logger နှစ်ခုတွင် တပ်ထားသည်။ ထို့ကြောင့်
ဖိုင် တစ်ခုတည်းသို့ ရေးပြီး အမည် ဖြင့် ခွဲခြားနိုင်သည်။
`propagate = False` ဖြစ်သောကြောင့် root logger သို့ မ ရောက်ပါ။
ထို အချက်ကြောင့် log တစ်ကြောင်းလျှင် တစ်ကြိမ်သာ ပါသည်။
`line.split("|")` သည် လိုင်း တစ်ခုကို field သုံးခုအဖြစ် ခွဲသည်။
