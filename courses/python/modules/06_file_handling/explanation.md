# Module 06 — File Handling

## 0. ဤ module ကို မည်သို့ ဖတ်ရမည်

ဤ module သည် အဆင့် လေးဆင့်ဖြင့် တည်ဆောက်ထားသည်။ ပထမ ဖတ်သည့် အခါ အဆင့် ၁ မှ
အဆင့် ၄ အထိ အစဉ်လိုက် ဖတ်ပါ။ အဆင့် ၁ နှင့် ၂ သည် နေ့စဉ် အလုပ်တွင် အများဆုံး
သုံးသည့် အပိုင်း ဖြစ်ပြီး အဆင့် ၃ နှင့် ၄ သည် ဖိုင် ဒေတာ ပျက်စီးမှု၊ encoding
အမှား နှင့် စွမ်းဆောင်ရည် ပြဿနာ ပေါ်လာသည့် အခါ ပြန်ဖတ်ရန် ဖြစ်သည်။ Code block
တိုင်းကို ကိုယ်တိုင် run ကြည့်နိုင်ပြီး `# →` ဖြင့် ပြထားသည့် တန်ဖိုးများသည်
ဤ စက်ပေါ်တွင် တကယ် run ၍ ရရှိသည့် ရလဒ် ဖြစ်သည်။

| အဆင့် | အခန်း | ရရှိမည့် စွမ်းရည် | ဖတ်ရန် အချိန် |
|---|---|---|---|
| ၁ | Beginner | ဖိုင် ဆိုသည်မှာ ဘာလဲ၊ `open`၊ `write`၊ `close` ၏ အစဉ် | ၁၅ မိနစ် |
| ၂ | Core | mode ရွေးချယ်မှု၊ `with`၊ ဖတ်နည်း လေးမျိုး၊ CSV/JSON၊ `pathlib` | ၉၀ မိနစ် |
| ၃ | Advanced | pointer သဘောတရား၊ newline၊ encoding အမှား၊ လမ်းကြောင်း လုံခြုံမှု | ၆၀ မိနစ် |
| ၄ | Expert | CPython ၏ buffer အလွှာ၊ တိုင်းတာမှု၊ atomic write ပုံစံ | ၆၀ မိနစ် |

## 1. ပြဿနာ — memory ထဲတွင်သာ ရှိသည့် ဒေတာ

Program တစ်ခု run နေစဉ် အတွင်း ဖန်တီးထားသည့် list၊ dict နှင့် variable များသည်
memory ထဲတွင်သာ ရှိသည်။ Program ပြီးဆုံးသည်နှင့် ထို ဒေတာအားလုံး ပျောက်ကွယ်
သွားသည်။ ဤ အချက်ကို စမ်းသပ်ရန် မိမိ၏ process မှ child process
တစ်ခုကို ခေါ်ပြီး ထို child process တွင် variable ရှိ/မရှိ စစ်နိုင်သည်။

```python
import subprocess
import sys

value = "kept only in this process"
result = subprocess.run(
    [sys.executable, "-c", "print('child knows value:', 'value' in dir())"],
    capture_output=True, text=True,
)
print(result.stdout.strip())
print("parent still holds :", value)
# → child knows value: False
# → parent still holds : kept only in this process
```

child process သည် parent process ၏ variable ကို မမြင်ပါ။ process တစ်ခုစီတွင် ကိုယ်ပိုင်
memory နေရာ ရှိသည်။ ထို အတွက် ဒေတာကို process တစ်ခုမှ တစ်ခုသို့ ပို့ရန်၊
နောက်တစ်ကြိမ် ပြန်လည် အသုံးပြုရန် သို့မဟုတ် အခြား သူ တစ်ဦးထံ ပေးပို့ရန်
**ဖိုင်** တစ်ခု လိုအပ်သည်။

**File** ဆိုသည်မှာ storage ပေါ်တွင် အမည် တစ်ခု ပေးထားသည့် byte အစုအဝေး ဖြစ်သည်။
OS ၏ အမြင်တွင် ဖိုင် တစ်ခုသည် directory entry တစ်ခု (အမည်) နှင့် ထို အမည် ညွှန်ပြသည့်
inode တစ်ခု (အရွယ်အစား၊ ပိုင်ရှင်၊ ခွင့်ပြုချက်၊ disk ပေါ်ရှိ နေရာ) တို့ ဖြစ်သည်။
Python က ထို byte အစုအဝေးကို အစမှ အဆုံးအထိ တစ်ခုတည်းသော ရေတွင်းကြိုး အဖြစ်
မြင်သည်။

ဖိုင် သုံးမျိုး ရှိသည့် အကြောင်း ရှင်းရာတွင် အောက်ပါ ခွဲခြားမှုကို မှတ်ရသည်။

- **Text file** — စာလုံးများကို encoding တစ်ခုခု (အများအားဖြင့် UTF-8) ဖြင့်
  byte အဖြစ် ပြောင်းပြီး သိမ်းသည်။ `.txt`၊ `.csv`၊ `.json`၊ `.py` သည် text file ဖြစ်သည်။
- **Binary file** — byte များကို အတိအကျ သိမ်းသည်။ ပုံ၊ အသံ၊ ချုံ့ထားသည့် ဖိုင်၊
  database ဖိုင် နှင့် စက်ဖြင့် ဖတ်သည့် format များသည် binary file ဖြစ်သည်။

ဤ ခွဲခြားမှုသည် အလှဆင်ခြင်း မဟုတ်ပါ။ Text mode တွင် Python သည် byte နှင့် စာလုံး
အကြား အလိုအလျောက် ပြောင်းလဲမှု (decode/encode) ကို ပြုလုပ်သည်။ ထို ပြောင်းလဲမှုတွင်
encoding တစ်ခု လိုအပ်သည်။ Encoding မှားလျှင် စာလုံး ပျက်သွားသည် သို့မဟုတ်
exception ဖြစ်သည်။ Binary mode တွင် ထို ပြောင်းလဲမှု မရှိပါ။ Byte သည် byte အတိုင်း
ကျန်သည်။

ထို အတွက် ဖိုင် တစ်ခုကို မဖွင့်မီ မေးခွန်း လေးခုကို အဖြေရှာရသည်။

1. **မည်သည့် ဖိုင်** — လမ်းကြောင်း အပြည့်အစုံ သို့မဟုတ် working directory မှ
   တွက်ချက်ထားသည့် `Path` object။
2. **မည်သည့် mode** — ဖတ်ရန်၊ ရေးရန်၊ ထပ်ထည့်ရန် သို့မဟုတ် နှစ်မျိုးလုံး။
3. **မည်သည့် encoding** — text mode ဖြစ်လျှင် `utf-8` ကို တိတိကျကျ ရေးရသည်။
4. **မည်သူ ပိတ်မည်** — `with` block ဖြင့် Python ကို တာဝန်ပေးခြင်း သို့မဟုတ်
   `close()` ကို ကိုယ်တိုင် ခေါ်ခြင်း။

မေးခွန်း လေးခုလုံးကို ကြိုတင် ဖြေထားလျှင် ဤ module ၏ အမှား အများစု မဖြစ်တော့ပါ။
ဖိုင် လုပ်ငန်း တစ်ခုစီတွင် ဤ မေးခွန်း လေးခုကို ပြန်မေးသည့် အလေ့အထကို တည်ဆောက်ရန်
ဖြစ်သည်။

## 2. အဆင့် ၁ — Beginner: ဖိုင် ဆိုသည်မှာ ဘာလဲ

### တစ်ခုတည်းသော စိတ်ပုံရိပ်

ဖိုင် တစ်ခုကို **စာရွက် တစ်ရွက်** အဖြစ် မှတ်ပါ။ Disk ပေါ်တွင် ထို စာရွက်သည်
အမြဲ ရှိနေသည်။ Program က `open()` ကို ခေါ်သည့် အခါ ထို စာရွက်ကို ကိုင်ထားသည့်
**လက်ကိုင် (handle)** တစ်ခု ရသည်။ ကိုင်ထားစဉ် အတွင်း ဖတ်ခြင်း၊ ရေးခြင်း ကို
လုပ်နိုင်သည်။ `close()` ကို ခေါ်သည့် အခါ လက်ကိုင်ကို ပြန်အပ်လိုက်သည်။

ထို ပုံရိပ်တွင် အချက် သုံးချက် ပါသည်။

1. **စာရွက်** — disk ပေါ်ရှိ byte များ။ Program မရှိတော့လျှင်လည်း ကျန်သည်။
2. **လက်ကိုင်** — `open()` က ပြန်ပေးသည့် object။ ဤ object မရှိတော့လျှင် ဖိုင် ကို
   ဆက်မရေးနိုင်တော့ပါ။
3. **ခဲတံ၏ ထိပ်** — လက်ရှိ ရေးမည့် သို့မဟုတ် ဖတ်မည့် နေရာ။ ဤ နေရာကို
   **file pointer** ဟု ခေါ်သည်။ ရေးသည်နှင့် အရှေ့သို့ ရွေ့သည်။

```text
+-------------------+
| RAM               |
| list, dict, str   |
| exit -> gone      |
+---------+---------+
          | write()
+---------v---------+
| DISK              |
| note.txt          |
| survives restart  |
+-------------------+
```

**Figure 1 — memory နှင့် disk ၏ အခန်းကဏ္ဍ ခွဲခြားမှု**

ပုံရှင်းလင်းချက်။ အပေါ် ဘယ်ဘက် အကွက်သည် RAM ကို ကိုယ်စားပြုသည်။ List၊ dict
နှင့် string များသည် ထို နေရာတွင် ရှိပြီး program ပြီးဆုံးသည့် အခါ အားလုံး
ပျောက်သည်။ အောက် အကွက်သည် disk ကို ကိုယ်စားပြုသည်။ `write()` ဖြင့် ရေးလိုက်သည့်
byte များသည် disk ပေါ်တွင် ကျန်နေပြီး program ကို ပြန် run သည့် အခါ ပြန်ဖတ်နိုင်သည်။
မျှားသည် အပေါ်မှ အောက်သို့ ညွှန်သည်။ ဆိုလိုသည်မှာ ဒေတာသည် memory မှ disk သို့
တစ်လမ်းသာ စီးသည်။ Disk ပေါ်ရှိ ဒေတာကို memory ထဲ ပြန်ယူရန် `read()` ကို
ခေါ်ရသည်။ ဤ ပုံကို မှတ်ထားလျှင် "program ပိတ်လိုက်သည့် အခါ ဒေတာ အဘယ်ကြောင့် ပျောက်သနည်း"
ဆိုသည့် မေးခွန်း မပေါ်တော့ပါ။

### အသေးဆုံး program တစ်ခုကို အဆင့်လိုက် ကြည့်ခြင်း

အောက်ပါ program သည် ဖိုင် တစ်ခု ဖန်တီး၊ ရေး၊ ပိတ်၊ ပြန်ဖတ်သည်။ အဆင့် တစ်ဆင့်စီ
ပြီးတိုင်း အခြေအနေ ဘယ်လို ပြောင်းသည်ကို မှတ်ရန် ဖြစ်သည်။

```python
from pathlib import Path
import tempfile

with tempfile.TemporaryDirectory() as tmp:
    path = Path(tmp) / "note.txt"
    print("1. file name     :", path.name)
    handle = open(path, "w", encoding="utf-8")
    print("2. opened        :", handle.mode, "| closed:", handle.closed)
    count = handle.write("hello\n")
    print("3. write() return:", count, "| tell:", handle.tell())
    handle.close()
    print("4. after close   :", handle.closed)
    print("5. size on disk  :", path.stat().st_size, "bytes")
    print("6. read back     :", repr(path.read_text(encoding="utf-8")))
# → 1. file name     : note.txt
# → 2. opened        : w | closed: False
# → 3. write() return: 6 | tell: 6
# → 4. after close   : True
# → 5. size on disk  : 6 bytes
# → 6. read back     : 'hello\n'
```

အဆင့် တစ်ဆင့်စီတွင် ဖြစ်ပေါ်သည့် အခြေအနေကို ဇယား အနေဖြင့် ချရေးကြည့်ပါ။

| အဆင့် | လုပ်ဆောင်ချက် | Disk ပေါ်တွင် | Pointer | ပြန်ရသည့် တန်ဖိုး |
|---|---|---|---|---|
| 1 | `path` တည်ဆောက်ခြင်း | ဖိုင် မရှိသေး | — | `Path` object |
| 2 | `open(path, "w")` | ဖိုင် အလွတ် ဖန်တီး | 0 | handle |
| 3 | `write("hello\n")` | buffer ထဲ တွင် | 6 | `6` |
| 4 | `close()` | byte ၆ ခု ရောက်ပြီး ပိတ် | — | `None` |
| 5 | `stat().st_size` | 6 byte | — | `6` |
| 6 | `read_text()` | မပြောင်း | — | `'hello\n'` |

အဆင့် ၃ တွင် `write()` သည် ရေးလိုက်သည့် **စာလုံး အရေအတွက်** ကို ပြန်ပေးသည်။
`"hello\n"` တွင် စာလုံး ၆ ခု ရှိသည့် အတွက် `6` ရသည်။ Pointer သည်လည်း ၆ သို့
ရွေ့သွားသည်။ အဆင့် ၄ တွင် `close()` က `None` ကို ပြန်ပေးသည်။ သို့သော် ထို အဆင့်သည်
အရေးအကြီးဆုံး ဖြစ်သည်။ Buffer ထဲတွင် ရှိနေသည့် byte များကို disk ပေါ်
တကယ် ရေးပြီး OS handle ကို ပြန်အပ်သည်။

### `write()` နှင့် `print()` ကွာခြားချက်

Beginner အများစု လွဲသည့် နေရာ ဖြစ်သည်။ `print()` သည် အဆုံးတွင် လိုင်းအသစ်
ထည့်ပေးသည်။ `write()` သည် မထည့်ပါ။

