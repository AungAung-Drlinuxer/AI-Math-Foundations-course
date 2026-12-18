# Module 11 — Databases နှင့် SQLite

## ၀။ ဤ module ကို မည်သို့ ဖတ်ရမည်

ဤ module သည် data ကို program ၏ memory ထဲမှ disk ပေါ်သို့ ရွှေ့ပြီး၊ ထို data ကို
မေးခွန်းမေးနိုင်သည့် ပုံစံဖြင့် သိမ်းဆည်းခြင်းကို ရှင်းပြသည်။ အဆင့် လေးဆင့်
ခွဲထားသည်။ အဆင့်တစ်ခုစီသည် ယခင်အဆင့်၏ ဗဟုသုတကို အသုံးပြုပြီး အသစ်သော
အလွှာတစ်ခုကို ထပ်တိုးသည်။ ပထမဆုံး ဖတ်ရှုသူသည် အဆင့် ၁ နှင့် အဆင့် ၂ ကို
အစဉ်လိုက် ဖတ်ပြီး code ကို ကိုယ်တိုင် ရိုက်ထည့် run ကြည့်ရမည်။ အဆင့် ၃ နှင့်
အဆင့် ၄ သည် ဤ module ကို ပြီးဆုံးပြီးနောက် application တစ်ခု ရေးသည့်အခါ
ပြန်လည် ဖတ်ရန် ဖြစ်သည်။

| အဆင့် | အာရုံစိုက်သည့် အကြောင်းအရာ | ဖတ်ရန် အချိန် | လိုအပ်သည့် နောက်ခံ |
|---|---|---|---|
| ၁ — Beginner | table ၏ ပုံသဏ္ဌာန်၊ row တစ်ခု ဘယ်လို ဖြစ်ပေါ်သည် | မိနစ် ၂၀ | variable၊ list၊ function ခေါ်ခြင်း |
| ၂ — Core | CRUD၊ parameter၊ transaction၊ aggregate | နာရီ ၂ | အဆင့် ၁ |
| ၃ — Advanced | NULL၊ အမျိုးအစား၊ index၊ lock၊ constraint | နာရီ ၃ | အဆင့် ၂ |
| ၄ — Expert | ဖိုင်၏ byte အဆင့်၊ module အတွင်းပိုင်း၊ တိုင်းတာမှု | နာရီ ၄ | အဆင့် ၃ |

ဤစာတမ်းတွင် code block တစ်ခုစီ၏ အောက်တွင် `# →` ဖြင့် စတင်သည့် comment များ
ပါသည်။ ထို comment များသည် စာရေးသူ ခန့်မှန်းထားသည့် ရလဒ် မဟုတ်ပါ။ Python
3.12 ဖြင့် ကိုယ်တိုင် run ပြီး ရရှိသည့် output အတိအကျ ဖြစ်သည်။ ထို output နှင့်
ကိုယ့် machine ၏ output မတူလျှင် ပထမဆုံး စစ်ရမည့် အရာမှာ Python ဗားရှင်း
ဖြစ်သည်။ `sqlite3` module သည် Python နှင့် အတူ ပါလာသည့် SQLite library ကို
သုံးသောကြောင့် SQLite ဗားရှင်း ကွာခြားလျှင် အချို့ error စာသား ကွာနိုင်သည်။

## ၁။ ပြဿနာ — memory ထဲမှာ သိမ်းထားသည့် data ပျောက်ခြင်း

Python program တစ်ခု run ပြီးလျှင် variable များ အားလုံး ပျောက်ကွယ်သွားသည်။
`list` သို့မဟုတ် `dict` ထဲတွင် သိမ်းထားသည့် data သည် process ပိတ်သည်နှင့်
တစ်ခါတည်း ကုန်ဆုံးသည်။ ထို့ကြောင့် နောက်တစ်ကြိမ် run သည့်အခါ data ကို
ပြန်လည် တည်ဆောက်ရသည်။ လူ ၁၀၀၀၀၀ ခန့်၏ အချက်အလက်ကို JSON ဖိုင် တစ်ခုတည်းတွင်
သိမ်းထားလျှင် တစ်ခုတည်းသော record ကို ရှာရန်ပင် ဖိုင်တစ်ခုလုံးကို
ဖတ်ရသည်။ တစ်ချိန်တည်းတွင် process နှစ်ခုက ဖိုင်တစ်ခုတည်းကို ရေးလျှင်
data ပျက်စီးနိုင်သည်။

ပြဿနာကို သုံးပိုင်း ခွဲကြည့်နိုင်သည်။

1. **တည်မြဲမှု (persistence)** — process ပိတ်ပြီးနောက်လည်း data ကျန်ရှိရမည်။
2. **ရှာဖွေမှု (lookup)** — record တစ်ခုကို ဖိုင်တစ်ခုလုံး ဖတ်စရာ မလိုဘဲ
   ရှာနိုင်ရမည်။
3. **တစ်ပြိုင်နက် ရေးမှု (concurrency)** — process နှစ်ခု တစ်ချိန်တည်း
   ရေးလျှင်လည်း data မပျက်ရ၊ ရေးမှု တစ်ခုလုံး အောင်မြင်သည် သို့မဟုတ်
   လုံးဝ မဖြစ်မြောက်သည် ဆိုသည့် အာမခံချက် ရှိရမည်။

JSON ဖိုင်တစ်ခုဖြင့် ပထမ နှစ်ပိုင်းကို ဖြေရှင်းနိုင်သော်လည်း တတိယ ပိုင်းတွင်
အားနည်းသည်။ ထို အားနည်းချက်ကို အောက်ပါ ဇယားတွင် `list[dict]` နှင့်
နှိုင်းယှဉ်ပြထားသည်။

Relational database သည် ဤပြဿနာကို အောက်ပါ နည်းလမ်းများဖြင့် ဖြေရှင်းသည်။

- data ကို disk ပေါ်တွင် စနစ်တကျ သိမ်းဆည်းသည်။
- `SELECT ... WHERE` ဖြင့် record တစ်ခုကို လျင်မြန်စွာ ရှာနိုင်သည်။
- index ဖြင့် ရှာဖွေမှုကို ပိုမို မြန်ဆန်စေနိုင်သည်။
- transaction ဖြင့် ရေးမှု တစ်စုကို အောင်မြင်သည် သို့မဟုတ် လုံးဝ ပျက်ပြယ်သည်
  ဆိုသည့် အာမခံချက် ရရှိသည်။

ဤ module တွင် database server တစ်ခု တပ်ဆင်ရန် မလိုအပ်ပါ။ SQLite သည် library
တစ်ခုအဖြစ် သင့် program ထဲတွင် ပါလာပြီး data ကို ဖိုင် တစ်ခုတည်းတွင်
သိမ်းသည်။ PostgreSQL သို့မဟုတ် MySQL ကဲ့သို့ server မလိုအပ်သောကြောင့်
သင်ခန်းစာ တစ်လျှောက်လုံးတွင် `:memory:` database ဖြင့် စမ်းသပ်နိုင်သည်။
နောက်ပိုင်း server database သို့ ပြောင်းသည့်အခါ SQL စာသား အားလုံးနီးပါး
အတူတူပင် ဖြစ်သည်။ ကွာခြားသည့် အပိုင်းမှာ connection ဖွင့်ခြင်း နှင့်
အချို့ အမျိုးအစားများ ဖြစ်သည်။

## ၂။ အဆင့် ၁ — Beginner: table ဆိုသည်မှာ ဘာလဲ

### ၂.၁ စိတ်ထဲ ဆွဲထားရမည့် ပုံ

Relational database တွင် data ကို table များအဖြစ် ခွဲထားသည်။ Table တစ်ခုတွင်
row (record) နှင့် column (field) ရှိသည်။ Spreadsheet တစ်ခုနှင့် ပုံသဏ္ဌာန်
တူသော်လည်း အဓိက ကွာခြားချက် နှစ်ခု ရှိသည်။

1. Column တစ်ခုစီတွင် data အမျိုးအစား (`INTEGER`, `TEXT`, `REAL`) ကို
   ကြိုတင် သတ်မှတ်ထားသည်။ ထို့ကြောင့် မှားယွင်းသည့် အမျိုးအစား ထည့်လျှင်
   database က ငြင်းပယ်သည်။
2. `PRIMARY KEY` ဟုခေါ်သည့် column တစ်ခုသည် row တစ်ခုစီကို ထူးခြားစွာ
   ခွဲခြားပေးသည်။ `INTEGER PRIMARY KEY` ကို ထည့်သွင်းသည့်အခါ အလွတ်ထားလျှင်
   SQLite က ၁, ၂, ၃ ... စသည်ဖြင့် အလိုအလျောက် တိုးပေးသည်။

အောက်ပါ ဇယားသည် list of dict နှင့် table ၏ ကွာခြားချက်ကို နှိုင်းယှဉ်ပြသည်။

| လိုအပ်ချက် | `list[dict]` | relational table |
|---|---|---|
| Program ပိတ်ပြီးနောက် ကျန်ရှိမှု | မကျန်ရှိ | disk ပေါ်တွင် ကျန်ရှိ |
| Record တစ်ခု ရှာရန် | loop ဖြင့် အစဉ် စစ်ရသည် | `WHERE` ဖြင့် တိုက်ရိုက် ရှာသည် |
| data အမျိုးအစား စစ်ဆေးမှု | မရှိ | column အမျိုးအစားဖြင့် စစ်သည် |
| တစ်ပြိုင်နက် ရေးမှု | ထိန်းချုပ်ရန် ခက်သည် | transaction ဖြင့် ထိန်းသည် |
| အနှစ်ချုပ် တွက်ချက်မှု | ကိုယ်တိုင် ရေးရသည် | `GROUP BY`, `SUM` ဖြင့် တွက်သည် |
| ဒေတာ ပမာဏ ကြီးလာလျှင် | memory ပြည့်နိုင် | disk ပေါ်တွင် တိုးချဲ့နိုင် |
| တစ်ခုတည်းသော row ပြင်ဆင်မှု | dict တစ်ခုလုံး ပြန်ရေးရသည် | `UPDATE ... WHERE id = ?` |
| မှားယွင်းသည့် ရေးမှု ပြန်ဖျက်မှု | ကိုယ်တိုင် ကူးထားရသည် | `rollback()` |

Table တစ်ခုတွင် row တစ်ခုသည် "အရာဝတ္ထု တစ်ခု" ဖြစ်သည်။ Column တစ်ခုသည်
ထို အရာဝတ္ထု၏ "ဂုဏ်သတ္တိ တစ်ခု" ဖြစ်သည်။ `employees` table တွင် row တစ်ခုသည်
ဝန်ထမ်း တစ်ဦး ဖြစ်ပြီး column များသည် အမည်၊ အသက်၊ ဌာန ဖြစ်သည်။ ဤ
စိတ်ပုံကို မှန်ကန်စွာ ကိုင်ထားလျှင် နောက်ပိုင်း `JOIN` နှင့် normalization ကို
ဖတ်ရှုရာတွင် မရှုပ်ထွေးပါ။

```mermaid
erDiagram
    EMPLOYEES {
        INTEGER id PK
        TEXT name
        INTEGER age
        TEXT department
    }
    SALES {
        INTEGER id PK
        TEXT date
        TEXT product
        INTEGER sales
        TEXT region
    }
    EMPLOYEES ||--o{ SALES : "handles"
```

**Figure 1 — table နှစ်ခု၏ column များ၊ primary key နှင့် ဆက်စပ်မှု**

ပုံရှင်းလင်းချက်။ ပုံတွင် table နှစ်ခု ပြထားသည်။ `EMPLOYEES` table တွင် column
လေးခု ရှိပြီး `id` သည် `PK` (primary key) အဖြစ် သတ်မှတ်ထားသည်။ `SALES` table
တွင်လည်း `id` ကို primary key အဖြစ် သတ်မှတ်ထားသည်။ မျဉ်းတစ်ကြောင်းသည်
table နှစ်ခု၏ ဆက်စပ်မှုကို ပြသည် — အလုပ်သမား တစ်ဦးသည် sales record
များစွာ ကို ကိုင်တွယ်နိုင်သည်။ Column အမည်များဘေးတွင် ပြထားသည့်
`INTEGER` နှင့် `TEXT` သည် ထို column တွင် သိမ်းနိုင်သည့် data အမျိုးအစားကို
ပြသည်။ ဤ module ၏ lab တွင် table တစ်ခုတည်းသာ အသုံးပြုသော်လည်း table
နှစ်ခု ဆက်စပ်သည့် ပုံစံကို နားလည်ထားလျှင် နောက်ပိုင်း `JOIN` ကို
ဖတ်ရှုနိုင်မည်။

### ၂.၂ ပထမဆုံး program — အဆင့်ဆင့် ခြေရာခံခြင်း

အောက်ပါ program သည် အသေးငယ်ဆုံး database တစ်ခုကို ဖန်တီးပြီး row နှစ်ခု
ထည့်သည်။ ထို့နောက် row အားလုံးကို ပြန်ဖတ်သည်။

```python
import sqlite3

conn = sqlite3.connect(":memory:")      # (1) database ဖွင့်သည်
cur = conn.cursor()                     # (2) SQL ပို့သည့် object ယူသည်

cur.execute("""
CREATE TABLE books (
    id    INTEGER PRIMARY KEY,
    title TEXT,
    year  INTEGER
)
""")                                    # (3) table ဖန်တီးသည်

cur.execute("INSERT INTO books (title, year) VALUES (?, ?)", ("Dune", 1965))
print(cur.lastrowid)                    # → 1

cur.execute("INSERT INTO books (title, year) VALUES (?, ?)", ("Foundation", 1951))
print(cur.lastrowid)                    # → 2

cur.execute("SELECT id, title, year FROM books ORDER BY id")
print(cur.fetchall())                   # → [(1, 'Dune', 1965), (2, 'Foundation', 1951)]

cur.execute("SELECT * FROM books WHERE year > ?", (1960,))
print(cur.fetchone())                   # → (1, 'Dune', 1965)
```

Program ကို လိုင်းအလိုက် ရပ်ပြီး state ကို ကြည့်လျှင် အောက်ပါအတိုင်း
ပြောင်းလဲသည်။

