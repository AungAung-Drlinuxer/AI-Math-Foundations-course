# COURSE_OUTLINE — Python Bootcamp (မြန်မာဘာသာ)

မူရင်း `~/Documents/Python-Bootcamp` ၏ section ၁၆ ခု၊ notebook ၄၂ ခုကို module
၁၆ ခုအဖြစ် တစ်လုံးချင်း တစ်လုံးချင်း ပုံဖော်ထားသည်။ ဤစာတမ်းက ဘယ် notebook
က ဘယ် module ထဲ ရောက်သည်ကို အပြည့်အစုံ ပြသည်။

## Section → Module

| # | Source folder | Notebook များ | Module |
|---|---|---|---|
| 1 | `1-Python Basics` | 1.0-basic, 1.1-Variables, 1.2-Datatypes, 1.3-operators | 01_python_basics |
| 2 | `2-Control Flow` | Conditionalstatements, Loops | 02_control_flow |
| 3 | `3-Data Structures` | 3.1-Lists, 3.1.1-ListExamples, 3.2-Tuples, 3.3-Sets, 3.4-Dictionaries | 03_data_structures |
| 4 | `4-Functions` | 4.1-functions, 4.2-examplesfunctions, 4.3-Lambda, 4.4-Mapsfunction, 4.5-filterfunction | 04_functions |
| 5 | `5-Modules` | 5.1-import, 5.2-Standardlibrary | 05_modules_packages |
| 6 | `6-File Handling` | 6.1-fileoperation, 6.2-filepath | 06_file_handling |
| 7 | `7-Exception Handling` | 7.1-exception | 07_exceptions |
| 8 | `8-Class And Objects` | 8.1-oops … 8.7-OperatorOverloading (၇ ခု) | 08_classes_objects |
| 9 | `9-Advance Python Concepts` | 9.1-Iterators, 9.2-Generators, 9.3-Decorators | 09_advanced_concepts |
| 10 | `10-Data Analysis With Python` | 10.1-numpy … 10.6-seaborn (၆ ခု) | 10_data_analysis |
| 11 | `11-Working With Databases` | 11.1-sqlite | 11_databases_sqlite |
| 12 | `12-Logging In Python` | 12.1-logging, 12.2-multiplelogger + `app.py`, `logs/` | 12_logging |
| 13 | `13-Flask` | `flask/*.py`, `templates/` | 13_flask |
| 14 | `14-Streamlit` | streamlit.ipynb, app.py, widgets.py, classification.py | 14_streamlit |
| 15 | `15-Memory Management` | memory_manage.ipynb | 15_memory_management |
| 16 | `16-Multithreading and Multiprocessing` | multi_threading.py, multi_processing.py, advance_*.py, factorial_*.py, webscrapping_*.py | 16_concurrency |

## အစဉ်လိုက် လေ့လာရမည့် အကြောင်းအရာ

### 01 Python အခြေခံ
indentation block၊ comment၊ variable binding နှင့် dynamic typing၊
datatype (int/float/complex/str/bool/None)၊ type conversion၊ string
index/slice၊ arithmetic/comparison/logical/bitwise operator၊ precedence။

### 02 Control flow
truthiness၊ if/elif/else၊ nested condition၊ ternary၊ for + range၊
while၊ break/continue/else၊ nested loop၊ accumulator pattern။

### 03 Data structures
list (mutable, method များ, comprehension, nested)၊ tuple (immutable,
unpacking)၊ set (unique, union/intersection)၊ dict (get/update/items,
comprehension)၊ နှိုင်းယှဉ်ဇယား။

### 04 Functions
def/parameter/return၊ default/keyword argument၊ *args/**kwargs၊
scope၊ lambda၊ map/filter၊ sorted(key=)။

### 05 Modules နှင့် packages
import ပုံစံများ၊ `__name__ == "__main__"`၊ package၊ standard library
(math/random/datetime/os/sys/json/collections/itertools)၊ pip နှင့်
virtual environment။

### 06 File handling
open mode၊ `with`၊ read/readline/readlines၊ CSV/JSON၊ pathlib (exists,
mkdir, join)၊ encoding။

### 07 Exception handling
traceback ဖတ်ခြင်း၊ try/except/else/finally၊ specific exception၊ raise၊
custom exception၊ မဖမ်းသင့်သည့် အခြေအနေ။

### 08 Classes နှင့် objects
class/instance၊ `__init__`/self၊ inheritance/super၊ polymorphism/ABC၊
encapsulation/property၊ magic method နှင့် operator overloading။

### 09 Advanced concepts
iterable vs iterator၊ `iter()`/`next()`/StopIteration၊ generator (`yield`)
နှင့် memory၊ generator expression၊ decorator၊ `functools.wraps`။

### 10 Data analysis
NumPy ndarray/shape/broadcasting၊ pandas Series/DataFrame၊ read_csv၊
filter/groupby/agg/merge၊ matplotlib/seaborn။

### 11 Databases (SQLite)
table/SQL CRUD၊ sqlite3 connection/cursor/commit၊ parameterized query ဖြင့်
SQL injection ကာကွယ်ခြင်း၊ transaction နှင့် rollback။

### 12 Logging
log level၊ basicConfig/format၊ file handler၊ rotation၊ module အလိုက်
logger နှင့် propagation။

### 13 Flask
route၊ GET/POST၊ request.form/json၊ Jinja template၊ jsonify နှင့် status
code။

### 14 Streamlit
script rerun model၊ widget၊ sidebar/columns၊ dataframe နှင့် chart။

### 15 Memory management
reference counting၊ `sys.getrefcount`၊ gc/cycle၊ mutable default
argument၊ tracemalloc။

### 16 Concurrency
thread vs process၊ `Thread`/`join`/`Lock`၊ I/O-bound vs CPU-bound၊
`Process`/`Pool`/`map`၊ GIL။