```python
from pathlib import Path
import tempfile

with tempfile.TemporaryDirectory() as tmp:
    path = Path(tmp) / "lines.txt"
    with open(path, "w", encoding="utf-8") as handle:
        handle.write("first")
        handle.write("second")
    print("write twice :", repr(path.read_text(encoding="utf-8")))
    with open(path, "w", encoding="utf-8") as handle:
        print("first", file=handle)
        print("second", file=handle)
    print("print twice :", repr(path.read_text(encoding="utf-8")))
    with open(path, "w", encoding="utf-8") as handle:
        handle.write("one\n")
        handle.write("\n")
    print("blank line  :", repr(path.read_text(encoding="utf-8")))
# → write twice : 'firstsecond'
# → print twice : 'first\nsecond\n'
# → blank line  : 'one\n\n'
```

`write()` နှစ်ခါ ခေါ်သည့် အခါ စာသား နှစ်ခု ကပ်သွားသည်။ `print(..., file=handle)`
ကမူ လိုင်းအသစ် ပါ ထည့်ပေးသည့် အတွက် လိုင်း နှစ်လိုင်း ရသည်။ လိုင်းအလွတ် ထည့်လိုလျှင်
`"\n"` ကို ကိုယ်တိုင် ရေးရသည်။ ဤ ကွာခြားချက်ကို သိထားလျှင် "စာသား အားလုံး တစ်လိုင်းတည်း
ဖြစ်နေတယ်" ဆိုသည့် ပြဿနာ မဖြစ်တော့ပါ။

### `read()` ကို နှစ်ခါ ခေါ်လျှင် ဘာဖြစ်မည်နည်း

Pointer သည် ဖတ်လိုက်သည့် နေရာအထိ ရွေ့သွားသည်။ ဒုတိယ အကြိမ် `read()` ခေါ်သည့် အခါ
pointer သည် အဆုံးတွင် ရှိနေသည့် အတွက် string အလွတ် ရသည်။ ဤ အချက်သည် အမှား
မဟုတ်ပါ။ ဖိုင် ကို အစမှ ပြန်ဖတ်လိုလျှင် pointer ကို ပြန်ရွှေ့ရသည်။

```python
from pathlib import Path
import tempfile

with tempfile.TemporaryDirectory() as tmp:
    path = Path(tmp) / "greeting.txt"
    path.write_text("hello\n", encoding="utf-8")
    handle = open(path, "r", encoding="utf-8")
    print("first read :", repr(handle.read()))
    print("second read:", repr(handle.read()))
    print("tell       :", handle.tell())
    handle.seek(0)
    print("after seek :", repr(handle.read()))
    handle.close()
# → first read : 'hello\n'
# → second read: ''
# → tell       : 6
# → after seek : 'hello\n'
```

`tell()` က pointer ၏ နေရာကို ပြသည်။ `seek(0)` က အစသို့ ပြန်ပို့သည်။ ဤ နေရာတွင်
pointer သည် "ဖတ်ပြီးသော ပမာဏ" မဟုတ်ဘဲ "နောက် ဖတ်မည့် နေရာ" ဖြစ်သည်ကို သတိထားရသည်။
ဖတ်ပြီးသည့် အရေအတွက်ကို လိုချင်လျှင် `tell()` ကို ဖတ်မီနှင့် ဖတ်ပြီး နှစ်ကြိမ်
ခေါ်ပြီး နှုတ်ရသည်။

### `w` နှင့် `a` — ဒုတိယ အကြိမ် ရေးသည့် အခါ

```python
from pathlib import Path
import tempfile

with tempfile.TemporaryDirectory() as tmp:
    path = Path(tmp) / "notes.txt"
    with open(path, "w", encoding="utf-8") as handle:
        handle.write("first version\n")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write("second version\n")
    print("after two w writes:", repr(path.read_text(encoding="utf-8")))
    with open(path, "a", encoding="utf-8") as handle:
        handle.write("appended line\n")
    print("after a write     :", repr(path.read_text(encoding="utf-8")))
    with open(path, "a", encoding="utf-8") as handle:
        print("a-mode tell()     :", handle.tell())
# → after two w writes: 'second version\n'
# → after a write     : 'second version\nappended line\n'
# → a-mode tell()     : 29
```

`w` ဖြင့် ဒုတိယ အကြိမ် ဖွင့်သည့် အခါ ပထမ စာသား ပျောက်သွားသည်။ `a` ဖြင့် ဖွင့်သည့်
အခါ မူရင်း ကျန်ပြီး အဆုံးတွင် ထပ်ထည့်သည်။ `a` mode တွင် pointer သည် အစတွင်
မရှိဘဲ အဆုံးတွင် ရှိသည်ကို `tell()` က ပြသည်။ ဤ နေရာတွင် `29` သည် ဖိုင် ၏
byte အရေအတွက် နှင့် တူသည်။

### ပထမ တစ်ပတ်တွင် အဖြစ်များသည့် အမှား သုံးခု

**အမှား ၁ — `encoding` မရေးခြင်း။** `open(path, "w")` ဟု ရေးလျှင် Python သည်
စက်၏ default encoding ကို သုံးသည်။ Linux တွင် UTF-8 ဖြစ်သော်လည်း Windows တွင်
`cp1252` ဖြစ်နိုင်သည်။ မြန်မာ စာလုံး ပါသည့် ဖိုင် ကို ထို စက်များတွင် ဖတ်သည့် အခါ
`UnicodeDecodeError` ဖြစ်နိုင်သည်။ ထို အတွက် ဖွင့်တိုင်း `encoding="utf-8"` ကို
ရေးရသည်။

**အမှား ၂ — `close()` ကို မေ့ခြင်း။** `handle = open(...)` ဟု ရေးပြီး `close()` မ
ခေါ်လျှင် buffer ထဲရှိ ဒေတာ disk ပေါ် မရောက်သေးပါ။ Program ပြတ်သွားလျှင် ထို ဒေတာ
ပျောက်သည်။ `with` ကို သုံးလျှင် ဤ အမှား မဖြစ်နိုင်ပါ။

**အမှား ၃ — `w` ကို ထပ်ထည့်ရန် ထင်ခြင်း။** `w` သည် အဟောင်း အားလုံးကို ဖြတ်တောက်သည်။
မူရင်း ဒေတာ လိုအပ်လျှင် `a` ကို သုံးရသည်။ အမှား ၂ နှင့် ၃ ကို ပေါင်းမိလျှင်
ဒေတာ လုံးဝ ပျောက်နိုင်သည်။

## 3. အဆင့် ၂ — Core: နေ့စဉ် သုံးသည့် API များ

### 3.1 `open()` နှင့် mode များ

`open(path, mode="r", encoding=None)` သည် ဖိုင် object တစ်ခု ပြန်ပေးသည်။ ဒုတိယ
argument သည် ဖိုင် ကို မည်သို့ အသုံးပြုမည်ကို သတ်မှတ်သည့် mode ဖြစ်သည်။ Mode
ကို မှားရွေးခြင်းသည် ဤ module ၏ အဖျက်စွမ်းအား အကြီးဆုံး အမှား ဖြစ်သည်။

| Mode | ဖတ် | ရေး | ဖိုင် မရှိလျှင် | ဖိုင် ရှိလျှင် | Pointer အစ |
|---|---|---|---|---|---|
| `r` | ✓ | ✗ | `FileNotFoundError` | မထိ | 0 |
| `w` | ✗ | ✓ | ဖန်တီး | အဟောင်း အားလုံး ဖြတ်တောက် | 0 |
| `a` | ✗ | ✓ | ဖန်တီး | မဖြတ်တောက်၊ အဆုံးတွင် ရေး | အဆုံး |
| `r+` | ✓ | ✓ | `FileNotFoundError` | မထိ၊ နေရာအလိုက် ရေး | 0 |
| `w+` | ✓ | ✓ | ဖန်တီး | အဟောင်း အားလုံး ဖြတ်တောက် | 0 |
| `a+` | ✓ | ✓ | ဖန်တီး | မဖြတ်တောက် | အဆုံး (ဖတ်ရန် `seek(0)`) |
| `rb` / `wb` | ✓ | ✓ | mode အလိုက် | mode အလိုက် | 0 |

Mode တစ်ခုစီတွင် ကိုယ်ပိုင် အသုံးချမှု ရှိသည်။

- **`r`** — ဖတ်ရန် သာ။ မရှိသည့် ဖိုင် အတွက် exception ဖြစ်သည့် အတွက် ဖိုင် ရှိမရှိ
  ကို ကြိုတင် စစ်ရသည့် အခါ သုံးသည်။ ဒေတာ မပျက်စီးနိုင်သည့် အန္တရာယ် အကင်းဆုံး mode။
- **`w`** — အသစ် ရေးရန်။ ဖိုင် ရှိပြီးသား ဖြစ်လျှင် အတွင်းရှိ အရာအားလုံးကို ဖြတ်တောက်ပြီး
  အသစ် စတင်သည်။ ရလဒ် ဖိုင် တစ်ခုလုံးကို အစမှ ပြန်ရေးသည့် အခါ သုံးသည်။
- **`a`** — ထပ်ထည့်ရန်။ Log ဖိုင်၊ အစဉ်လိုက် မှတ်တမ်း အတွက် သင့်လျော်သည်။ Pointer
  သည် အဆုံးတွင် ရှိသည့် အတွက် `seek(0)` ခေါ်သည့် အခါပင် ရေးသည့် နေရာကို OS က
  အဆုံးသို့ ပြန်ပို့သည်။
- **`r+`** — ရှိပြီးသား ဖိုင် ကို ဖြတ်တောက်ခြင်း မရှိဘဲ ဖတ်/ရေး။ ဖိုင် ထဲရှိ စာလုံး
  အချို့ကို နေရာတကျ အစားထိုးရန် သုံးသည်။
- **`w+` / `a+`** — ဖတ်/ရေး နှစ်မျိုးလုံး လိုပြီး ဖိုင် မရှိလျှင်လည်း ဖန်တီးလိုသည့် အခါ။
- **`rb` / `wb`** — binary။ Encoding မပါ။ ပုံ၊ archive နှင့် byte အဆင့် ကိုင်တွယ်ရန်
  ဖိုင် အတွက် သုံးသည်။

```mermaid
flowchart TD
    A["ဖိုင် ဖွင့်လိုသည်"] --> B{"ဒေတာ စာသား ဖြစ်သလား"}
    B -- "ဟုတ်သည်" --> C{"ဖတ်မည်လား ရေးမည်လား"}
    B -- "မဟုတ်" --> D["rb သို့မဟုတ် wb ကို သုံး"]
    C -- "ဖတ်သည်" --> E["r နှင့် encoding utf-8"]
    C -- "ရေးသည်" --> F{"အဟောင်း ထိန်းမည်လား"}
    F -- "ထိန်းသည်" --> G["a mode"]
    F -- "မထိန်း" --> H["w mode"]
    D --> I["bytes အတိအကျ ဖတ်/ရေး"]
    E --> J["with block ဖြင့် ပတ်ပြီး ဖတ်"]
    G --> K["with block ဖြင့် ပတ်ပြီး ရေး"]
    H --> K
```

**Figure 2 — mode ရွေးချယ်သည့် ဆုံးဖြတ်ချက် လမ်းကြောင်း**

ပုံရှင်းလင်းချက်။ ဤ ပုံသည် ဖိုင် တစ်ခုကို ဖွင့်သည့် အခါ မည်သည့် mode ကို
ရွေးရမည်ကို ဆုံးဖြတ်သည့် လမ်းကြောင်းကို ပြသည်။ ပထမ ဆုံး ဒေတာသည်
စာသား ဖြစ်သလား မေးသည်။ မဟုတ်လျှင် `rb` သို့မဟုတ် `wb` ဖြင့် binary
အနေဖြင့် ဖတ် သို့မဟုတ် ရေးသည်။ စာသား ဖြစ်လျှင် ဖတ်မည်လား ရေးမည်လား
ခွဲသည်။ ဖတ်လျှင် `r` mode နှင့် `encoding="utf-8"` ကို သုံးသည်။ ရေးလျှင်
အဟောင်း ဒေတာကို ထိန်းထားလိုသလား ထပ်မံ မေးသည်။ ထိန်းလျှင် `a` mode
ဖြစ်ပြီး မထိန်းလျှင် `w` mode ဖြစ်သည်။ နောက်ဆုံး အဆင့်တွင် mode အားလုံးကို
`with` block ဖြင့် ပတ်ပြီး ဖိုင် ပိတ်မှုကို သေချာစေသည်။ ဤ ဆုံးဖြတ်ချက်
လမ်းကြောင်းကို မှတ်ထားလျှင် ဖိုင် ဒေတာ ပျက်စီးမှုနှင့် encoding အမှား
အများစုကို ရှောင်နိုင်သည်။

### 3.2 `encoding` — byte နှင့် စာလုံး အကြား စာချုပ်

Text mode တွင် `open()` သည် byte များကို စာလုံး (`str`) အဖြစ် ပြောင်းပေးသည်။
ထို ပြောင်းလဲမှုကို **decode** ဟု ခေါ်သည်။ ရေးသည့် အခါ စာလုံးကို byte ပြန်ပြောင်းသည်။
ထို ပြောင်းလဲမှုကို **encode** ဟု ခေါ်သည်။ Encoding ဆိုသည်မှာ ထို နှစ်ခု အကြား
သတ်မှတ်ထားသည့် စည်းမျဉ်း ဖြစ်သည်။

စာလုံး တစ်ခုသည် byte တစ်ခု နှင့် တူသည်ဟု ထင်ရသော်လည်း တူ မဟုတ်ပါ။

