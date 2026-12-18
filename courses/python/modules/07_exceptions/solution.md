# အဖြေများ — Module 07 (Exception Handling)

အဖြေ တစ်ခုစီကို `modules/07_exceptions/lab.py` ထဲတွင် `exercise_1` …
`exercise_6` အဖြစ် ထည့်ထားသည်။ အောက်ပါ code များကို Python 3.12 တွင်
တိုက်ရိုက် run နိုင်သည်။

## Exercise 1 — စာသားမှ ဂဏန်းသို့ ဘေးကင်းစွာ ပြောင်းခြင်း

```python
def safe_int(raw):
    try:
        return int(raw)
    except ValueError:
        return None

print(safe_int("42"))
print(safe_int("4.2"))
print(safe_int(" 7 "))

try:
    safe_int(None)
except TypeError as exc:
    print("TypeError:", exc)
```

```text
42
None
7
TypeError: int() argument must be a string, a bytes-like object or a real number, not 'NoneType'
```

ရှင်းလင်းချက် — `int("4.2")` သည် အမျိုးအစား မှန် (`str`) သော်လည်း တန်ဖိုး
မသင့်လျော်သဖြင့် `ValueError` ဖြစ်သည်။ ၎င်းကို ဖမ်းပြီး `None` ပြန်ပေးသည်။
`int(None)` တွင်မူ argument ၏ အမျိုးအစား မကိုက်ညီသဖြင့် `TypeError` ဖြစ်ပြီး
ထို error ကို မဖမ်းထားပါ။ ထို့ကြောင့် bug သည် အပြင်သို့ ပျံ့ပြီး ခေါ်သူထံ
ရောက်သည်။ `" 7 "` တွင် `int` က နေရာလွတ်များကို ကိုယ်တိုင် ဖြတ်တောက်
ပေးသဖြင့် `7` ရရှိသည်။

## Exercise 2 — try/except/else/finally ၏ အစီအစဉ်

```python
def divide(a, b):
    stages = ["try"]
    try:
        value = a / b
    except ZeroDivisionError:
        stages.append("except:ZeroDivisionError")
        return None, stages
    else:
        stages.append("else")
        return value, stages
    finally:
        stages.append("finally")

print(divide(10, 4))
print(divide(1, 0))
```

```text
(2.5, ['try', 'else', 'finally'])
(None, ['try', 'except:ZeroDivisionError', 'finally'])
```

ရှင်းလင်းချက် — `except` block တွင် `return` ရှိသော်လည်း `finally` က
`return` မတိုင်မီ run သည်။ ထို့ကြောင့် ပြန်ပေးလိုက်သည့် tuple ထဲရှိ
စာရင်းတွင် `"finally"` ပါလာသည်။ ဤ နမူနာက `finally` ၏ ဧကန်မှုကို
ပြသည်။ `finally` ထဲတွင် `return` ထည့်လျှင် ထို `return` က အပေါ်ရှိ
`return` ကို ဖုံးကွယ်မည် ဖြစ်သဖြင့် မထည့်ရ။

## Exercise 3 — exception အမျိုးအစား ခွဲခြားခြင်း

```python
def classify(raw):
    try:
        int(raw)
    except ValueError:
        try:
            float(raw)
        except ValueError:
            return "text"
        return "float"
    return "int"

print(classify("10"))
print(classify("2.5"))
print(classify("1e3"))
print(classify("abc"))
```

```text
int
float
float
text
```

ရှင်းလင်းချက် — `try` block ကို သေးငယ်စွာ ထားပြီး တစ်ခုစီအတွက်
သီးခြား စစ်သည်။ `int("10")` အောင်မြင်သဖြင့် `"int"` ရသည်။ `int("2.5")`
မှာ `ValueError` ဖြစ်ပြီး အတွင်းပိုင်း `float("2.5")` အောင်မြင်သဖြင့်
`"float"` ရသည်။ `"1e3"` သည် သိပ္ပံ သင်္ကေတ ဖြစ်သဖြင့် `int` မရဘဲ
`float` ရသည်။ `"abc"` သည် နှစ်ဆင့်လုံးတွင် မအောင်မြင်သဖြင့် `"text"` ရသည်။

## Exercise 4 — custom exception အဆင့်ဆင့်