| အဆင့် | လုပ်ဆောင်ချက် | Table ၏ အခြေအနေ | ရလဒ် |
|---|---|---|---|
| (1) | `connect(":memory:")` | database မရှိသေး | connection object |
| (2) | `cursor()` | မပြောင်း | cursor object |
| (3) | `CREATE TABLE` | column ၃ ခု၊ row ၀ ခု | `cur.rowcount` သည် -1 |
| (4) | `INSERT` Dune | row ၁ ခု | `lastrowid` = 1 |
| (5) | `INSERT` Foundation | row ၂ ခု | `lastrowid` = 2 |
| (6) | `SELECT ... ORDER BY id` | မပြောင်း | row ၂ ခု |
| (7) | `SELECT ... WHERE year > ?` | မပြောင်း | row ၁ ခု |

အဆင့် (3) တွင် `rowcount` သည် -1 ဖြစ်သည်ကို တွေ့ရမည်။ `CREATE`, `SELECT`
ကဲ့သို့ row မပြောင်းသည့် statement အတွက် SQLite က အရေအတွက် မပေးပါ။
အဆင့် (4) တွင် `id` ကို ကိုယ်တိုင် မထည့်ခဲ့သော်လည်း 1 ဖြစ်လာသည်။
`INTEGER PRIMARY KEY` column ကို SQLite က rowid နှင့် ချိတ်ထားသောကြောင့်
အလွတ်ထားလျှင် အလိုအလျောက် တန်ဖိုး ပေးသည်။ ဤအချက်ကို အဆင့် ၃ တွင်
အသေးစိတ် ပြန်ဖွင့်မည်။

အဆင့် (6) တွင် `ORDER BY id` ပါသည်။ `ORDER BY` မပါလျှင် row အစီအစဉ်ကို
SQLite က အာမမခံပါ။ ယခု စမ်းသပ်မှုတွင် 1, 2 ဟု ထွက်သည်မှာ ဖြစ်နိုင်သည်။
သို့သော် ထို အစီအစဉ်ကို မမှီခိုရ။

ပုံဆွဲကြည့်လျှင် row တစ်ခု ဖြစ်ပေါ်လာသည့် လမ်းကြောင်းသည် အောက်ပါအတိုင်း
ဖြစ်သည်။

```text
+----------------------------+
| Python: ("Dune", 1965)     |
+----------------------------+
              |
              | execute(sql, params)
              v
+----------------------------+
| record: header + varint    |
| lengths + text payload     |
+----------------------------+
              |
              v
+----------------------------+
| page 4096 bytes, slot 1    |
+----------------------------+
```

**Figure 2 — Python tuple တစ်ခုမှ SQLite page ပေါ်ရှိ record တစ်ခုသို့**

ပုံရှင်းလင်းချက်။ ထိပ်ဆုံး အကွက်တွင် Python ကိုင်ထားသည့် tuple ကို ပြသည်။
`("Dune", 1965)` သည် memory ထဲတွင် ရှိပြီး `id` မပါပါ။ ဒုတိယ အကွက်သို့
သွားသည့် မြှားတွင် `execute(sql, params)` ဟု ရေးထားသည်။ ထို အဆင့်တွင်
`sqlite3` module က SQL စာသားနှင့် parameter ကို ခွဲထားပြီး SQLite engine
သို့ ပို့သည်။ တတိယ အကွက်တွင် tuple သည် row တစ်ခု၏ record body ဖြစ်လာသည်။
Column တစ်ခုစီ၏ တန်ဖိုးကို အရှည် သိရန် varint ခေါင်းစီးဖြင့် ရှေ့တွင်
ရေးထားသည်။ စတုတ္ထ အကွက်တွင် ထို row သည် ဖိုင်၏ page တစ်ခုပေါ်ရှိ slot
တစ်ခုတွင် နေရာယူသည်။ ဤ လမ်းကြောင်းကို နားလည်ထားလျှင် "data က
ဘယ်အချိန် disk ပေါ် ရောက်သနည်း" ဆိုသည့် မေးခွန်းကို နောက်ပိုင်း
တွင် ဖြေနိုင်မည်။ အဖြေမှာ `execute()` အချိန်တွင် မဟုတ်ဘဲ `commit()`
အချိန်တွင် ဖြစ်သည်။

### ၂.၃ ပထမအပတ် လေ့လာသူ တွေ့တတ်သည့် အမှား သုံးခု

**အမှား ၁ — `commit()` မေ့ခြင်း။** `:memory:` database တွင် connection ပိတ်သည်နှင့်
database တစ်ခုလုံး ပျောက်သည်။ ထို့ကြောင့် `:memory:` တွင် ဤအမှားကို
မမြင်ရပါ။ ဖိုင် database တွင် မြင်ရသည်။ အောက်ပါ စမ်းသပ်မှုသည် ဖိုင်
တစ်ခုကို အသုံးပြုပြီး ထို အခြေအနေကို ပြသည်။

```python
import sqlite3, os

path = "demo.db"
if os.path.exists(path):
    os.remove(path)

first = sqlite3.connect(path)
first.execute("CREATE TABLE t (id INTEGER PRIMARY KEY, v TEXT)")
first.commit()
first.execute("INSERT INTO t (v) VALUES (?)", ("lost",))

second = sqlite3.connect(path)
print(second.execute("SELECT COUNT(*) FROM t").fetchone()[0])   # → 0
first.close()

third = sqlite3.connect(path)
print(third.execute("SELECT COUNT(*) FROM t").fetchone()[0])    # → 0
first.close(); second.close(); third.close()
os.remove(path)
```

`commit()` မခေါ်သေးသောကြောင့် ဒုတိယ connection က row ကို မမြင်ပါ။
ပထမ connection ကို ပိတ်လိုက်သည့်အခါ ထို row သည် လုံးဝ ပျောက်သွားသည်။
အဆင့် ၂ တွင် ဤအကြောင်းကို transaction အပိုင်းတွင် ပြန်ရှင်းမည်။

**အမှား ၂ — `fetchall()` ကို နှစ်ကြိမ် ခေါ်ခြင်း။** `fetchall()` သည် cursor ရှိ
ရလဒ် အားလုံးကို ယူသွားသည်။ ဒုတိယ အကြိမ် ခေါ်လျှင် list အလွတ်
ရရှိသည်။

```python
import sqlite3

conn = sqlite3.connect(":memory:")
cur = conn.cursor()
cur.execute("CREATE TABLE books (id INTEGER PRIMARY KEY, title TEXT, year INTEGER)")
cur.executemany("INSERT INTO books (title, year) VALUES (?, ?)",
                [("Dune", 1965), ("Foundation", 1951)])
conn.commit()

cur.execute("SELECT title FROM books ORDER BY id")
print(cur.fetchone())    # → ('Dune',)
print(cur.fetchmany(1))  # → [('Foundation',)]
print(cur.fetchall())    # → []
```

Cursor သည် ရလဒ် စာရင်း၏ လက်ရှိ နေရာကို မှတ်ထားသည်။ fetch တစ်ကြိမ်
ခေါ်တိုင်း ထို နေရာ ရှေ့သို့ ရွေ့သည်။ ရလဒ်ကို နှစ်ကြိမ် သုံးလိုလျှင်
`rows = cur.fetchall()` ဟု variable တစ်ခုထဲ သိမ်းထားရသည်။

**အမှား ၃ — column အမည် မတူဘဲ တန်ဖိုးကို ခန့်မှန်းခြင်း။** `SELECT *` သည်
column များကို schema ထဲတွင် ရှိသည့် အစီအစဉ်အတိုင်း ပြန်ပေးသည်။
`SELECT *` ကို သုံးပြီး `row[2]` ဟု ခန့်မှန်းရေးလျှင် နောက်ပိုင်း column
တစ်ခု ထပ်ထည့်သည့်အခါ code ပျက်သည်။ ထို့ကြောင့် column အမည်ကို
အတိအကျ ရေးသင့်သည်။ လိုအပ်သည့် column နှစ်ခုကိုသာ ယူလျှင် database မှ
ပို့သည့် data နည်းလာပြီး code ဖတ်ရလည်း ရှင်းသည်။

## ၃။ အဆင့် ၂ — Core: နေ့စဉ် အသုံးပြုသည့် CRUD နှင့် transaction

### ၃.၁ connection နှင့် cursor

`sqlite3` တွင် အရေးကြီးသည့် object နှစ်ခု ရှိသည်။

- **connection** — database ဖိုင် (သို့မဟုတ် `:memory:` database) နှင့်
  ချိတ်ဆက်မှုကို ကိုယ်စားပြုသည်။ `commit()` နှင့် `rollback()` သည်
  connection ၏ method ဖြစ်သည်။
- **cursor** — SQL statement ကို ပို့ပြီး ရလဒ်ကို ပြန်ယူသည့် object ဖြစ်သည်။
  `execute()`, `executemany()`, `fetchone()`, `fetchall()` သည် cursor ၏
  method ဖြစ်သည်။

ဤ ခွဲခြားမှုသည် အစပိုင်းတွင် ပိုလွန်းသည်ဟု ထင်နိုင်သည်။ သို့သော်
transaction ကို connection အဆင့်တွင် ထိန်းချုပ်သဖြင့် statement များစွာ
ပို့သည့်တိုင် ထို statement အားလုံးသည် connection တစ်ခုတည်း၏
transaction ထဲတွင် ပါဝင်သည်။ `commit()` ကို cursor မှ မ ခေါ်နိုင်ပါ။

```python
import sqlite3

conn = sqlite3.connect(":memory:")
cur = conn.cursor()

cur.execute("""
CREATE TABLE employees (
    id         INTEGER PRIMARY KEY,
    name       TEXT NOT NULL,
    age        INTEGER,
    department TEXT
)
""")
conn.commit()

cur.execute("SELECT name FROM sqlite_master WHERE type = 'table'")
print(cur.fetchall())
# → [('employees',)]
```

ဤ code သည် memory ထဲတွင်သာ တည်ရှိသည့် database တစ်ခု ဖန်တီးသည်။
`sqlite_master` သည် schema ကို သိမ်းထားသည့် အထူး table ဖြစ်ပြီး
ဖန်တီးထားသည့် table များကို စစ်ဆေးရန် အသုံးပြုနိုင်သည်။ `:memory:` သည်
စမ်းသပ်မှု တစ်ခုစီတွင် database အသစ် ရရှိစေပြီး ဖိုင် အဟောင်း၏
ကျန်ရှိမှုကို မမှီခိုစေရ။ `:memory:` database သည် connection တစ်ခုနှင့်
တစ်ခု သီးခြား ဖြစ်သည်။

မျှဝေလိုလျှင် URI ဖြင့် `file:name?mode=memory&cache=shared` ကို
ရေးရသည်။ သာမန် application တွင် ဖိုင် တစ်ခုတည်းကို connection များစွာဖြင့်
ဖွင့်သည့် ပုံစံက ပိုမို ရှင်းလင်းသည်။

```mermaid
flowchart LR
    A["connect()"] --> B["connection"]
    B --> C["cursor()"]
    C --> D["execute(sql, params)"]
    D --> E{"အောင်မြင်ပြီးလား"}
    E -->|အောင်မြင်| F["commit()"]
    E -->|မအောင်မြင်| G["rollback()"]
    F --> H["disk ပေါ်တွင် တည်မြဲ"]
    G --> I["ယခင်အခြေအနေသို့ ပြန်လည်"]
    B --> J["close()"]
```

**Figure 3 — connection မှ cursor သို့၊ ထိုမှ commit သို့မဟုတ် rollback သို့
သွားသည့် လုပ်ငန်းစဉ်**

ပုံရှင်းလင်းချက်။ လုပ်ငန်းစဉ်သည် ဘယ်ဘက်မှ စတင်သည်။ `connect()` သည်
connection object ကို ဖန်တီးသည်။ ထို object မှ `cursor()` ဖြင့် cursor ကို
ရယူသည်။ SQL statement ကို `execute()` သို့ ပို့ပြီးနောက် အောင်မြင်လျှင်
`commit()` ကို ခေါ်ရသည်။ `commit()` မခေါ်ဘဲ connection ကို ပိတ်လျှင်
ပြောင်းလဲမှုသည် မတည်မြဲပါ။ မအောင်မြင်လျှင် `rollback()` ကို ခေါ်ပြီး
မူလ အခြေအနေသို့ ပြန်ရောက်စေသည်။ နောက်ဆုံးတွင် `close()` ဖြင့်
ချိတ်ဆက်မှုကို ပိတ်ရသည်။ ဤအစီအစဉ်ကို မှတ်ထားလျှင် "data မသိမ်းရသေး"
ဆိုသည့် အမှားများကို ရှောင်နိုင်မည်။ ပုံတွင် `commit()` နှင့် `rollback()`
နှစ်ခုသည် cursor မှ မဟုတ်ဘဲ connection မှ ခွဲထွက်သည်ကို သတိထားရသည်။

### ၃.၂ Table ဖန်တီးခြင်း နှင့် schema စစ်ဆေးခြင်း

`CREATE TABLE` သည် column အမည်၊ အမျိုးအစား နှင့် constraint ကို သတ်မှတ်သည်။
`NOT NULL` သည် တန်ဖိုး မဖြစ်မနေ ရှိရမည်ဟု ဆိုသည်။ `PRIMARY KEY` သည်
row တစ်ခုစီကို ထူးခြားစေသည်။ ဤ constraint များကို `PRAGMA table_info(<table>)`
ဖြင့် ပြန်စစ်နိုင်သည်။ ထို pragma သည် column တစ်ခုစီအတွက် အစဉ်နံပါတ်၊
အမည်၊ အမျိုးအစား၊ `NOT NULL` ဖြစ်မဖြစ် (1/0)၊ default တန်ဖိုး နှင့်
primary key အတွင်း ပါဝင်သည့် နေရာ — အချက် ခြောက်ခု ပြန်ပေးသည်။
`name` column တွင် စတုတ္ထ တန်ဖိုး `1` ဖြစ်နေလျှင် `NOT NULL` ရှိသည်ဟု
ဆိုလိုသည်။

### ၃.၃ ထည့်ခြင်း — `INSERT`, `executemany()`, `lastrowid`

`INSERT` ပြီးနောက် ထည့်လိုက်သည့် row ၏ `id` ကို `lastrowid` မှ ရသည်။
Row များစွာ ထည့်လိုလျှင် `executemany()` ကို သုံးသည်။