```python
text = "café မြန်မာ"
data = text.encode("utf-8")
print("characters    :", len(text))
print("utf-8 bytes   :", len(data))
print("utf-8 payload :", data)
print("first element :", data[0], type(data[0]).__name__)
print("decode back   :", data.decode("utf-8") == text)
# → characters    : 11
# → utf-8 bytes   : 24
# → utf-8 payload : b'caf\xc3\xa9 \xe1\x80\x99\xe1\x80\xbc\xe1\x80\x94\xe1\x80\xba\xe1\x80\x99\xe1\x80\xac'
# → first element : 99 int
# → decode back   : True
```

စာလုံး ၁၁ ခုသည် byte ၂၄ ခု ဖြစ်သည်။ မြန်မာ စာလုံး တစ်ခုစီသည် UTF-8 တွင်
byte သုံးခု သုံးသည်။ `data[0]` သည် စာလုံး မဟုတ်ဘဲ `int` ဖြစ်သည်။ `bytes`
object ကို index လုပ်လျှင် 0 မှ 255 အတွင်း ကိန်း ရသည်။ ဤ အချက်သည်
binary mode နှင့် text mode ကို ခွဲခြားသည့် အဓိက အကြောင်း ဖြစ်သည်။

Encoding မှားလျှင် နှစ်မျိုး ဖြစ်နိုင်သည်။ Exception ဖြစ်ခြင်း သို့မဟုတ်
တိတ်ဆိတ်စွာ ပျက်စီးခြင်း။ ဒုတိယ အမျိုးအစားသည် ပိုအန္တရာယ် ရှိသည်။

```python
from pathlib import Path
import tempfile

with tempfile.TemporaryDirectory() as tmp:
    path = Path(tmp) / "myanmar.txt"
    path.write_bytes("မြန်မာ\n".encode("utf-8"))
    print("raw bytes     :", path.read_bytes())
    with open(path, "r", encoding="utf-8") as handle:
        print("utf-8 read    :", repr(handle.read()))
    with open(path, "r", encoding="cp1252") as handle:
        print("cp1252 read   :", repr(handle.read()))
    try:
        with open(path, "r", encoding="ascii") as handle:
            handle.read()
    except UnicodeDecodeError as error:
        print("ascii read    : UnicodeDecodeError |", error.reason)
        print("byte range    :", error.start, "to", error.end)
    with open(path, "r", encoding="ascii", errors="replace") as handle:
        damaged = handle.read()
    print("errors=replace:", damaged.count("\ufffd"), "replacement characters")
# → raw bytes     : b'\xe1\x80\x99\xe1\x80\xbc\xe1\x80\x94\xe1\x80\xba\xe1\x80\x99\xe1\x80\xac\n'
# → utf-8 read    : 'မြန်မာ\n'
# → cp1252 read   : 'á€™á€¼á€”á€ºá€™á€¬\n'
# → ascii read    : UnicodeDecodeError | ordinal not in range(128)
# → byte range    : 0 to 1
# → errors=replace: 18 replacement characters
```

`cp1252` ဖြင့် ဖတ်သည့် အခါ exception မ ဖြစ်ပါ။ သို့သော် ရလဒ်သည် အဓိပ္ပာယ် မရှိသည့်
စာလုံးများ ဖြစ်သည်။ ဤ အမျိုးအစားကို **mojibake** ဟု ခေါ်သည်။ `ascii` ဖြင့် ဖတ်သည့်
အခါမူ exception ဖြစ်ပြီး မည်သည့် byte နေရာတွင် ပြဿနာ ရှိသည်ကို `start` နှင့်
`end` က ပြသည်။ `errors="replace"` ဖြင့် ဖတ်လျှင် exception မ ဖြစ်ဘဲ ဖတ်မရသည့်
byte တိုင်း အတွက် `\ufffd` (replacement character) ထည့်သည်။ ထို အတွက် ဒေတာ
မည်မျှ ပျက်စီးသည်ကို အရေအတွက် ဖြင့် တွက်နိုင်သည်။

Encoding ရွေးချယ်မှု အတွက် လက်တွေ့ စည်းမျဉ်း တစ်ခု ရှိသည်။ ကိုယ်တိုင် ဖန်တီးသည့်
ဖိုင် တိုင်းကို `utf-8` ဖြင့် ရေးပြီး ဖတ်သည့် အခါတွင်လည်း encoding ကို
တိတိကျကျ ရေးရသည်။ Default ကို မမှီခိုရ။

### 3.3 `with` — ဖိုင် ပိတ်မှုကို အာမခံခြင်း

`open()` ဖြင့် ဖွင့်ထားသည့် ဖိုင်ကို အသုံးပြုပြီးလျှင် ပိတ်ရမည်။ မပိတ်လျှင်
buffer ထဲရှိ ဒေတာ disk ပေါ် မရောက်သေးခြင်း၊ ဖိုင် lock ကျန်ခြင်းနှင့် ဖိုင်
အရေအတွက် ကန့်သတ်ချက် ပြည့်ခြင်းတို့ ဖြစ်နိုင်သည်။

```python
from pathlib import Path
import tempfile

with tempfile.TemporaryDirectory() as tmp:
    path = Path(tmp) / "guard.txt"
    with open(path, "w", encoding="utf-8") as handle:
        handle.write("before\n")
        try:
            handle.write("partial\n")
            raise ValueError("boom inside the with block")
        except ValueError as error:
            print("caught inside :", error)
        print("still open    :", not handle.closed)
    print("after block   :", handle.closed)
    print("content       :", repr(path.read_text(encoding="utf-8")))
    handle = open(path, "r", encoding="utf-8")
    handle.close()
    print("double close  :", handle.closed)
    try:
        handle.read()
    except ValueError as error:
        print("read on closed:", type(error).__name__, "|", error)
# → caught inside : boom inside the with block
# → still open    : True
# → after block   : True
# → content       : 'before\npartial\n'
# → double close  : True
# → read on closed: ValueError | I/O operation on closed file.
```

Block အတွင်း exception ဖြစ်သည့် အခါတွင်လည်း ဖိုင် ပိတ်သည်။ ဤ အာမခံချက်ကို
`with` က ပေးသည်။ `with` သည် context manager protocol ကို သုံးသည်။ `open()` က
ပြန်ပေးသည့် object တွင် `__enter__` နှင့် `__exit__` method နှစ်ခု ရှိသည်။
Block ထဲ ဝင်သည့် အခါ `__enter__` က object ကို ပြန်ပေးပြီး block မှ ထွက်သည့်
အခါ (exception ဖြစ်သည်ဖြစ်စေ) `__exit__` ကို ခေါ်သည်။ `__exit__` ထဲတွင်
`flush()` နှင့် `close()` ပါဝင်သည်။

`handle.closed` က ဖိုင် ပိတ်ပြီး/မပြီး စစ်ဆေးသည့် attribute ဖြစ်သည်။ ပိတ်ပြီးသား
ဖိုင် ကို ထပ်ပိတ်လျှင် error မ ဖြစ်ပါ။ သို့သော် ပိတ်ပြီးသား ဖိုင် ကို ဖတ်လျှင်
`ValueError` ဖြစ်သည်။ ဤ အမှား စာသားသည် `I/O operation on closed file.` ဖြစ်ပြီး
traceback တွင် ထို စာသား ပေါ်လာလျှင် ဖိုင် ပိတ်ပြီးမှ ဖတ်နေသည်ဟု ချက်ချင်း
သိရသည်။

```mermaid
sequenceDiagram
    participant C as Code
    participant F as File object
    participant D as Disk
    C->>F: open(path, "w", encoding="utf-8")
    F->>D: ဖိုင် ဖန်တီး သို့မဟုတ် ဖြတ်တောက်
    C->>F: write("first line")
    F->>F: buffer ထဲ သိမ်းထား
    C->>F: with block ပြီးဆုံး
    F->>D: buffer ကို ရေးပြီး ဖိုင် ပိတ်
    D-->>C: ဒေတာ disk ပေါ် တည်ငြိမ်
```

**Figure 3 — ဖိုင် ရေးခြင်း၏ အဆင့်ဆင့် လုပ်ငန်းစဉ်**

ပုံရှင်းလင်းချက်။ ဤ ပုံသည် `open()` မှစ၍ ဖိုင် ပိတ်သည်အထိ ဖြစ်ပေါ်သည့်
ဆက်သွယ်မှုကို ပြသည်။ Code က `open(path, "w", encoding="utf-8")` ကို ခေါ်သည့်
အခါ File object တစ်ခု ဖန်တီးပြီး disk ပေါ်တွင် ဖိုင် ဖန်တီးခြင်း သို့မဟုတ်
အဟောင်း ဖြတ်တောက်ခြင်း ကို လုပ်သည်။ ထို့နောက် `write()` ကို ခေါ်သည့်
အခါ ဒေတာသည် disk ပေါ် တိုက်ရိုက် မရောက်သေးဘဲ File object ၏ buffer ထဲ
သိမ်းထားသည်။ `with` block ပြီးဆုံးသည့် အခါ buffer ထဲရှိ ဒေတာကို disk ပေါ်
ရေးပြီး ဖိုင် ကို ပိတ်သည်။ ထို အဆင့် မပြီးမီ program ပြတ်သွားလျှင် ဒေတာ
တစ်စိတ်တစ်ပိုင်း ပျောက်နိုင်သည်။ ထို အတွက် `with` ကို မဖြစ်မနေ သုံးရသည်။

### 3.4 ဖတ်ခြင်း နည်းလမ်း လေးမျိုး

| နည်းလမ်း | ပြန်ပေးသည့် အမျိုးအစား | Memory | သင့်လျော်သည့် အခြေအနေ |
|---|---|---|---|
| `read()` | `str` တစ်ခုလုံး | ဖိုင် အရွယ်အစား အတိုင်း | ဖိုင် ငယ်၊ config၊ JSON |
| `read(size)` | `str` အပိုင်း | `size` အတိုင်း | အပိုင်းလိုက် ကိုင်တွယ်ရန် |
| `readline()` | `str` တစ်လိုင်း | လိုင်း တစ်လိုင်း | header ဖတ်ပြီး ကျန် လွှဲရန် |
| `readlines()` | `list[str]` | ဖိုင် တစ်ခုလုံး + list | လိုင်း အားလုံးကို နောက်မှ ပြန်လိုရန် |
| `for line in handle` | iterator | လိုင်း တစ်လိုင်း | ဖိုင် ကြီး၊ log processing |

```python
from pathlib import Path
import tempfile

with tempfile.TemporaryDirectory() as tmp:
    path = Path(tmp) / "words.txt"
    path.write_text("alpha\nbeta\ngamma\n", encoding="utf-8")
    with open(path, "r", encoding="utf-8") as handle:
        print("read(4)      :", repr(handle.read(4)))
        print("tell after   :", handle.tell())
        print("readline()   :", repr(handle.readline()))
        print("readline()   :", repr(handle.readline()))
        print("readline()   :", repr(handle.readline()))
        print("at EOF       :", repr(handle.readline()))
    with open(path, "r", encoding="utf-8") as handle:
        print("readlines()  :", handle.readlines())
    with open(path, "r", encoding="utf-8") as handle:
        rows = [line.rstrip("\n") for line in handle]
    print("iteration    :", rows, "| count", len(rows))
# → read(4)      : 'alph'
# → tell after   : 4
# → readline()   : 'a\n'
# → readline()   : 'beta\n'
# → readline()   : 'gamma\n'
# → at EOF       : ''
# → readlines()  : ['alpha\n', 'beta\n', 'gamma\n']
# → iteration    : ['alpha', 'beta', 'gamma'] | count 3
```

ပထမ ဥပမာတွင် `read(4)` က စာလုံး လေးခု ဖတ်ပြီး pointer ကို 4 တွင် ထားခဲ့သည်။
ထို နေရာမှ `readline()` က `'a\n'` ကို ပြန်ပေးသည်။ ဆိုလိုသည်မှာ pointer သည်
စာလုံး အလယ်တွင် ရှိနေသည့် အတွက် လိုင်း တစ်ခုလုံး မဟုတ်ဘဲ ကျန်သည့် အပိုင်းကို
ပြန်ပေးခြင်း ဖြစ်သည်။ `readline()` သည် pointer ၏ နေရာမှ စဖတ်သည်ဟု
နားလည်ရသည်။ ထို အတွက် တစ်လိုင်းလုံး လိုလျှင် `readline()` ကို အစမှ ခေါ်ရသည်
သို့မဟုတ် `read(size)` နှင့် မရောရ။

### 3.5 ရေးခြင်း၊ append နှင့် file pointer

`write()` သည် စာလုံး အရေအတွက်ကို ပြန်ပေးသည်။ `writelines()` သည် string list
တစ်ခုကို အစဉ်လိုက် ရေးသည်။ သို့သော် `writelines()` သည် လိုင်း တစ်ခုစီအကြား
`\n` ကို အလိုအလျောက် မထည့်ပါ။ ထို အတွက် list ထဲရှိ string တစ်ခုစီတွင် `\n`
ပါရှိရမည်။

```python
from pathlib import Path
import tempfile

with tempfile.TemporaryDirectory() as tmp:
    path = Path(tmp) / "out.txt"
    with open(path, "w", encoding="utf-8") as handle:
        print("write returns:", handle.write("one\ntwo\n"))
        written = handle.writelines(["three\n", "four\n"])
        print("writelines   :", written)
    print("file         :", repr(path.read_text(encoding="utf-8")))
    with open(path, "a", encoding="utf-8") as handle:
        handle.writelines(["five", "six"])
    print("no newlines  :", repr(path.read_text(encoding="utf-8")))
# → write returns: 8
# → writelines   : None
# → file         : 'one\ntwo\nthree\nfour\n'
# → no newlines  : 'one\ntwo\nthree\nfour\nfivesix'
```

