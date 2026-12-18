# Module 01 — အဖြေများ

အောက်ပါ code များကို `modules/01_python_basics/lab.py` ထဲတွင်
function တစ်ခုစီအဖြစ် ထည့်သွင်းနိုင်သည်။ ရလဒ် တိုင်းကို Python 3.12 တွင်
run ပြီး စစ်ဆေးထားသည်။

## Exercise 1 — အပူချိန် ပြောင်းလဲခြင်း

```python
def exercise_1(celsius):
    if celsius < -273.15:
        raise ValueError("celsius below absolute zero")
    return round(celsius * 9 / 5 + 32, 2)


print(exercise_1(0), exercise_1(100), exercise_1(36.6), exercise_1(-40))
# → 32.0 212.0 97.88 -40.0
```

ရှင်းလင်းချက် — ဖော်မြူလာကို တိုက်ရိုက် အသုံးပြုသည်။ `9 / 5` သည်
float ဖြစ်သောကြောင့် ရလဒ်သည် အလိုအလျောက် float ဖြစ်သည်။ `-273.15`
ထက် နည်းသည့် တန်ဖိုးကို ဦးစွာ စစ်ဆေးသည်။ ထို တန်ဖိုးသည် ရုပ်ပိုင်းအရ
မဖြစ်နိုင်ပါ။ `round(value, 2)` က ဒသမ နှစ်နေရာ ဖြတ်သည်။ မျှော်လင့်ရလဒ်
မှာ ပုံနှိပ်ထားသည့် အတိုင်း ဖြစ်သည်။

## Exercise 2 — ယူနစ် ပြောင်းလဲခြင်း

```python
FACTORS = {"km": 0.621371, "kg": 2.20462, "l": 0.264172}


def exercise_2(value, unit):
    key = unit.lower()
    if key not in FACTORS:
        raise ValueError(f"unsupported unit: {unit!r}")
    return round(value * FACTORS[key], 4)


print(exercise_2(10, "km"), exercise_2(2.5, "KG"), exercise_2(1, "l"))
# → 6.2137 5.5115 0.2642
```

ရှင်းလင်းချက် — ကိန်းသေ သုံးခုကို dict တွင် သိမ်းထားသည်။ `unit.lower()`
က စာလုံး အကြီး အသေး မခွဲခြားရန် ကူညီသည်။ `key not in FACTORS` စစ်ဆေးမှု
က မသိသည့် ယူနစ်ကို ကျော်လွှားခြင်း မဖြစ်စေရန် တားဆီးသည်။
`2.5 * 2.20462` ၏ တိကျသည့် တန်ဖိုးသည် `5.51155` ဖြစ်ပြီး `round()`
က `5.5115` ကို ပြန်သည်။

## Exercise 3 — datatype နှင့် promotion စစ်ဆေးခြင်း

```python
def exercise_3(a, b):
    return type(a + b).__name__


print(exercise_3(3, 4), exercise_3(3, 4.5), exercise_3(1.5, 2j))
# → int float complex
print(exercise_3(10, 3), exercise_3(10, 3.0))
# → int float
```

ရှင်းလင်းချက် — `type()` သည် class object ကို ပြန်သည်။
`.__name__` က ထို class ၏ အမည်ကို string အဖြစ် ပေးသည်။ ရလဒ်သည်
`int → float → complex` အစီအစဉ်အတိုင်း အလိုအလျောက် အဆင့်တက်သည်။
ညာဘက်သို့ ရွေ့သည့် အဆင့်တက် ခြင်းသာ ဖြစ်သည်။

## Exercise 4 — expression တွက်ချက်ခြင်း

```python
import ast
import operator

BINARY = {
    ast.Add: operator.add,
    ast.Sub: operator.sub,
    ast.Mult: operator.mul,
    ast.Div: operator.truediv,
    ast.FloorDiv: operator.floordiv,
    ast.Mod: operator.mod,
    ast.Pow: operator.pow,
}
UNARY = {ast.UAdd: operator.pos, ast.USub: operator.neg}


def exercise_4(expression):
    tree = ast.parse(expression, mode="eval")

    def walk(node):
        if isinstance(node, ast.Expression):
            return walk(node.body)
        if isinstance(node, ast.Constant):
            if isinstance(node.value, bool) or not isinstance(node.value, (int, float)):
                raise ValueError(f"unsupported literal: {node.value!r}")
            return node.value
        if isinstance(node, ast.BinOp):
            handler = BINARY.get(type(node.op))
            if handler is None:
                raise ValueError(f"unsupported operator: {type(node.op).__name__}")
            right = walk(node.right)
            if isinstance(node.op, (ast.Div, ast.FloorDiv, ast.Mod)) and right == 0:
                raise ZeroDivisionError("division by zero")
            return handler(walk(node.left), right)
        if isinstance(node, ast.UnaryOp):
            handler = UNARY.get(type(node.op))
            if handler is None:
                raise ValueError(f"unsupported unary: {type(node.op).__name__}")
            return handler(walk(node.operand))
        raise ValueError(f"unsupported node: {type(node).__name__}")

    return walk(tree)


print(exercise_4("2 + 3 * 4"))
# → 14
print(exercise_4("(2 + 3) * 4"))
# → 20
print(exercise_4("2 ** 10"), exercise_4("21 // 5"), exercise_4("-2 ** 2"))
# → 1024 4 -4
```