```python
class AppError(Exception):
    pass

class InvalidInput(AppError):
    def __init__(self, field, message):
        super().__init__(f"{field}: {message}")
        self.field = field

class NotFound(AppError):
    def __init__(self, key):
        super().__init__(f"missing key: {key}")
        self.key = key

def handle(kind):
    try:
        if kind == "missing":
            raise NotFound("id")
        raise InvalidInput("age", "must be positive")
    except InvalidInput as exc:
        return "invalid", exc.field
    except AppError as exc:
        return "app", type(exc).__name__

print(handle("missing"))
print(handle("bad"))
print(issubclass(InvalidInput, AppError), issubclass(NotFound, AppError))
```

```text
('app', 'NotFound')
('invalid', 'age')
True True
```

ရှင်းလင်းချက် — `InvalidInput` ကို အပေါ်တွင် ထားသဖြင့် ၎င်းနှင့်
ကိုက်ညီသည့် exception ကို အရင် ဖမ်းသည်။ `NotFound` သည် `InvalidInput`
မဟုတ်သဖြင့် အောက်ရှိ `AppError` block သို့ ရောက်သည်။ အစီအစဉ်ကို
ပြောင်းပြန်ထားလျှင် `AppError` က အားလုံးကို ဖမ်းသဖြင့် ဒုတိယ block သို့
ဘယ်တော့မှ မရောက်တော့ပါ။

## Exercise 5 — exception chaining

```python
class InvalidInput(Exception):
    def __init__(self, field, message):
        super().__init__(f"{field}: {message}")
        self.field = field

def load_level(raw):
    try:
        level = int(raw)
    except ValueError as exc:
        raise InvalidInput("level", "not an integer") from exc
    if level < 1:
        raise InvalidInput("level", "must be >= 1")
    return level

try:
    load_level("x")
except InvalidInput as exc:
    print(exc)
    print(type(exc.__cause__).__name__)

try:
    load_level("0")
except InvalidInput as exc:
    print(exc)
    print(exc.__cause__)

print(load_level("3"))
```

```text
level: not an integer
ValueError
level: must be >= 1
None
3
```

ရှင်းလင်းချက် — ပထမ အခြေအနေတွင် `int` ၏ `ValueError` ကို
`__cause__` အဖြစ် သိမ်းထားသဖြင့် မူလ အကြောင်းရင်း မပျောက်ပါ။
ဒုတိယ အခြေအနေတွင် အောက်ခံ error မရှိဘဲ တိုက်ရိုက် မြှင့်တင်သဖြင့်
`__cause__` သည် `None` ဖြစ်သည်။ `raise ... from ...` ကို အောက်ခံ
error ကို အပေါ်လွှာ error အဖြစ် ပြောင်းသည့် နေရာတွင်သာ သုံးသင့်သည်။

## Exercise 6 — validator နှင့် finally

```python
class AppError(Exception):
    pass

class ValidationReport(AppError):
    def __init__(self, errors):
        super().__init__(f"{len(errors)} error(s)")
        self.errors = tuple(errors)

STATS = {"checks": 0}

def validate(record):
    errors = []
    try:
        name = record.get("name")
        if not isinstance(name, str) or not name.strip():
            errors.append("name: required")
        quantity = record.get("quantity")
        try:
            number = int(quantity)
        except (TypeError, ValueError):
            errors.append("quantity: integer required")
        else:
            if number <= 0:
                errors.append("quantity: must be positive")
        if errors:
            raise ValidationReport(errors)
        return True
    finally:
        STATS["checks"] += 1

for record in ({"name": "", "quantity": "x"},
               {"name": "pen", "quantity": "0"},
               {"name": "pen", "quantity": "3"}):
    try:
        print(validate(record))
    except ValidationReport as exc:
        print(exc.errors)
print(STATS["checks"])
```

```text
('name: required', 'quantity: integer required')
('quantity: must be positive',)
True
3
```

ရှင်းလင်းချက် — အမှားအားလုံးကို စုစည်းပြီးမှ တစ်ကြိမ်တည်း မြှင့်တင်သဖြင့်
အသုံးပြုသူသည် တစ်ခါတည်း အားလုံးကို ပြင်နိုင်သည်။ `finally` က
မြှင့်တင်မှု ဖြစ်သည့်အခါတွင်လည်း run သဖြင့် `STATS["checks"]` သည်
အခေါ်အရေအတွက် သုံးခုနှင့် ကိုက်ညီသည်။ `int(None)` က `TypeError`
ဖြစ်သဖြင့် ထို အမျိုးအစားကိုပါ ဖမ်းထားသည်။