`write()` က `8` ကို ပြန်ပေးသည်။ `writelines()` က `None` ကို ပြန်ပေးသည်။ ဤ ကွာခြားချက်
သည် အရေးမကြီးသော်လည်း တန်ဖိုး ပြန်မရသည့် method ကို စစ်ဆေးရန် မကြိုးစားရန်
သိထားရသည်။ ဒုတိယ ဥပမာတွင် `"five"` နှင့် `"six"` တွင် `\n` မပါသည့် အတွက်
`fivesix` ဟု ကပ်သွားသည်။ `writelines()` သည် "လိုင်းများ ရေးသည်" မဟုတ်ဘဲ
"string များကို အစဉ်လိုက် ရေးသည်" ဟု နားလည်ရသည်။

**File pointer** ဆိုသည်မှာ ဖိုင် ထဲတွင် နောက် ဖတ် သို့မဟုတ် ရေးမည့် နေရာကို
ညွှန်ပြသည့် အမှတ် ဖြစ်သည်။ `tell()` က လက်ရှိ နေရာကို ပြန်ပေးပြီး `seek(0)` က
အစသို့ ပြန်ရွှေ့သည်။

| ခေါ်ဆိုမှု | အဓိပ္ပာယ် |
|---|---|
| `tell()` | လက်ရှိ pointer ၏ နေရာ |
| `seek(0)` | အစသို့ |
| `seek(0, 2)` | အဆုံးသို့ (whence 2 = ဖိုင် အဆုံး) |
| `seek(10)` | အစမှ 10 စာလုံး/byte နေရာ |
| `seek(-5, 2)` | အဆုံးမှ နောက်သို့ 5 (binary mode တွင်သာ) |

`r+` mode တွင် ရေးခြင်းသည် **ထည့်သွင်း ရေးခြင်း မဟုတ်ပါ**။ လက်ရှိ pointer နေရာမှ
စ၍ ရှိပြီးသား စာလုံးများကို ဖုံးအုပ်သည်။ ဖိုင် မရှည်တိုးပါ။

```python
from pathlib import Path
import tempfile

with tempfile.TemporaryDirectory() as tmp:
    path = Path(tmp) / "record.txt"
    path.write_text("ID=0001 NAME=alpha\n", encoding="utf-8")
    with open(path, "r+", encoding="utf-8") as handle:
        handle.seek(11)
        handle.write("beta ")
        print("tell after write:", handle.tell())
    print("r+ result       :", repr(path.read_text(encoding="utf-8")))
    with open(path, "r+", encoding="utf-8") as handle:
        print("read after r+   :", repr(handle.read()))
        handle.seek(0, 2)
        handle.write("TAIL")
    print("append via seek :", repr(path.read_text(encoding="utf-8")))
# → tell after write: 16
# → r+ result       : 'ID=0001 NAMbeta ha\n'
# → read after r+   : 'ID=0001 NAMbeta ha\n'
# → append via seek : 'ID=0001 NAMbeta ha\nTAIL'
```

Pointer ကို 11 သို့ ရွှေ့ပြီး `"beta "` ကို ရေးသည့် အခါ `NAME=` ၏ နေရာတွင်
`beta ` က ဝင်သွားသည်။ ဖိုင် မရှည်လာပါ။ ထို့ကြောင့် `r+` ကို စာလုံး အရေအတွက်
တိတိကျကျ တူညီသည့် အစားထိုးမှု အတွက်သာ သုံးသင့်သည်။ စာလုံး အရေအတွက်
မတူလျှင် ဖိုင် ကို အသစ် ပြန်ရေးခြင်းက ပိုလုံခြုံသည်။

`w+` mode တွင် ရေးပြီးနောက် ဖတ်လိုလျှင် `seek(0)` ကို မဖြစ်မနေ ခေါ်ရသည်။
မခေါ်လျှင် pointer သည် အဆုံးတွင် ရှိနေသည့် အတွက် ဖတ်သည့် အခါ string အလွတ်ကို
ရမည်။

### 3.6 CSV ဖိုင်များ

CSV (comma-separated values) သည် ဇယားပုံစံ ဒေတာကို စာသား အဖြစ် သိမ်းသည့်
ရိုးရှင်းသည့် format ဖြစ်သည်။ `csv` module သည် ကော်မာ၊ ကိုးကားချက် နှင့်
လိုင်းအသစ် ကို မှန်ကန်စွာ ကိုင်တွယ်ပေးသည်။ Excel မှ ဖွင့်သည့် ဖိုင်များအတွက်
`newline=""` ကို ထည့်ရသည်။ မထည့်လျှင် Windows တွင် လိုင်းအကြား ပိုနေသည့်
လိုင်းအလွတ်များ ဖြစ်ပေါ်နိုင်သည်။

```python
import csv
from pathlib import Path
import tempfile

with tempfile.TemporaryDirectory() as tmp:
    path = Path(tmp) / "people.csv"
    with open(path, "w", encoding="utf-8", newline="") as handle:
        writer = csv.writer(handle)
        writer.writerow(["name", "city", "age"])
        writer.writerow(["Krish", "Yangon", 32])
        writer.writerow(["Aye, Daw", "Mandalay", 28])
    print("raw text  :", repr(path.read_text(encoding="utf-8")))
    with open(path, "r", encoding="utf-8", newline="") as handle:
        rows = list(csv.DictReader(handle))
    print("row count :", len(rows))
    print("first row :", rows[0])
    print("second    :", rows[1])
    print("age is str:", type(rows[0]["age"]).__name__)
    print("total age :", sum(int(row["age"]) for row in rows))
# → raw text  : 'name,city,age\nKrish,Yangon,32\n"Aye, Daw",Mandalay,28\n'
# → row count : 2
# → first row : {'name': 'Krish', 'city': 'Yangon', 'age': '32'}
# → second    : {'name': 'Aye, Daw', 'city': 'Mandalay', 'age': '28'}
# → age is str: str
# → total age : 60
```

ဤ နမူနာတွင် `csv.writer` ဖြင့် ခေါင်းစဉ် လိုင်းနှင့် ဒေတာ နှစ်လိုင်း ရေးသည်။
ပြန်ဖတ်သည့် အခါ `csv.DictReader` က ပထမ လိုင်းကို column အမည်အဖြစ် ယူပြီး
လိုင်း တစ်ခုစီကို dict အဖြစ် ပြန်ပေးသည်။ CSV မှ ဖတ်သည့် တန်ဖိုးများသည် string
ဖြစ်သည်ကို တွေ့ရသည်။ `age` သည် `32` မဟုတ်ဘဲ `'32'` ဖြစ်သည်။ ထို အတွက်
ဂဏန်း တွက်ချက်ရန် `int(row["age"])` ဖြင့် ပြောင်းရသည်။ `"Aye, Daw"` ဟူသည့်
တန်ဖိုးတွင် ကော်မာ ပါသည့် အတွက် writer က ကိုးကားချက် ထည့်ပေးသည်။ ထို ကိစ္စကို
ကိုယ်တိုင် `split(",")` ဖြင့် လုပ်လျှင် မှားမည် ဖြစ်သည်။

CSV ၏ အသေးစိတ် သုံးခုကို သိထားရသည်။

**ပထမ — လိုင်း အဆုံးသတ် စာလုံး။** `csv` module ၏ default dialect သည် Excel အတွက်
ဖြစ်ပြီး လိုင်း အဆုံးတွင် `\r\n` ကို ရေးသည်။ Linux တွင် ထို ဖိုင်ကို `xxd` ဖြင့်
ကြည့်လျှင် `0d` ပါလာသည်ကို တွေ့ရသည်။

**ဒုတိယ — `newline=""` ၏ အခန်းကဏ္ဍ။** `open()` ၏ default အရ text mode တွင်
`\r\n` ကို `\n` အဖြစ် ပြောင်းသည်။ ထို ပြောင်းလဲမှုကို ပိတ်ရန် `newline=""` ကို
ပေးရသည်။ မပေးလျှင် ရေးသည့် အခါ `\r\n` သည် `\r\r\n` ဖြစ်နိုင်ပြီး ဖတ်သည့် အခါ
လိုင်းအလွတ် ပေါ်လာသည်။

**တတိယ — `quotechar` နှင့် `delimiter` ပြောင်းနိုင်ခြင်း။** TSV ဖိုင် အတွက်
`delimiter="\t"` ကို ပေးရသည်။ ဥရောပ ဘာသာစကား အချို့တွင် `;` ကို သုံးသည်။

```python
import csv
import io

rows = [["id", "note"], [1, "line one"], [2, "comma, inside"], [3, 'quote " inside']]
buffer = io.StringIO()
writer = csv.writer(buffer)
writer.writerows(rows)
print("linterm    :", repr(writer.dialect.lineterminator))
print("written    :", repr(buffer.getvalue()))
buffer.seek(0)
for row in csv.reader(buffer):
    print("parsed     :", row)
buffer = io.StringIO()
csv.writer(buffer, delimiter=";").writerow(["a", "b", "c"])
print("delimiter  :", repr(buffer.getvalue()))
# → linterm    : '\r\n'
# → written    : 'id,note\r\n1,line one\r\n2,"comma, inside"\r\n3,"quote "" inside"\r\n'
# → parsed     : ['id', 'note']
# → parsed     : ['1', 'line one']
# → parsed     : ['2', 'comma, inside']
# → parsed     : ['3', 'quote " inside']
# → delimiter  : 'a;b;c\r\n'
```

ဤ ဥပမာတွင် `io.StringIO()` ကို ဖိုင် အစား သုံးထားသည်။ `StringIO` သည် memory ထဲ
တွင် အလုပ်လုပ်သည့် text stream ဖြစ်ပြီး API သည် ဖိုင် object နှင့် တူသည်။
ထို အတွက် `csv` module ကို ဖိုင် မပါဘဲ စမ်းသပ်နိုင်သည်။ ကိုးကားချက် ပါသည့်
တန်ဖိုးကို `""` ဖြင့် ထပ်ကာကွယ်သည်ကို `3,"quote "" inside"` တွင် တွေ့ရသည်။
ဖတ်သည့် အခါ မူရင်း တန်ဖိုး ပြန်ရသည်။

### 3.7 JSON ဖိုင်များ

JSON သည် dict နှင့် list ကဲ့သို့သော ဖွဲ့စည်းမှုကို စာသား အဖြစ် သိမ်းသည့်
format ဖြစ်ပြီး ဝန်ဆောင်မှု များအကြား ဒေတာ ဖလှယ်ရာတွင် အသုံးများသည်။
`json.dumps` က object ကို string အဖြစ် ပြောင်းပြီး `json.loads` က ပြန်ပြောင်းသည်။
`json.dump` နှင့် `json.load` ကမူ ဖိုင် object နှင့် တိုက်ရိုက် အလုပ်လုပ်သည်။

```python
import json
from pathlib import Path
import tempfile

with tempfile.TemporaryDirectory() as tmp:
    path = Path(tmp) / "config.json"
    data = {"name": "Krish", "age": 25, "tags": ["python", "file"], "active": True}
    with open(path, "w", encoding="utf-8") as handle:
        json.dump(data, handle, indent=2, sort_keys=True)
    print(path.read_text(encoding="utf-8"))
    with open(path, "r", encoding="utf-8") as handle:
        restored = json.load(handle)
    print("restored type :", type(restored).__name__)
    print("equal to data :", restored == data)
    print("compact form  :", json.dumps({"b": 1, "a": 2}, separators=(",", ":")))
    print("tuple becomes :", json.dumps((1, 2, 3)))
    print("ensure_ascii  :", json.dumps({"k": "မြန်မာ"}, ensure_ascii=True))
    print("raw unicode   :", json.dumps({"k": "မြန်မာ"}, ensure_ascii=False))
    try:
        json.dumps({"when": {1, 2}})
    except TypeError as error:
        print("set fails     :", type(error).__name__)
# → {
# →   "active": true,
# →   "age": 25,
# →   "name": "Krish",
# →   "tags": [
# →     "python",
# →     "file"
# →   ]
# → }
# → restored type : dict
# → equal to data : True
# → compact form  : {"b":1,"a":2}
# → tuple becomes : [1, 2, 3]
# → ensure_ascii  : {"k": "\u1019\u103c\u1014\u103a\u1019\u102c"}
# → raw unicode   : {"k": "မြန်မာ"}
# → set fails     : TypeError
```

ဤ နမူနာတွင် `json.dump` ကို `indent=2` နှင့် `sort_keys=True` ဖြင့် ခေါ်သည်။
`indent` က လူဖတ်ရန် လွယ်ကူစေရန် အကွာအဝေး ထည့်ပေးပြီး `sort_keys` က key များကို
အက္ခရာ အစဉ်လိုက် စီပေးသည်။ ထို နှစ်ခုကို သုံးခြင်းဖြင့် output သည် run တိုင်း
တူညီပြီး version control တွင် ကွာခြားချက်ကို ဖတ်ရလွယ်သည်။ ပြန်ဖတ်သည့် အခါ
`restored` သည် dict ဖြစ်ပြီး int တန်ဖိုး ၂၅ သည် int အဖြစ် ပြန်လာသည်ကို
တွေ့ရသည်။ JSON တွင် မည်သည့် Python object မဆို မသိမ်းနိုင်ပါ။ dict၊ list၊
str၊ int၊ float၊ bool နှင့် None သာ သိမ်းနိုင်သည်။

### 3.8 `pathlib` ဖြင့် လမ်းကြောင်း ကိုင်တွယ်ခြင်း

လမ်းကြောင်း ကို string ဖြင့် ပေါင်းခြင်းသည် အန္တရာယ် ရှိသည်။ Windows တွင်
`\` ကို သုံးပြီး Linux တွင် `/` ကို သုံးသည်။ `pathlib.Path` က ထို ကွာခြားချက်ကို
ဖုံးကွယ်ပေးသည်။ `/` operator ဖြင့် လမ်းကြောင်း ပေါင်းနိုင်သည်။

```python
from pathlib import Path
import tempfile