```python
import sqlite3

conn = sqlite3.connect(":memory:")
cur = conn.cursor()
cur.execute("""
CREATE TABLE employees (
    id         INTEGER PRIMARY KEY,
    name       TEXT NOT NULL,
    age        INTEGER,
    department TEXT
)
""")

cur.executemany(
    "INSERT INTO employees (name, age, department) VALUES (?, ?, ?)",
    [("Krish", 32, "Data Scientist"),
     ("Bob", 25, "Engineering"),
     ("Charlie", 35, "Finance")],
)
conn.commit()

cur.execute("SELECT id, name, age, department FROM employees ORDER BY id")
for row in cur.fetchall():
    print(row)
# → (1, 'Krish', 32, 'Data Scientist')
# → (2, 'Bob', 25, 'Engineering')
# → (3, 'Charlie', 35, 'Finance')
```

`executemany()` သည် statement တစ်ခုကို တစ်ကြိမ် prepare လုပ်ပြီး row တစ်ခုစီအတွက်
ထပ် run သည်။ ထို့ကြောင့် loop ထဲတွင် `execute()` ခေါ်သည့် ပုံစံထက် မြန်သည်။
`lastrowid` သည် နောက်ဆုံး ထည့်လိုက်သည့် row ၏ id ဖြစ်ပြီး `executemany()`
ပြီးနောက် တန်ဖိုးသည် မရေရာပါ။ Row တစ်ခုစီ၏ id လိုလျှင် `execute()` ကို
တစ်ကြိမ်ချင်း ခေါ်ရသည်။

`ORDER BY id` မပါလျှင် row အစီအစဉ်ကို SQLite က အာမမခံပါ။ ထို့ကြောင့်
ရလဒ်ကို ပုံသေ စစ်ဆေးလိုလျှင် အမြဲ `ORDER BY` ထည့်ရသည်။ `INSERT` တွင်
column အမည်ကို အတိအကျ ရေးသင့်သည်။ Column အစီအစဉ်ကို မှီခိုသည့်
`INSERT INTO t VALUES (?, ?)` သည် column တစ်ခု ထပ်ထည့်သည့်အခါ
တိတ်ဆိတ်စွာ မှားသွားနိုင်သည်။

### ၃.၄ ဖတ်ခြင်း — `fetchone()`, `fetchmany()`, `fetchall()`, iteration

Cursor သည် ရလဒ်တန်း တစ်ခုစီကို အစဉ်လိုက် ပေးသည်။

```python
import sqlite3

conn = sqlite3.connect(":memory:")
cur = conn.cursor()
cur.execute("CREATE TABLE tags (id INTEGER PRIMARY KEY, name TEXT)")
cur.executemany("INSERT INTO tags (name) VALUES (?)",
                [("python",), ("sqlite",), ("sql",), ("database",)])
conn.commit()

cur.execute("SELECT name FROM tags ORDER BY id")
print(cur.fetchone())     # → ('python',)
print(cur.fetchmany(2))   # → [('sqlite',), ('sql',)]
print(cur.fetchall())     # → [('database',)]
print(cur.fetchall())     # → []
print(cur.fetchone())     # → None

cur.execute("SELECT id, name FROM tags ORDER BY id")
print([d[0] for d in cur.description])
# → ['id', 'name']
print([row[1] for row in cur.execute("SELECT id, name FROM tags ORDER BY id")])
# → ['python', 'sqlite', 'sql', 'database']
```

`description` သည် column အမည်များကို ပေးသည်။ `execute()` မလုပ်ရသေးလျှင်
`None` ဖြစ်သည်။ နောက်ဆုံး လိုင်းတွင် cursor ကို တိုက်ရိုက် iterate လုပ်သည်။
ဤပုံစံသည် `fetchall()` ထက် memory နည်းသဖြင့် row များစွာ ရှိသည့်
မေးခွန်းအတွက် သုံးသင့်သည်။ `execute()` ပြန်ပေးသည့် တန်ဖိုးသည် cursor
ကိုယ်တိုင် ဖြစ်သဖြင့် `for row in conn.execute(sql)` ဟု connection မှ
တိုက်ရိုက် ရေးနိုင်သည်။

### ၃.၅ ပြင်ခြင်း နှင့် ဖျက်ခြင်း — `rowcount`

`UPDATE` နှင့် `DELETE` တွင် ပြောင်းလဲခံရသည့် row အရေအတွက်ကို `rowcount`
ဖြင့် စစ်နိုင်သည်။

```python
import sqlite3

conn = sqlite3.connect(":memory:")
cur = conn.cursor()
cur.execute("CREATE TABLE employees (id INTEGER PRIMARY KEY, name TEXT, age INTEGER)")
cur.executemany("INSERT INTO employees (name, age) VALUES (?, ?)",
                [("Krish", 32), ("Bob", 25), ("Charlie", 35)])
conn.commit()

cur.execute("UPDATE employees SET age = ? WHERE name = ?", (34, "Krish"))
print(cur.rowcount)          # → 1

cur.execute("UPDATE employees SET age = ? WHERE name = ?", (40, "Nobody"))
print(cur.rowcount)          # → 0

cur.execute("DELETE FROM employees WHERE name = ?", ("Bob",))
print(cur.rowcount)          # → 1

cur.execute("SELECT id, name, age FROM employees ORDER BY id")
print(cur.fetchall())        # → [(1, 'Krish', 34), (3, 'Charlie', 35)]
```

ဒုတိယ မေးခွန်းတွင် `rowcount` သည် 0 ဖြစ်သည်။ ထို မေးခွန်းသည် အမှား
မဟုတ်ပါ — ကိုက်ညီသည့် row မရှိခြင်းသာ ဖြစ်သည်။ ထို့ကြောင့်
"ပြင်ဆင်မှု အောင်မြင်ပြီးလား" ကို `rowcount` ဖြင့် စစ်နိုင်ပြီး
အသုံးပြုသူအား "ထို id ဖြင့် record မရှိ" ဟု အသိပေးနိုင်သည်။

`UPDATE` တွင် `WHERE` မေ့လျှင် table တစ်ခုလုံး၏ row အားလုံး ပြောင်းလဲခံရမည်။
`DELETE` တွင် `WHERE` မေ့လျှင် row အားလုံး ပျောက်မည်။ ဤအမှားသည်
အဖြစ်များပြီး ပြန်လည် မရယူနိုင်သည့် ဆုံးရှုံးမှု ဖြစ်စေနိုင်သည်။
ထို့ကြောင့် `UPDATE` နှင့် `DELETE` ကို မရေးမီ `WHERE` ပါမပါ အမြဲ စစ်ရသည်။
အလေ့အကျင့် တစ်ခု ထည့်နိုင်သည် — ပထမဆုံး တူညီသည့် `WHERE` ဖြင့်
`SELECT COUNT(*)` ကို run ပြီး မည်မျှ row ပြောင်းလဲမည်ကို ကြည့်ပြီးမှ
`UPDATE` ကို ရေးသည်။

| လုပ်ဆောင်ချက် | SQL statement | `sqlite3` ပုံစံ | ရလဒ် ရယူရန် |
|---|---|---|---|
| Create | `CREATE TABLE ...` | `cur.execute(sql)` | မလို |
| Create | `INSERT INTO ... VALUES (?, ?)` | `cur.execute(sql, params)` | `cur.lastrowid` |
| Read | `SELECT ... WHERE ...` | `cur.execute(sql, params)` | `fetchone()` / `fetchall()` |
| Update | `UPDATE ... SET ... WHERE ...` | `cur.execute(sql, params)` | `cur.rowcount` |
| Delete | `DELETE FROM ... WHERE ...` | `cur.execute(sql, params)` | `cur.rowcount` |
| Bulk create | `INSERT INTO ... VALUES (?, ?)` | `cur.executemany(sql, rows)` | `cur.rowcount` |

### ၃.၆ parameterized query နှင့် SQL injection

SQL injection ဆိုသည်မှာ အသုံးပြုသူ ထည့်လိုက်သည့် စာသားကို SQL statement
ထဲသို့ တိုက်ရိုက် ပေါင်းထည့်လိုက်ခြင်းကြောင့် မူလ ရည်ရွယ်ထားသည့်
statement ၏ ဖွဲ့စည်းပုံပင် ပြောင်းလဲသွားခြင်း ဖြစ်သည်။ အောက်ပါ
နမူနာကို ကြည့်ပါ။ အသုံးပြုသူက အမည် အစား `Bob' OR '1'='1` ကို ရိုက်ထည့်သည်။

```python
import sqlite3

conn = sqlite3.connect(":memory:")
cur = conn.cursor()
cur.execute("CREATE TABLE employees (id INTEGER PRIMARY KEY, name TEXT, age INTEGER)")
cur.executemany("INSERT INTO employees (name, age) VALUES (?, ?)",
                [("Krish", 32), ("Bob", 25), ("Charlie", 35)])
conn.commit()

name = "Bob' OR '1'='1"

# မှားယွင်းသည့် နည်းလမ်း — f-string ဖြင့် တိုက်ရိုက် ပေါင်းထည့်သည်
sql = f"SELECT COUNT(*) FROM employees WHERE name = '{name}'"
print(sql)
# → SELECT COUNT(*) FROM employees WHERE name = 'Bob' OR '1'='1'
cur.execute(sql)
print(cur.fetchone()[0])     # → 3

# မှန်ကန်သည့် နည်းလမ်း — ? placeholder နှင့် parameter tuple
cur.execute("SELECT COUNT(*) FROM employees WHERE name = ?", (name,))
print(cur.fetchone()[0])     # → 0
```

ပထမ နည်းလမ်းတွင် `name` ထဲမှ `'` သည် string ၏ အဆုံးသတ် အမှတ်အသား
အဖြစ် အလုပ်လုပ်သွားပြီး `OR '1'='1` သည် အသစ်သော condition တစ်ခု ဖြစ်လာသည်။
`1=1` သည် အမြဲမှန်သောကြောင့် `WHERE` condition သည် row အားလုံးအတွက်
မှန်လာပြီး count သည် ၃ ဖြစ်သွားသည်။ တိုက်ခိုက်သူသည် ထို နေရာတွင်
`'; DROP TABLE employees; --` ကဲ့သို့သော စာသားကို ထည့်နိုင်လျှင် table ကိုပင်
ဖျက်ပစ်နိုင်သည်။

ဒုတိယ နည်းလမ်းတွင် `?` သည် parameter တစ်ခုအတွက် နေရာ လွတ်တစ်ခု ဖြစ်သည်။
`sqlite3` သည် parameter ကို SQL စာသား အဖြစ် မပေါင်းထည့်ပါ။ သီးခြား
တန်ဖိုး အဖြစ် statement သို့ ပို့သည်။ ထို့ကြောင့် ထည့်လိုက်သည့် စာသား
တစ်ခုလုံးကို "အမည်" အဖြစ်သာ ယူပြီး SQL ၏ ဖွဲ့စည်းပုံကို မပြောင်းလဲနိုင်ပါ။
ရလဒ်မှာ ၀ ဖြစ်သည် — ထို အမည်ဖြင့် row မရှိသောကြောင့် ဖြစ်သည်။

သတိပြုရန် အချက်များ —

- Value အားလုံးကို `?` ဖြင့် ပို့ရသည်။ String, integer, `None` အားလုံး
  parameter အဖြစ် ပို့နိုင်သည်။
- Table အမည် နှင့် column အမည်ကို `?` ဖြင့် မပို့နိုင်ပါ။ ထို အမည်များကို
  code ထဲတွင် ကြိုတင် သတ်မှတ်ထားသည့် စာရင်းမှ ရွေးချယ်ရသည်။
- Parameter တစ်ခုတည်း ဖြစ်လျှင်ပင် `(value,)` ဟု tuple အဖြစ် ပို့ရသည်။
  `(value)` သည် tuple မဟုတ်ဘဲ ကွင်းစ ဖြစ်သောကြောင့် အမှား ဖြစ်နိုင်သည်။
- `%` သို့မဟုတ် `+` ဖြင့် SQL ကို ကိုယ်တိုင် ပေါင်းခြင်းကို လုံးဝ ရှောင်ရသည်။

`?` သည် တန်ဖိုး နေရာတွင်သာ အလုပ်လုပ်သည်။ Table အမည်သည် SQL ၏
ဖွဲ့စည်းပုံ အစိတ်အပိုင်း ဖြစ်သောကြောင့် အစားထိုး မရပါ။ ထို ကြိုးစားမှုသည်
`OperationalError: near "?": syntax error` ဖြင့် ပျက်သည်။ ထို လိုအပ်ချက်အတွက်
အမည်ကို ကြိုတင် သတ်မှတ်ထားသည့် set ထဲမှ စစ်ပြီး ရွေးရသည်။ ဤ ပုံစံကို
allow-list ဟု ခေါ်သည်။

### ၃.၇ transaction နှင့် `rollback`

Transaction ဆိုသည်မှာ ရေးမှု တစ်စုကို တစ်ခုတည်းသော ယူနစ် အဖြစ်
သတ်မှတ်ခြင်း ဖြစ်သည်။ အားလုံး အောင်မြင်လျှင် `commit()` ဖြင့် တည်မြဲစေပြီး
တစ်ခုခု မှားယွင်းလျှင် `rollback()` ဖြင့် အားလုံးကို ပယ်ဖျက်သည်။
ငွေ လွှဲပြောင်းမှုတွင် အကောင့် တစ်ခုမှ နုတ်ပြီး အခြား အကောင့်သို့ ထည့်ရသည်။
နုတ်မှု အောင်မြင်ပြီး ထည့်မှု မအောင်မြင်လျှင် ငွေ ပျောက်ကွယ်သွားမည်။
Transaction ဖြင့် ထို အခြေအနေကို ရှောင်နိုင်သည်။

```python
import sqlite3

conn = sqlite3.connect(":memory:")
cur = conn.cursor()
cur.execute("CREATE TABLE notes (id INTEGER PRIMARY KEY, body TEXT)")

with conn:                                  # အောင်မြင်လျှင် commit၊ exception ဖြစ်လျှင် rollback
    cur.execute("INSERT INTO notes (body) VALUES (?)", ("first",))

with conn:
    cur.execute("INSERT INTO notes (body) VALUES (?)", ("second",))
    conn.rollback()                         # ဤ block ၏ ရေးမှုကို ပယ်ဖျက်သည်

cur.execute("SELECT COUNT(*) FROM notes")
print(cur.fetchone()[0])                    # → 1
```

`with conn:` သည် context manager ဖြစ်သည်။ Block ပုံမှန် ပြီးဆုံးလျှင်
`commit()` ကို ခေါ်သည်။ `Exception` ဖြစ်ပေါ်လျှင် `rollback()` ကို ခေါ်သည်။
ဒုတိယ block တွင် `rollback()` ကို ကိုယ်တိုင် ခေါ်ထားသောကြောင့်
"second" သည် မကျန်ရှိပါ။

