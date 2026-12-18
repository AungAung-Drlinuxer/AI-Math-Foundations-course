# MODULE_SPEC — Python Bootcamp (မြန်မာဘာသာ)

`~/Documents/Python-Bootcamp` ၏ notebook ၄၂ ခုကို module ၁၆ ခုအဖြစ် ဖွဲ့စည်း
ထားသည်။ Module တစ်ခုစီအတွက် `WRITING_RULES.md` ကို အရင် ဖတ်ပြီး ဖိုင် ၅ ခု
ကို သက်ဆိုင်ရာ folder ထဲ ရေးရမည်။ Root file များ၊ အခြား module များကို
မပြင်ရ။

**Source of truth:** သီးခြား ခေါင်းစဉ်တစ်ခုအတွက် ရှင်းလင်းချက်သည်
`~/Documents/Python-Bootcamp/` အတွင်းရှိ သက်ဆိုင်ရာ notebook များနှင့်
ကိုက်ညီရမည်။ ခေါင်းစဉ်အသစ်များ တီထွင်မထည့်ရ — လိုအပ်လျှင် နက်ရှိုင်း
အောင် ရှင်းပြနိုင်သည်။ Output တန်ဖိုးများကို ကိုယ်တိုင် run ပြီး စစ်ရမည်။

| Module | Folder | Source notebooks |
|---|---|---|
| 01 | `modules/01_python_basics/` | `1-Python Basics/1.0-basic.ipynb`, `1.1-Variables.ipynb`, `1.2-Datatypes.ipynb`, `1.3-operators.ipynb` |
| 02 | `modules/02_control_flow/` | `2-Control Flow/Conditionalstatements.ipynb`, `Loops.ipynb` |
| 03 | `modules/03_data_structures/` | `3-Data Structures/3.1-Lists.ipynb`, `3.1.1-ListExamples.ipynb`, `3.2-Tuples.ipynb`, `3.3-Sets.ipynb`, `3.4-Dictionaries.ipynb` |
| 04 | `modules/04_functions/` | `4-Functions/4.1-functions.ipynb`, `4.2-examplesfunctions.ipynb`, `4.3-Lambda.ipynb`, `4.4-Mapsfunction.ipynb`, `4.5-filterfunction.ipynb` |
| 05 | `modules/05_modules_packages/` | `5-Modules/5.1-import.ipynb`, `5.2-Standardlibrary.ipynb` |
| 06 | `modules/06_file_handling/` | `6-File Handling/6.1-fileoperation.ipynb`, `6.2-filepath.ipynb` |
| 07 | `modules/07_exceptions/` | `7-Exception Handling/7.1-exception.ipynb` |
| 08 | `modules/08_classes_objects/` | `8-Class And Objects/8.1-oops.ipynb` … `8.7-OperatorOverloading.ipynb` |
| 09 | `modules/09_advanced_concepts/` | `9-Advance Python Concepts/9.1-Iterators.ipynb`, `9.2-Generators.ipynb`, `9.3-Decorators.ipynb` |
| 10 | `modules/10_data_analysis/` | `10-Data Analysis With Python/10.1-numpy.ipynb` … `10.6-seaborn.ipynb` |
| 11 | `modules/11_databases_sqlite/` | `11-Working With Databases/11.1-sqlite.ipynb` |
| 12 | `modules/12_logging/` | `12-Logging In Python/12.1-logging.ipynb`, `12.2-multiplelogger.ipynb`, `app.py`, `logs/` |
| 13 | `modules/13_flask/` | `13-Flask/flask/*.py`, `templates/` |
| 14 | `modules/14_streamlit/` | `14-Streamlit/streamlit.ipynb`, `app.py`, `widgets.py`, `classification.py` |
| 15 | `modules/15_memory_management/` | `15-Memory Management/memory_manage.ipynb` |
| 16 | `modules/16_concurrency/` | `16-Multithreading and Multiprocessing/*.py` |

---

## 01 — Python အခြေခံ (syntax, variable, datatype, operator)
- indentation ကို block အဖြစ် အသုံးပြုခြင်း၊ code block မှားရင် ဖြစ်သည့်
  IndentationError၊ comment နှင့် `;` မသုံးခြင်း။
- variable binding၊ dynamic typing၊ `type()`၊ multiple assignment၊
  naming convention (snake_case)။