with tempfile.TemporaryDirectory() as tmp:
    root = Path(tmp)
    target = root / "reports" / "2026" / "summary.csv"
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text("a,b\n", encoding="utf-8")
    print("name        :", target.name)
    print("stem        :", target.stem)
    print("suffix      :", target.suffix)
    print("suffixes    :", (root / "archive.tar.gz").suffixes)
    print("parent name :", target.parent.name)
    print("parts tail  :", target.parts[-3:])
    print("exists/file :", target.exists(), target.is_file(), target.is_dir())
    print("with_suffix :", target.with_suffix(".json").name)
    print("relative_to :", target.relative_to(root).as_posix())
    print("is_relative :", target.is_relative_to(root))
    print("iterdir     :", sorted(child.name for child in (root / "reports").iterdir()))
    print("rglob csv   :", sorted(p.name for p in root.rglob("*.csv")))
# → name        : summary.csv
# → stem        : summary
# → suffix      : .csv
# → suffixes    : ['.tar', '.gz']
# → parent name : 2026
# → parts tail  : ('reports', '2026', 'summary.csv')
# → exists/file : True True False
# → with_suffix : summary.json
# → relative_to : reports/2026/summary.csv
# → is_relative : True
# → iterdir     : ['2026']
# → rglob csv   : ['summary.csv']
```

ဤ နမူနာတွင် `root / "reports" / "2026" / "summary.csv"` ဖြင့် လမ်းကြောင်းကို
အဆင့်ဆင့် ပေါင်းသည်။ `mkdir(parents=True, exist_ok=True)` က အလယ်အလတ်
directory များကို ပါ ဖန်တီးပေးပြီး ရှိပြီးသားဖြစ်လျှင် error မ ထုတ်ပါ။
`name` က ဖိုင် အမည် အပြည့်အစုံ၊ `stem` က extension မပါသည့် အမည်၊ `suffix` က
extension ကို ပြသည်။ `suffixes` က `.tar.gz` ကဲ့သို့ extension နှစ်ခု ပါလျှင်
နှစ်ခုလုံးကို list အဖြစ် ပြသည်။ `parts` က လမ်းကြောင်း တစ်ဆင့်စီကို tuple
အဖြစ် ပြသည်။

`Path` object သည် immutable နှင့် pure ဖြစ်သည်။ `target.with_suffix(".json")` က
object အသစ် ပြန်ပေးသည်။ မူရင်း `target` မပြောင်းပါ။ ထို အတွက် `p.with_suffix(".txt")`
ဟု ရေးပြီး ရလဒ်ကို မသိမ်းလျှင် ဘာမှ မဖြစ်ပါ။

`Path.exists()` ဖြင့် စစ်ပြီး နောက်မှ `open()` လုပ်ခြင်းသည် ကြားဖြတ် အချိန်တွင်
ဖိုင် ပြောင်းသွားနိုင်သည့် အန္တရာယ် ရှိသည်။ ထို ကွာဟမှုကို **TOCTOU**
(time-of-check to time-of-use) ဟု ခေါ်သည်။ ထို အတွက် ဖိုင် ရှိမရှိ ကို ကြိုတင်
စစ်ပြီး မှီခိုခြင်း ထက် `try/except FileNotFoundError` ဖြင့် တိုက်ရိုက် ကိုင်တွယ်ခြင်းက
ပိုလုံခြုံသည်။ `open()` ၏ အမှား စာသားတွင် ပြဿနာ ၏ အကြောင်းရင်း တိုက်ရိုက်
ပါလာသည့် အတွက် traceback ဖတ်ရလည်း ပိုလွယ်သည်။

## 4. အဆင့် ၃ — Advanced: အစွန်း အခြေအနေများ

### 4.1 Text mode တွင် `seek()` ၏ သဘောတရား

Binary mode တွင် `seek(n)` သည် byte နေရာ `n` သို့ ရွှေ့သည်။ Text mode တွင်
ထို ကဲ့သို့ မရိုးရှင်းပါ။ Text mode ၏ pointer သည် byte နေရာ မဟုတ်ဘဲ
"opaque cookie" ဖြစ်သည်။ ထို cookie တွင် byte offset အပြင် decoder ၏
အခြေအနေ (မပြီးသေးသည့် စာလုံး၏ byte များ၊ newline အခြေအနေ) ပါဝင်သည်။
`tell()` က ပြန်ပေးသည့် တန်ဖိုးသည် ထို cookie ဖြစ်ပြီး `seek()` ကို ထို တန်ဖိုးဖြင့်
ပြန်ခေါ်မှသာ အာမခံချက် ရှိသည်။

```python
from pathlib import Path
import tempfile

with tempfile.TemporaryDirectory() as tmp:
    path = Path(tmp) / "mixed.txt"
    path.write_text("က\nခ\nဂ\n", encoding="utf-8")
    with open(path, "r", encoding="utf-8") as handle:
        print("tell at start :", handle.tell())
        print("one line      :", repr(handle.readline()))
        cookie = handle.tell()
        print("cookie after  :", cookie)
        handle.seek(cookie)
        print("seek cookie ok:", repr(handle.readline()))
        handle.seek(3)
        print("seek(3) text  :", repr(handle.read()))
        print("tell now      :", handle.tell())
# → tell at start : 0
# → one line      : 'က\n'
# → cookie after  : 4
# → seek cookie ok: 'ခ\n'
# → seek(3) text  : '\nခ\nဂ\n'
# → tell now      : 12
```

မြန်မာ စာလုံး တစ်ခုသည် UTF-8 တွင် byte သုံးခု ဖြစ်သည့် အတွက် `"က\n"` ၏
cookie သည် 4 ဖြစ်သည်။ `seek(3)` ဖြင့် စာလုံး တစ်ခု၏ byte အုပ်စု အလယ်သို့
ရောက်သည့် အခါ exception မ ဖြစ်ပါ။ သို့သော် ရလဒ်သည် `'\nခ\nဂ\n'` ဖြစ်ပြီး
ပထမ စာလုံး ပျောက်ကာ လိုင်းအလွတ် တစ်ခု ပေါ်လာသည်။ ဤ ကဲ့သို့ တိတ်ဆိတ်စွာ
မှားယွင်းမှုသည် ရှာရ ခက်သည်။ ထို အတွက် text mode တွင် `seek()` ကို 0 သို့မဟုတ်
`tell()` မှ ရသည့် cookie ဖြင့်သာ ခေါ်ရသည်။

### 4.2 Newline ကိုင်တွယ်မှု

Text mode တွင် Python သည် default အားဖြင့် **universal newlines** ကို ဖွင့်ထားသည်။
ဖတ်သည့် အခါ `\r\n`၊ `\r` နှင့် `\n` အားလုံးကို `\n` အဖြစ် ပြောင်းသည်။ ရေးသည့်
အခါ `\n` ကို OS ၏ လိုင်း အဆုံးသတ် စာလုံး အဖြစ် ပြောင်းသည်။ Linux တွင် ထို
ပြောင်းလဲမှု မရှိသော်လည်း Windows တွင် `\r\n` ဖြစ်လာသည်။

```python
from pathlib import Path
import tempfile

with tempfile.TemporaryDirectory() as tmp:
    path = Path(tmp) / "crlf.txt"
    path.write_bytes(b"one\r\ntwo\r\nthree\r\n")
    with open(path, "r", encoding="utf-8") as handle:
        default = handle.read()
    with open(path, "r", encoding="utf-8", newline="") as handle:
        strict = handle.read()
    with open(path, "r", encoding="utf-8", newline="\n") as handle:
        only_lf = handle.read()
    print("raw bytes    :", path.read_bytes())
    print("default      :", repr(default))
    print("newline=''   :", repr(strict))
    print("newline='\\n' :", repr(only_lf))
    print("splitlines   :", default.splitlines())
    with open(path, "w", encoding="utf-8", newline="\r\n") as handle:
        handle.write("a\nb\n")
    print("written crlf :", path.read_bytes())
# → raw bytes    : b'one\r\ntwo\r\nthree\r\n'
# → default      : 'one\ntwo\nthree\n'
# → newline=''   : 'one\r\ntwo\r\nthree\r\n'
# → newline='\n' : 'one\r\ntwo\r\nthree\r\n'
# → splitlines   : ['one', 'two', 'three']
# → written crlf : b'a\r\nb\r\n'
```

`newline=""` သည် ပြောင်းလဲမှု နှစ်မျိုးလုံးကို ပိတ်သည်။ `newline="\n"` ကလည်း
ပြောင်းလဲမှု ကို ပိတ်ပြီး `\n` ကို လိုင်း အဆုံးအဖြစ် သတ်မှတ်သည်။ ဖတ်သည့်
အခါ ထို နှစ်ခု၏ ရလဒ် တူညီသည်။ ရေးသည့် အခါတွင်မူ ကွာသည်။ `newline="\r\n"`
ဖြင့် ရေးလျှင် `\n` တိုင်း `\r\n` ဖြစ်လာသည်ကို နောက်ဆုံး လိုင်းက ပြသည်။

ဤ အချက်သည် CSV အတွက် အရေးကြီးသည်။ `csv` module သည် လိုင်း အဆုံးသတ်ကို
ကိုယ်တိုင် ရေးသည်။ `open()` က ထပ်ပြောင်းလျှင် `\r\r\n` ဖြစ်နိုင်သည်။ ထို အတွက်
`newline=""` ကို မဖြစ်မနေ ပေးရသည်။ `csv` module ၏ စာရွက်စာတမ်းတွင်လည်း
ထို သို့ ရေးထားသည်။

Newline နှင့် ဆက်စပ်သည့် အချက် နှစ်ခု ရှိသည်။

1. **Byte နေရာ နှင့် စာလုံး နေရာ မတူခြင်း။** Universal newline ဖွင့်ထားလျှင်
   `\r\n` နှစ် byte သည် `\n` တစ် စာလုံး ဖြစ်သွားသည်။ ထို အတွက် `tell()` ၏
   cookie သည် byte offset နှင့် တိုက်ရိုက် မကိုက်ညီနိုင်ပါ။
2. **`splitlines()` က ပိုသည့် စာလုံးများကို ခွဲသည်။** `"\n"` အပြင် `\r`၊
   `\v`၊ `\f` နှင့် Unicode line separator များကိုပါ ခွဲသည်။ ထို အတွက် ဖိုင်
   လိုင်း ခွဲရန် `splitlines()` ကို သုံးလျှင် မမျှော်လင့်သည့် အပိုင်း ရနိုင်သည်။

### 4.3 Encoding ၏ အစွန်း အခြေအနေများ

**BOM (byte order mark).** `utf-8-sig` ဖြင့် ရေးလျှင် ဖိုင် အစတွင် `EF BB BF`
သုံး byte ထည့်သည်။ ထို byte များကို `utf-8` ဖြင့် ဖတ်လျှင် စာလုံး `\ufeff`
အဖြစ် ပါလာပြီး string နှိုင်းယှဉ်မှု မှားနိုင်သည်။ Excel မှ ထုတ်သည့် CSV ဖိုင်များတွင်
BOM ပါလေ့ ရှိသည့် အတွက် `encoding="utf-8-sig"` ဖြင့် ဖတ်ခြင်းက ပထမ column
အမည်တွင် `\ufeff` ကပ်ပါမှုကို ဖြေရှင်းသည်။

**`errors` parameter ၏ ရွေးချယ်မှုများ။**

| တန်ဖိုး | အပြုအမူ |
|---|---|
| `strict` (default) | exception ဖြစ်သည် |
| `replace` | `\ufffd` ဖြင့် အစားထိုးသည် |
| `ignore` | ဖျက်ပစ်သည် (ဒေတာ တိတ်ဆိတ်စွာ ပျောက်) |
| `backslashreplace` | `\xe1` ကဲ့သို့ စာသား အဖြစ် ရေးသည် |
| `surrogateescape` | မမှန်သည့် byte ကို `\udcXX` အဖြစ် သိမ်းပြီး ပြန်ရေးလျှင် မူရင်း byte ပြန်ရသည် |

```mermaid
flowchart LR
    A["ဖိုင် ထဲရှိ bytes"] --> B{"ဖွင့်သည့် mode"}
    B -- "text ဖြစ်သည်" --> C["decode(encoding, errors)"]
    C --> D["str: စာလုံး အဆင့်"]
    B -- "binary ဖြစ်သည်" --> E["bytes: byte အဆင့်"]
    D --> F["write သည့် အခါ encode(encoding)"]
    F --> G["bytes ပြန်"]
    G --> H["disk"]
    E --> H
```

**Figure 4 — text mode နှင့် binary mode ၏ ဒေတာ စီးဆင်းမှု**

ပုံရှင်းလင်းချက်။ ဤ ပုံသည် ဖိုင် တစ်ခုကို ဖွင့်သည့် အခါ ဒေတာ မည်သည့်
အဆင့်တွင် ဘယ်လို ပြောင်းလဲသည်ကို ပြသည်။ ဘယ်ဘက် မှ စသည့် byte များသည်
disk ပေါ်တွင် ရှိသည်။ Mode ကို စစ်ပြီး text mode ဖြစ်လျှင် `decode` အဆင့်က
encoding စည်းမျဉ်း အရ byte များကို `str` အဖြစ် ပြောင်းသည်။ ထို အဆင့်တွင်
errors parameter က မမှန်သည့် byte များကို မည်သို့ ကိုင်တွယ်မည်ကို ဆုံးဖြတ်သည်။
Binary mode ဖြစ်လျှင် ထို အဆင့် ကို ကျော်ပြီး `bytes` အတိုင်း ရသည်။
ညာဘက် လမ်းကြောင်းသည် ရေးသည့် အခါ ဖြစ်ပေါ်သည့် ပြောင်းပြန် လုပ်ငန်းစဉ် ဖြစ်သည်။
`str` ကို `encode` ဖြင့် byte ပြန်ပြောင်းပြီး disk ပေါ် ရေးသည်။ ဤ ပုံမှ ရရှိသည့်
အချက်မှာ text mode တွင် ဖတ်သည့် byte အရေအတွက်နှင့် ရသည့် စာလုံး အရေအတွက်
မတူနိုင်ခြင်း ဖြစ်သည်။

### 4.4 Buffering — ရေးလိုက်သည့် ဒေတာ ဘယ်အခါ disk ရောက်သနည်း

`write()` ကို ခေါ်သည့် အခါ ဒေတာသည် OS ထံ တိုက်ရိုက် မရောက်ပါ။ Python ၏
buffer ထဲတွင် စုထားသည်။ Buffer ပြည့်သည့် အခါ သို့မဟုတ် `flush()`၊ `close()`
ခေါ်သည့် အခါမှ disk သို့ ရောက်သည်။ ထို အချက်ကို ဖိုင် နှစ်ခုဖြင့် စမ်းနိုင်သည်။

```python
from pathlib import Path
import tempfile