`with conn:` block အတွင်း exception ဖြစ်လျှင် ထို block ၏ ရေးမှု အားလုံး
ပျက်ပြယ်ပြီး ဥပမာ — ငွေ နုတ်မှု နှင့် ထည့်မှု နှစ်ခုလုံး မဖြစ်မြောက်တော့ပါ။
လက်ကျန် ငွေ စုစုပေါင်း မပြောင်းလဲပါ။ `conn.in_transaction` သည် လက်ရှိ
transaction ဖွင့်ထားခြင်း ရှိမရှိကို ပြပြီး `commit()` သို့မဟုတ် `rollback()`
ပြီးနောက် `False` ဖြစ်သည်။

`with conn:` သည် connection ကို ပိတ်မပေးပါ။ ထို block မှ ထွက်ပြီးနောက်
connection ကို ဆက်သုံးနိုင်သည်။ ပိတ်ရန် `close()` ကို သီးခြား ခေါ်ရသည်။
ဤအချက်သည် `with open(...)` နှင့် ကွာခြားသည့် နေရာ ဖြစ်ပြီး
အများစု ရှုပ်ထွေးသည့် အချက် ဖြစ်သည်။

```text
 +------------------+
 | cursor.execute() |
 +------------------+
          | SQL
          v
 +------------------+
 | page cache       |
 | (dirty pages)    |
 +------------------+
      |            |
  commit()         rollback()
      |            |
      v            v
 +---------+  +---------+
 | db file |  | discard |
 | durable |  | changes |
 +---------+  +---------+
```

**Figure 4 — cursor မှ page cache သို့၊ ထိုမှ commit နှင့် rollback လမ်းကြောင်း**

ပုံရှင်းလင်းချက်။ ဤပုံသည် Python မှ disk သို့ ရေးမှု တစ်ခု သွားသည့်
လမ်းကြောင်းကို ပြသည်။ ပထမ အကွက်တွင် `cursor.execute()` က SQL statement
ကို database engine သို့ ပို့သည်။ ဒုတိယ အကွက်တွင် ပြောင်းလဲမှုကို
ချက်ချင်း disk သို့ မ ရေးသေးဘဲ page cache ထဲတွင် dirty page အဖြစ်
သိမ်းထားသည်။ ထို အကွက်မှ လမ်းကြောင်း နှစ်ခု ခွဲထွက်သည်။ `commit()`
လမ်းကြောင်းက dirty page များကို ဖိုင်သို့ ရေးပြီး တည်မြဲစေသည်။
`rollback()` လမ်းကြောင်းက ထို ပြောင်းလဲမှုများကို ပယ်ဖျက်သဖြင့် ဖိုင်သည်
မူလ အခြေအနေတွင် ကျန်သည်။ အောက်ခြေ အကွက် နှစ်ခုသည် အဓိက
ကွာခြားချက်ကို ပြသည် — `commit()` လမ်းကြောင်းတွင်သာ ဖိုင် ပြောင်းလဲသည်။

### ၃.၈ aggregate query

Real application တွင် "ဌာန တစ်ခုစီတွင် လူ ဘယ်နှစ်ဦး ရှိသည်"၊ "ဒေသ အလိုက်
ရောင်းအား စုစုပေါင်း" စသည့် အနှစ်ချုပ် ရလဒ်များ လိုအပ်သည်။ ထို လုပ်ဆောင်ချက်ကို
SQL က `GROUP BY` နှင့် aggregate function များဖြင့် တွက်ပေးသည်။

| Function | အဓိပ္ပာယ် | ဥပမာ |
|---|---|---|
| `COUNT(*)` | row အရေအတွက် | ဌာန တစ်ခုစီ၏ ဝန်ထမ်း အရေအတွက် |
| `COUNT(col)` | `NULL` မဟုတ်သည့် တန်ဖိုး အရေအတွက် | အသက် ဖြည့်ထားသူ အရေအတွက် |
| `SUM(col)` | ပေါင်းလဒ် | ရောင်းအား စုစုပေါင်း |
| `AVG(col)` | ပျမ်းမျှ | ပျမ်းမျှ အသက် |
| `MAX(col)` / `MIN(col)` | အကြီးဆုံး / အငယ်ဆုံး | အမြင့်ဆုံး ရောင်းအား |

```python
import sqlite3

conn = sqlite3.connect(":memory:")
cur = conn.cursor()
cur.execute("""
CREATE TABLE employees (
    id         INTEGER PRIMARY KEY,
    name       TEXT NOT NULL,
    age        INTEGER,
    department TEXT
)
""")
cur.executemany(
    "INSERT INTO employees (name, age, department) VALUES (?, ?, ?)",
    [("Krish", 32, "Data Scientist"), ("Bob", 25, "Engineering"),
     ("Charlie", 35, "Finance"), ("Dana", None, "Engineering"),
     ("Eve", 41, "Finance"), ("Fay", 29, "Data Scientist")],
)
conn.commit()

cur.execute("""
SELECT department, COUNT(*) AS headcount, AVG(age) AS avg_age
FROM employees
GROUP BY department
ORDER BY department
""")
for row in cur.fetchall():
    print(row)
# → ('Data Scientist', 2, 30.5)
# → ('Engineering', 2, 25.0)
# → ('Finance', 2, 38.0)
```

`GROUP BY department` သည် တူညီသည့် `department` တန်ဖိုး ရှိသည့် row များကို
အုပ်စု တစ်ခုစီ အဖြစ် စုစည်းသည်။ `COUNT(*)` နှင့် `AVG(age)` သည် အုပ်စု တစ်ခုစီ
အတွက် သီးခြား တွက်သည်။ `AS headcount` သည် ရလဒ် column အတွက် အမည်
အသစ် ပေးခြင်း ဖြစ်သည်။ `ORDER BY` မပါလျှင် အုပ်စု အစီအစဉ်ကို
အာမမခံပါ။

`Engineering` အုပ်စုတွင် row နှစ်ခု ရှိပြီး `Dana` ၏ အသက်သည် `NULL` ဖြစ်သည်။
`COUNT(*)` က 2 ဟု ပြပြီး `AVG(age)` က 25.0 ဟု ပြသည်။ `AVG` သည် `NULL` ကို
မရေတွက်ပါ။ ထို့ကြောင့် 25 နှင့် `NULL` နှစ်ခု၏ ပျမ်းမျှသည် 12.5 မဟုတ်ဘဲ
25.0 ဖြစ်သည်။ `NULL` ကို သုည အဖြစ် ရေတွက်လိုလျှင် `AVG(COALESCE(age, 0))`
ဟု ရေးရသည်။

```python
import sqlite3

conn = sqlite3.connect(":memory:")
cur = conn.cursor()
cur.execute("CREATE TABLE sales (id INTEGER PRIMARY KEY, region TEXT, amount INTEGER)")
cur.executemany("INSERT INTO sales (region, amount) VALUES (?, ?)",
                [("North", 100), ("South", 200), ("North", 150),
                 ("East", 250), ("South", 50)])
conn.commit()

cur.execute("SELECT SUM(amount) FROM sales")
print(cur.fetchone()[0])      # → 750

cur.execute("SELECT region, SUM(amount) AS total FROM sales GROUP BY region ORDER BY region")
print(cur.fetchall())
# → [('East', 250), ('North', 250), ('South', 250)]
```

`SUM` သည် row အားလုံး၏ တန်ဖိုးကို ပေါင်းသည်။ `GROUP BY` မပါလျှင်
ရလဒ်သည် row တစ်ခုတည်း ဖြစ်သည်။ အုပ်စု ရလဒ်များ၏ ပေါင်းလဒ်သည်
စုစုပေါင်း ပေါင်းလဒ်နှင့် တူရမည် — 250 + 250 + 250 = 750 ဖြစ်သည်။
မတူလျှင် `WHERE` သို့မဟုတ် `GROUP BY` တွင် တစ်ခုခု လွဲနေသည်။

## ၄။ အဆင့် ၃ — Advanced: NULL၊ အမျိုးအစား၊ index နှင့် lock

### ၄.၁ `NULL` ၏ သဘောတရား — တန်ဖိုး နှစ်ခု မဟုတ်ဘဲ သုံးခု

SQL တွင် အခြေအနေ တစ်ခု၏ အဖြေသည် `True`, `False` နှစ်မျိုး မဟုတ်ပါ။
`True`, `False`, `UNKNOWN` သုံးမျိုး ရှိသည်။ `NULL` နှင့် နှိုင်းယှဉ်သည့်
အခါတိုင်း အဖြေသည် `UNKNOWN` ဖြစ်ပြီး `WHERE` က ထို row ကို ဖယ်ထုတ်သည်။

```python
import sqlite3

conn = sqlite3.connect(":memory:")
conn.execute("CREATE TABLE t (id INTEGER PRIMARY KEY, name TEXT, age INTEGER)")
conn.executemany("INSERT INTO t (name, age) VALUES (?, ?)",
                 [("ann", 30), ("bob", None), ("cid", 40)])

print(conn.execute("SELECT COUNT(*) FROM t WHERE age = NULL").fetchone())
# → (0,)
print(conn.execute("SELECT COUNT(*) FROM t WHERE age IS NULL").fetchone())
# → (1,)
print(conn.execute("SELECT COUNT(*) FROM t WHERE age <> 30").fetchone())
# → (1,)
print(conn.execute("SELECT COUNT(*) FROM t WHERE age <> 30 OR age IS NULL").fetchone())
# → (2,)
```

`age = NULL` သည် မည်သည့် row အတွက်မျှ မမှန်ပါ။ `NULL` သည် "မသိသော
တန်ဖိုး" ဖြစ်သောကြောင့် "မသိသော တန်ဖိုး သည် 30 နှင့် တူညီသလား" ဟု
မေးလျှင် အဖြေမှာ "မသိ" ဖြစ်သည်။ `NULL` သည် သုည မဟုတ်ပါ၊ ဗလာ စာသား
`''` လည်း မဟုတ်ပါ။ တတိယ မေးခွန်းသည် `bob` ကို မယူသဖြင့် "အသက် 30
မဟုတ်သူ အားလုံး" ကို လိုလျှင် `OR age IS NULL` ကို ထပ်ထည့်ရသည်။

Aggregate function များသည် `NULL` ကို မရေတွက်ပါ။

```python
import sqlite3

conn = sqlite3.connect(":memory:")
conn.execute("CREATE TABLE t (id INTEGER PRIMARY KEY, name TEXT, age INTEGER)")
conn.executemany("INSERT INTO t (name, age) VALUES (?, ?)",
                 [("ann", 30), ("bob", None), ("cid", 40)])

print(conn.execute("SELECT COUNT(*), COUNT(age), AVG(age), SUM(age) FROM t").fetchone())
# → (3, 2, 35.0, 70)
print(conn.execute("SELECT SUM(age + 10), SUM(age) + 10 * COUNT(*) FROM t").fetchone())
# → (90, 100)

for row in conn.execute("SELECT name, COALESCE(age, 0) FROM t ORDER BY id"):
    print(row)
# → ('ann', 30)
# → ('bob', 0)
# → ('cid', 40)
```

`COUNT(*)` က 3 ဖြစ်ပြီး `COUNT(age)` က 2 ဖြစ်သည်။ `AVG` ကို 3 ဖြင့်
စားလျှင် 23.33 ရမည်။ SQLite က 2 ဖြင့် စားသဖြင့် 35.0 ရသည်။
`SUM(age + 10)` သည် `NULL` row ကို ချန်လှပ်သဖြင့် 90 ရပြီး
`SUM(age) + 10 * COUNT(*)` က 100 ရသည်။ ဂဏန်း နှစ်ခု တူသည်ဟု
ထင်ရသော်လည်း `NULL` ရှိလျှင် မတူပါ။ `COALESCE(age, 0)` သည်
`NULL` ကို သုည ဖြင့် အစားထိုးသည်။ `IFNULL(a, b)` သည် တူညီသည့်
အလုပ်ကို လုပ်သော်လည်း `COALESCE` သည် အခြား database တွင်ပါ ရှိသဖြင့်
ရွှေ့ပြောင်းလွယ်သည်။

`NULL` ကို စစ်ရန် `IS NULL` နှင့် `IS NOT NULL` ကို သုံးရသည်။
`= NULL` ကို ဘယ်တော့မှ မရေးရ။

### ၄.၂ အမျိုးအစား (type affinity)

SQLite သည် column အမျိုးအစားကို တင်းကျပ်စွာ မစစ်ပါ။ Column တစ်ခုတွင်
သတ်မှတ်ထားသည့် အမျိုးအစားကို "affinity" ဟု ခေါ်သည်။ ထည့်လိုက်သည့်
တန်ဖိုးကို ထို affinity သို့ ပြောင်းနိုင်လျှင် ပြောင်းသည်။

| Column အမျိုးအစား | Affinity | အပြုအမူ |
|---|---|---|
| `INTEGER`, `INT`, `BIGINT` | INTEGER | ဂဏန်း စာသားကို integer အဖြစ် ပြောင်း |
| `TEXT`, `VARCHAR`, `CHAR`, `CLOB` | TEXT | ဂဏန်းကို စာသား အဖြစ် ပြောင်း |
| `REAL`, `DOUBLE`, `FLOAT` | REAL | ကိန်းပြည့်ကို floating point အဖြစ် ပြောင်း |
| `BLOB`, အမည် မပါ | BLOB | ဘာမှ မပြောင်း |
| `NUMERIC`, `DECIMAL`, `BOOLEAN`, `DATE` | NUMERIC | ဂဏန်း ဖြစ်နိုင်လျှင် ဂဏန်း အဖြစ် ပြောင်း |

```python
import sqlite3

conn = sqlite3.connect(":memory:")
conn.execute("CREATE TABLE aff (i INTEGER, t TEXT, r REAL, n NUMERIC)")
for expr in ("'123'", "'3.7'", "'abc'"):
    conn.execute(f"INSERT INTO aff (i, t, r, n) VALUES ({expr}, {expr}, {expr}, {expr})")

for row in conn.execute("SELECT i, typeof(i), t, typeof(t), r, typeof(r), n, typeof(n) FROM aff"):
    print(row)
# → (123, 'integer', '123', 'text', 123.0, 'real', 123, 'integer')
# → (3.7, 'real', '3.7', 'text', 3.7, 'real', 3.7, 'real')
# → ('abc', 'text', 'abc', 'text', 'abc', 'text', 'abc', 'text')
```