- datatype: int, float, complex, str, bool, None; `int → float → complex`
  promotion; string indexing/slicing၊ immutable ဖြစ်ခြင်း။
- operator: arithmetic, comparison, logical, bitwise, assignment,
  `//` နှင့် `%`, operator precedence။
- Lab: temperature/units converter နှင့် expression evaluator (stdlib only)။

## 02 — Control flow (if/elif/else, loop)
- truthiness၊ `if/elif/else` အစီအစဉ်၊ nested condition၊ ternary။
- `for` နှင့် iterable၊ `range(start, stop, step)`၊ `while` နှင့် loop
  condition၊ `break`/`continue`/`else`၊ nested loop။
- Off-by-one၊ infinite loop၊ loop အတွင်း accumulator သုံးခြင်း။
- Lab: grade classifier၊ FizzBuzz မျိုးဆက်၊ digit sum၊ nested pattern။

## 03 — Data structures (list, tuple, set, dict)
- list: mutability၊ indexing/slicing၊ append/extend/insert/pop/remove၊
  sort/reverse၊ list comprehension၊ nested list။
- tuple: immutability၊ packing/unpacking၊ tuple ကို key အဖြစ် သုံးခြင်း။
- set: uniqueness၊ union/intersection/difference၊ membership speed။
- dict: key/value၊ `get`၊ update၊ iteration (keys/values/items)၊
  dict comprehension၊ nested dict။
- နှိုင်းယှဉ်ဇယား — mutability၊ ordering၊ duplicate၊ lookup complexity။
- Lab: inventory တစ်ခုကို dict ဖြင့် စီမံခြင်း (add/remove/low-stock)။

## 04 — Functions (def, argument, lambda, map/filter)
- `def`၊ parameter/argument၊ return၊ default argument၊ keyword argument။
- `*args`/`**kwargs`၊ scope (local/global)၊ `global` keyword။
- lambda၊ `map()`၊ `filter()`၊ `sorted(key=...)`။
- Docstring နှင့် function ကို သေးငယ်စွာ ခွဲခြင်း။
- Lab: reusable helper ၆ ခု (validation, conversion, aggregation)။

## 05 — Modules နှင့် packages
- `import`၊ `from ... import`၊ `as`၊ module ကို ကိုယ်တိုင် ဖန်တီးခြင်း။
- `__name__ == "__main__"`၊ package (`__init__.py`)။
- standard library: `math`, `random`, `datetime`, `os`, `sys`, `json`,
  `collections`, `itertools`။
- `pip`၊ virtual environment — dependency ကို project အလိုက် ခွဲခြင်း။
- Lab: module နှစ်ခု ဖန်တီးပြီး import လုပ်ခြင်း (temp dir ထဲ)။

## 06 — File handling
- `open()` mode (`r`, `w`, `a`, `r+`, `rb`)၊ encoding သတ်မှတ်ခြင်း။
- `with` context manager နှင့် file ပိတ်ခြင်း၊ `read`/`readline`/`readlines`။
- CSV/JSON ဖတ်ခြင်း (`csv`, `json`)။
- `pathlib.Path`၊ path join၊ exists၊ mkdir၊ filename safe handling။
- Lab: text log ဖိုင်ကို parse လုပ်ပြီး summary ထုတ်ခြင်း (tempfile)။

## 07 — Exception handling
- exception ဆိုသည်မှာ၊ traceback ဖတ်ခြင်း။
- `try/except/else/finally`၊ specific exception ကို ဖမ်းခြင်း။
- `raise`၊ custom exception class၊ exception chaining (`raise ... from`)။
- ဘယ်အခါ ဖမ်းသင့်/မသင့်၊ bare `except` ကို ရှောင်ခြင်း။
- Lab: input validator ကို exception ဖြင့် ကိုင်တွယ်ခြင်း။

## 08 — Classes နှင့် objects (OOP)
- class/instance၊ `__init__`၊ `self`၊ attribute/method။
- inheritance၊ `super()`၊ method overriding။
- polymorphism၊ abstract base class (`abc`)။
- encapsulation (`_`/`__` name mangling)၊ property။
- magic methods (`__str__`, `__repr__`, `__len__`, `__eq__`) နှင့်
  operator overloading (`__add__`)။