with tempfile.TemporaryDirectory() as tmp:
    path = Path(tmp) / "live.txt"
    writer = open(path, "w", encoding="utf-8")
    writer.write("buffered line\n")
    with open(path, "r", encoding="utf-8") as reader:
        print("before flush :", repr(reader.read()))
    writer.flush()
    with open(path, "r", encoding="utf-8") as reader:
        print("after flush  :", repr(reader.read()))
    writer.write("second line\n")
    writer.close()
    print("after close  :", repr(path.read_text(encoding="utf-8")))
    print("tell on disk :", path.stat().st_size)
# → before flush : ''
# → after flush  : 'buffered line\n'
# → after close  : 'buffered line\nsecond line\n'
# → tell on disk : 26
```

`flush()` မခေါ်မီ ဒုတိယ handle က ဘာမှ မ မြင်ပါ။ `flush()` ခေါ်ပြီးသည့် နောက်
ဒေတာ ပေါ်လာသည်။ ဤ အချက်သည် log ဖိုင် ကို အခြား process တစ်ခုက ဖတ်သည့်
အခါ အရေးကြီးသည်။ `flush()` သည် Python ၏ buffer ကို OS ထံ ပို့သည်။
`os.fsync()` ကမူ OS ၏ cache ကို disk ပေါ် တကယ် ရေးရန် အတင်းခိုင်းသည်။
ထို နှစ်ခုသည် အဆင့် မတူပါ။

### 4.5 CSV ၏ အစွန်း အခြေအနေများ

CSV သည် "ရိုးရှင်း" ဟု ခေါ်သော်လည်း တိကျသည့် စံ မရှိပါ။ RFC 4180 ဟု ခေါ်သည့်
အကြံပြုချက် ရှိသော်လည်း Excel၊ Google Sheets နှင့် database export များသည်
ကိုယ်ပိုင် အလေ့အထ ရှိသည်။ ထို အတွက် CSV ဖတ်သည့် code သည် မမျှော်လင့်သည့်
အခြေအနေကို ခံနိုင်ရည် ရှိရမည်။

အဖြစ်များသည့် ပြဿနာ နှစ်ခု ရှိသည်။

**ပထမ — ကော်မာ အရေအတွက် မမှန်ခြင်း။** လိုင်း တစ်ခုတွင် column နည်းလျှင်
`DictReader` က `None` ကို ပေးသည်။ ပိုလျှင် ထို ပိုသည့် တန်ဖိုးများကို စွန့်ပစ်သည်။
`restkey` နှင့် `restval` ဖြင့် ထို အပြုအမူကို ထိန်းနိုင်သည်။

```python
import csv
import io

buffer = io.StringIO("id,name,age\n1,Krish,32\n2,Aye\n3,Ko,40,extra\n")
reader = csv.DictReader(buffer, restkey="overflow", restval="MISSING")
for row in reader:
    print(row)
print("fieldnames :", reader.fieldnames)
print("default limit:", csv.field_size_limit())
csv.field_size_limit(10 * 1024 * 1024)
print("limit raised :", csv.field_size_limit())

buffer = io.StringIO()
writer = csv.DictWriter(buffer, fieldnames=["id", "name"], extrasaction="ignore")
writer.writeheader()
writer.writerow({"id": 1, "name": "Krish", "age": 32})
print("dictwriter   :", repr(buffer.getvalue()))
# → {'id': '1', 'name': 'Krish', 'age': '32'}
# → {'id': '2', 'name': 'Aye', 'age': 'MISSING'}
# → {'id': '3', 'name': 'Ko', 'age': '40', 'overflow': ['extra']}
# → fieldnames : ['id', 'name', 'age']
# → default limit: 131072
# → limit raised : 10485760
# → dictwriter   : 'id,name\r\n1,Krish\r\n'
```

ကော်မာ နည်းသည့် လိုင်းတွင် `restval` ၏ တန်ဖိုး `'MISSING'` ပါလာသည်။ ကော်မာ
ပိုသည့် လိုင်းတွင် ပိုသည့် တန်ဖိုးများသည် `overflow` key အောက်တွင် list အဖြစ်
ရောက်သည်။ ထို အချက်ကို မသိလျှင် ဒေတာ တိတ်ဆိတ်စွာ ပျောက်သည်ကို သတိမထားမိနိုင်ပါ။
`DictWriter` သည် `fieldnames` တွင် မပါသည့် key ကို default အားဖြင့်
`ValueError` ဖြစ်စေသည်။ `extrasaction="ignore"` ဖြင့် လျစ်လျူရှုနိုင်သည်။

**ဒုတိယ — တန်ဖိုး အရွယ်အစား ကန့်သတ်ချက်။** `csv` module သည် ကွက် တစ်ခုကို
default အားဖြင့် 131072 စာလုံးအထိ ဖတ်သည်။ ထို ထက် ကြီးလျှင်
`_csv.Error: field larger than field limit` ဖြစ်သည်။ Base64 ဖြင့် ထည့်ထားသည့်
ဒေတာ သို့မဟုတ် စာပိုဒ် ရှည် ပါလျှင် ဤ အမှား ပေါ်နိုင်သည်။

### 4.6 JSON ၏ အစွန်း အခြေအနေများ

JSON သည် CSV ထက် တိကျသော်လည်း ကိုယ်ပိုင် ထူးခြားချက် ရှိသည်။

```python
import json

print("float precision:", json.dumps(0.1 + 0.2))
print("large int      :", json.dumps(2 ** 63))
print("nan allowed    :", json.dumps({"x": float("nan")}))
print("inf allowed    :", json.dumps({"y": float("inf")}))
print("strict nan     :", end=" ")
try:
    json.dumps({"x": float("nan")}, allow_nan=False)
except ValueError as error:
    print(type(error).__name__)
print("duplicate keys :", json.loads('{"a": 1, "a": 2}'))
print("types differ   :", json.loads('{"a": 1}') == {"a": "1"})
print("sort by key    :", json.dumps({"b": 2, "a": 1}, sort_keys=True))
print("round trip     :", json.loads(json.dumps({"a": [1, None, True]})))
# → float precision: 0.30000000000000004
# → large int      : 9223372036854775808
# → nan allowed    : {"x": NaN}
# → inf allowed    : {"y": Infinity}
# → strict nan     : ValueError
# → duplicate keys : {'a': 2}
# → types differ   : False
# → sort by key    : {"a": 1, "b": 2}
# → round trip     : {'a': [1, None, True]}
```

ဤ ရလဒ် လေးခုကို သတိထားရသည်။

1. **`NaN` နှင့် `Infinity` သည် JSON စံတွင် မပါပါ။** Python က default အားဖြင့်
   ထို တန်ဖိုးများကို ရေးခွင့်ပြုသည်။ ထို ဖိုင် ကို အခြား ဘာသာစကား (JavaScript၊
   Go) ဖြင့် ဖတ်လျှင် error ဖြစ်နိုင်သည်။ ထို အတွက် ပြင်ပ စနစ်သို့ ပို့မည့်
   JSON အတွက် `allow_nan=False` ကို သုံးရသည်။
2. **Float ၏ တိကျမှု။** `0.1 + 0.2` သည် `0.30000000000000004` ဖြစ်သည်။
   ဤ အချက်သည် JSON ၏ အမှား မဟုတ်ဘဲ binary float ၏ သဘောတရား ဖြစ်သည်။
   ငွေ တွက်ချက်မှု အတွက် float ကို မသုံးသင့်ပါ။
3. **Duplicate key သည် နောက်ဆုံး တန်ဖိုးကို ယူသည်။** `{"a": 1, "a": 2}` ကို
   ဖတ်လျှင် `{'a': 2}` ရသည်။ Error မ ဖြစ်ပါ။ ထို အတွက် ဒေတာ ဆုံးရှုံးမှုကို
   သတိမထားမိနိုင်ပါ။
4. **အမျိုးအစား တိတိကျကျ ရှိခြင်း။** `1` နှင့် `"1"` သည် မတူပါ။ CSV တွင်
   ထို ကွာခြားချက် ပျောက်သွားသော်လည်း JSON တွင် ရှိသည်။ ထို အတွက် JSON သည်
   config နှင့် API အတွက် ပိုသင့်လျော်သည်။

### 4.7 ဖိုင် အမည် နှင့် လမ်းကြောင်း လုံခြုံမှု

အသုံးပြုသူ ပေးသည့် အမည်ကို ဖိုင် အမည် အဖြစ် တိုက်ရိုက် သုံးခြင်းသည်
အန္တရာယ် ရှိသည်။ `"../../etc/passwd"` ကဲ့သို့သော တန်ဖိုးသည် သတ်မှတ်ထားသည့်
directory အပြင်သို့ ရောက်နိုင်သည်။ ထို အတွက် အမည်မှ စာလုံး၊ ဂဏန်း၊ `-` နှင့်
`_` ကိုသာ ခွင့်ပြုပြီး ကျန်ကို ဖယ်ရှားခြင်း သို့မဟုတ် `Path(name).name` ဖြင့်
directory အပိုင်း အားလုံးကို ဖြတ်ခြင်း ကို ပြုလုပ်ရသည်။

ရိုးရှင်းသည့် နည်းလမ်းတွင် ချို့ယွင်းချက် တစ်ခု ရှိသည်။ `[^A-Za-z0-9_-]` ကို
`_` ဖြင့် အစားထိုးလျှင် extension ၏ အစက်သည်လည်း ပျောက်သွားသည်။
`report.txt` သည် `report_txt` ဖြစ်သွားသည်။ ထို အတွက် stem နှင့် suffix ကို
ခွဲပြီး ကိုင်တွယ်ရသည်။

```python
import re
from pathlib import Path
import tempfile

NAIVE = re.compile(r"[^A-Za-z0-9_-]")
ALLOWED_SUFFIX = {".txt", ".csv", ".json", ".png"}

def naive_name(raw: str) -> str:
    return NAIVE.sub("_", Path(raw).name) or "untitled"

def safe_name(raw: str) -> str:
    stem = re.sub(r"[^A-Za-z0-9_-]", "_", Path(raw).stem).strip("_") or "untitled"
    suffix = Path(raw).suffix.lower()
    if suffix not in ALLOWED_SUFFIX:
        suffix = ".bin"
    return stem[:40] + suffix

for value in ["report.txt", "../../etc/passwd", "a b/c?.txt", "", "notes.md"]:
    print(f"{value[:18]!r:22} naive={naive_name(value)[:14]!r:18} safe={safe_name(value)[:26]!r}")

with tempfile.TemporaryDirectory() as tmp:
    root = Path(tmp) / "uploads"
    root.mkdir()
    candidate = (root / safe_name("../../etc/passwd")).resolve()
    print("escapes root:", not candidate.is_relative_to(root.resolve()))
    print("final path  :", candidate.relative_to(root.resolve()).as_posix())
# → 'report.txt'           naive='report_txt'       safe='report.txt'
# → '../../etc/passwd'     naive='passwd'           safe='passwd.bin'
# → 'a b/c?.txt'           naive='c__txt'           safe='c.txt'
# → ''                     naive='untitled'         safe='untitled.bin'
# → 'notes.md'             naive='notes_md'         safe='notes.bin'
# → escapes root: False
# → final path  : passwd.bin
```

`safe_name()` သည် stem ကို သန့်ရှင်းစေပြီး suffix ကို ခွင့်ပြုထားသည့် စာရင်းနှင့်
တိုက်စစ်သည်။ ခွင့်မပြုသည့် suffix ကို `.bin` ဖြစ်လာသည့် အတွက် `.exe` သို့မဟုတ်
`.sh` ကဲ့သို့ အန္တရာယ် ရှိနိုင်သည့် extension များ မဝင်နိုင်ပါ။ `stem[:40]` က
အမည် အရှည် ကန့်သတ်ချက်ကို ထိန်းသည်။

အမည် သန့်ရှင်းပြီးသည့် နောက်တွင်လည်း လမ်းကြောင်း စစ်ဆေးမှု လိုအပ်သည်။
`safe_name()` က `..` ကို ဖယ်ရှားသည့် အတွက် ထို ဥပမာတွင် escape မ ဖြစ်ပါ။
သို့သော် ကာကွယ်မှု တစ်လွှာ တည်း ကို မမှီခိုသင့်ပါ။ ဖိုင် ဖွင့်မည့် နေရာတွင်
`resolve()` ဖြင့် လမ်းကြောင်း အမှန် ကို ရယူပြီး `is_relative_to(root)` ဖြင့်
ခွင့်ပြုထားသည့် directory အတွင်း ရှိ/မရှိ ထပ်စစ်ရသည်။ ထို နှစ်လွှာ ကာကွယ်မှုက
directory traversal ကို ကာကွယ်သည်။

လမ်းကြောင်း နှင့် ဆက်စပ်သည့် အချက် တစ်ခု ထပ်မံ သတိထားရသည်။ `glob()` တွင်
pattern အထူးစာလုံးများ (`*`၊ `?`၊ `[]`) ပါလျှင် အသုံးပြုသူ ပေးသည့် အမည်ကို
တိုက်ရိုက် မထည့်ရ။ `**` သည် directory အားလုံးကို ဖြတ်သည့် အတွက် `glob` ကို
အသုံးပြုသူ input နှင့် တိုက်ရိုက် မခေါ်ရ။

## 5. အဆင့် ၄ — Expert: CPython ၏ အတွင်းပိုင်း နှင့် တိုင်းတာမှု

### 5.1 `open()` က ပြန်ပေးသည့် object သုံးလွှာ

`open(path, "r", encoding="utf-8")` က ပြန်ပေးသည့် object သည် class တစ်ခု တည်း
မဟုတ်ပါ။ Object သုံးခု တန်းစီထားသည်။ အပေါ်ဆုံးက `TextIOWrapper` ဖြစ်သည်။
ထို object က စာလုံး (`str`) ကို ကိုင်တွယ်ပြီး encoding ကို သိသည်။ အလယ်က
`BufferedReader` သို့မဟုတ် `BufferedWriter` ဖြစ်သည်။ ထို object က byte အစု
(8192 byte default) ကို memory ထဲ ဆွဲယူပြီး ထိန်းထားသည်။ အောက်ဆုံးက `FileIO`
ဖြစ်သည်။ ထို object က OS ထံ တိုက်ရိုက် ခေါ်ဆိုမှု (`read`၊ `write`၊ `seek`) ကို
ပြုလုပ်သည်။

```python
import io
import tempfile
from pathlib import Path