`INTEGER` column သို့ `'123'` ထည့်လျှင် integer 123 ဖြစ်လာသည်။ `'3.7'` ကို
integer အဖြစ် ပြောင်း၍ မရသဖြင့် REAL အဖြစ် သိမ်းသည်။ `TEXT` column သည်
ဂဏန်း အားလုံးကို စာသား အဖြစ် သိမ်းသည်။ `'abc'` ကို NUMERIC column တွင်
ဂဏန်း အဖြစ် ပြောင်း၍ မရသဖြင့် စာသား အဖြစ် ကျန်သည်။

ဤ ပျော့ပျောင်းမှုကြောင့် `TEXT` column တွင် ဂဏန်း 42 ထည့်လျှင်ပင်
စာသား `'42'` အဖြစ် သိမ်းခံရပြီး ရှာရာတွင်လည်း စာသား `'42'` ဖြင့်
ရှာရသည်။ ထို့ကြောင့် API မှ လာသည့် ဂဏန်းနှင့် database မှ ပြန်လာသည့်
စာသား မတူညီခြင်းကို ဖြစ်စေနိုင်သည်။ အမျိုးအစား မှန်ကန်မှုကို application
အဆင့်တွင် စစ်ရသည်။

### ၄.၃ အစီအစဉ်၊ collation နှင့် ကန့်သတ်ချက်

`ORDER BY` သည် column တန်ဖိုးဖြင့် စီသည်။ စာသား စီရာတွင် default
collation သည် binary ဖြစ်သဖြင့် စာလုံးအကြီး အားလုံးသည် စာလုံးအသေး
အားလုံးထက် ရှေးကျသည်။

`COLLATE NOCASE` ကို သုံးလျှင် `A` နှင့် `a` သည် တူညီသည့် တန်ဖိုး
ဖြစ်လာပြီး ထို နှစ်ခု၏ အစီအစဉ်ကို SQLite က အာမမခံပါ။ သေချာလိုလျှင်
`ORDER BY v COLLATE NOCASE, rowid` ဟု ဒုတိယ key ကို ထည့်ရသည်။

`LIMIT` နှင့် `OFFSET` ဖြင့် စာမျက်နှာ ခွဲနိုင်သည်။ `OFFSET` သည် row
အရေအတွက် ကြီးလာလျှင် နှေးလာသည်။ အကြောင်းမှာ ရှေ့ဆုံး row များကို
ဖတ်ပြီး လွှင့်ပစ်ရသောကြောင့် ဖြစ်သည်။ စာမျက်နှာ ၁၀၀၀ သို့ ခုန်လျှင်
row ၁၀၀၀၀၀ ခန့်ကို ဖတ်ရသည်။ ကြီးမားသည့် table တွင် "နောက်စာမျက်နှာ"
အတွက် `WHERE id > ? ORDER BY id LIMIT ?` ဟု keyset နည်းလမ်းကို
သုံးသင့်သည်။

`BETWEEN a AND b` သည် နှစ်ဖက်စွန်း ပါဝင်သည်။ `LIKE` သည် `%` နှင့် `_` ကို
wildcard အဖြစ် သုံးပြီး ASCII စာလုံးများအတွက် အကြီးအသေး မခွဲပါ။
စာလုံး အကြီးအသေး ခွဲလိုလျှင် `PRAGMA case_sensitive_like = ON` ကို
သုံးရသည်။ `COLLATE BINARY` ဖြင့် မရပါ။ `GLOB` သည် `*` နှင့် `?` ကို
သုံးပြီး အကြီးအသေး ခွဲသည်။

### ၄.၄ index နှင့် `EXPLAIN QUERY PLAN`

Index သည် column တစ်ခု၏ တန်ဖိုးများကို စီထားသည့် ဖွဲ့စည်းပုံ တစ်ခု ဖြစ်သည်။
Index မရှိလျှင် SQLite သည် table တစ်ခုလုံးကို အစဉ်လိုက် ဖတ်ရသည် (`SCAN`)။
Index ရှိလျှင် လိုအပ်သည့် နေရာသို့ တိုက်ရိုက် ခုန်နိုင်သည် (`SEARCH`)။

```python
import sqlite3

conn = sqlite3.connect(":memory:")
conn.execute("""CREATE TABLE employees (
    id INTEGER PRIMARY KEY, name TEXT NOT NULL,
    age INTEGER, department TEXT)""")
conn.executemany("INSERT INTO employees (name, age, department) VALUES (?, ?, ?)",
                 [("Krish", 32, "Data Scientist"), ("Bob", 25, "Engineering"),
                  ("Charlie", 35, "Finance"), ("Dana", None, "Engineering"),
                  ("Eve", 41, "Finance"), ("Fay", 29, "Data Scientist")])


def plan(sql, *params):
    rows = conn.execute("EXPLAIN QUERY PLAN " + sql, params).fetchall()
    return [row[-1] for row in rows]


print(plan("SELECT * FROM employees WHERE department = ?", "Finance"))
# → ['SCAN employees']
conn.execute("CREATE INDEX idx_emp_dept ON employees (department)")
print(plan("SELECT * FROM employees WHERE department = ?", "Finance"))
# → ['SEARCH employees USING INDEX idx_emp_dept (department=?)']
print(plan("SELECT * FROM employees WHERE age > ?", 30))
# → ['SCAN employees']
print(plan("SELECT * FROM employees ORDER BY name"))
# → ['SCAN employees', 'USE TEMP B-TREE FOR ORDER BY']
```

Index မရှိမီတွင် `SCAN` ဖြစ်သည်။ Index ဖန်တီးပြီးနောက် `SEARCH` ဖြစ်လာပြီး
မည်သည့် index ကို သုံးသည်ကို ပြသည်။ `age` တွင် index မရှိသဖြင့်
တတိယ မေးခွန်းသည် `SCAN` ပြန်ဖြစ်သည်။ စတုတ္ထ မေးခွန်းတွင် `ORDER BY name`
အတွက် သီးခြား စီရသဖြင့် `TEMP B-TREE` ဖန်တီးရသည်။ `name` တွင် index
ရှိလျှင် ထို စီရမှု မလိုတော့ပါ။

```python
import sqlite3

conn = sqlite3.connect(":memory:")
conn.execute("CREATE TABLE t (a INTEGER, b INTEGER, c TEXT)")
conn.execute("CREATE INDEX idx_ab ON t (a, b)")
print(conn.execute("EXPLAIN QUERY PLAN SELECT * FROM t WHERE a = 1").fetchall()[-1][-1])
# → SEARCH t USING INDEX idx_ab (a=?)
print(conn.execute("EXPLAIN QUERY PLAN SELECT * FROM t WHERE b = 2").fetchall()[-1][-1])
# → SCAN t
print(conn.execute("EXPLAIN QUERY PLAN SELECT * FROM t WHERE a = 1 AND b = 2").fetchall()[-1][-1])
# → SEARCH t USING INDEX idx_ab (a=? AND b=?)
```

Composite index `(a, b)` ကို ဘယ်ဘက် မှ စသည့် column အတွက်သာ သုံးနိုင်သည်။
`b` တစ်ခုတည်းဖြင့် ရှာလျှင် မသုံးနိုင်ပါ။ ဤအကြောင်းကြောင့် composite index တွင် column အစီအစဉ်သည် အရေးကြီးသည် —
အများဆုံး ရှာသည့် column ကို ရှေ့ဆုံးတွင် ထားရသည်။ Index သည် အခမဲ့
မဟုတ်ပါ။ `INSERT`, `UPDATE`, `DELETE` တစ်ခုစီတွင် index ကိုပါ ပြင်ရသဖြင့်
index များလာလျှင် ရေးမှု နှေးလာပြီး ဖိုင် ကြီးလာသည်။ ထို့ကြောင့်
ဖတ်မှု မြန်ရန် လိုအပ်သည့် column တွင်သာ index ထည့်ရသည်။ Query planner သည်
statistic များကို မသိလျှင် ဆုံးဖြတ်ချက် မှားနိုင်သဖြင့် `ANALYZE` ကို
အခါအားလျော်စွာ run သင့်သည်။

### ၄.၅ constraint နှင့် UPSERT

Constraint သည် data ၏ မှန်ကန်မှုကို database အဆင့်တွင် ကာကွယ်သည်။

| Constraint | အဓိပ္ပာယ် | ချိုးဖောက်လျှင် |
|---|---|---|
| `NOT NULL` | တန်ဖိုး မဖြစ်မနေ ရှိရမည် | `IntegrityError` |
| `UNIQUE` | တန်ဖိုး ထပ်မနိုင်ပါ | `IntegrityError` |
| `PRIMARY KEY` | `UNIQUE` + `NOT NULL` | `IntegrityError` |
| `CHECK (expr)` | သတ်မှတ်ချက် မှန်ရမည် | `IntegrityError` |
| `FOREIGN KEY` | အခြား table တွင် ရှိရမည် | `IntegrityError` |
| `DEFAULT` | တန်ဖိုး မပေးလျှင် အသုံးပြုမည် | — |

```python
import sqlite3

conn = sqlite3.connect(":memory:")
conn.execute("""CREATE TABLE stock (
    sku TEXT PRIMARY KEY,
    qty INTEGER NOT NULL DEFAULT 0 CHECK (qty >= 0))""")
conn.execute("INSERT INTO stock (sku, qty) VALUES (?, ?)", ("A1", 5))

conn.execute("""INSERT INTO stock (sku, qty) VALUES ('A1', 3)
                ON CONFLICT(sku) DO UPDATE SET qty = qty + excluded.qty""")
print(conn.execute("SELECT * FROM stock").fetchall())
# → [('A1', 8)]

try:
    conn.execute("INSERT INTO stock (sku, qty) VALUES ('A1', 1)")
except sqlite3.IntegrityError as exc:
    print(type(exc).__name__, exc)
# → IntegrityError UNIQUE constraint failed: stock.sku
```

`ON CONFLICT ... DO UPDATE` သည် UPSERT ဟု ခေါ်သည်။ Row မရှိလျှင်
ထည့်သည်၊ ရှိလျှင် ပြင်သည်။ `excluded` သည် ထည့်လိုက်မည့် တန်ဖိုး
အသစ်ကို ကိုယ်စားပြုသည်။ ဤ ပုံစံသည် "ပထမ SELECT လုပ်ပြီး မရှိလျှင်
INSERT" ဟု နှစ်ကြိမ် ခေါ်သည့် ပုံစံထက် ကောင်းသည် — ထို ပုံစံတွင်
အခြား process တစ်ခုက ကြားတွင် ထည့်နိုင်သောကြောင့် ဖြစ်သည်။

Foreign key ကို SQLite တွင် default အားဖြင့် မစစ်ပါ။ Connection တစ်ခုစီတွင်
ဖွင့်ရသည်။

```python
import sqlite3

conn = sqlite3.connect(":memory:")
conn.execute("PRAGMA foreign_keys = ON")
conn.executescript("""
CREATE TABLE dept (id INTEGER PRIMARY KEY, name TEXT);
CREATE TABLE emp (id INTEGER PRIMARY KEY, name TEXT,
                  dept_id INTEGER REFERENCES dept(id));
INSERT INTO dept VALUES (1, 'Eng');
INSERT INTO emp VALUES (1, 'Ann', 1);
""")
try:
    conn.execute("INSERT INTO emp (name, dept_id) VALUES ('Bo', 99)")
except sqlite3.IntegrityError as exc:
    print(type(exc).__name__, exc)
# → IntegrityError FOREIGN KEY constraint failed

print(conn.execute("PRAGMA foreign_keys").fetchone())
# → (1,)
print(conn.execute("SELECT emp.name, dept.name FROM emp JOIN dept ON dept.id = emp.dept_id").fetchall())
# → [('Ann', 'Eng')]
```

`PRAGMA foreign_keys = ON` မပါလျှင် ဒုတိယ `INSERT` သည် တိတ်ဆိတ်စွာ
အောင်မြင်သွားမည်။ ထို pragma သည် connection တစ်ခုစီအတွက် ဖြစ်ပြီး
ဖိုင်ထဲတွင် မသိမ်းပါ။ ထို့ကြောင့် connection ဖွင့်တိုင်း ခေါ်ရသည်။

### ၄.၆ transaction အဆင့်များ၊ lock နှင့် savepoint

ဖတ်ရုံသာ လုပ်သည့် transaction သည် အခြား ဖတ်မှုကို မပိတ်ဆို့ပါ။ ရေးမှု
စတင်သည်နှင့် ထို database ကို အခြား ရေးမှု မလုပ်နိုင်တော့ပါ။

```mermaid
stateDiagram-v2
    [*] --> Idle
    Idle --> Read: SELECT
    Read --> Idle: commit / rollback
    Read --> Write: INSERT / UPDATE / DELETE
    Write --> Write: နောက်ထပ် ရေးမှု
    Write --> Idle: commit
    Write --> Idle: rollback
    Write --> Locked: အခြား connection က ရေးနေသည်
    Locked --> Write: timeout အတွင်း လွတ်သွားသည်
    Locked --> Failed: timeout ကုန်သည်
    Failed --> Idle: OperationalError
```

**Figure 5 — transaction ၏ အခြေအနေ နှင့် lock ကြောင့် ဖြစ်ပေါ်သည့် လမ်းကြောင်း**

ပုံရှင်းလင်းချက်။ ပုံသည် `Idle` အခြေအနေမှ စတင်သည်။ `SELECT` ကို
run လျှင် `Read` သို့ ရောက်ပြီး ထို အခြေအနေတွင် အခြား connection များ
ဖတ်နိုင်ဆဲ ဖြစ်သည်။ `INSERT`, `UPDATE` သို့မဟုတ် `DELETE` ကို ရေးလျှင်
`Write` သို့ ရောက်ပြီး ထို ဖိုင်ကို အခြား ရေးမှု မလုပ်နိုင်တော့ပါ။
`commit` သို့မဟုတ် `rollback` ဖြင့် `Idle` သို့ ပြန်ရောက်သည်။ ညာဘက်
လမ်းကြောင်းတွင် အခြား connection တစ်ခုက ရေးနေလျှင် `Locked` ဖြစ်သည်။
ထို အခြေအနေတွင် `timeout` ကုန်သည်အထိ စောင့်သည်။ လွတ်သွားလျှင်
ရေးမှု ဆက်လုပ်နိုင်သည်။ မလွတ်လျှင် `sqlite3.OperationalError` ဖြစ်ပေါ်ပြီး
`Idle` သို့ ပြန်ရောက်သည်။