ရှင်းလင်းချက် — `eval()` သည် string ကို တိုက်ရိုက် run သည်။ ထို့ကြောင့်
လုံခြုံရေး အန္တရာယ် ရှိသည်။ `ast.parse(..., mode="eval")` က စာသားကို
syntax tree အဖြစ် ခွဲပေးရုံသာ ဖြစ်သည်။ ထို tree ကို ကိုယ်တိုင်
လျှောက်ပြီး ခွင့်ပြုထားသည့် node များကိုသာ တွက်ချက်သည်။ ဤနည်းဖြင့်
`__import__('os')` ကဲ့သို့ ခေါ်ဆိုမှုများသည် `ValueError` ဖြစ်လာသည်။
`ast.Pow` သည် ညာမှ ဘယ်သို့ အလုပ်လုပ်သည့် ဂုဏ်သတ္တိကို tree က
အလိုအလျောက် ထိန်းသိမ်းထားသည်။ ထို့ကြောင့် `-2 ** 2` သည် `-4` ရသည်။

## Exercise 5 — string မှ အညွှန်းများ ထုတ်ခြင်း

```python
def exercise_5(text):
    if not isinstance(text, str):
        raise TypeError("text must be a str")
    if not text:
        raise ValueError("text must not be empty")
    return (text[0], text[-1], text[::-1])


print(exercise_5("Python"))
# → ('P', 'n', 'nohtyP')
print(exercise_5("a"))
# → ('a', 'a', 'a')
```

ရှင်းလင်းချက် — `text[0]` က ပထမ စာလုံး၊ `text[-1]` က နောက်ဆုံး စာလုံး
ဖြစ်သည်။ အနုတ် အညွှန်းသည် အဆုံးမှ စသည်။ `text[::-1]` တွင် `start`
နှင့် `stop` ကို ချန်ထားပြီး `step` ကို `-1` သတ်မှတ်သည်။ ထို့ကြောင့်
စာသား တစ်ခုလုံးကို ပြောင်းပြန် စီပေးသည်။ string အလွတ်ကို
`ValueError` ဖြင့် ကာကွယ်ထားသည်။ အကြောင်းမှာ `text[0]` သည်
`IndexError` ဖြစ်မည် ဖြစ်သောကြောင့် ဖြစ်သည်။

## Exercise 6 — စက္ကန့်ကို နာရီ၊ မိနစ်၊ စက္ကန့် ခွဲခြင်း

```python
def exercise_6(total_seconds):
    if total_seconds < 0:
        raise ValueError("total_seconds must not be negative")
    hours, remainder = divmod(total_seconds, 3600)
    minutes, seconds = divmod(remainder, 60)
    return f"{hours:02d}:{minutes:02d}:{seconds:02d}"


print(exercise_6(0))
# → 00:00:00
print(exercise_6(3661))
# → 01:01:01
print(exercise_6(59), exercise_6(90000))
# → 00:00:59 25:00:00
```

ရှင်းလင်းချက် — `divmod(a, b)` သည် `(a // b, a % b)` ကို တစ်ကြိမ်တည်း
ပြန်သည်။ ပထမ အဆင့်တွင် ၃၆၀၀ ဖြင့် စားပြီး နာရီ ရသည်။ ကျန်သည့်
အပိုင်းကို ၆၀ ဖြင့် ထပ်စားပြီး မိနစ် နှင့် စက္ကန့် ရသည်။
f-string တွင် `:02d` က ဂဏန်း တစ်လုံး ဖြစ်လျှင် သုည ဖြည့်ပေးသည်။

## စမ်းသပ်မှု အားလုံးကို တစ်ကြိမ်တည်း run ခြင်း

```bash
python3 modules/01_python_basics/lab.py
```

မျှော်လင့်ရလဒ် —

```text
[PASS] EX_1 -- celsius_to_fahrenheit
[PASS] EX_2 -- unit_converter
[PASS] EX_3 -- datatype_of_sum
[PASS] EX_4 -- expression_evaluator
[PASS] EX_5 -- string_extremes
[PASS] EX_6 -- seconds_to_clock
[PASS] All 6/6 exercises passed successfully.
```