- Lab: `BankAccount`/`Library` မျိုး class အစုအဖွဲ့။

## 09 — Advanced concepts (iterator, generator, decorator)
- iterable vs iterator၊ `iter()`/`next()`၊ `StopIteration`။
- generator function (`yield`)၊ memory သက်သာမှု၊ generator expression။
- decorator ဆိုသည်မှာ၊ function ကို argument အဖြစ် ယူခြင်း၊ `functools.wraps`။
- decorator ဖြင့် logging/timing။
- Lab: lazy pipeline (generator) နှင့် timing decorator။

## 10 — Data analysis (NumPy, pandas, viz)
- NumPy ndarray၊ shape/dtype၊ vectorized operation နှင့် broadcasting၊
  Boolean indexing။
- pandas Series/DataFrame၊ `read_csv`၊ `head/info/describe`၊ column select။
- data manipulation: filter၊ `groupby`၊ `agg`၊ `merge`၊ missing value။
- matplotlib line/bar/histogram၊ seaborn distribution/heatmap။
- pandas မရှိလျှင် လက်ဖြင့် (dict + csv + statistics) ဖြင့် ညီမျှသည့်
  တွက်ချက်မှုကို lab တွင် ပြရမည်။
- Lab: CSV ၁ ဖိုင်ကို groupby/mean/max ဖြင့် အနှစ်ချုပ်ခြင်း။

## 11 — Databases (SQLite)
- relational table၊ SQL `CREATE/INSERT/SELECT/UPDATE/DELETE`။
- `sqlite3` module၊ connection/cursor၊ `commit`၊ parameterized query
  (`?`) ဖြင့် SQL injection ကို ကာကွယ်ခြင်း။
- transaction နှင့် rollback။
- Lab: in-memory DB တွင် table ၁ ခု ဖန်တီး၊ CRUD၊ aggregate query။

## 12 — Logging
- `print` နှင့် logging ကွာခြားချက်၊ log level (DEBUG/INFO/WARNING/ERROR/
  CRITICAL)။
- `basicConfig`၊ format/datefmt၊ file handler၊ rotation။
- logger အများအပြား (module အလိုက် `getLogger(__name__)`) နှင့်
  propagation။
- Lab: logger နှစ်ခု + file handler ကို temp dir ထဲ စမ်းသပ်ခြင်း။

## 13 — Flask
- web request → route → response သံသရာ။
- `@app.route`၊ GET/POST၊ `request.form`/`request.json`။
- Jinja template rendering၊ `render_template`။
- JSON API (`jsonify`) နှင့် status code။
- Lab: Flask မရှိလျှင် route logic ကို pure function အဖြစ် စမ်းသပ်ရမည်။

## 14 — Streamlit
- Streamlit ဆိုသည်မှာ၊ script သည် အပေါ်မှ အောက်သို့ တစ်ကြိမ်ချင်း
  run ခြင်း။
- widget (`text_input`, `slider`, `selectbox`, `file_uploader`)။
- layout (`sidebar`, `columns`)၊ chart နှင့် dataframe ပြခြင်း။
- Lab: widget အခြေခံသည့် calculator logic (pure function)။

## 15 — Memory management
- object ၏ lifecycle၊ reference counting၊ `sys.getrefcount`။
- garbage collection (`gc.collect`၊ cyclic reference၊ `gc.garbage`)။
- mutable default argument ကဲ့သို့ ချိတ်ဆက်မှု အန္တရာယ်။
- `tracemalloc` ဖြင့် memory အသုံးပြုမှု ခန့်မှန်းခြင်း။
- Lab: refcount ပြောင်းလဲမှုနှင့် cycle ကို စမ်းသပ်ခြင်း။

## 16 — Multithreading နှင့် multiprocessing
- concurrency vs parallelism၊ thread နှင့် process ၏ ကွာခြားချက်။
- `threading.Thread`၊ `join`၊ `Lock`၊ shared state ၏ အန္တရာယ်။
- I/O-bound (thread သင့်) နှင့် CPU-bound (process သင့်)။
- `multiprocessing.Process`၊ `Pool`၊ `map`။
- GIL ၏ အခန်းကဏ္ဍ။
- Lab: counter race (Lock) နှင့် process pool summation။