```python
import sqlite3, os

path = "lock_demo.db"
if os.path.exists(path):
    os.remove(path)

a = sqlite3.connect(path, isolation_level=None, timeout=0.2)
a.execute("CREATE TABLE t (v TEXT)")
b = sqlite3.connect(path, isolation_level=None, timeout=0.2)

a.execute("BEGIN IMMEDIATE")              # ရေးမှု lock ကို ချက်ချင်း ယူသည်
a.execute("INSERT INTO t VALUES ('x')")
try:
    b.execute("INSERT INTO t VALUES ('y')")
except sqlite3.OperationalError as exc:
    print(type(exc).__name__, exc)
# → OperationalError database is locked

print(b.execute("SELECT COUNT(*) FROM t").fetchone())
# → (0,)
a.execute("COMMIT")
print(b.execute("SELECT COUNT(*) FROM t").fetchone())
# → (1,)
a.close(); b.close()
os.remove(path)
```

`BEGIN IMMEDIATE` သည် ရေးမှု lock ကို ချက်ချင်း ယူသည်။ `BEGIN` သာဖြစ်လျှင်
lock ကို ပထမ ရေးမှု မလုပ်မချင်း မယူသဖြင့် transaction အလယ်တွင်
lock မရဘဲ ရှိနေနိုင်သည်။ `timeout` သည် lock ကို မည်မျှ စက္ကန့် စောင့်မည်ကို
သတ်မှတ်သည်။ default မှာ 5 စက္ကန့် ဖြစ်ပြီး ဤ စမ်းသပ်မှုတွင် 0.2
သတ်မှတ်ထားသဖြင့် ချက်ချင်း အမှား ထွက်သည်။

ဒုတိယ connection က ဖတ်လျှင် `(0,)` ရသည်။ ပထမ connection ၏ ရေးမှုသည်
မပေါင်းစည်းရသေးသဖြင့် အခြား connection က မမြင်နိုင်ပါ။ `COMMIT`
ပြီးနောက်မှ 1 ကို မြင်သည်။

Transaction အလယ်တွင် ရေးမှု တစ်စုကို သီးခြား ပြန်ဖျက်လိုလျှင်
savepoint ကို သုံးသည်။

```python
import sqlite3

conn = sqlite3.connect(":memory:", isolation_level=None)
conn.execute("CREATE TABLE t (v TEXT)")
conn.execute("BEGIN")
conn.execute("INSERT INTO t VALUES ('a')")
conn.execute("SAVEPOINT sp1")
conn.execute("INSERT INTO t VALUES ('b')")
conn.execute("ROLLBACK TO sp1")
conn.execute("RELEASE sp1")
conn.execute("INSERT INTO t VALUES ('c')")
conn.execute("COMMIT")
print(conn.execute("SELECT v FROM t ORDER BY rowid").fetchall())
# → [('a',), ('c',)]
```

`ROLLBACK TO sp1` သည် ထို အမှတ်အသား နောက်ပိုင်း ရေးမှုများကိုသာ ဖျက်သည်။
`'a'` ကျန်ရှိပြီး `'b'` ပျောက်သည်။ Savepoint ကို ထပ်ဆင့် ထည့်နိုင်သဖြင့်
အလွှာစုံ ပြန်ဖျက်မှု လုပ်နိုင်သည်။

## ၅။ အဆင့် ၄ — Expert: ဖိုင်၊ module အတွင်းပိုင်း နှင့် တိုင်းတာမှု

### ၅.၁ database ဖိုင်၏ ဖွဲ့စည်းပုံ

SQLite ဖိုင်သည် page များဖြင့် ဖွဲ့စည်းထားသည်။ Page တစ်ခု၏ အရွယ်သည်
default အားဖြင့် 4096 byte ဖြစ်သည်။ ဖိုင်၏ ပထမ 100 byte သည် header ဖြစ်ပြီး
ကျန် အပိုင်းသည် page များ ဖြစ်သည်။

```python
import sqlite3, os, pathlib

path = "layout.db"
if os.path.exists(path):
    os.remove(path)

conn = sqlite3.connect(path)
conn.execute("CREATE TABLE t (id INTEGER PRIMARY KEY, v TEXT)")
conn.executemany("INSERT INTO t (v) VALUES (?)", [(f"row{i}",) for i in range(500)])
conn.commit()

print(conn.execute("PRAGMA page_count").fetchone(), os.path.getsize(path))
# → (4,) 16384
print(conn.execute("PRAGMA page_size").fetchone())
# → (4096,)

header = pathlib.Path(path).read_bytes()[:72]
print(header[:16])
# → b'SQLite format 3\x00'
print(int.from_bytes(header[16:18], "big"))
# → 4096
print(header[21], header[22], header[23])
# → 64 32 32
print(int.from_bytes(header[28:32], "big"))
# → 4
print(int.from_bytes(header[56:60], "big"))
# → 1
```

Page ၄ ခု × 4096 byte = 16384 byte ဖြစ်သည်ကို `os.path.getsize` က
အတည်ပြုသည်။ ပထမ 16 byte သည် magic string ဖြစ်ပြီး ထို စာသားကို
မတွေ့လျှင် SQLite က ဖိုင်ကို database အစစ် အဖြစ် မဖွင့်ပါ။

```text
+--------+---------------------------+
| offset | field                     |
+--------+---------------------------+
| 0      | magic "SQLite format 3"   |
| 16     | page size (4096)          |
| 18     | write version (1)         |
| 19     | read version (1)          |
| 21     | max payload fraction (64) |
| 22     | min payload fraction (32) |
| 23     | leaf payload fraction (32)|
| 28     | page count (4)            |
| 56     | text encoding (1 = UTF-8) |
| 60     | user_version              |
| 68     | application_id            |
+--------+---------------------------+
```

**Figure 6 — database ဖိုင်၏ ပထမ 100 byte header အတွင်း အချက်အလက် အစီအစဉ်**

ပုံရှင်းလင်းချက်။ ပုံသည် ဖိုင်၏ ပထမ ဘိုက်များကို ဇယားအဖြစ် ပြသည်။
ဘယ်ဘက် column သည် offset ဖြစ်ပြီး ညာဘက် column သည် ထို နေရာတွင်
ရှိသည့် အချက်အလက် ဖြစ်သည်။ Offset 0 တွင် magic string ရှိသည်။
Offset 16 တွင် page အရွယ်ကို 2 byte ဖြင့် သိမ်းသည်။ Offset 18 နှင့်
19 တွင် ရေးသည့် နှင့် ဖတ်သည့် format ဗားရှင်း ရှိသည်။ Offset 21, 22, 23
တွင် page တစ်ခုအတွင်း data ထည့်နိုင်သည့် အချိုးများ ရှိသည်။ Offset 28
တွင် ဖိုင်၏ page အရေအတွက် ရှိသည်။ Offset 56 တွင် စာသား encoding ရှိပြီး
`1` သည် UTF-8 ဖြစ်သည်။ Offset 60 တွင် `user_version` ရှိသဖြင့်
application က မိမိ၏ schema ဗားရှင်းကို ထို နေရာတွင် သိမ်းနိုင်သည်။
Offset 68 တွင် `application_id` ရှိသည်။ ဤ ဇယားကို ဖတ်တတ်လျှင်
ဖိုင် တစ်ခုသည် SQLite database ဟုတ်မဟုတ် ကို code ဖြင့် စစ်နိုင်သည်။

Page အရေအတွက်သည် row ဖျက်လျှင် ချက်ချင်း မလျော့ပါ။ ထို page များကို
`freelist` ထဲသို့ ထည့်ပြီး နောက် `INSERT` အတွက် ပြန်သုံးသည်။
`PRAGMA freelist_count` က ထို အရေအတွက်ကို ပြသည်။ `VACUUM` သည် ဖိုင်ကို
အသစ် ပြန်တည်ဆောက်ပြီး လွတ်နေသည့် page များကို ဖယ်ရှားသဖြင့်
ဖိုင် သေးလာသည်။ ထို လုပ်ဆောင်ချက်သည် ဖိုင်တစ်ခုလုံးကို ပြန်ရေးသဖြင့်
အချိန်နှင့် disk နေရာ နှစ်ဆ လိုသည်။

### ၅.၂ journal mode နှင့် WAL

| Mode | ဖိုင် | အကျိုးအမြတ် | အကျိုးနည်း |
|---|---|---|---|
| `delete` (default) | `-journal` | ရိုးရှင်း၊ သဟဇာတ အကောင်းဆုံး | commit တစ်ကြိမ်စီတွင် ဖိုင် ဖျက်ရသည် |
| `truncate` | `-journal` | ဖိုင် ဖျက်ခြင်း မလို | အချို့ filesystem တွင် မြန်သည် |
| `persist` | `-journal` | ဖိုင် ပြန်သုံး | ဖိုင် အရွယ် ကြီးနေသည် |
| `wal` | `-wal`, `-shm` | ဖတ်မှု က ရေးမှုကို မပိတ်ဆို့ | ဖိုင် ၂ ခု ပိုသည် |
| `memory` | မရှိ | အမြန်ဆုံး | crash ဖြစ်လျှင် ပျက်စီးနိုင် |

`PRAGMA journal_mode=<mode>` သည် ပြောင်းလဲမှု အောင်မြင်လျှင် mode အသစ်ကို
ပြန်ပေးပြီး မအောင်မြင်လျှင် မူလ mode ကို ပြန်ပေးသဖြင့် ရလဒ်ကို စစ်ရသည်။

`wal` mode တွင် ဖတ်သူသည် ရေးနေသည့် အချိန်တွင်ပင် ဖတ်နိုင်သည်။
ထို အချက်သည် web application အတွက် အလွန် အသုံးဝင်သည်။

```mermaid
sequenceDiagram
    participant W as ရေးသူ connection
    participant DB as database ဖိုင်
    participant R as ဖတ်သူ connection
    W->>DB: PRAGMA journal_mode=WAL
    W->>DB: BEGIN IMMEDIATE
    W->>DB: INSERT (page အသစ်ကို -wal တွင် ရေး)
    R->>DB: SELECT
    DB-->>R: မူလ snapshot ကို ပြန်
    W->>DB: COMMIT
    R->>DB: SELECT
    DB-->>R: snapshot အသစ် ကို ပြန်
```

**Figure 7 — WAL mode တွင် ရေးသူ နှင့် ဖတ်သူ တစ်ပြိုင်နက် အလုပ်လုပ်ပုံ**

ပုံရှင်းလင်းချက်။ ပုံတွင် connection နှစ်ခု နှင့် database ဖိုင် တစ်ခု
ပါသည်။ ရေးသူက `PRAGMA journal_mode=WAL` ဖြင့် mode ကို ပြောင်းသည်။
ထို့နောက် `BEGIN IMMEDIATE` ဖြင့် ရေးမှု စတင်ပြီး `INSERT` လုပ်သည်။
ထို အချိန်တွင် ပြောင်းလဲမှုကို မူလ ဖိုင်ထဲ မရေးသေးဘဲ `-wal` ဖိုင်ထဲ
ရေးသည်။ ဖတ်သူက `SELECT` လုပ်သည့်အခါ မူလ snapshot ကို ရသဖြင့်
ရေးမှု မပြီးသေးသည့် data ကို မမြင်ရပါ။ `COMMIT` ပြီးနောက် ဖတ်သူ
ထပ်မေးလျှင် snapshot အသစ်ကို ရသည်။ ဖတ်သူသည် ရေးသူကို စောင့်စရာ
မလိုသည်ကို သတိထားရသည်။ Rollback journal mode တွင် ရေးနေစဉ် ဖတ်လျှင်
စောင့်ရသည်။ ထို ကွာခြားချက်သည် WAL ၏ အဓိက အကျိုးအမြတ် ဖြစ်သည်။

```python
import sqlite3, os

path = "wal_files.db"
for suffix in ("", "-journal", "-wal", "-shm"):
    if os.path.exists(path + suffix):
        os.remove(path + suffix)

conn = sqlite3.connect(path)
conn.execute("CREATE TABLE t (v TEXT)")
conn.commit()
conn.execute("BEGIN")
conn.execute("INSERT INTO t VALUES ('a')")
print(sorted(f for f in os.listdir(".") if f.startswith("wal_files")))
# → ['wal_files.db', 'wal_files.db-journal']

conn.commit()
conn.execute("PRAGMA journal_mode=wal")
conn.execute("INSERT INTO t VALUES ('b')")
print(sorted(f for f in os.listdir(".") if f.startswith("wal_files")))
# → ['wal_files.db', 'wal_files.db-shm', 'wal_files.db-wal']

conn.close()
print(sorted(f for f in os.listdir(".") if f.startswith("wal_files")))
# → ['wal_files.db']
for suffix in ("", "-journal", "-wal", "-shm"):
    if os.path.exists(path + suffix):
        os.remove(path + suffix)
```

Rollback journal mode တွင် ရေးမှု စဉ်အတွင်း `-journal` ဖိုင် ပေါ်လာပြီး
`commit` ပြီးနောက် ပျောက်သည်။ WAL mode တွင် `-wal` နှင့် `-shm` ဖိုင်
နှစ်ခု ရှိနေပြီး connection ပိတ်သည့်အခါ ပျောက်သည်။ `-wal` ဖိုင်ကို
ဖျက်လိုက်လျှင် commit ပြီးသော data ပျောက်နိုင်သဖြင့် backup လုပ်သည့်အခါ
ဖိုင် သုံးခုလုံးကို တစ်ပြိုင်နက် ကူးရသည်။ သို့မဟုတ် `Connection.backup()`
ကို သုံးရသည်။

```python
import sqlite3, os

src_path, dst_path = "src.db", "dst.db"
for path in (src_path, dst_path):
    if os.path.exists(path):
        os.remove(path)

src = sqlite3.connect(src_path)
src.execute("CREATE TABLE t (v TEXT)")
src.executemany("INSERT INTO t VALUES (?)", [("a",), ("b",)])
src.commit()

dst = sqlite3.connect(dst_path)
src.backup(dst)
print(dst.execute("SELECT COUNT(*) FROM t").fetchone())
# → (2,)
dst.close(); src.close()
for path in (src_path, dst_path):
    os.remove(path)
```