with tempfile.TemporaryDirectory() as tmp:
    path = Path(tmp) / "demo.txt"
    path.write_text("alpha\nbeta\n", encoding="utf-8")
    handle = open(path, "r", encoding="utf-8")
    print("text class    :", type(handle).__name__)
    print("buffer class  :", type(handle.buffer).__name__)
    print("raw class     :", type(handle.buffer.raw).__name__)
    print("default buffer:", io.DEFAULT_BUFFER_SIZE)
    print("encoding      :", handle.encoding)
    print("errors mode   :", handle.errors)
    handle.read()
    print("newlines seen :", repr(handle.newlines))
    print("name attr     :", Path(handle.name).name)
    print("mode attr     :", handle.mode)
    print("capabilities  :", handle.readable(), handle.writable(), handle.seekable())
    handle.close()
# → text class    : TextIOWrapper
# → buffer class  : BufferedReader
# → raw class     : FileIO
# → default buffer: 8192
# → encoding      : utf-8
# → errors mode   : strict
# → newlines seen : '\n'
# → name attr     : demo.txt
# → mode attr     : r
# → capabilities  : True False True
```

`handle.buffer` က အလယ် လွှာ ကို ပြပြီး `handle.buffer.raw` က အောက်ဆုံး လွှာ ကို
ပြသည်။ `handle.newlines` သည် universal newline က မြင်ခဲ့သည့် လိုင်း အဆုံးသတ်
အမျိုးအစားကို ပြသည်။ ဖိုင် တစ်ခုတည်းတွင် `\n` နှင့် `\r\n` နှစ်မျိုးလုံး ပါလျှင်
ထို attribute သည် tuple ဖြစ်လာသည်။ `capabilities` သုံးခုက mode အလိုက်
ပြောင်းသည်။ `w` mode တွင် `readable()` သည် `False` ဖြစ်ပြီး ဖတ်ရန် ကြိုးစားလျှင်
`io.UnsupportedOperation` ဖြစ်သည်။

```text
+------------------------------+
|  code:  handle.read()        |
+--------------+---------------+
               |
+--------------v---------------+
| TextIOWrapper (str)          |
|  encoding=utf-8              |
+--------------+---------------+
               |
+--------------v---------------+
| BufferedReader (8192 bytes)  |
|  current chunk in memory     |
+--------------+---------------+
               |
+--------------v---------------+
| FileIO -> OS file descriptor |
|  byte offset                 |
+--------------+---------------+
               |
+--------------v---------------+
| disk: bytes                  |
+------------------------------+
```

**Figure 5 — `open()` က ဖန်တီးသည့် object သုံးလွှာ**

ပုံရှင်းလင်းချက်။ ဤ ပုံသည် အပေါ်မှ အောက်သို့ လွှာ သုံးခုကို ပြသည်။ အပေါ်ဆုံး
အကွက်သည် ကိုယ်ရေးသည့် code ဖြစ်ပြီး `handle.read()` ဟု ခေါ်သည့် အခါ ခေါ်ဆိုမှုသည်
အောက်သို့ ဆင်းသည်။ ဒုတိယ အကွက် `TextIOWrapper` က byte ကို `str` အဖြစ်
ပြောင်းသည့် တာဝန် ရှိသည်။ ထို အကွက်တွင် encoding နှင့် newline အခြေအနေ
သိမ်းထားသည်။ တတိယ အကွက် `BufferedReader` က byte အစု 8192 ခုကို memory ထဲ
ဆွဲယူထားသည်။ ထို အတွက် ဖိုင် ငယ်ကို ဖတ်သည့် အခါ OS ကို တစ်ကြိမ်သာ
ခေါ်ရသည်။ စတုတ္ထ အကွက် `FileIO` က OS ၏ file descriptor နှင့် byte offset ကို
ကိုင်ထားသည်။ အောက်ဆုံး အကွက်သည် disk ဖြစ်သည်။ ဤ လွှာ ခွဲထားမှုက
အပေါ်မှ ကြည့်လျှင် ဖိုင် တစ်ခုတည်း ဖြစ်သော်လည်း အတွင်းတွင် တာဝန် သုံးပိုင်း
ကွဲနေသည်ကို ပြသည်။

### 5.2 Buffer ၏ အကျိုးကို syscall အရေအတွက် ဖြင့် တိုင်းခြင်း

"Buffer က မြန်စေသည်" ဟု ဆိုရုံ ဖြင့် မလုံလောက်ပါ။ OS ကို ခေါ်သည့် အရေအတွက်
ကို ရေတွက်နိုင်သည်။ အောက်ပါ class သည် raw stream ကို ဖုံးပြီး `readinto`
ခေါ်သည့် အရေအတွက်ကို မှတ်သည်။

```python
import io

class CountingRaw(io.RawIOBase):
    def __init__(self, payload: bytes) -> None:
        self._stream = io.BytesIO(payload)
        self.reads = 0
        self.bytes_read = 0

    def readable(self) -> bool:
        return True

    def readinto(self, target) -> int:
        chunk = self._stream.read(len(target))
        self.reads += 1
        self.bytes_read += len(chunk)
        target[:len(chunk)] = chunk
        return len(chunk)

payload = b"x" * 20000
raw = CountingRaw(payload)
buffered = io.BufferedReader(raw)
for _ in range(100):
    buffered.read(1)
print("read(1) x100 calls   :", raw.reads)
print("bytes pulled from raw:", raw.bytes_read)

raw = CountingRaw(payload)
buffered = io.BufferedReader(raw, buffer_size=64)
for _ in range(100):
    buffered.read(1)
print("64-byte buffer calls :", raw.reads)
print("bytes pulled again   :", raw.bytes_read)
# → read(1) x100 calls   : 1
# → bytes pulled from raw: 8192
# → 64-byte buffer calls : 2
# → bytes pulled again   : 128
```

`read(1)` ကို 100 ကြိမ် ခေါ်သည့် အခါ raw layer ကို တစ်ကြိမ်သာ ခေါ်သည်။ Buffer က
8192 byte ကို တစ်ခါတည်း ဆွဲယူပြီး ကျန်သည့် 99 ကြိမ်ကို memory ထဲမှ ပေးသည်။
Buffer ကို 64 byte သို့ လျှော့သည့် အခါ raw layer ကို နှစ်ကြိမ် ခေါ်ရသည်။
ဤ ကိန်းဂဏန်း နှစ်ခုသည် deterministic ဖြစ်သည်။ ထို အတွက် ဤ စမ်းသပ်မှုကို
စက်တိုင်းတွင် တူညီသည့် ရလဒ် ဖြင့် ပြန်လုပ်နိုင်သည်။

### 5.3 Memory ကို `tracemalloc` ဖြင့် တိုင်းခြင်း

`readlines()` နှင့် iteration ၏ ကွာခြားချက်ကို ခန့်မှန်းခြင်း မဟုတ်ဘဲ တိုင်းနိုင်သည်။
`tracemalloc` သည် Python ၏ allocation ကို မှတ်ပြီး peak ကို ပြန်ပေးသည်။

```python
import tracemalloc
import tempfile
from pathlib import Path

with tempfile.TemporaryDirectory() as tmp:
    path = Path(tmp) / "big.log"
    with open(path, "w", encoding="utf-8") as handle:
        handle.writelines(f"line {n:05d} payload\n" for n in range(20000))
    print("file size        :", path.stat().st_size, "bytes")

    tracemalloc.start()
    with open(path, "r", encoding="utf-8") as handle:
        rows = handle.readlines()
    current, peak = tracemalloc.get_traced_memory()
    tracemalloc.stop()
    print("readlines peak   :", peak, "bytes |", len(rows), "lines")
    del rows

    tracemalloc.start()
    total = 0
    with open(path, "r", encoding="utf-8") as handle:
        for line in handle:
            total += 1
    current, peak = tracemalloc.get_traced_memory()
    tracemalloc.stop()
    print("iteration peak   :", peak, "bytes |", total, "lines")
# → file size        : 380000 bytes
# → readlines peak   : 1386877 bytes | 20000 lines
# → iteration peak   : 21825 bytes | 20000 lines
```

ဖိုင် သည် 380000 byte ဖြစ်သည်။ `readlines()` ၏ peak သည် 1386877 byte ဖြစ်သည်။
ဆိုလိုသည်မှာ ဖိုင် အရွယ်အစား၏ 3.6 ဆ ဖြစ်သည်။ အကြောင်းမှာ လိုင်း တစ်လိုင်းစီ
အတွက် `str` object တစ်ခု (header ပါ) နှင့် list ၏ pointer တစ်ခု လိုအပ်သည်။
Iteration ၏ peak သည် 21825 byte သာ ဖြစ်သည်။ ဆိုလိုသည်မှာ လိုင်း တစ်လိုင်း
သာ memory ထဲ ရှိသည်။ ဤ ကွာခြားချက်သည် ဖိုင် ကြီးလာသည်နှင့် အမျှ
ပိုကြီးလာသည်။

`timeit` ဖြင့် နည်းလမ်း သုံးမျိုးကို တိုင်းကြည့်လျှင် အမြန်ဆုံးနှင့်
အနှေးဆုံး၏ ကွာခြားချက်သည် 1.2 ဆ မှ 1.5 ဆ အတွင်း သာ ရှိသည်။ ထို အတွက်
ဆုံးဖြတ်ချက်ကို အမြန်နှုန်းဖြင့် မချသင့်ပါ။ Memory ဖြင့် ချသင့်သည်။
လိုင်း တစ်လိုင်း (စာလုံး 19 ခု) သည် `sys.getsizeof` အရ 60 byte ဖြစ်ပြီး
စာလုံး တစ်ခုလျှင် 41 byte ထပ်ပိုကုန်သည်။ `list` ထဲတွင် entry တစ်ခုစီအတွက်
8 byte (pointer) လိုသည်။ ထို အတွက် လိုင်း 20000 အတွက် 1.2 MB နှင့် 160 KB
ပေါင်းပြီး 1.36 MB ခန့် ရသည်။ ထို တွက်ချက်မှုသည် အထက်တွင် တိုင်းထားသည့် 1386877 byte နှင့်
ကိုက်ညီသည်။

### 5.4 ထုတ်လုပ်မှု ပုံစံ — atomic write

Config ဖိုင် သို့မဟုတ် state ဖိုင် ကို ရေးသည့် အခါ အလယ်တွင် program ပြတ်သွားလျှင်
ဖိုင် သည် တစ်ပိုင်းတစ်စ ဖြစ်နိုင်သည်။ ထို အခြေအနေတွင် ဖိုင် ကို ပြန်ဖတ်လျှင်
JSON parse error ဖြစ်ပြီး app မ စတင်နိုင်တော့ပါ။ ဖြေရှင်းချက်မှာ ဖိုင် အသစ်ကို
အမည် ပြောင်းပြီး ရေးပြီးမှ မူရင်း အမည်သို့ atomic rename လုပ်ခြင်း ဖြစ်သည်။

```python
import os
from pathlib import Path
import tempfile

def write_atomic(path: Path, text: str, *, crash: bool = False) -> None:
    temporary = path.with_name(path.name + ".tmp")
    with open(temporary, "w", encoding="utf-8") as handle:
        handle.write(text)
        handle.flush()
        os.fsync(handle.fileno())
    if crash:
        temporary.unlink()
        raise RuntimeError("simulated crash before os.replace")
    os.replace(temporary, path)

with tempfile.TemporaryDirectory() as tmp:
    path = Path(tmp) / "config.json"
    path.write_text('{"version": 1}\n', encoding="utf-8")
    try:
        write_atomic(path, '{"version": 2}\n', crash=True)
    except RuntimeError as error:
        print("crash        :", error)
    print("target intact:", path.read_text(encoding="utf-8").strip())
    print("dir contents :", sorted(p.name for p in Path(tmp).iterdir()))
    write_atomic(path, '{"version": 2}\n')
    print("after replace:", path.read_text(encoding="utf-8").strip())
