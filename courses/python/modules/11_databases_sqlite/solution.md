# Module 11 — လေ့ကျင့်ခန်း အဖြေများ

## Exercise 1 — Table ဖန်တီးခြင်း နှင့် record စာရင်းသွင်းခြင်း

```python
import sqlite3

conn = sqlite3.connect(":memory:")
cur = conn.cursor()
cur.execute("""
CREATE TABLE books (
    id     INTEGER PRIMARY KEY,
    title  TEXT NOT NULL,
    author TEXT,
    year   INTEGER
)
""")

books = [("Dune", "Frank Herbert", 1965),
         ("Neuromancer", "William Gibson", 1984),
         ("Foundation", "Isaac Asimov", 1951)]
cur.executemany("INSERT INTO books (title, author, year) VALUES (?, ?, ?)", books)
conn.commit()

cur.execute("SELECT COUNT(*) FROM books")
print(cur.fetchone()[0])          # → 3
conn.close()
```

`executemany()` သည် tuple သုံးခုကို statement တစ်ခုတည်းဖြင့် ထည့်သည်။
`id` ကို မပေးထားသောကြောင့် `INTEGER PRIMARY KEY` က ၁, ၂, ၃ ကို
အလိုအလျောက် ပေးသည်။ `commit()` မပါလျှင် connection ပိတ်သည်နှင့်
data ပျောက်သည်။

## Exercise 2 — `WHERE` နှင့် parameterized query

```python
import sqlite3

conn = sqlite3.connect(":memory:")
cur = conn.cursor()
cur.execute("CREATE TABLE books (id INTEGER PRIMARY KEY, title TEXT, author TEXT, year INTEGER)")
cur.executemany("INSERT INTO books (title, author, year) VALUES (?, ?, ?)",
                [("Dune", "Frank Herbert", 1965),
                 ("Neuromancer", "William Gibson", 1984),
                 ("Foundation", "Isaac Asimov", 1951)])
conn.commit()

cur.execute("SELECT title, year FROM books WHERE year > ? ORDER BY year", (1960,))
print(cur.fetchall())
# → [('Dune', 1965), ('Neuromancer', 1984)]

cur.execute("SELECT title FROM books WHERE title = ?", ("Dune",))
print(cur.fetchone())
# → ('Dune',)
```

ခုနှစ်ကို `?` ဖြင့် ပို့သည်။ Parameter သည် tuple ဖြစ်ရမည်။
`(1960,)` တွင် ကော်မာ ပါသည် — မပါလျှင် `1960` သည် int ဖြစ်ပြီး
tuple မဟုတ်သောကြောင့် `ProgrammingError` ထွက်သည်။ `ORDER BY year`
ပါသောကြောင့် ရလဒ် အစီအစဉ်သည် ပုံသေ ဖြစ်သည်။

## Exercise 3 — `UPDATE` နှင့် `rowcount`

```python
cur.execute("UPDATE books SET year = ? WHERE title = ?", (1966, "Dune"))
print(cur.rowcount)               # → 1
conn.commit()

cur.execute("UPDATE books SET year = ? WHERE title = ?", (2000, "Unknown"))
print(cur.rowcount)               # → 0

cur.execute("SELECT year FROM books WHERE title = ?", ("Dune",))
print(cur.fetchone()[0])          # → 1966
```

`rowcount` သည် ပြောင်းလဲခံရသည့် row အရေအတွက်ကို ပြသည်။
မရှိသည့် title အတွက် ၀ ဖြစ်သည်။ ထို အချက်ကို အသုံးပြုပြီး
"ပြောင်းလဲမှု တကယ် ဖြစ်ပါသလား" ကို စစ်နိုင်သည်။

## Exercise 4 — `DELETE` နှင့် ကျန်ရှိသည့် row စစ်ဆေးခြင်း