`backup()` သည် ဖိုင် တစ်ခုမှ တစ်ခုသို့ page အဆင့်တွင် ကူးပြီး ကူးနေစဉ်
ရေးမှု ရှိလျှင်လည် ရပ်တန့်စရာ မလိုပါ။ ဤ module ၏ စမ်းသပ်မှုတွင်
`:memory:` connection ကို အရင်းအမြစ်အဖြစ် သုံးလျှင် `backup()` သည်
မပြန်လာသည်ကို တွေ့ရသည်။ ထို့ကြောင့် `:memory:` database ကို သိမ်းလိုလျှင်
`iterdump()` ဖြင့် SQL စာသား ထုတ်ပြီး ဖိုင်တွင် ရေးသင့်သည်။ `iterdump()`
သည် `BEGIN TRANSACTION;`၊ `CREATE TABLE`၊ `INSERT` နှင့် `COMMIT;`
လိုင်းများကို အစဉ်လိုက် ထုတ်ပေးပြီး ထို စာသားကို `executescript()` ဖြင့်
ပြန်ဖွင့်နိုင်သည်။

### ၅.၃ `sqlite3` module ၏ အတွင်းပိုင်း

Default အားဖြင့် `isolation_level` သည် `''` ဖြစ်ပြီး `INSERT`, `UPDATE`,
`DELETE` မတိုင်မီ `BEGIN` ကို module က အလိုအလျောက် ပို့သည်။ `SELECT`
နှင့် `CREATE TABLE` အတွက် မပို့ပါ။

```python
import sqlite3

conn = sqlite3.connect(":memory:")
print(repr(conn.isolation_level), conn.autocommit, conn.in_transaction)
# → '' -1 False

conn.execute("CREATE TABLE t (v TEXT)")
print(conn.in_transaction)
# → False

conn.execute("INSERT INTO t VALUES ('a')")
print(conn.in_transaction)
# → True

conn.commit()
print(conn.in_transaction)
# → False
```

`autocommit` က `-1` ဖြစ်သည်။ `-1` သည် `LEGACY_TRANSACTION_CONTROL` ဖြစ်ပြီး
ယခင်ဗားရှင်းများ၏ အပြုအမူကို ထိန်းထားခြင်း ဖြစ်သည်။ Python 3.12 တွင်
`autocommit=True` ကို ပေးနိုင်ပြီး ထို အခြေအနေတွင် module က `BEGIN` ကို
လုံးဝ မပို့ပါ။ Statement တစ်ခုစီသည် ကိုယ်ပိုင် transaction ဖြစ်သဖြင့်
`INSERT` ပြီးနောက်လည် `in_transaction` သည် `False` ဖြစ်နေပြီး row ကို
ချက်ချင်း ဖတ်နိုင်သည်။

`execute()` ကို တူညီသည့် SQL ဖြင့် ထပ်ခါ ခေါ်တိုင်း module သည် prepare
လုပ်ထားသည့် statement ကို ပြန်သုံးသည်။ Default အားဖြင့် statement 128 ခုအထိ
cache လုပ်သဖြင့် loop ထဲတွင် တူညီသည့် SQL ကို ထပ်ခေါ်ခြင်းသည် SQL စာသား
အသစ် တည်ဆောက်ခြင်းထက် မြန်သည်။

Python 3.12 မှစပြီး `datetime` အတွက် default adapter နှင့် converter ကို
deprecate လုပ်ထားသဖြင့် DeprecationWarning ထွက်သည်။ ထို့ကြောင့်
ISO 8601 စာသား (`YYYY-MM-DD HH:MM:SS`) အဖြစ် ကိုယ်တိုင် ပြောင်းပြီး
သိမ်းသင့်သည်။ ထို အခါ `typeof(at)` သည် `'text'` ဖြစ်ပြီး ဂဏန်း column များ
အတွက် `typeof` သည် `'integer'` သို့မဟုတ် `'real'` ဖြစ်သည်။ ထို ပုံစံသည်
အက္ခရာ အစီအစဉ် နှင့် အချိန် အစီအစဉ် တူညီသဖြင့် `WHERE at >= ? AND at < ?`
ဖြင့် အချိန် အတိုင်းအတာ ရှာနိုင်သည်။

Default အားဖြင့် row တစ်ခုသည် tuple ဖြစ်သည်။ `sqlite3.Row` ကို
သတ်မှတ်လျှင် column အမည်ဖြင့် ဖတ်နိုင်သည်။

```python
import sqlite3

conn = sqlite3.connect(":memory:")
conn.row_factory = sqlite3.Row
conn.execute("CREATE TABLE p (id INTEGER PRIMARY KEY, name TEXT, city TEXT)")
conn.executemany("INSERT INTO p (name, city) VALUES (?, ?)",
                 [("Ann", "Yangon"), ("Bo", "Mandalay")])

row = conn.execute("SELECT id, name FROM p ORDER BY id").fetchone()
print(row["name"], row[0])
# → Ann 1
print(tuple(row), dict(row))
# → (1, 'Ann') {'id': 1, 'name': 'Ann'}
print(row.keys())
# → ['id', 'name']
```

`sqlite3.Row` သည် tuple ကဲ့သို့ index ဖြင့်လည် ဖတ်နိုင်ပြီး column အမည်ဖြင့်လည်
ဖတ်နိုင်သည်။ `dict(row)` ဖြင့် dict အဖြစ် ပြောင်းနိုင်သည်။ ထို ပုံစံသည်
`row[2]` ကဲ့သို့ နံပါတ်ဖြင့် ဖတ်ခြင်းထက် ဖတ်ရ လွယ်သည်။

`sqlite3` module သည် thread-safe အဆင့် 3 (serialized) ဖြစ်သည်။ သို့သော်
connection object တစ်ခုကို ဖန်တီးခဲ့သည့် thread မှသာ သုံးနိုင်သည်။
အခြား thread မှ သုံးလျှင် `ProgrammingError` ဖြစ်သည်။ ထို ကန့်သတ်ချက်ကို
ဖျက်လိုလျှင် `check_same_thread=False` ကို ပေးနိုင်သော်လည်း ထို
အခြေအနေတွင် ကိုယ်တိုင် lock ထားရသည်။ ပိုမို ကောင်းသည့် နည်းလမ်းမှာ
thread တစ်ခုစီအတွက် connection တစ်ခုစီ ဖွင့်ခြင်း ဖြစ်သည်။

Connection ပိတ်ပြီးနောက် cursor ကို သုံးလျှင် `ProgrammingError: Cannot
operate on a closed database.` ထွက်သည်။ ထို အမှားသည် cursor မဟုတ်ဘဲ
connection ပိတ်ထားခြင်းကို ညွှန်းသည်။

### ၅.၄ အချိန် နှင့် memory တိုင်းတာခြင်း

အောက်ပါ စမ်းသပ်မှုသည် row 2000 ခု ထည့်သည့် နည်းလမ်း သုံးမျိုးကို
ဖိုင် database တွင် နှိုင်းယှဉ်သည်။ `synchronous=FULL` သည် default ဖြစ်ပြီး
commit တစ်ကြိမ်စီတွင် disk သို့ အမှန် ရေးရန် စောင့်သည်။

| နည်းလမ်း | `synchronous=FULL` | `synchronous=OFF` |
|---|---|---|
| row တစ်ခုစီတွင် `commit()` | 3549 ms | 122 ms |
| transaction တစ်ခုတည်း၊ loop ဖြင့် `execute()` | 5.2 ms | 2.7 ms |
| transaction တစ်ခုတည်း၊ `executemany()` | 4.1 ms | 1.9 ms |

ဤ ဂဏန်းများသည် ဤ machine တွင် Python 3.12 ဖြင့် တိုင်းထားသည့် ရလဒ်
ဖြစ်သည်။ ဂဏန်း အတိအကျသည် hardware နှင့် filesystem အလိုက် ကွာမည်။
သို့သော် အချိုးသည် အလွန် ကြီးသည် — row တစ်ခုစီ `commit()` လုပ်ခြင်းသည်
transaction တစ်ခုတည်းဖြင့် ထည့်ခြင်းထက် အဆ ၇၀၀ ခန့် နှေးသည်။
အကြောင်းမှာ commit တစ်ကြိမ်စီတွင် journal ဖိုင် ရေးခြင်း၊ `fsync`
ခေါ်ခြင်း နှင့် ဖိုင် ပိတ်ခြင်း ပါဝင်သောကြောင့် ဖြစ်သည်။
`executemany()` သည် loop ထက် အနည်းငယ် မြန်သည် — statement ကို တစ်ကြိမ်သာ
prepare လုပ်ပြီး row တစ်ခုစီအတွက် ပြန်သုံးသောကြောင့် ဖြစ်သည်။

Memory ကို `tracemalloc` ဖြင့် တိုင်းနိုင်သည်။

```python
import sqlite3, tracemalloc

conn = sqlite3.connect(":memory:")
conn.execute("CREATE TABLE t (id INTEGER PRIMARY KEY, s TEXT)")
conn.executemany("INSERT INTO t (s) VALUES (?)", [(f"payload-{i:05d}",) for i in range(20000)])

tracemalloc.start()
rows = conn.execute("SELECT s FROM t").fetchall()
_, peak_all = tracemalloc.get_traced_memory()
tracemalloc.stop()
print(len(rows), round(peak_all / 1024))
# → 20000 2068

tracemalloc.start()
count = 0
for row in conn.execute("SELECT s FROM t"):
    count += 1
_, peak_iter = tracemalloc.get_traced_memory()
tracemalloc.stop()
print(count, round(peak_iter / 1024))
# → 20000 0
```

Row 20000 ခုအတွက် `fetchall()` သည် peak 2068 KiB ခန့် ယူသည်။ Iterate လုပ်သည့်
နည်းလမ်းတွင် peak သည် 1 KiB အောက် ဖြစ်သဖြင့် 0 ဟု ပြသည်။ Row တစ်ခုစီ၏
အရွယ်သည် သေးငယ်သော်လည်း အရေအတွက် များလာလျှင် memory ပြဿနာ
ဖြစ်လာသဖြင့် export လုပ်သည့် code တွင် `fetchall()` ကို မသုံးဘဲ
iterate လုပ်သင့်သည်။

### ၅.၅ လက်တွေ့ production ပုံစံ

Application တွင် database code ကို နေရာအနှံ့ မရေးသင့်ပါ။ Connection ဖွင့်ခြင်း၊
commit လုပ်ခြင်း၊ ပိတ်ခြင်းတို့ကို နေရာတစ်ခုတည်းတွင် ထားသင့်သည်။

```python
import sqlite3


class Repo:
    def __init__(self, path=":memory:"):
        self.conn = sqlite3.connect(path)
        self.conn.row_factory = sqlite3.Row
        self.conn.execute("PRAGMA foreign_keys = ON")
        self.conn.executescript("""
            CREATE TABLE IF NOT EXISTS task (
                id    INTEGER PRIMARY KEY,
                title TEXT NOT NULL UNIQUE,
                done  INTEGER NOT NULL DEFAULT 0 CHECK (done IN (0, 1))
            );
        """)
        self.conn.commit()

    def __enter__(self):
        return self

    def __exit__(self, exc_type, exc, tb):
        if exc_type is None:
            self.conn.commit()
        else:
            self.conn.rollback()
        self.conn.close()
        return False

    def add(self, title):
        cur = self.conn.execute("INSERT INTO task (title) VALUES (?)", (title,))
        return cur.lastrowid

    def finish(self, task_id):
        cur = self.conn.execute("UPDATE task SET done = 1 WHERE id = ?", (task_id,))
        return cur.rowcount

    def pending(self):
        sql = "SELECT id, title FROM task WHERE done = 0 ORDER BY id"
        return [dict(row) for row in self.conn.execute(sql)]


with Repo() as repo:
    first = repo.add("write schema")
    second = repo.add("add index")
    print(first, second)                       # → 1 2
    print(repo.finish(second))                 # → 1
    print(repo.pending())                      # → [{'id': 1, 'title': 'write schema'}]
    try:
        repo.add("write schema")
    except sqlite3.IntegrityError as exc:
        print(type(exc).__name__, exc)
        # → IntegrityError UNIQUE constraint failed: task.title
```

ဤ class တွင် အချက် လေးခု သတိထားရသည်။ ပထမ — `__exit__` က exception
ရှိမရှိ အလိုက် commit သို့မဟုတ် rollback ကို ရွေးသဖြင့် ခေါ်သည့် နေရာတွင်
`try/except` မလိုဘဲ ရေးမှု တစ်စုလုံး အောင်မြင်သည် သို့မဟုတ် ပျက်ပြယ်သည်။
ဒုတိယ — `PRAGMA foreign_keys` ကို connection ဖွင့်သည့် နေရာတစ်ခုတည်းတွင်
ထားသည်။ တတိယ — `row_factory` ကို `Row` သတ်မှတ်ထားသဖြင့် column အမည်ဖြင့်
ဖတ်နိုင်သည်။ စတုတ္ထ — `CREATE TABLE IF NOT EXISTS` ကို သုံးသဖြင့်
နှစ်ကြိမ် run လျှင် အမှား မထွက်ပါ။

Production တွင် ထပ်ဆောင်း လိုအပ်သည့် အချက်များ ရှိသည် — ဖိုင် database
အတွက် `PRAGMA journal_mode=WAL` ကို တစ်ကြိမ် သတ်မှတ်ရသည်၊
`PRAGMA synchronous=NORMAL` သည် WAL နှင့် တွဲသုံးလျှင် လုံခြုံမှုကို
များစွာ မလျှော့ဘဲ အမြန်နှုန်း ရသည်၊ `timeout` ကို သတ်မှတ်ပြီး
`database is locked` အတွက် ပြန်ကြိုးစားမှု (retry) ကို ထည့်ရသည်။

## ၆။ နှိုင်းယှဉ်ဇယား

| အချက် | `:memory:` | ဖိုင် database |
|---|---|---|
| တည်ရှိမှု | process နှင့် အတူ | disk ပေါ်တွင် |
| connection နှစ်ခု | database နှစ်ခု | database တစ်ခုကို မျှဝေ |
| အမြန်နှုန်း | အလွန် မြန် | disk ပေါ်မူတည် |
| Process ပြန်စ | ပျောက် | ကျန် |
| Backup | `iterdump()` | `backup()` |