# → crash        : simulated crash before os.replace
# → target intact: {"version": 1}
# → dir contents : ['config.json']
# → after replace: {"version": 2}
```

ဤ ပုံစံတွင် အဆင့် လေးဆင့် ရှိသည်။ ပထမ — ဖိုင် အသစ် ကို `.tmp` အမည်ဖြင့်
တူညီသည့် directory ထဲ ရေးသည်။ ထို directory ထဲ ရေးခြင်းက rename ကို
atomic ဖြစ်စေသည်။ ဒုတိယ — `flush()` ဖြင့် Python buffer ကို ရှင်းသည်။
တတိယ — `os.fsync()` ဖြင့် OS cache ကို disk ပေါ် ရေးရန် အတင်းခိုင်းသည်။
စတုတ္ထ — `os.replace()` ဖြင့် အမည် လဲသည်။ `os.replace()` သည် POSIX တွင်
atomic ဖြစ်သည့် အတွက် ဖတ်သည့် သူသည် ဖိုင် အဟောင်း သို့မဟုတ် ဖိုင် အသစ် ကို
သာ မြင်သည်။ တစ်ပိုင်းတစ်စ ဖိုင် ကို မ မြင်နိုင်ပါ။

`crash=True` ဖြင့် `os.replace()` မတိုင်မီ ပြတ်သွားသည့် အခြေအနေကို တုပထားသည်။
ထို အခါ မူရင်း ဖိုင် သည် `{"version": 1}` အတိုင်း ကျန်နေသည်။ `.tmp` ဖိုင် ကိုလည်း
ဖျက်ထားသည့် အတွက် အမှိုက် မ ကျန်ပါ။ ဤ အာမခံချက်သည် backup ဖိုင် သို့မဟုတ်
lock ဖိုင် မလိုဘဲ ရရှိသည်။

ထို ပုံစံတွင် သတိထားရန် အချက် တစ်ခု ရှိသည်။ `.tmp` ဖိုင် သည် မူရင်း ဖိုင် နှင့်
တူညီသည့် filesystem တွင် ရှိရမည်။ အခြား disk သို့ ရေးပြီး rename လုပ်လျှင်
`OSError: Invalid cross-device link` ဖြစ်ပြီး atomic အာမခံချက် ပျက်သည်။
ထို အတွက် `.tmp` ဖိုင် ကို မူရင်း ဖိုင် ၏ directory ထဲတွင် ဖန်တီးရသည်။

## 6. နှိုင်းယှဉ်ဇယား

### 6.1 CSV၊ JSON နှင့် ရိုးရိုး စာသား

| ချက် | CSV | JSON | ရိုးရိုး စာသား |
|---|---|---|---|
| ဖွဲ့စည်းမှု | ဇယား (row x column) | tree (dict/list) | လိုင်း အစဉ် |
| အမျိုးအစား တိကျမှု | မရှိ (အားလုံး string) | ရှိ (int/float/bool/null) | မရှိ |
| လူ ဖတ်ရန် | လွယ် | အလယ်အလတ် | အလွယ်ဆုံး |
| Nested data | မရ | ရ | မရ |
| Excel တွင် ဖွင့်နိုင်ခြင်း | ရ | မရ | ရ |
| သင့်လျော်သည့် အသုံးချမှု | ဇယား export/import | config၊ API payload | log၊ note၊ report |

### 6.2 `os.path` နှင့် `pathlib`

| ချက် | `os.path` (string) | `pathlib.Path` |
|---|---|---|
| လမ်းကြောင်း ပေါင်းခြင်း | `os.path.join(a, b)` | `a / b` |
| OS ကွာခြားချက် | ကိုယ်တိုင် သတိထားရ | အလိုအလျောက် |
| ဖတ်/ရေး | `open()` သီးခြား | `read_text()`၊ `write_text()` |
| ရှာဖွေခြင်း | `glob.glob()` | `glob()`၊ `rglob()` |
| အမှား ဖြစ်နိုင်သည့် နေရာ | string နှင့် ရောနိုင်သည် | object အမျိုးအစား ကွဲသည် |
| သင့်လျော်သည့် အခြေအနေ | ရှိပြီးသား code နှင့် တွဲရန် | code အသစ် တိုင်း |

### 6.3 Buffering အမျိုးအစား သုံးမျိုး

| အမျိုးအစား | ဒေတာ ဘယ်အခါ ထွက်သနည်း | ဘယ်မှာ တွေ့ရသနည်း |
|---|---|---|
| Unbuffered | `write()` တိုင်း | `buffering=0` (binary mode သာ) |
| Line buffered | `\n` တိုင်း | terminal (`isatty()`)၊ `buffering=1` |
| Block buffered | buffer ပြည့်သည့် အခါ | ဖိုင် (default 8192 byte) |

## 7. မည်သည့် အဆင့်ကို ဘယ်အချိန် သုံးရမည်

- **ဖိုင် တစ်ခုကို တစ်ခါ ဖတ်/ရေး ရုံ** — Beginner ပုံစံ။ `Path.read_text()` သို့မဟုတ်
  `with open(...)` ဖြင့် လုံလောက်သည်။
- **ဖိုင် တစ်ခုကို အကြိမ်ကြိမ် ကိုင်တွယ်သည့် tool** — Core ပုံစံ။ Mode ကို
  ဇယား ဖြင့် ရွေးပြီး `with` ကို မဖြစ်မနေ သုံးသည်။
- **ဒေတာ ပျက်စီးမှု ခံနိုင်ရည် လိုအပ်သည့် နေရာ** (config၊ state၊ import/export) —
  Advanced ပုံစံ။ Encoding၊ newline၊ suffix နှင့် လမ်းကြောင်း ကို တိတိကျကျ
  သတ်မှတ်သည်။
- **ဖိုင် အရွယ်အစား သိတိုင်း မသိနိုင်သည့် နေရာ** သို့မဟုတ် **ဖိုင် ကို အခြား
  process က ဖတ်သည့် နေရာ** — Expert ပုံစံ။ Iteration၊ `flush()`၊ atomic write
  နှင့် တိုင်းတာမှု ကို သုံးသည်။

## 8. အမှားများ နှင့် သတိပြုရန်

- **`FileNotFoundError`** — `r` mode ဖြင့် မရှိသည့် ဖိုင် ဖွင့်သည့် အခါ ဖြစ်သည်။
  `Path.exists()` ဖြင့် ကြိုတင် စစ်ဆေးနိုင်သော်လည်း `try/except` က ပိုလုံခြုံသည်။
- **`UnicodeDecodeError`** — ဖိုင် ၏ encoding နှင့် ဖတ်သည့် encoding မတူသည့်
  အခါ ဖြစ်သည်။ ရေးသည့် အခါနှင့် ဖတ်သည့် အခါ နှစ်ခုလုံးတွင် `encoding="utf-8"`
  ကို တိတိကျကျ သတ်မှတ်ရသည်။
- **`w` mode ဖြင့် ဒေတာ ပျက်စီးခြင်း** — ဖိုင် ရှိပြီးသား ဖြစ်လျှင် အားလုံး
  ဖြတ်တောက်သည်။ ထပ်ထည့်လိုလျှင် `a` ကို သုံးရသည်။
- **`seek(0)` မခေါ်ခြင်း** — `w+` သို့မဟုတ် `r+` တွင် ရေးပြီးနောက် ဖတ်လျှင်
  pointer သည် အဆုံးတွင် ရှိနေသည့် အတွက် string အလွတ် ရသည်။
- **ဖိုင် မပိတ်ခြင်း** — `with` ကို မသုံးလျှင် buffer မရောက်သေးခြင်းနှင့် ဖိုင်
  lock ကျန်ခြင်း ဖြစ်နိုင်သည်။ `handle.closed` ဖြင့် စစ်နိုင်သည်။
- **CSV တွင် `newline=""` မထည့်ခြင်း** — Windows တွင် လိုင်းအလွတ်များ ပိုလာနိုင်သည်။
- **Text mode တွင် မတရား `seek()` ခေါ်ခြင်း** — cookie မဟုတ်သည့် ကိန်းဖြင့်
  ရွှေ့လျှင် စာလုံး အလယ်သို့ ရောက်ပြီး ဒေတာ ပျက်နိုင်သည်။
- **အသုံးပြုသူ အမည်ကို တိုက်ရိုက် သုံးခြင်း** — `../` ပါလျှင် ခွင့်ပြုထားသည့်
  directory အပြင်သို့ ရောက်နိုင်သည်။

## 9. ကိုယ်တိုင် စစ်ဆေးရန် မေးခွန်း

1. (Beginner) `write()` နှင့် `print(..., file=handle)` ၏ ကွာခြားချက်ကား အဘယ်နည်း။
   *အဖြေ — `write()` သည် လိုင်းအသစ် မထည့်ပါ။ `print()` က ထည့်ပေးသည်။*
2. (Beginner) `handle.read()` ကို နှစ်ခါ ခေါ်လျှင် ဒုတိယ အကြိမ် ဘာကြောင့် အလွတ်
   ရသနည်း။ *အဖြေ — pointer သည် ဖိုင် အဆုံးတွင် ရှိနေသည့် အတွက် ဖြစ်သည်။
   `seek(0)` ဖြင့် ပြန်ရွှေ့ရသည်။*
3. (Core) `w` နှင့် `a` mode ၏ အဓိက ကွာခြားချက်ကား အဘယ်နည်း။
   *အဖြေ — `w` သည် ဖိုင် ရှိပြီးသား ဖြစ်လျှင် အဟောင်း အားလုံးကို ဖြတ်တောက်သည်။
   `a` သည် အဆုံးတွင် ထပ်ထည့်ပြီး အဟောင်းကို ထိန်းထားသည်။*
4. (Core) `with open(...) as f:` ကို ဘာကြောင့် သုံးသနည်း။
   *အဖြေ — block ပြီးဆုံးသည့် အခါ ဖိုင် ကို အလိုအလျောက် ပိတ်ပေးသည့် အတွက်
   buffer ရောက်မှုနှင့် ဖိုင် lock ပြဿနာကို ရှောင်နိုင်သည်။ Exception ဖြစ်လျှင်လည်း
   ပိတ်သည်။*
5. (Core) `readlines()` ထက် iteration က ဘာကြောင့် ပိုသင့်လျော်သနည်း။
   *အဖြေ — `readlines()` သည် ဖိုင် တစ်ခုလုံးကို memory ထဲ ထည့်သည်။ Iteration က
   လိုင်း တစ်လိုင်းချင်း ဖတ်သည့် အတွက် ဖိုင် ကြီးများအတွက် memory သက်သာသည်။*
6. (Core) CSV မှ ဖတ်သည့် ဂဏန်းများကို ဘာကြောင့် ပြောင်းရသနည်း။
   *အဖြေ — CSV တွင် ဒေတာအားလုံးသည် စာသား ဖြစ်သည်။ ဂဏန်း တွက်ချက်ရန်
   `int()` သို့မဟုတ် `float()` ဖြင့် ပြောင်းရသည်။*
7. (Advanced) `newline=""` ကို CSV တွင် ဘာကြောင့် မဖြစ်မနေ ပေးရသနည်း။
   *အဖြေ — `csv` module က လိုင်း အဆုံးသတ်ကို ကိုယ်တိုင် ရေးသည်။ `open()` က
   ထပ်ပြောင်းလျှင် `\r\r\n` ဖြစ်ပြီး လိုင်းအလွတ် ပေါ်လာနိုင်သည်။*
8. (Advanced) `Path.mkdir(parents=True, exist_ok=True)` ၏ အကျိုးကား အဘယ်နည်း။
   *အဖြေ — အလယ်အလတ် directory များကို ပါ ဖန်တီးပေးပြီး directory ရှိပြီးသား
   ဖြစ်လျှင် error မ ထုတ်ပါ။*
9. (Advanced) ဖိုင် တစ်ခု ရေးပြီးသည့် နောက် အခြား process က ဘာကြောင့် မ မြင်သနည်း။
   *အဖြေ — ဒေတာသည် Python ၏ buffer ထဲတွင် ရှိနေဆဲ ဖြစ်သည်။ `flush()` ကို
   ခေါ်မှ OS ထံ ရောက်သည်။*
10. (Expert) Atomic write တွင် `os.replace()` ကို ဘာကြောင့် သုံးသနည်း။
    *အဖြေ — POSIX တွင် rename သည် atomic ဖြစ်သည့် အတွက် ဖတ်သည့် သူသည် ဖိုင်
    အဟောင်း သို့မဟုတ် ဖိုင် အသစ် ကိုသာ မြင်သည်။ တစ်ပိုင်းတစ်စ ဖိုင် မ မြင်နိုင်ပါ။*

## 10. အနှစ်ချုပ်

ဖိုင် လုပ်ငန်း တိုင်းတွင် မေးခွန်း လေးခု ရှိသည်။ မည်သည့် ဖိုင်၊ မည်သည့် mode၊
မည်သည့် encoding၊ မည်သူ ပိတ်မည်။ ဤ လေးခုကို ဖြေထားလျှင် ဒေတာ ပျက်စီးမှု
အများစု မဖြစ်တော့ပါ။ `with` က ပိတ်မှုကို အာမခံသည်။ `encoding="utf-8"` က
စာလုံး ပျက်မှုကို ကာကွယ်သည်။ `Path` က လမ်းကြောင်း ကို OS အလိုက် မှန်ကန်စွာ
ကိုင်တွယ်သည်။

ဖတ်ခြင်း နှင့် ရေးခြင်း ၏ အဆင့် နှစ်ဆင့် ကို ခွဲထားရသည်။ ဖတ်သည့် အဆင့်တွင်
ဖိုင် အရွယ်အစား က နည်းလမ်းကို ဆုံးဖြတ်သည်။ ရေးသည့် အဆင့်တွင် ဖိုင် အဟောင်း ကို
ထိန်းမည်/ဖြတ်မည် ဆိုသည့် ဆုံးဖြတ်ချက် က အရေးကြီးသည်။ ဒေတာ အရေးကြီးလျှင်
`.tmp` ဖိုင် နှင့် `os.replace()` ဖြင့် atomic write ကို သုံးသည်။

နောက် module တွင် ဤ ဖိုင် လုပ်ငန်း များ မှ ဖြစ်ပေါ်သည့် အမှား (`FileNotFoundError`၊
`UnicodeDecodeError`၊ `PermissionError`) များကို မည်သို့ ဖမ်းဆီး ကိုင်တွယ်မည်
ဆိုသည်ကို လေ့လာမည်။