```python
cur.execute("SELECT COUNT(*) FROM books")
before = cur.fetchone()[0]

cur.execute("DELETE FROM books WHERE title = ?", ("Foundation",))
print(cur.rowcount)               # → 1
conn.commit()

cur.execute("SELECT COUNT(*) FROM books")
print(cur.fetchone()[0] == before - 1)   # → True

cur.execute("SELECT title FROM books WHERE title = ?", ("Foundation",))
print(cur.fetchone())             # → None
```

`WHERE` မပါလျှင် row အားလုံး ဖျက်ခံရမည်။ ထို့ကြောင့် `DELETE`
တွင် `WHERE` ပါမပါ အမြဲ စစ်ရသည်။ ဖျက်ပြီးနောက် `fetchone()` သည်
row မရှိသောကြောင့် `None` ကို ပြန်သည်။ `fetchall()` ဖြစ်လျှင်
`[]` ကို ပြန်မည်။

## Exercise 5 — `GROUP BY` ဖြင့် အနှစ်ချုပ် တွက်ချက်ခြင်း

```python
import sqlite3

conn = sqlite3.connect(":memory:")
cur = conn.cursor()
cur.execute("CREATE TABLE sales (id INTEGER PRIMARY KEY, region TEXT, amount INTEGER)")
cur.executemany("INSERT INTO sales (region, amount) VALUES (?, ?)",
                [("North", 100), ("South", 200), ("North", 150),
                 ("East", 250), ("South", 50)])
conn.commit()

cur.execute("SELECT region, SUM(amount) FROM sales GROUP BY region ORDER BY region")
totals = dict(cur.fetchall())
print(totals)                     # → {'East': 250, 'North': 250, 'South': 250}

cur.execute("SELECT SUM(amount) FROM sales")
print(cur.fetchone()[0])          # → 750
print(sum(totals.values()))       # → 750
```

`GROUP BY region` သည် ဒေသ တစ်ခုစီအလိုက် row များကို စုသည်။
`SUM(amount)` သည် အုပ်စု တစ်ခုစီ၏ ပေါင်းလဒ်ကို တွက်သည်။
`dict(cur.fetchall())` သည် (region, total) tuple များကို dict အဖြစ်
ပြောင်းသည်။ အုပ်စု ပေါင်းလဒ်များ၏ စုစုပေါင်းသည် table တစ်ခုလုံး၏
`SUM` နှင့် ညီရမည်။

## Exercise 6 — SQL injection ကာကွယ်ခြင်း နှင့် `rollback`

```python
import sqlite3

conn = sqlite3.connect(":memory:")
cur = conn.cursor()
cur.execute("CREATE TABLE users (id INTEGER PRIMARY KEY, name TEXT)")
cur.executemany("INSERT INTO users (name) VALUES (?)", [("ann",), ("bob",), ("cid",)])
conn.commit()

attack = "x' OR '1'='1"

cur.execute(f"SELECT COUNT(*) FROM users WHERE name = '{attack}'")
print(cur.fetchone()[0])          # → 3

cur.execute("SELECT COUNT(*) FROM users WHERE name = ?", (attack,))
print(cur.fetchone()[0])          # → 0

with conn:
    cur.execute("INSERT INTO users (name) VALUES (?)", ("eve",))
    conn.rollback()

cur.execute("SELECT COUNT(*) FROM users")
print(cur.fetchone()[0])          # → 3
```

ပထမ query တွင် `'` က string ကို ပိတ်လိုက်ပြီး `OR '1'='1` က
condition အသစ် ဖြစ်လာသည်။ `1=1` သည် အမြဲမှန်သောကြောင့် row
အားလုံး ပြန်လာသည်။ ဒုတိယ query တွင် `?` က တန်ဖိုးကို သီးခြား
ပို့သောကြောင့် စာသား တစ်ခုလုံးကို အမည် အဖြစ်သာ ရှာသည်။
ရလဒ်မှာ ၀ ဖြစ်သည်။ နောက်ဆုံး အပိုင်းတွင် `rollback()` က
"eve" ကို ပယ်ဖျက်သောကြောင့် row အရေအတွက်သည် ၃ တွင် ရှိနေသည်။