| Method | ပြန်ပေးသည့် အမျိုးအစား | ဘယ်အခါ |
|---|---|---|
| `fetchone()` | tuple တစ်ခု သို့မဟုတ် `None` | row တစ်ခုတည်း |
| `fetchmany(n)` | tuple များ၏ list | အပိုင်းလိုက် |
| `fetchall()` | tuple များ၏ list | row နည်းလျှင် |
| `for row in cur` | tuple တစ်ခုစီ | row များလျှင် |
| `cur.rowcount` | ပြောင်းလဲသည့် row အရေအတွက် | `UPDATE` / `DELETE` |
| `cur.lastrowid` | နောက်ဆုံး id | `INSERT` |

| transaction ပုံစံ | commit | rollback | ဘယ်အခါ |
|---|---|---|---|
| `with conn:` | block ပြီးလျှင် အလိုအလျောက် | exception ဖြစ်လျှင် | သာမန် application code |
| `isolation_level=None` | ကိုယ်တိုင် `COMMIT` | ကိုယ်တိုင် `ROLLBACK` | lock ကို အတိအကျ ထိန်းလိုလျှင် |
| `autocommit=True` | statement တစ်ခုစီ | မရှိ | ဖတ်ရုံသာ လုပ်သည့် code |

| အချက် | SQLite | PostgreSQL / MySQL |
|---|---|---|
| တပ်ဆင်မှု | မလို | server တစ်ခု လို |
| တစ်ပြိုင်နက် ရေးသူ | တစ်ဦး | များစွာ |
| သင့်တော်သည့် နေရာ | desktop app၊ prototype | web service၊ အဖွဲ့ |

`OperationalError` သည် SQL မှားခြင်း၊ table မရှိခြင်း နှင့် lock အတွက်
ဖြစ်သည်။ `IntegrityError` သည် constraint ချိုးဖောက်မှုအတွက် ဖြစ်သည်။
`ProgrammingError` သည် API ကို မှားသုံးခြင်း — ဥပမာ binding အရေအတွက်
မကိုက်ခြင်း — အတွက် ဖြစ်သည်။ ထို သုံးမျိုးသည် `DatabaseError` ၏
အောက်တွင် ရှိသည်။ `IntegrityError` ကို အသုံးပြုသူအား "ဤ အမည် ရှိပြီး"
ဟု ပြန်ပြောရန် သုံးပြီး `OperationalError` ကို log ရေးပြီး ပြန်ကြိုးစားရန်
သုံးသည်။

## ၇။ မည်သည့် အဆင့်ကို ဘယ်အချိန် သုံးရမည်

- **Application တစ်ခု ရေးသည့်အခါ** — အဆင့် ၁ ၏ စိတ်ပုံ နှင့် အဆင့် ၂ ၏ CRUD၊
  parameterized query၊ `with conn:` ကို သုံးပါ။ `commit()` ကို အမြဲ ခေါ်ပါ။
- **ရလဒ် မကိုက်သည့်အခါ** — အဆင့် ၃ ၏ `NULL` အပိုင်းကို ပထမ ဖတ်ပါ။
  အမှား အများစုသည် `NULL` သို့မဟုတ် အမျိုးအစား ကြောင့် ဖြစ်သည်။
- **နှေးသည့် query ရှိသည့်အခါ** — `EXPLAIN QUERY PLAN` ကို run ပြီး `SCAN`
  ကို ရှာပါ။ ထို့နောက် index ထည့်ပါ။
- **`database is locked` ဖြစ်သည့်အခါ** — အဆင့် ၃ ၏ lock အပိုင်း နှင့်
  အဆင့် ၄ ၏ WAL အပိုင်းကို ဖတ်ပါ။
- **အဖွဲ့ သုံးမည့် service ဖြစ်လျှင်** — SQLite သည် မသင့်တော်နိုင်သဖြင့်
  server database သို့ ပြောင်းရန် စဉ်းစားပါ။

## ၈။ အမှားများ နှင့် သတိပြုရန်

**commit မေ့ခြင်း** — `INSERT` ပြီးနောက် `commit()` မခေါ်ဘဲ `close()` လုပ်လျှင်
data မကျန်ရှိပါ။ `:memory:` database တွင် connection ပိတ်သည်နှင့် database
တစ်ခုလုံး ပျောက်သည်။ ဖိုင် database တွင် အခြား connection က မမြင်နိုင်ဘဲ
ပိတ်သည့်အခါ ပျက်ပြယ်သည်။

**ပိတ်ထားသည့် database ကို ဆက်သုံးခြင်း** — `close()` ပြီးနောက် cursor ကို
ဆက်သုံးလျှင် အောက်ပါ အမှား ထွက်သည်။

```python
import sqlite3

conn = sqlite3.connect(":memory:")
cur = conn.cursor()
conn.close()
try:
    cur.execute("SELECT 1")
except sqlite3.ProgrammingError as exc:
    print(type(exc).__name__, exc)
# → ProgrammingError Cannot operate on a closed database.
```

**`fetchall()` ကို နှစ်ကြိမ် ခေါ်ခြင်း** — ပထမ `fetchall()` သည် ရလဒ် အားလုံးကို
ယူသွားသဖြင့် ဒုတိယ အကြိမ်တွင် list အလွတ် ရရှိသည်။

**`WHERE` မပါသည့် `UPDATE` / `DELETE`** — row အားလုံး ပြောင်းလဲခံရသည်
သို့မဟုတ် ပျောက်သည်။ မရေးမီ `WHERE` ကို စစ်ပြီး `rowcount` ဖြင့်
အတည်ပြုရသည်။

**SQL injection** — f-string သို့မဟုတ် `%` ဖြင့် SQL ကို ပေါင်းခြင်းသည်
အကြီးမားဆုံး လုံခြုံရေး အားနည်းချက် ဖြစ်သည်။ အသုံးပြုသူ ထည့်သည့်
တန်ဖိုး တိုင်းကို `?` ဖြင့်သာ ပို့ရသည်။

**Column အမျိုးအစား** — SQLite သည် အမျိုးအစား စစ်ဆေးမှုတွင် ပျော့ပျောင်းသည်။
`TEXT` column တွင် ဂဏန်း ထည့်လျှင်ပင် လက်ခံသည်။ ထို့ကြောင့် အမျိုးအစား
မှန်ကန်မှုကို application အဆင့်တွင်ပါ စစ်ရသည်။

**`rowcount` ကို `SELECT` ပြီးနောက် မယုံခြင်း** — `SELECT` နှင့်
`CREATE TABLE` အတွက် `rowcount` သည် `-1` ဖြစ်သည်။ "row ရှိမရှိ" ကို
`fetchone() is None` သို့မဟုတ် `COUNT(*)` ဖြင့် စစ်ရသည်။

**`ORDER BY` မပါဘဲ အစီအစဉ်ကို ယုံခြင်း** — ယခု မှန်နေသည်မှာ index အခြေအနေ
ကြောင့် ဖြစ်နိုင်ပြီး index တစ်ခု ထည့်သည့်အခါ ပြောင်းသွားနိုင်သည်။

**`PRAGMA foreign_keys` ကို မဖွင့်ခြင်း** — SQLite တွင် foreign key ကို
default အားဖြင့် မစစ်ပါ။

```python
import sqlite3

conn = sqlite3.connect(":memory:")
print(conn.execute("PRAGMA foreign_keys").fetchone())
# → (0,)
conn.execute("PRAGMA foreign_keys = ON")
print(conn.execute("PRAGMA foreign_keys").fetchone())
# → (1,)
```

**`None` ကို SQL စာသားထဲ ပေါင်းခြင်း** — f-string ဖြင့် `None` ကို ပေါင်းလျှင်
စာသား `None` ဖြစ်သွားပြီး syntax error ဖြစ်သည်။ `?` ဖြင့် ပို့လျှင် `NULL`
အဖြစ် မှန်ကန်စွာ ရောက်သည်။

## ၉။ ကိုယ်တိုင် စစ်ဆေးရန် မေးခွန်း

**၁။ (Beginner) `connection` နှင့် `cursor` ၏ တာဝန် ကွာခြားချက်ကို ဖော်ပြပါ။**
connection သည် ချိတ်ဆက်မှုကို ကိုယ်စားပြုပြီး `commit()`/`rollback()` ကို
ပိုင်ဆိုင်သည်။ cursor သည် SQL ပို့ပြီး ရလဒ် ယူသည်။

**၂။ (Beginner) `INSERT` ပြီးနောက် `commit()` မခေါ်လျှင် ဘာဖြစ်မည်နည်း။**
ပြောင်းလဲမှုသည် မတည်မြဲပါ။ connection ပိတ်သည်နှင့် ပျက်ပြယ်ပြီး
အခြား connection မှ မမြင်နိုင်ပါ။

**၃။ (Beginner) `fetchone()` နှင့် `fetchall()` ကို ဘယ်အခါ သုံးသင့်သနည်း။**
Row တစ်ခုတည်း လိုလျှင် `fetchone()`၊ အားလုံး လိုလျှင် `fetchall()`။
Row များလွန်းလျှင် `fetchall()` သည် memory များစွာ ယူသည်။

**၄။ (Core) `?` placeholder သည် SQL injection ကို ဘယ်လို ကာကွယ်သနည်း။**
Parameter ကို SQL စာသား အဖြစ် မပေါင်းထည့်ဘဲ တန်ဖိုး အဖြစ် သီးခြား
ပို့သောကြောင့် ထည့်လိုက်သည့် စာသားသည် statement ၏ ဖွဲ့စည်းပုံကို
မပြောင်းလဲနိုင်ပါ။

**၅။ (Core) `GROUP BY department` နှင့် `COUNT(*)` ကို တွဲသုံးလျှင် ဘာရမည်နည်း။**
ဌာန တစ်ခုစီတွင် ရှိသည့် row အရေအတွက် ကို အုပ်စု တစ်ခုစီအတွက်
သီးခြား ရရှိသည်။

**၆။ (Core) `with conn:` တွင် exception ဖြစ်လျှင် ဘာဖြစ်သနည်း။**
Block ၏ ရေးမှု အားလုံး `rollback()` ဖြစ်ပြီး မူလ အခြေအနေသို့ ပြန်ရောက်သည်။
Connection ကိုမူ မပိတ်ပါ။

**၇။ (Advanced) `age = NULL` နှင့် `age IS NULL` မည်သို့ ကွာသနည်း။**
`age = NULL` သည် `UNKNOWN` ဖြစ်သဖြင့် row တစ်ခုမျှ မရသည်။
`age IS NULL` သည် တန်ဖိုး မရှိသည့် row များကို မှန်ကန်စွာ ရသည်။

**၈။ (Advanced) Index တစ်ခု ထည့်လျှင် ဘာအကျိုးနှင့် ဘာအကျိုးနည်းရှိသနည်း။**
ဖတ်မှု မြန်လာပြီး `SCAN` သည် `SEARCH` ဖြစ်လာသည်။ သို့သော် ရေးမှု တစ်ခုစီတွင်
index ကိုပါ ပြင်ရသဖြင့် ရေးမှု နှေးလာပြီး ဖိုင် ကြီးလာသည်။

**၉။ (Expert) `commit()` တစ်ကြိမ်စီ ခေါ်ခြင်းသည် အဘယ်ကြောင့် နှေးသနည်း။**
Commit တစ်ကြိမ်စီတွင် journal ဖိုင် ရေးခြင်း၊ `fsync` ဖြင့် disk သို့
အမှန် ရေးရန် စောင့်ခြင်း နှင့် ဖိုင် ပိတ်ခြင်း ပါဝင်သဖြင့် disk ၏
အမြန်နှုန်းဖြင့် ကန့်သတ်ခံရသည်။

**၁၀။ (Expert) `-wal` ဖိုင်ကို ဖျက်လိုက်လျှင် ဘာဖြစ်နိုင်သနည်း။**
WAL mode တွင် commit ပြီးသော ပြောင်းလဲမှု အချို့သည် `-wal` ဖိုင်ထဲတွင်သာ
ရှိသေးသဖြင့် ထို data ပျောက်နိုင်သည်။ ထို့ကြောင့် backup တွင် ဖိုင်
သုံးခုလုံးကို တစ်စုတည်း ကူးရသည်။

## ၁၀။ အနှစ်ချုပ်

- Relational table သည် row နှင့် column ဖြင့် ဖွဲ့စည်းသည်။ Column တစ်ခုစီတွင်
  အမျိုးအစား ရှိပြီး primary key က row တစ်ခုစီကို ထူးခြားစေသည်။
- connection က ချိတ်ဆက်မှု နှင့် transaction ကို ကိုင်သည်။ cursor က SQL ပို့ပြီး
  ရလဒ် ယူသည်။
- CRUD သည် `CREATE`, `INSERT`, `SELECT`, `UPDATE`, `DELETE` ဖြစ်သည်။
  `lastrowid` နှင့် `rowcount` က ရလဒ် အချက်အလက်ကို ပေးသည်။
- Parameter ကို အမြဲ `?` ဖြင့် ပို့ရသည်။ f-string ဖြင့် SQL ပေါင်းခြင်းသည်
  injection ကို ဖွင့်ပေးသည်။
- `with conn:` က အောင်မြင်လျှင် commit၊ exception ဖြစ်လျှင် rollback လုပ်သည်။
- Aggregate query သည် `GROUP BY` နှင့် `COUNT`, `SUM`, `AVG`, `MIN`, `MAX`
  ဖြင့် အနှစ်ချုပ် ရလဒ် ထုတ်ပြီး `NULL` ကို မရေတွက်ပါ။
- `NULL` သည် တန်ဖိုး မဟုတ်ပါ။ `IS NULL` ဖြင့်သာ စစ်နိုင်သည်။
- Index က ဖတ်မှုကို မြန်စေပြီး ရေးမှုကို နှေးစေသည်။ `EXPLAIN QUERY PLAN`
  ဖြင့် အသုံးပြုမှုကို စစ်နိုင်သည်။
- SQLite ဖိုင်သည် 4096 byte page များဖြင့် ဖွဲ့စည်းသည်။ `commit()` သည်
  page cache မှ ဖိုင်သို့ ရေးပြီး `VACUUM` က လွတ်နေသည့် page များကို ဖယ်ရှားသည်။
- WAL mode က ဖတ်သူနှင့် ရေးသူကို တစ်ပြိုင်နက် အလုပ်လုပ်ခွင့် ပြုသည်။
  ရေးမှု အရေအတွက် များလျှင် transaction တစ်ခုတည်းတွင် စုပြီး
  `executemany()` ကို သုံးရသည်။ ကွာခြားချက်သည် အဆ ရာနှင့်ချီ ဖြစ်နိုင်သည်။
