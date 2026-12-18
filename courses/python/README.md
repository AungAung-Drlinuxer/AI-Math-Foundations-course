# Python Bootcamp — မြန်မာဘာသာ Course

`~/Documents/Python-Bootcamp` (codebasics Python bootcamp notebook ၄၂ ခု၊
section ၁၆ ခု) ကို အခြေခံမှ စ၍ အစဉ်လိုက် လေ့လာနိုင်သည့် မြန်မာဘာသာ course
အဖြစ် ပြန်လည်ရေးသားထားသည်။ Module တစ်ခုစီတွင် ရှင်းလင်းချက် (Mermaid
diagram ပါ)၊ လက်တွေ့ lab၊ လေ့ကျင့်ခန်း ၆ ခုနှင့် အဖြေများ၊ ဝေါဟာရ
(`vocabulary.md`) နှင့် quiz (`quiz.md`) ပါဝင်သည်။ ဝေါဟာရ အားလုံး၏
ပေါင်းချုပ်ကို `GLOSSARY.md` (term ၃၅၃) တွင် ကြည့်နိုင်သည်။

ဤ course သည် `AI-Math-Foundations-course` app တွင် `courses/python`
အဖြစ် ပေါင်းစည်းပြီး <https://aimath.drlinuxer.com/python/> တွင်
browser ထဲက Pyodide ဖြင့် lab များကို တိုက်ရိုက် run နိုင်သည်
(modules 05/15/16 သည် subprocess/multiprocessing လိုအပ်သဖြင့် read-only)။

## ဘယ်သူတွေအတွက်လဲ

- Python ကို ပထမဆုံး စတင်လေ့လာသူ။
- အခြေခံရှိပြီး OOP၊ file၊ exception၊ concurrency ကို စနစ်တကျ ပြန်လည်
  လေ့လာလိုသူ။
- pandas/NumPy၊ SQLite၊ Flask၊ Streamlit ကို လက်တွေ့ အသုံးချလိုသူ။

## Module များ

| Module | Folder | အကြောင်းအရာ | Source section |
|---|---|---|---|
| 01 | `modules/01_python_basics/` | syntax, variable, datatype, operator | 1-Python Basics |
| 02 | `modules/02_control_flow/` | if/elif/else, for, while | 2-Control Flow |
| 03 | `modules/03_data_structures/` | list, tuple, set, dict | 3-Data Structures |
| 04 | `modules/04_functions/` | def, argument, lambda, map/filter | 4-Functions |
| 05 | `modules/05_modules_packages/` | import, package, standard library, pip | 5-Modules |
| 06 | `modules/06_file_handling/` | open/with, CSV, JSON, pathlib | 6-File Handling |
| 07 | `modules/07_exceptions/` | try/except, raise, custom exception | 7-Exception Handling |
| 08 | `modules/08_classes_objects/` | class, inheritance, polymorphism, magic method | 8-Class And Objects |
| 09 | `modules/09_advanced_concepts/` | iterator, generator, decorator | 9-Advance Python Concepts |
| 10 | `modules/10_data_analysis/` | NumPy, pandas, visualization | 10-Data Analysis With Python |
| 11 | `modules/11_databases_sqlite/` | SQL, sqlite3, transaction | 11-Working With Databases |
| 12 | `modules/12_logging/` | log level, handler, multiple logger | 12-Logging In Python |
| 13 | `modules/13_flask/` | route, request/response, Jinja | 13-Flask |
| 14 | `modules/14_streamlit/` | widget, layout, chart | 14-Streamlit |
| 15 | `modules/15_memory_management/` | reference counting, gc, tracemalloc | 15-Memory Management |
| 16 | `modules/16_concurrency/` | thread, process, Lock, Pool, GIL | 16-Multithreading and Multiprocessing |

## လေ့လာနည်း

1. Module 01 → 16 အစဉ်လိုက် `explanation.md` ဖတ်ပါ။ Mermaid diagram များကို
   GitHub သို့မဟုတ် VS Code preview တွင် ကြည့်နိုင်သည်။
2. `exercise.md` မေးခွန်း ၆ ခုကို ကိုယ်တိုင် ရေးပြီး `solution.md` နှင့်
   တိုက်ဆိုင်ပါ။
3. `python3 modules/NN_slug/lab.py` ကို run ပါ — exit 0 ဖြစ်ရမည်။
4. Module တစ်ခုလုံးအတွက် `python3 run_all_labs.py` ကို run ပါ။

## Requirements

- Python 3.12 (stdlib သာ လုံလောက်သည်)။
- `explanation.md` တွင် ပြထားသည့် pandas/NumPy/Flask/Streamlit code ကို
  ကိုယ်တိုင် run လိုလျှင် —
  `python3 -m venv .venv && . .venv/bin/activate && pip install -r requirements.txt`

## စစ်ဆေးခြင်း

```
python3 run_all_labs.py
python3 scripts/verify_course_build.py --min-chars 48000 --exercises 6
```

Verifier သည် ဖိုင်အပြည့်အစုံ (၇ ဖိုင် — README/explanation/exercise/
solution/vocabulary/quiz/lab)၊ explanation ၏ အနက်၊ exercise/lab ကိုက်ညီမှု၊
ဝေါဟာရ အနည်းဆုံး ၁၂ term နှင့် quiz မေးခွန်း ၆ × အဖြေရွေး ၄ ခု၊ Mermaid
figure နှင့် walkthrough တိုက်ဆိုင်မှု၊ formal register နှင့် lab output
တည်ငြိမ်မှုကို စစ်ဆေးသည်။

စာအုပ်ပုံစံ (explanation → lab → exercise → solution → vocabulary → quiz)
အားလုံးကို တစ်ဖိုင်တည်း ဖတ်လိုလျှင် `python3 scripts/build_book.py`
(ရလဒ် — `COURSE_BOOK.md`)။

Depth floor သည် `explanation.md` တစ်ခုလျှင် **စာလုံး ၄၈,၀၀၀** ဖြစ်သည်။
Module တစ်ခုစီသည် **Beginner → Core → Advanced → Expert** အဆင့် လေးဆင့်ဖြင့်
တည်ဆောက်ထားပြီး အဆင့်တစ်ခုစီတွင် အသစ်ထပ်တိုးသည့် ဥပမာ၊ edge case နှင့်
တိုင်းတာမှု ပါဝင်သည်။ စာလုံး ပြည့်ရန် ထပ်နေသည့် အကြောင်းအရာ မထည့်ရ။

## Source

မူရင်း — `~/Documents/Python-Bootcamp` (codebasics, MIT license)။ ဤ repo သည်
မြန်မာဘာသာ ရှင်းလင်းချက်၊ လေ့ကျင့်ခန်းနှင့် lab များကို အသစ်ရေးသားထားပြီး
မူရင်း notebook များကို ပြင်ဆင်ထားခြင်း မရှိပါ။
