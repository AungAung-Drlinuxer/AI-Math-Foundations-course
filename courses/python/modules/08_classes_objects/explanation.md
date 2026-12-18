# Module 08 — Classes နှင့် Objects

## 0. ဤ module ကို မည်သို့ ဖတ်ရမည်

ဤ module သည် class နှင့် object ကို အဆင့် လေးဆင့်ဖြင့် တည်ဆောက်သည်။ အဆင့်တစ်ခုစီသည်
ရှေ့အဆင့်၏ သိပြီးသား အချက်များကို ပြန်မရှင်းဘဲ အပေါ်သို့ တစ်ထပ် တက်သည်။ ထို့ကြောင့်
အဆင့်တစ်ခုကို ကျော်လျှင် နောက်အဆင့်တွင် ဝေါဟာရ အသစ်များ တစ်ပြိုင်နက် ရောက်လာမည်
ဖြစ်သဖြင့် အစဉ်လိုက် ဖတ်ရန် အကြံပြုသည်။

| အဆင့် | ဘာကို ရရှိမည် | မည်သူ ဖတ်သင့်သည် |
|---|---|---|
| Beginner | class ဆိုသည်မှာ ဘာနည်း၊ object တစ်ခု ဘယ်လို ဖြစ်ပေါ်သည်၊ အခြေအနေ (state) ကို ဘယ်သူ ပိုင်သလဲ | ပထမဆုံး ကြိမ် ဖတ်သူ |
| Core | `__init__`၊ `self`၊ attribute နှင့် method၊ class attribute နှင့် instance attribute | နေ့စဉ် code ရေးသူ |
| Advanced | inheritance၊ `super()`၊ overriding၊ polymorphism၊ `abc`၊ name mangling | ကုဒ် ပြန်လည် အသုံးချလိုသူ |
| Expert | property၊ magic method၊ `__eq__`/`__hash__`၊ operator overloading၊ `__slots__`၊ တိုင်းတာမှု | library နှင့် framework ရေးသူ |

အဆင့် တစ်ခုစီတွင် code နမူနာများ ပါသည်။ code block တစ်ခုစီအောက်ရှိ `# →` မှတ်ချက်သည်
ထို code ကို Python 3.12 တွင် တကယ် run ၍ ရရှိသည့် output ဖြစ်သည်။ ဖတ်ရုံဖြင့်
ကျန်ခဲ့သည့် အပိုင်းကို နောက်ဆုံး အခန်း၏ မေးခွန်း ကိုးခုဖြင့် စစ်ဆေးနိုင်သည်။

ဤ module ၏ ပန်းတိုင်ကို တစ်ကြောင်းတည်းဖြင့် ဆိုလျှင် — data နှင့် ထို data ကို
ကိုင်တွယ်သည့် လုပ်ဆောင်ချက်ကို တစ်ခုတည်း ယူနစ်အဖြစ် ထုပ်ပိုးပြီး၊ ထို ယူနစ်ကို
အမည်တစ်ခုဖြင့် ခေါ်နိုင်စေရန် ဖြစ်သည်။ ထို ယူနစ်ကို class ဟု ခေါ်သည်။

## 1. ပြဿနာ — data နှင့် လုပ်ဆောင်ချက် ကွဲနေခြင်း

အစောပိုင်း module များတွင် data ကို dict ဖြင့် သိမ်းပြီး လုပ်ဆောင်ချက်ကို သီးခြား
function ဖြင့် ရေးခဲ့သည်။ အောက်ပါ ပုံစံသည် စာရင်းတစ်ခုကို ကိုင်တွယ်သည့် နည်းလမ်း
ဖြစ်သည်။

```python
account = {"owner": "Krish", "balance": 5000}

def deposit(acc, amount):
    acc["balance"] += amount
    return acc["balance"]

def withdraw(acc, amount):
    if amount > acc["balance"]:
        return "insufficient"
    acc["balance"] -= amount
    return acc["balance"]

print(deposit(account, 100))
print(withdraw(account, 300))
```

```text
# → 5100
# → 4800
```

ဤ ပုံစံသည် အသေးစား ဥပမာအတွက် အဆင်ပြေသည်။ function နှစ်ခုသည် dict တစ်ခုကို
argument အဖြစ် လက်ခံပြီး ထို dict ၏ `balance` key ကို ပြင်သည်။ ပြဿနာ မရှိဟု
ထင်ရသည်။ သို့သော် စာရင်း များလာလျှင်၊ အမျိုးအစား ကွဲလာလျှင် ချို့ယွင်းချက် လေးမျိုး
တစ်ပြိုင်နက် ပေါ်လာသည်။

**ပထမ — မှားယွင်းသည့် dict ကို မှားယွင်းသည့် function ထံ ပေးမိနိုင်သည်။** dict နှစ်ခုတွင်
key အမည် တူညီပါက function သည် ဘယ် dict ဖြစ်သည်ကို မသိဘဲ ဆက်လုပ် ဆောင်သည်။
အောက်ပါ ဥပမာတွင် ငွေစုစာရင်း (savings) နှင့် ချေးငွေစာရင်း (loan) နှစ်ခုလုံးတွင်
`owner` နှင့် `balance` ပါသည်။ အတိုးတွက်သည့် function ကို ချေးငွေစာရင်းသို့ ပေးမိလျှင်
error က `rate` key မရှိသည့် အချက်ကို ပြမည် ဖြစ်သော်လည်း၊ ချေးငွေစာရင်းတွင်လည်း
`rate` ဟု အမည်တူ key တစ်ခု ထည့်ထားလျှင် error လုံးဝ မပေါ်ဘဲ မှားယွင်းသည့်
တွက်ချက်မှု ထွက်လာမည်။

```python
savings = {"owner": "Krish", "balance": 5000, "rate": 0.05}
loan = {"owner": "Krish", "balance": 5000, "due": "2026-01-01"}

def add_interest(acc):
    acc["balance"] = round(acc["balance"] * (1 + acc["rate"]), 2)
    return acc["balance"]

print(add_interest(savings))
try:
    print(add_interest(loan))
except KeyError as exc:
    print("KeyError:", exc)
```

```text
# → 5250.0
# → KeyError: 'rate'
```

`add_interest(loan)` သည် ချေးငွေစာရင်းကို အတိုး တွက်ရန် ကြိုးစားသည်။ ထို function ၏
အမည်က "ဤ dict သည် ငွေစုစာရင်း ဖြစ်ရမည်" ဟု မဆိုနိုင်ပါ။ စစ်ဆေးမှုကို function ထဲတွင်
ကိုယ်တိုင် ရေးထည့်ရမည် ဖြစ်သဖြင့် function တိုင်းတွင် ထပ်ခါတလဲလဲ ရေးရမည်။

**ဒုတိယ — `balance` ကို မည်သူမဆို တိုက်ရိုက် ပြင်နိုင်သည်။** အောက်ပါ လုပ်ဆောင်ချက်က
စာရင်းတွင် အနုတ်တန်ဖိုး ဖြစ်စေသည်။ မည်သည့် နေရာကမျှ မတားဆီးပါ။

```python
loan = {"owner": "Krish", "balance": 5000, "due": "2026-01-01"}

def withdraw(acc, amount):
    acc["balance"] -= amount
    return acc["balance"]

print(withdraw(loan, 9000))
print(loan["balance"])
```

```text
# → -4000
# → -4000
```

ဤ နေရာတွင် `-4000` သည် တရားဝင် int တစ်ခု ဖြစ်သည်။ Python က ဘာမျှ မတားဆီးပါ။
စည်းမျဉ်း ("လက်ကျန် အနုတ် မဖြစ်ရ") ကို သိသည့် တစ်ခုတည်းသော နေရာ မရှိသဖြင့်
စည်းမျဉ်းကို function တိုင်းတွင် ပြန်ရေးရမည်၊ တစ်နေရာ မေ့လျှင် ချို့ယွင်းချက် ဖြစ်သည်။

**တတိယ — စာရင်း အမျိုးအစား တစ်ခုစီအတွက် သီးခြား function အစုကို ထပ်ရေးရသည်။**
ငွေစုစာရင်းတွင် အတိုး ထည့်နိုင်သည်၊ ချေးငွေစာရင်းတွင် အတိုး ကောက်နိုင်သည်၊
လက်ရှိစာရင်းတွင် အနုတ်ခွင့်ပြုသည်။ function အမည်တိုင်းတွင် `savings_` သို့မဟုတ်
`loan_` ကဲ့သို့ ရှေ့ဆက် ထည့်ရမည် ဖြစ်သဖြင့် အမည် ရှည်လာပြီး၊ အသစ် တစ်မျိုး
ထပ်လာတိုင်း function အစု တစ်ခုလုံး ထပ်တိုးလာသည်။

**စတုတ္ထ — ဤ data ကို ဘယ်သူ ပိုင်သည်ကို မည်သူမျှ မပြောနိုင်ခြင်း။** `account` သည်
dict တစ်ခု ဖြစ်သည်။ ထို dict ကို ဖန်တီးသူ၊ ဖတ်သူ၊ ပြင်သူ အားလုံးသည် တူညီသည့်
အခွင့်အရေး ရှိသည်။ code ဖတ်သူသည် `account` ကို မည်သည့် function များ ပြင်သည်ကို
မြင်ရန် function တစ်ခုစီကို ရှာရမည်။

class သည် ဤ ပြဿနာ လေးခုကို တစ်ပြိုင်နက် ဖြေရှင်းသည်။ class တွင် data (attribute)
နှင့် ထို data ကို ကိုင်တွယ်သည့် လုပ်ဆောင်ချက် (method) နှစ်မျိုးလုံး ပါသဖြင့်
ပထမ ပြဿနာ ပျောက်သည်။ စည်းမျဉ်းကို method တစ်နေရာတည်းတွင် ရေးနိုင်သဖြင့်
ဒုတိယ ပြဿနာ ပျောက်သည်။ အမျိုးအစား တစ်ခုစီကို class တစ်ခုဖြင့် ကိုယ်စားပြုနိုင်သဖြင့်
တတိယ ပြဿနာ ပျောက်သည်။ object တစ်ခုစီသည် မိမိ data ကို မိမိ ပိုင်သဖြင့်
စတုတ္ထ ပြဿနာ ပျောက်သည်။

သို့သော် class သည် အခမဲ့ မဟုတ်ပါ။ attribute နှစ်ခုသာ ရှိသည့် data အတွက် class
ရေးခြင်းသည် dict ရေးခြင်းထက် စာကြောင်း ပိုများသည်။ ဤ module ၏ ကျန်အခန်းများသည်
"ဘယ်အခါ class သုံးသင့်သည်" ဟူသည့် မေးခွန်းကို အဆင့်တစ်ခုစီတွင် ပြန်ဖြေမည် ဖြစ်သည်။

## 2. အဆင့် 1 — Beginner: class သည် ပုံစံစာရွက် ဖြစ်သည်

### 2.1 တစ်ခုတည်းသော စိတ်ပုံ

ရုံးတွင် အသုံးပြုသည့် ဖောင်စာရွက် (form) ကို စဉ်းစားပါ။ ဖောင်တွင် "အမည်"၊ "အသက်" ဟူသည့်
ကွက်လပ် (field) နှစ်ခု ရှိသည်။ ဖောင်တစ်ခုတည်းကို အသုံးပြု၍ လူ တစ်ရာစာ ဖြည့်နိုင်သည်။
ဖြည့်ပြီးသည့် ဖောင်တစ်ခုစီတွင် ကိုယ်ပိုင် အမည် ရှိသည်။ တစ်ခုကို ပြင်လျှင် ကျန်တစ်ခု
မပြောင်းပါ။

- **class** သည် အလွတ် ဖောင်စာရွက် (ပုံစံ) ဖြစ်သည်။ ကွက်လပ်များ ဘာတွေ ရှိမည်၊
  ဖောင်ပေါ်တွင် ဘာ လုပ်ရမည်ကို သတ်မှတ်ထားသည်။
- **object** (instance) သည် ဖြည့်ပြီး ဖောင်တစ်ခု ဖြစ်သည်။ ကွက်လပ်တိုင်းတွင် တန်ဖိုး
  တစ်ခု ရှိသည်။
- **attribute** သည် ကွက်လပ်တစ်ခု၏ တန်ဖိုး ဖြစ်သည်။ `d1.name` သည် `d1` ဖောင်၏
  "အမည်" ကွက်လပ် ဖြစ်သည်။
- **method** သည် ဖောင်ပေါ်တွင် ရိုက်နှိပ်ထားသည့် လမ်းညွှန် ဖြစ်သည် — "ဤ ဖောင်၏
  အမည်ကို ယူ၍ စာကြောင်း တစ်ကြောင်း ဖန်တီးပါ" ကဲ့သို့ ဖြစ်သည်။

ဤ စိတ်ပုံသည် အစပိုင်းအတွက် လုံလောက်သည်။ class က ဖောင်တစ်ခုထက် ပိုသည့် အလုပ်များ
(ဆက်ခံခြင်း၊ စစ်ဆေးခြင်း) ကို လုပ်နိုင်သည်ကို နောက်အဆင့်များတွင် တွေ့ရမည်။

### 2.2 class တစ်ခု ရေးခြင်း

```python
class Dog:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def bark(self):
        return f"{self.name} says woof"

d1 = Dog("Buddy", 3)
d2 = Dog("Lucy", 4)
print(d1.name, d1.age)
print(d2.name, d2.age)
print(d1.bark())
print(d2.bark())
```

```text
# → Buddy 3
# → Lucy 4
# → Buddy says woof
# → Lucy says woof
```

စာကြောင်း တစ်ကြောင်းစီသည် အောက်ပါအတိုင်း အလုပ်လုပ်သည်။

1. `class Dog:` သည် class အသစ် တစ်ခုကို စတင်သည်။ `Dog` သည် အမည် ဖြစ်သည်။
2. အတွင်းတွင် `def __init__(self, name, age):` ရှိသည်။ ၎င်းသည် object ဖန်တီးချိန်တွင်
   အလိုအလျောက် run သည့် method ဖြစ်သည်။
3. `d1 = Dog("Buddy", 3)` သည် `Dog` ကို ခေါ်သည်။ Python က object အလွတ် တစ်ခု
   ဖန်တီးပြီး `__init__` သို့ `self` အဖြစ် ပေးသည်။
4. `self.name = name` သည် ထို object ပေါ်တွင် `name` ဟူသည့် ကွက်လပ်ကို ဖန်တီး၍
   `"Buddy"` ကို ထည့်သည်။
5. `d1.bark()` တွင် `self` သည် `d1` ဖြစ်သဖြင့် `self.name` သည် `"Buddy"` ဖြစ်သည်။
6. `d2 = Dog("Lucy", 4)` သည် object အသစ် တစ်ခု ဖန်တီးသည်။ `d2` ၏ ကွက်လပ်များသည်
   `d1` နှင့် မသက်ဆိုင်ပါ။

### 2.3 object တစ်ခု၏ အခြေအနေ အဆင့်ဆင့် ပြောင်းလဲပုံ

အောက်ပါ program သည် ငွေစာရင်း တစ်ခုကို ဖန်တီးပြီး ငွေ ထည့်သည်။ စာကြောင်း တစ်ကြောင်း
ပြီးတိုင်း object ၏ အခြေအနေ (state) ကို print ဖြင့် ကြည့်ထားသည်။

```python
class Account:
    def __init__(self, owner, balance):
        self.owner = owner
        self.balance = balance

    def deposit(self, amount):
        self.balance = self.balance + amount

acc = Account("Krish", 5000)
print("step1", acc.owner, acc.balance)
acc.deposit(100)
print("step2", acc.balance)
acc.deposit(-200)
print("step3", acc.balance)
```

```text
# → step1 Krish 5000
# → step2 5100
# → step3 4900
```

အခြေအနေကို အဆင့်လိုက် ခြေရာခံကြည့်ပါ။

| အဆင့် | ဖြစ်ပျက်သည့် အရာ | `acc.owner` | `acc.balance` |
|---|---|---|---|
| ၁ | `Account("Krish", 5000)` ခေါ် | (မရှိသေး) | (မရှိသေး) |
| ၂ | `__init__` စ run | `"Krish"` | `5000` |
| ၃ | `acc.deposit(100)` ခေါ် | `"Krish"` | `5100` |
| ၄ | `acc.deposit(-200)` ခေါ် | `"Krish"` | `4900` |

နောက်ဆုံး အဆင့်တွင် `4900` ဖြစ်နေသည်ကို သတိပြုပါ။ `-200` ကို ရိုးရိုး ပေါင်းလိုက်သဖြင့်
လက်ကျန် လျော့သွားသည်။ ဤ ဥပမာတွင် စစ်ဆေးမှု မရှိပါ။ စစ်ဆေးမှု ထည့်လိုလျှင်
`deposit` ထဲတွင် ရေးရမည် ဖြစ်ပြီး၊ ထို စစ်ဆေးမှုကို အခြား နေရာ တစ်ခုတည်းတွင်သာ
ရေးရန် လိုအပ်သည်ကို နောက်အဆင့်တွင် တွေ့ရမည်။

`deposit` သည် တန်ဖိုး မည်သည့် အရာ မျှ မပြန်ပါ။ `self.balance` ကို တိုက်ရိုက် ပြင်သည်။
ဤ ပုံစံသည် method တစ်ခု၏ ပုံမှန် အလုပ်လုပ်ပုံ ဖြစ်သည် — object ၏ အခြေအနေကို
ပြောင်းလဲခြင်းသည် အဓိက အလုပ် ဖြစ်လျှင် `return` မလိုအပ်ပါ။

### 2.4 ပထမ ရက်သတ္တပတ်တွင် မကြာခဏ ဖြစ်သည့် အမှား သုံးခု

**အမှား ၁ — ကွင်းစ (parentheses) မေ့ခြင်း။** `d1.bark` သည် method ကို ခေါ်ခြင်း မဟုတ်ပါ။
၎င်းသည် method object ကို ရရှိစေသည်။ ခေါ်ရန် `d1.bark()` ဟု ကွင်းစ ထည့်ရသည်။

```python
class Dog:
    def __init__(self, name):
        self.name = name

    def bark(self):
        return f"{self.name} says woof"

d1 = Dog("Buddy")
print(d1.bark() == "Buddy says woof")
print(d1.bark == "Buddy says woof")
print(type(d1.bark).__name__)
```

```text
# → True
# → False
# → method
```

ပထမ လိုင်းက method ကို ခေါ်သဖြင့် စာသား ရသည်။ ဒုတိယ လိုင်းက ခေါ်ခြင်း မရှိသဖြင့်
စာသားနှင့် နှိုင်းယှဉ်လျှင် `False` ဖြစ်သည်။ တတိယ လိုင်းက ရလဒ်သည် `method` အမျိုးအစား
ဖြစ်သည်ကို ပြသည်။ print တွင် method ကို တိုက်ရိုက် ထည့်လျှင် ၎င်း၏ လိပ်စာ ပါသည့်
စာသား ထွက်မည် ဖြစ်သဖြင့် ဤ နေရာတွင် အမျိုးအစား အမည်ကိုသာ ပြထားသည်။

**အမှား ၂ — method ၏ ပထမ parameter တွင် `self` မေ့ခြင်း။** `def speak():` ဟု ရေးလျှင်
`Cat().speak()` သည် argument တစ်ခုကို ပေးလိုက်သော်လည်း method က လက်ခံရန် နေရာ
မရှိပါ။

```python
class Cat:
    def speak():
        return "meow"

try:
    Cat().speak()
except TypeError as exc:
    print("TypeError:", exc)
```

```text
# → TypeError: Cat.speak() takes 0 positional arguments but 1 was given
```

စာသားတွင် "0 positional arguments but 1 was given" ဟု ပြသည်။ ထို `1` သည် ကိုယ်တိုင်
ပေးလိုက်သည့် argument မဟုတ်ပါ။ Python က `self` အတွက် object ကို အလိုအလျောက်
ထည့်ပေးလိုက်ခြင်း ဖြစ်သည်။ ထို အချက်ကို နောက်အခန်းတွင် အသေးစိတ် ရှင်းမည်။

**အမှား ၃ — attribute အမည် လွဲရိုက်ခြင်း။** Python သည် attribute အသစ် ဖန်တီးရန်
ခွင့်ပြုသဖြင့် `d1.nmae = "Buddhi"` ဟု ရိုက်မှားလျှင် error မပေါ်ပါ။ ကွက်လပ် အသစ်
တစ်ခု ဖြစ်လာသည်။

```python
class Dog:
    def __init__(self, name, age):
        self.name = name
        self.age = age

d1 = Dog("Buddy", 3)
d1.nmae = "Buddhi"
print(d1.name, d1.nmae)
print(sorted(vars(d1)))
```

```text
# → Buddy Buddhi
# → ['age', 'name', 'nmae']
```

`vars(d1)` သည် object ၏ attribute အားလုံးကို dict အဖြစ် ပြသည်။ စာရင်းထဲတွင် `name`
နှင့် `nmae` နှစ်ခုလုံး ရှိသည်ကို တွေ့ရသည်။ ထို နေရာတွင် မှားယွင်းမှုကို ရှာရန်
`vars()` ကို သုံးခြင်းသည် အလေ့အကျင့် ကောင်း ဖြစ်သည်။

### 2.5 object နှစ်ခုသည် သီးခြား ဖြစ်သည်

```python
class Dog:
    def __init__(self, name, age):
        self.name = name
        self.age = age

d1 = Dog("Buddy", 3)
d2 = Dog("Lucy", 4)
d1.name = "Max"
print(d1.name, d2.name)
print(d1 is d2, d1 == d2)
print(isinstance(d1, Dog), type(d1) is Dog)
```

```text
# → Max Lucy
# → False False
# → True True
```

`d1.name` ကို ပြင်လိုက်သော်လည်း `d2.name` မပြောင်းပါ။ `d1 is d2` သည် `False` ဖြစ်သည် —
object နှစ်ခုသည် memory တွင် သီးခြား နေရာ နှစ်ခု ဖြစ်သည်။ `d1 == d2` သည်လည်း
`False` ဖြစ်သည်။ ဤ နေရာတွင် `==` သည် တန်ဖိုး မနှိုင်းယှဉ်ဘဲ object တူမတူသာ စစ်သည်။
တန်ဖိုး နှိုင်းယှဉ်လိုလျှင် `__eq__` ကို ကိုယ်တိုင် ရေးရမည်။ ထို အချက်ကို Expert အဆင့်တွင်
ပြန်တွေ့မည်။

## 3. အဆင့် 2 — Core: `__init__`, `self`, attribute နှင့် method

Beginner အဆင့်တွင် class ကို ဖောင်စာရွက်နှင့် နှိုင်းယှဉ်ခဲ့သည်။ ဤ အဆင့်တွင် ဖောင်
တစ်ခု ဖြစ်ပေါ်သည့် အစီအစဉ် တစ်ခုလုံးကို စာကြောင်း အဆင့်ဖြင့် ကြည့်မည်။ ထို အစီအစဉ်ကို
တိတိကျကျ သိလျှင် နောက်ပိုင်း error များ၏ အကြောင်းရင်းကို အလွယ်တကူ ရှာနိုင်သည်။

### 3.1 object တစ်ခု ဖန်တီးခြင်း၏ အစီအစဉ်

`d = Dog("Buddy", 3)` ဟု ရေးလျှင် အဆင့် သုံးဆင့် ဖြစ်သည်။

1. `Dog` သည် class ဖြစ်သဖြင့် ခေါ်နိုင်သည်။ Python က memory တွင် object အလွတ်
   တစ်ခုကို ဖန်တီးသည်။ ထို object တွင် attribute မရှိသေးပါ။
2. ထို object ကို ပထမ argument အဖြစ် `Dog.__init__` သို့ ပေးလိုက်သည်။ ကျန်
   argument များ (`"Buddy"`၊ `3`) သည် နောက်မှ လိုက်သည်။
3. `__init__` ပြီးဆုံးလျှင် ထို object ကို caller ထံ ပြန်ပေးသည်။ `d` သည် ထို object
   ကို ရည်ညွှန်းသည်။

အဆင့် ၂ တွင် object သည် ရှိပြီး ဖြစ်သည်ကို သတိပြုပါ။ `__init__` သည် object ကို
ဖန်တီးခြင်း မဟုတ်ပါ။ ဖန်တီးပြီး ဖြစ်သည့် object ကို ပြည့်စေခြင်း ဖြစ်သည်။ ထို
အချက်ကို အောက်ပါ code က ပြသည်။

```python
order = []

class Probe:
    def __init__(self):
        order.append("init")

p = Probe()
print(order, isinstance(p, Probe))
```

```text
# → ['init'] True
```

`p` သည် `Probe` ၏ instance ဖြစ်ပြီး ဖြစ်သည်ကို `isinstance` က ပြသည်။ `__init__`
ထဲတွင် `p` ကို မသိသေးသော်လည်း `self` မှတစ်ဆင့် ထို object ကို ကိုင်တွယ်နိုင်သည်။

### 3.2 `__init__` ၏ တာဝန်

`__init__` သည် attribute များကို သတ်မှတ်သည့် နေရာ ဖြစ်သည်။ ၎င်း၏ တာဝန် နှစ်ခု
သာ ရှိသည်။

- object တွင် လိုအပ်သည့် attribute အားလုံးကို ဖန်တီးခြင်း။
- လက်ခံသည့် argument များကို စစ်ဆေးပြီး မှားယွင်းလျှင် exception မြှင့်တင်ခြင်း။

`__init__` သည် `None` ကို ပြန်ရမည်။ အခြား တန်ဖိုး ပြန်လျှင် Python က `TypeError`
မြှင့်တင်သည်။ ဤ စည်းမျဉ်းသည် မတော်တဆ ရလဒ် ပြန်မိခြင်းကို တားဆီးသည်။

```python
class BadInit:
    def __init__(self):
        return 5

try:
    BadInit()
except TypeError as exc:
    print("TypeError:", exc)
```

```text
# → TypeError: __init__() should return None, not 'int'
```

ထို error စာသားတွင် function အမည် မပါဘဲ `__init__()` ဟုသာ ပြသည်ကို သတိပြုပါ။
error ကို ဖတ်သည့်အခါ "မည်သည့် class ၏ `__init__` နည်း" ဟု မေးရမည်။ traceback ၏
အပေါ်ပိုင်းတွင် class နှင့် ဖိုင် အမည် ပါသည်။

`__init__` ထဲတွင် စစ်ဆေးမှု ထည့်ခြင်းက မှားယွင်းသည့် object ကို တည်ဆောက်ချိန်တွင်
ချက်ချင်း ရပ်စေသဖြင့် ချို့ယွင်းချက်ကို လျင်မြန်စွာ တွေ့စေသည်။

```python
class Account:
    def __init__(self, owner, balance=0):
        if balance < 0:
            raise ValueError("opening balance cannot be negative")
        self.owner = owner
        self.balance = balance

    def describe(self):
        return f"{self.owner}: {self.balance}"

print(Account("Krish").describe())
try:
    Account("Krish", -100)
except ValueError as exc:
    print("ValueError:", exc)
```

```text
# → Krish: 0
# → ValueError: opening balance cannot be negative
```

`Account("Krish")` သည် `balance=0` ကို အသုံးပြုသည်။ default argument သည်
`__init__` ၏ signature တွင် ပါသဖြင့် ခေါ်သူသည် မပေးလည်း ရသည်။ ဤ နေရာတွင်
`0` သည် immutable ဖြစ်သဖြင့် ဘေး အာနိသင် မရှိပါ။ 3.6 တွင် mutable default ၏
ပြဿနာကို ကြည့်မည်။

### 3.3 `self` သည် keyword မဟုတ်ပါ

`self` သည် Python ၏ keyword မဟုတ်ပါ။ method ၏ ပထမ parameter အတွက် သတ်မှတ်ထားသည့်
အမည် တစ်ခုသာ ဖြစ်သည်။ `this` ဟု အမည်ပြောင်းလည်း အလုပ်လုပ်သည်။

```python
class Dog:
    def __init__(this, name):
        this.name = name

    def bark(this):
        return f"{this.name} says woof"

print(Dog("Buddy").bark())
print(Dog.bark(Dog("Lucy")))
```

```text
# → Buddy says woof
# → Lucy says woof
```

ဤ code သည် run သည်။ သို့သော် `this` ကို မသုံးသင့်ပါ။ အကြောင်းရင်း နှစ်ခု ရှိသည်။
ပထမ — Python စာပေ တစ်ခုလုံးတွင် `self` ကို သုံးသဖြင့် ဖတ်ရှုသူသည် ချက်ချင်း
နားလည်သည်။ ဒုတိယ — editor နှင့် linter အများစုသည် `self` ကို အထူး ကိုင်တွယ်သည်။

အရေးကြီးသည့် အချက်မှာ `d.bark()` နှင့် `Dog.bark(d)` သည် တူညီခြင်း ဖြစ်သည်။
ပထမပုံစံကို bound call၊ ဒုတိယပုံစံကို unbound call ဟု ခေါ်သည်။ Python က
`d.bark` ကို ရှာသည့်အခါ class ထဲမှ function ကို ယူပြီး `d` ကို ပထမ argument
အဖြစ် ချိတ်ထားသည့် bound method တစ်ခု ဖန်တီးပေးသည်။

```python
class Box:
    def __init__(self, v):
        self.v = v

    def show(self):
        return self.v

b = Box(7)
print(Box.show(b))
print(Box.show.__name__)
```

```text
# → 7
# → show
```

`Box.show` သည် class ၏ attribute ဖြစ်သည့် function ဖြစ်သည်။ `b.show` သည် ထို
function နှင့် `b` ကို ချိတ်ထားသည့် အရာ ဖြစ်သည်။ `b.show.__self__` သည် `b` ဖြစ်ပြီး
`b.show.__func__` သည် `Box.show` ဖြစ်သည်။ ဤ အချက်သည် နောက်ပိုင်း decorator
နှင့် callback များတွင် အရေးပါလာမည်။

### 3.4 attribute နှင့် method ကွာခြားချက်

attribute သည် တန်ဖိုး တစ်ခု ဖြစ်သည်။ method သည် ခေါ်နိုင်သည့် function တစ်ခု
ဖြစ်သည်။ နှစ်ခုလုံးကို `obj.name` ဖြင့် ရယူသဖြင့် မျက်စိဖြင့် ခွဲရ ခက်သည်။
`callable()` က ခွဲပေးသည်။

```python
class Temp:
    def __init__(self):
        self.value = 21

    def report(self):
        return f"{self.value}C"

t = Temp()
print(type(t.value).__name__, callable(t.value))
print(type(t.report).__name__, callable(t.report))
print(t.report.__self__ is t)
print(t.report())
```

```text
# → int False
# → method True
# → True
# → 21C
```

`t.value` သည် `int` ဖြစ်ပြီး ခေါ်နိုင်ခြင်း မရှိပါ။ `t.report` သည် `method` ဖြစ်ပြီး
ခေါ်နိုင်သည်။ `t.report.__self__ is t` က `True` ဖြစ်သည်ကို ကြည့်ပါ — bound
method သည် object ကို မှတ်ထားသည်။ ထို့ကြောင့် ထို method ကို object တစ်ခုမှ
နောက်တစ်ခုသို့ လွှဲပေးလျှင် ပထမ object ကိုသာ ဆက်လက် ကိုင်တွယ်သည်။

method သည် အမှန်တကယ် class ၏ attribute ဖြစ်သည်။ `vars(Temp)` ထဲတွင် `report`
ကို တွေ့နိုင်သည်။ `vars(t)` ထဲတွင် မပါပါ။ ဤ ကွာခြားချက်သည် class attribute နှင့်
instance attribute ၏ အခြေခံ ဖြစ်သည်။

### 3.5 method ထဲမှ attribute ကို ပြောင်းခြင်း

method ထဲတွင် `self.x = ...` ဟု ရေးလျှင် object ၏ attribute ကို ပြန်သတ်မှတ်သည်။
`self.items.append(...)` ဟု ရေးလျှင် attribute ကို မပြန်သတ်မှတ်ဘဲ ထို attribute
ရည်ညွှန်းနေသည့် list ကို ပြင်သည်။ နှစ်ခုသည် မတူပါ။

- `self.items = [...]` — attribute အသစ် တစ်ခု သတ်မှတ်သည်။ အဟောင်း list ကို
  အခြား နေရာက ကိုင်ထားလျှင် ထို နေရာက အဟောင်းကိုသာ ဆက်မြင်သည်။
- `self.items.append(...)` — list တစ်ခုတည်းကို ပြင်သည်။ list ကို ကိုင်ထားသည့်
  နေရာ အားလုံး အပြောင်းအလဲကို မြင်သည်။

ဤ ကွာခြားချက်သည် နောက်ပိုင်း bug များ၏ အဓိက အရင်းအမြစ် ဖြစ်သည်။ method
တစ်ခုက "ပြင်သည်" ဟု ဆိုလျှင် ဘယ်အရာကို ပြင်သည်ကို တိတိကျကျ သိရမည်။

```python
class Cart:
    def __init__(self, items=None):
        self.items = list(items) if items is not None else []

    def add(self, name):
        self.items.append(name)

    def clear_wrong(self):
        self.items = []

    def clear_right(self):
        self.items.clear()

c = Cart()
c.add("pen")
c.add("book")
alias = c.items
print(c.items, len(alias))
c.clear_right()
print(c.items, alias, c.items is alias)
```

```text
# → ['pen', 'book'] 2
# → [] [] True
```

`clear_right` သည် list ကို နေရာတည်းတွင် ရှင်းသဖြင့် `alias` သည်လည်း အလွတ်
ဖြစ်သွားသည်။ `clear_wrong` ကို ခေါ်လျှင် `self.items` သည် list အသစ် တစ်ခုကို
ညွှန်မည် ဖြစ်ပြီး `alias` သည် အဟောင်း list ကို ဆက်ညွှန်နေမည်။ ထို အခြေအနေတွင်
"ရှင်းပြီး" ဟု ထင်ရသော်လည်း အခြား နေရာက ဒေတာ အဟောင်းကို မြင်နေမည်။

### 3.6 `__init__` ၏ mutable default

default argument ကို function သတ်မှတ်သည့် အချိန်တွင် တစ်ကြိမ်သာ တွက်သည်။
ထို့ကြောင့် default သည် list သို့မဟုတ် dict ဖြစ်လျှင် instance အားလုံး တူညီသည့်
အရာကို မျှဝေ သုံးမည်။

```python
class Tags:
    def __init__(self, items=[]):
        self.items = items

    def add(self, x):
        self.items.append(x)

t1, t2 = Tags(), Tags()
t1.add("a")
print(t1.items, t2.items, t1.items is t2.items)
```

```text
# → ['a'] ['a'] True
```

`t2` ကို ဘာမျှ မလုပ်ရသေးသော်လည်း `t2.items` တွင် `"a"` ပါနေသည်။ အကြောင်းရင်းမှာ
default list သည် `__init__` ၏ default တန်ဖိုး တစ်ခုတည်း ဖြစ်ပြီး instance နှစ်ခုလုံး
ထို list တစ်ခုတည်းကို ရည်ညွှန်းနေခြင်း ဖြစ်သည်။ ဖြေရှင်းချက်မှာ `None` ကို
default အဖြစ် သုံးပြီး ထဲတွင် list အသစ် ဖန်တီးခြင်း ဖြစ်သည်။

```python
class Tags2:
    def __init__(self, items=None):
        self.items = list(items) if items is not None else []

    def add(self, x):
        self.items.append(x)

u1, u2 = Tags2(), Tags2()
u1.add("a")
print(u1.items, u2.items, u1.items is u2.items)
print(Tags2(["x", "y"]).items)
```

```text
# → ['a'] [] False
# → ['x', 'y']
```

`list(items)` ဟု ကူးယူခြင်းသည် အရေးကြီးသည်။ caller ပေးလိုက်သည့် list ကို
တိုက်ရိုက် သိမ်းလျှင် caller က ထို list ကို နောက်ပိုင်း ပြင်လျှင် object ၏
အခြေအနေ ပါ ပြောင်းသွားမည်။

### 3.7 class attribute ဆိုသည်မှာ

class body ထဲတွင် `def` မဟုတ်ဘဲ တိုက်ရိုက် သတ်မှတ်သည့် အမည်သည် class attribute
ဖြစ်သည်။ ၎င်းသည် class တစ်ခုလုံးတွင် တစ်ခုတည်း ရှိသည်။ instance အားလုံး ထို
တစ်ခုတည်းကို မြင်သည်။

```python
class Settings:
    retries = 3

s1 = Settings()
s2 = Settings()
print(s1.retries, s2.retries, "retries" in vars(s1))
Settings.retries = 5
print(s1.retries, s2.retries)
s1.retries = 9
print(s1.retries, s2.retries, "retries" in vars(s1))
```

```text
# → 3 3 False
# → 5 5
# → 9 5 True
```

ပထမ လိုင်းတွင် `s1.retries` နှင့် `s2.retries` နှစ်ခုလုံး `3` ဖြစ်ပြီး `vars(s1)` ထဲတွင်
`retries` မပါပါ။ ဆိုလိုသည်မှာ တန်ဖိုးသည် `s1` တွင် မရှိဘဲ class တွင် ရှိသည်။
`Settings.retries = 5` ဟု class ကို ပြင်လျှင် instance နှစ်ခုလုံး `5` ကို မြင်သည်။
`s1.retries = 9` ဟု instance ကို ပြင်လျှင် `s1` တွင် attribute အသစ် ဖြစ်လာပြီး
`s2` သည် class ၏ `5` ကို ဆက်မြင်သည်။ ဤ ဖြစ်စဉ်ကို shadowing ဟု ခေါ်သည်။

### 3.8 ဖတ်ခြင်း နှင့် ရေးခြင်း မတူညီခြင်း

အပေါ်က ဥပမာ၏ အဓိက အချက်မှာ ဖတ်ခြင်းနှင့် ရေးခြင်း မတူညီခြင်း ဖြစ်သည်။

- `obj.name` ဖတ်လျှင် Python က instance ၏ `__dict__` တွင် အရင် ရှာသည်။ မတွေ့လျှင်
  class ၏ `__dict__` သို့ ဆက်သွားသည်။
- `obj.name = value` ရေးလျှင် instance ၏ `__dict__` တွင်သာ ရေးသည်။ class ကို
  ဘယ်တော့မျှ မထိပါ။

ထို့ကြောင့် `self.count += 1` ဟု ရေးလျှင် instance attribute အသစ် ဖြစ်လာမည် ဖြစ်ပြီး
class attribute ကို မပြင်ပါ။ class attribute ကို ပြင်လိုလျှင် class အမည်ဖြင့်
တိတိကျကျ ရေးရမည်။

```python
class Counter:
    total = 0

    def __init__(self):
        self.hits = 0

    def hit(self):
        self.hits += 1
        Counter.total += 1

a = Counter()
b = Counter()
a.hit()
a.hit()
b.hit()
print(a.hits, b.hits)
print(Counter.total)
print("total" in vars(a), "total" in vars(Counter))
```

```text
# → 2 1
# → 3
# → False True
```

`a.hits` နှင့် `b.hits` သည် သီးခြား ဖြစ်သဖြင့် `2` နှင့် `1` ဖြစ်သည်။
`Counter.total` သည် class attribute ဖြစ်သဖြင့် object အားလုံး၏ လုပ်ဆောင်မှုကို
စုစည်းသည်။ `vars(a)` ထဲတွင် `total` မပါသည်ကို ကြည့်ပါ — `a` သည် ၎င်း၏
attribute အဖြစ် `total` ကို မသိမ်းထားပါ။

အောက်ပါ လုပ်ဆောင်ချက်က မှားယွင်းသည့် ပုံစံကို ပြသည်။

```python
class Counter:
    total = 3          # အထက်က ဥပမာ၏ နောက်ဆုံး တန်ဖိုး

class Shadow(Counter):
    def hit_wrong(self):
        self.total += 1

s = Shadow()
s.hit_wrong()
print(s.total, Counter.total, "total" in vars(s))
```

```text
# → 4 3 True
```

`s.total += 1` သည် `s.total` ကို ဖတ်သည်၊ `1` ပေါင်းပြီး
`s.__dict__` တွင် ရေးသည်။ ထို့ကြောင့် `s.total` သည် `4` ဖြစ်လာပြီး `Counter.total`
သည် `3` တွင် ရပ်နေသည်။ `"total" in vars(s)` က `True` ဖြစ်လာသည်။ class attribute
ကို ပြင်လိုသည့် ရည်ရွယ်ချက်ဖြင့် ရေးခဲ့သည့် code က instance attribute အသစ်
ဖန်တီးလိုက်ခြင်း ဖြစ်သည်။

### 3.9 mutable class attribute

class attribute သည် instance အားလုံး မျှဝေ သုံးသဖြင့် mutable ဖြစ်လျှင် အန္တရာယ်
ရှိသည်။ အောက်ပါ ဥပမာတွင် `tags` သည် list တစ်ခုတည်း ဖြစ်သည်။

```python
class Bad:
    tags = []

    def add(self, tag):
        self.tags.append(tag)

p, q = Bad(), Bad()
p.add("x")
print(q.tags, p.tags is q.tags)
```

```text
# → ['x'] True
```

`q` ကို ဘာမျှ မလုပ်ရသေးသော်လည်း `q.tags` တွင် `"x"` ရှိသည်။ `p.tags is q.tags`
က `True` ဖြစ်သဖြင့် list တစ်ခုတည်းကို နှစ်ခုလုံး ညွှန်နေသည်။ `append` သည်
attribute ကို ပြန်မသတ်မှတ်ဘဲ list ကို ပြင်သဖြင့် class တွင် ရှိသည့် list
တစ်ခုတည်း ပြောင်းသွားသည်။ ဖြေရှင်းချက်မှာ instance attribute ကို `__init__` ထဲတွင်
သတ်မှတ်ခြင်း ဖြစ်သည်။

```python
class Good:
    tags = ()

    def __init__(self, tags=None):
        self.tags = list(tags) if tags is not None else []

    def add(self, tag):
        self.tags.append(tag)

g1, g2 = Good(), Good()
g1.add("x")
print(g1.tags, g2.tags, g1.tags is g2.tags)
print(Good.tags)
```

```text
# → ['x'] [] False
# → ()
```

class attribute ကို immutable `()` ထားခြင်းသည် ရည်ရွယ်ချက်ကို ဖော်ပြသည် —
"မျှဝေသည့် တန်ဖိုး ရှိသည်၊ သို့သော် instance တစ်ခုစီက ကိုယ်ပိုင် list ထားသည်" ဟု
ဖြစ်သည်။

### 3.10 instance တစ်ခု၏ memory ပုံစံ

object တစ်ခုတွင် attribute များ ဘယ်လို သိမ်းထားသည်ကို သိလျှင် shadowing ကို
အလွတ်ကျက်ရန် မလိုပါ။ Python သည် instance တစ်ခုစီအတွက် dict တစ်ခု (သို့မဟုတ်
`__slots__` ရှိလျှင် ကွက်လပ် တိုက်ရိုက်) ကို သိမ်းထားသည်။ method များသည်
class ၏ dict ထဲတွင် တစ်ခုတည်း ရှိသည်။

```text
 instance p1          class Point
+-------------+       +-------------+
| __dict__    |       | __dict__    |
|   x = 2     |       |   area      |
|   y = 5     |       |   __init__  |
+-------------+       +-------------+
         |                     ^
         | no "area" here      |
         +--- fallback --------+
```

**Figure 1 — instance dict နှင့် class dict ၏ ခွဲထားမှု**

ပုံရှင်းလင်းချက်။ ဘယ်ဘက် အကွက်သည် `p1` ဟူသည့် object တစ်ခု၏ ကိုယ်ပိုင် dict ဖြစ်ပြီး
`x` နှင့် `y` ဟူသည့် ကွက်လပ် နှစ်ခုသာ ပါသည်။ ညာဘက် အကွက်သည် `Point` class ၏ dict
ဖြစ်ပြီး `area` နှင့် `__init__` ဟူသည့် method များ ပါသည်။ အောက်ခြေ မြှားသည်
"`p1.area` ကို ရှာလျှင် ဘယ်ဘက်တွင် မတွေ့သဖြင့် ညာဘက်သို့ ပြန်လှည့်သည်" ဟု
ဖတ်ရသည်။ ထို့ကြောင့် `p1` တွင် `area` ဟူသည့် attribute မရှိသော်လည်း `p1.area`
ဟု ရေးနိုင်သည်။ ပုံတွင် ဘယ်ဘက် အကွက်က သေးငယ်ပြီး ညာဘက် အကွက်က ကြီးသည်ကို
ကြည့်ပါ — object တစ်ထောင်ရှိလျှင် ဘယ်ဘက် အကွက် တစ်ထောင် ရှိမည် ဖြစ်သော်လည်း
ညာဘက် အကွက်သည် တစ်ခုတည်း ဖြစ်သည်။ ထို အချက်က memory သက်သာမှု၏ အခြေခံ
ဖြစ်သည်။

### 3.11 attribute ရှာဖွေပုံ အစီအစဉ်

```mermaid
flowchart TD
    S["p1.area"] --> A{"p1.__dict__ တွင် ရှိသလား"}
    A -- "ရှိ" --> V["ထို တန်ဖိုး ပြန်ပေး"]
    A -- "မရှိ" --> B{"type(p1).__dict__ တွင် ရှိသလား"}
    B -- "ရှိ" --> W{"function လား"}
    B -- "မရှိ" --> C["MRO အတိုင်း parent class များသို့"]
    C --> E["မတွေ့လျှင် AttributeError"]
    W -- "ဟုတ်" --> F["bound method ဖန်တီး"]
    W -- "မဟုတ်" --> V
    F --> V
```

**Figure 2 — `obj.name` တစ်ခု ရှာဖွေသည့် အစီအစဉ်**

ပုံရှင်းလင်းချက်။ ရှာဖွေမှုသည် `p1.__dict__` မှ စသည်။ ထို နေရာတွင် တွေ့လျှင်
ချက်ချင်း ပြန်ပေးသည် — class ကို လုံးဝ မကြည့်ပါ။ မတွေ့လျှင် `type(p1).__dict__`
သို့ ဆက်သွားသည်။ ထို နေရာတွင် တွေ့သည့် အရာသည် function ဖြစ်လျှင် Python က
`p1` ကို ပထမ argument အဖြစ် ချိတ်ထားသည့် bound method တစ်ခု ဖန်တီးပေးသည်။
function မဟုတ်လျှင် (ဥပမာ `retries = 3` ကဲ့သို့ ကိန်း) တန်ဖိုးကို တိုက်ရိုက်
ပြန်ပေးသည်။ နှစ်ခုလုံး မတွေ့လျှင် MRO အတိုင်း parent class များသို့ ဆက်သွားပြီး
အဆုံးတွင် `object` ကိုပါ စစ်သည်။ တစ်နေရာမှ မတွေ့လျှင် `AttributeError` ဖြစ်သည်။
ဤ အစီအစဉ်ကို သိထားလျှင် `s1.retries = 9` က class ကို မထိဘဲ instance တွင်
attribute အသစ် ဖန်တီးသည်ကို ရှင်းပြနိုင်သည် — ရေးသည့်အခါ ပထမ အကွက်တွင်သာ
ရေးသဖြင့် ဖြစ်သည်။

## 4. အဆင့် 3 — Advanced: inheritance, `super()`, polymorphism, `abc`

### 4.1 inheritance ဆိုသည်မှာ

inheritance သည် class တစ်ခုက အခြား class ၏ attribute နှင့် method ကို ဆက်ခံခြင်း
ဖြစ်သည်။ ဆက်ခံသည့် class ကို child class (subclass) ဟု ခေါ်ပြီး မူလ class ကို
parent class (base class၊ superclass) ဟု ခေါ်သည်။ code ထပ်ရေးရန် မလိုဘဲ ဆက်စပ်
သည့် အပြုအမူကို ပြန်သုံးနိုင်သည်။

inheritance သည် "A သည် B တစ်မျိုး ဖြစ်သည်" (is-a) ဆက်စပ်မှု ရှိလျှင် သင့်လျော်သည်။
`SavingsAccount` သည် `Account` တစ်မျိုး ဖြစ်သည်။ `Car` သည် `Vehicle` တစ်မျိုး
ဖြစ်သည်။ "A တွင် B ရှိသည်" (has-a) ဆက်စပ်မှု ဖြစ်လျှင် inheritance မသင့်လျော်ပါ —
ထို အခြေအနေတွင် attribute အဖြစ် ထည့်ခြင်းက ပိုရှင်းသည်။

### 4.2 child class ရေးခြင်း နှင့် `super()`

```python
class Account:
    def __init__(self, owner, balance=0):
        self.owner = owner
        self.balance = balance

    def describe(self):
        return f"{self.owner}: {self.balance}"

class SavingsAccount(Account):
    def __init__(self, owner, balance, rate):
        super().__init__(owner, balance)
        self.rate = rate

    def describe(self):
        return super().describe() + f" (rate {self.rate})"

s = SavingsAccount("Krish", 5000, 0.05)
print(s.describe())
print(isinstance(s, Account), isinstance(s, SavingsAccount))
print(issubclass(SavingsAccount, Account))
```

```text
# → Krish: 5000 (rate 0.05)
# → True True
# → True
```

`class SavingsAccount(Account):` ဟူသည့် ကွင်းစထဲရှိ အမည်က parent ကို ပြသည်။
`super().__init__(owner, balance)` က parent ၏ constructor ကို ခေါ်သဖြင့် `owner`
နှင့် `balance` ကို ထပ်မံ မရေးရပါ။ `describe` ကို child တွင် ပြန်ရေးထားခြင်းကို
method overriding ဟု ခေါ်သည်။ `super().describe()` ဖြင့် parent ၏ မူရင်း
လုပ်ဆောင်ချက်ကို ခေါ်ပြီး ၎င်းအပေါ် ထပ်ဖြည့်သည်။ `isinstance(s, Account)` က
`True` ဖြစ်သဖြင့် child object ကို parent အမျိုးအစား အဖြစ် သုံးနိုင်သည်။
`issubclass` သည် class နှစ်ခုကို တိုက်ရိုက် နှိုင်းယှဉ်သည် — object မလိုပါ။

### 4.3 `super().__init__()` မေ့ခြင်း

child တွင် `__init__` ရေးပြီး `super().__init__()` ကို မေ့လျှင် parent ၏ attribute
များ လုံးဝ မဖန်တီးပါ။ error သည် ချက်ချင်း မပေါ်ဘဲ ထို attribute ကို ပထမဆုံး
ဖတ်သည့် နေရာတွင် ပေါ်သည်။

```python
import traceback

class Account:
    def __init__(self, owner, balance=0):
        self.owner = owner
        self.balance = balance

class Broken(Account):
    def __init__(self, owner):
        self.owner = owner

bad = Broken("Krish")
print(bad.owner)
try:
    print(bad.balance)
except AttributeError as exc:
    print("AttributeError:", exc)
```

```text
# → Krish
# → AttributeError: 'Broken' object has no attribute 'balance'
```

`bad.owner` သည် အလုပ်လုပ်သည် — child က ကိုယ်တိုင် သတ်မှတ်ထားသဖြင့် ဖြစ်သည်။
`bad.balance` တွင်မှ ပျက်သည်။ ဤ ကဲ့သို့ error သည် object ဖန်တီးချိန်နှင့်
အလှမ်းဝေးသည့် နေရာတွင် ပေါ်လျှင် ရှာရ ခက်သည်။ ထို့ကြောင့် `__init__` ရေးတိုင်း
`super().__init__(...)` ကို ပထမ စာကြောင်း အဖြစ် ရေးခြင်းသည် အလေ့အကျင့် ကောင်း
ဖြစ်သည်။

argument မပေးမိလျှင် ပေါ်သည့် error သည် ပိုရှင်းသည်။

```python
import traceback

class Order:
    def __init__(self, item, qty):
        self.item = item
        self.qty = qty

try:
    Order("pen")
except TypeError:
    print(traceback.format_exc().strip().splitlines()[-1])
```

```text
# → TypeError: Order.__init__() missing 1 required positional argument: 'qty'
```

traceback ၏ နောက်ဆုံး လိုင်းတွင် class အမည်နှင့် parameter အမည် နှစ်ခုလုံး ပါသည်။
error ဖတ်ရာတွင် ထို လိုင်းကို အရင် ဖတ်ပြီး မည်သည့် class ဖြစ်သည်ကို သိပြီးမှ
အပေါ်သို့ တက်ကာ ခေါ်သည့် နေရာကို ရှာသည်။ `traceback` module ကို import
လုပ်ထားရန် လိုသည်။

### 4.4 class အဆင့်ဆင့်

```mermaid
classDiagram
    class Account {
        +str owner
        +float balance
        +describe() str
        +deposit(amount) None
        +withdraw(amount) bool
    }
    class SavingsAccount {
        +float rate
        +describe() str
        +add_interest() None
    }
    class CurrentAccount {
        +float overdraft
        +withdraw(amount) bool
    }
    Account <|-- SavingsAccount
    Account <|-- CurrentAccount
```

**Figure 3 — Account မိသားစု၏ class အဆင့်ဆင့်**

ပုံရှင်းလင်းချက်။ ပုံသည် class သုံးခု၏ ဆက်စပ်မှုကို ပြသည်။ အပေါ်တွင် `Account`
ရှိပြီး `owner` နှင့် `balance` ဟူသည့် attribute နှစ်ခု၊ `describe`၊ `deposit`၊
`withdraw` ဟူသည့် method သုံးခု ပါဝင်သည်။ မြှားသည် အပေါ်သို့ ညွှန်ပြီး "ဆက်ခံသည်"
ဟု ဖတ်ရသည်။ အောက်ဘယ်တွင် `SavingsAccount` ရှိပြီး `rate` ကို ထပ်ဖြည့်ကာ
`describe` ကို ပြန်ရေးသည်။ အောက်ညာတွင် `CurrentAccount` ရှိပြီး `overdraft`
ကို ထပ်ဖြည့်ကာ `withdraw` ကို ပြန်ရေးသည်။ class နှစ်ခုလုံးသည် `Account` ၏
`deposit` ကို မပြင်ဘဲ ဆက်ခံသဖြင့် ထို method ကို တစ်ကြိမ်တည်း ရေးထားခြင်းက
နှစ်နေရာတွင် အသုံးဝင်သည်။ `Account` ကို ပြင်လျှင် child နှစ်ခုလုံးတွင်
အကျိုးသက်ရောက်သည်။ ဤ ပုံက "တစ်နေရာတည်း သတ်မှတ်၊ နေရာများစွာ အသုံးချ" ဟူသည့်
inheritance ၏ အဓိက အကျိုးကျေးဇူးကို ပြသည်။

### 4.5 MRO — method တစ်ခုကို ဘယ် class မှ ရှာမည်

child တွင် method တစ်ခု မရှိလျှင် Python က parent သို့ ဆက်သွားသည်။ parent နှစ်ခု
ရှိလျှင် အစီအစဉ်ကို MRO (Method Resolution Order) က သတ်မှတ်သည်။ MRO ကို
`Cls.__mro__` ဖြင့် ကြည့်နိုင်သည်။

```python
class A:
    def who(self):
        return "A"

class B(A):
    def who(self):
        return "B>" + super().who()

class C(A):
    def who(self):
        return "C>" + super().who()

class D(B, C):
    def who(self):
        return "D>" + super().who()

print(D().who())
print([c.__name__ for c in D.__mro__])
```

```text
# → D>B>C>A
# → ['D', 'B', 'C', 'A', 'object']
```

`D` တွင် `who` ရှိသည်၊ ၎င်းက `super().who()` ကို ခေါ်သည်။ `super()` သည် "MRO
ထဲမှ နောက်တစ်ခု" ကို ရည်ညွှန်းသည်။ `D` ၏ MRO သည် `D, B, C, A, object` ဖြစ်သဖြင့်
`B` သို့ သွားသည်။ `B` က ထပ်ခေါ်လျှင် `C` သို့ သွားသည်။ `C` က ထပ်ခေါ်လျှင် `A`
သို့ သွားသည်။ ထို့ကြောင့် `D>B>C>A` ထွက်သည်။ `A` သည် `B` နှင့် `C` နှစ်ခုလုံး၏
parent ဖြစ်သော်လည်း တစ်ကြိမ်သာ ခေါ်ခံရသည်ကို သတိပြုပါ — MRO သည် class တစ်ခုကို
တစ်ကြိမ်သာ ပါစေသည်။

```mermaid
flowchart TD
    D["D"] --> B["B"]
    D --> C["C"]
    B --> A["A"]
    C --> A
    A --> O["object"]
```

**Figure 4 — `D(B, C)` ၏ MRO နှင့် `super()` ၏ လမ်းကြောင်း**

ပုံရှင်းလင်းချက်။ ပုံသည် class ငါးခု၏ ဆက်စပ်မှုကို သစ်ပင် ပုံစံဖြင့် ပြသည်။ `D`
သည် ထိပ်တွင် ရှိပြီး `B` နှင့် `C` နှစ်ခုလုံးသို့ မြှား နှစ်ခု ထွက်သည်။ `B` နှင့်
`C` နှစ်ခုလုံးသည် `A` သို့ ဆက်သွားပြီး `A` သည် `object` သို့ ဆက်သွားသည်။
ဤ ပုံတွင် မြှားများက "ဆက်ခံသည်" ကို ပြသည်။ `D().who()` ခေါ်လျှင် လမ်းကြောင်းသည်
မြှားအတိုင်း မဟုတ်ဘဲ MRO စာရင်း `D, B, C, A, object` အတိုင်း ဖြစ်သည်။ ဆိုလိုသည်မှာ
`D` ပြီးလျှင် `B`၊ ထို့နောက် `C`၊ ထို့နောက် `A` ဖြစ်သည်။ `B` မှ `A` သို့
တိုက်ရိုက် ခုန်ခြင်း မရှိပါ — `super()` က MRO ထဲမှ နောက်တစ်ခုကို ယူသဖြင့် `C`
ကို မလွန်ဆန်နိုင်ပါ။ ထို အစီအစဉ်ကို C3 linearization ဟု ခေါ်ပြီး Python က
class ဖန်တီးချိန်တွင် တွက်ထားသည်။ `A` သည် ပုံတွင် နှစ်ကြိမ် ချိတ်ဆက်ခံရသော်လည်း
MRO တွင် တစ်ကြိမ်သာ ပါသည်ကို တွေ့ရသည်။

multi-inheritance ကို အလွန်အကျွံ သုံးလျှင် MRO ကို ခြေရာခံရ ခက်လာသည်။
class တစ်ခုကို parent နှစ်ခုထက် ပိုမပေးခြင်းသည် ဖတ်ရှုရ လွယ်စေသည်။

### 4.6 method overriding

child က parent ၏ method ကို အမည်တူဖြင့် ပြန်ရေးခြင်းကို overriding ဟု ခေါ်သည်။
ပြန်ရေးသည့် method သည် parent ၏ မူရင်းကို အလိုအလျောက် မခေါ်ပါ။ လိုအပ်လျှင်
`super()` ဖြင့် ကိုယ်တိုင် ခေါ်ရသည်။

```python
class Report:
    def header(self):
        return "=== report ==="

    def render(self):
        return [self.header(), "body"]

class ShortReport(Report):
    def header(self):
        return "--- short ---"

print(Report().render())
print(ShortReport().render())
```

```text
# → ['=== report ===', 'body']
# → ['--- short ---', 'body']
```

`ShortReport` သည် `render` ကို မပြင်ပါ။ `header` ကိုသာ ပြန်ရေးသည်။ `render`
သည် `self.header()` ဟု ခေါ်သဖြင့် ခေါ်ခံရသည့် object ၏ class အလိုက် မတူညီသည့်
`header` ကို ရသည်။ ဤ ပုံစံကို template method ဟု ခေါ်သည် — parent က အစီအစဉ်ကို
သတ်မှတ်ပြီး child က အစိတ်အပိုင်း တစ်ခုကို ဖြည့်သည်။

### 4.7 polymorphism

polymorphism ဆိုသည်မှာ မတူညီသည့် class များကို တူညီသည့် ပုံစံဖြင့် ကိုင်တွယ်နိုင်ခြင်း
ဖြစ်သည်။ child class တစ်ခုစီက ထို method ကို ကိုယ်ပိုင် ပုံစံဖြင့် အကောင်အထည်ဖော်
သည်။ ခေါ်သည့် code က object ၏ class ကို မသိလည်း ရသည်။

```python
class Shape:
    def area(self):
        raise NotImplementedError

class Rectangle(Shape):
    def __init__(self, w, h):
        self.w, self.h = w, h

    def area(self):
        return self.w * self.h

class Circle(Shape):
    def __init__(self, r):
        self.r = r

    def area(self):
        return round(3.14159 * self.r ** 2, 2)

for shape in (Rectangle(4, 5), Circle(3)):
    print(type(shape).__name__, shape.area())
```

```text
# → Rectangle 20
# → Circle 28.27
```

loop ထဲရှိ `shape.area()` သည် object ၏ class အလိုက် မတူညီသည့် code ကို run သည်။
ခေါ်သည့် နေရာတွင် `if isinstance(...)` ဖြင့် ခွဲခြားရန် မလိုအပ်ပါ။ class အသစ်
ထပ်ထည့်လျှင်လည်း loop ကို မပြင်ရပါ။ ထို အချက်သည် polymorphism ၏ အဓိက တန်ဖိုး
ဖြစ်သည်။

polymorphism သည် inheritance မလိုဘဲ ဖြစ်နိုင်သည်။ Python က object ၏ class ကို
မစစ်ဘဲ method ရှိမရှိကိုသာ စစ်သည်။ ဤ အခြေအနေကို duck typing ဟု ခေါ်သည်။

```python
class CsvReport:
    def render(self):
        return "csv:1,2,3"

class JsonReport:
    def render(self):
        return 'json:{"a": 1}'

class HtmlReport:
    def render(self):
        return "<table></table>"

for rep in (CsvReport(), JsonReport(), HtmlReport()):
    print(rep.render())
```

```text
# → csv:1,2,3
# → json:{"a": 1}
# → <table></table>
```

class သုံးခုသည် parent တူတူ မရှိပါ။ `render` ဟူသည့် အမည်တူ method ရှိရုံဖြင့်
တူညီသည့် loop ထဲတွင် အလုပ်လုပ်သည်။ duck typing သည် လိုအပ်ချက်ကို လျှော့ပေးသော်လည်း
"ဤ method ကို class တိုင်း ရေးရမည်" ဟု အာမမခံနိုင်ပါ။ ထို အာမခံချက်ကို `abc`
က ပေးသည်။

### 4.8 abstract base class

parent က method တစ်ခုကို သတ်မှတ်ထားသော်လည်း အကောင်အထည်ဖော်မှုကို child class
များတွင် မဖြစ်မနေ ရေးစေလိုလျှင် `abc` module ကို သုံးသည်။ `@abstractmethod`
ပါသည့် class ကို တိုက်ရိုက် မဖန်တီးနိုင်ပါ။

```python
from abc import ABC, abstractmethod

class Vehicle(ABC):
    @abstractmethod
    def start_engine(self):
        ...

class Car(Vehicle):
    def start_engine(self):
        return "Car engine started"

print(Car().start_engine())
try:
    Vehicle()
except TypeError as exc:
    print("TypeError:", exc)
print(Vehicle.__abstractmethods__)
print(isinstance(Car(), Vehicle), isinstance("x", Vehicle))
```

```text
# → Car engine started
# → TypeError: Can't instantiate abstract class Vehicle without an implementation for abstract method 'start_engine'
# → frozenset({'start_engine'})
# → True False
```

`Vehicle` ကို တိုက်ရိုက် ဖန်တီးလျှင် `TypeError` ဖြစ်သဖြင့် မပြည့်စုံသည့် object ကို
မဖန်တီးနိုင်ပါ။ `Car` က `start_engine` ကို အကောင်အထည်ဖော်ထားသဖြင့် ဖန်တီးနိုင်သည်။
`Vehicle.__abstractmethods__` သည် အကောင်အထည်ဖော်ရန် ကျန်နေသည့် အမည်များကို
`frozenset` အဖြစ် ပြသည်။ ၎င်းသည် အလွတ် ဖြစ်လျှင် class ကို ဖန်တီးနိုင်သည်။
abstract class သည် "ဤ method ကို child class တိုင်း ရေးရမည်" ဟူသည့် စာချုပ်
(contract) အဖြစ် ဆောင်ရွက်သည်။

child က method တစ်ခုကို မရေးသေးလျှင် ထို child သည်လည်း abstract ဖြစ်နေသည်။

```python
from abc import ABC, abstractmethod

class Vehicle(ABC):
    @abstractmethod
    def start_engine(self):
        ...

class Truck(Vehicle):
    pass

try:
    Truck()
except TypeError as exc:
    print("TypeError:", exc)
```

```text
# → TypeError: Can't instantiate abstract class Truck without an implementation for abstract method 'start_engine'
```

error စာသားတွင် `Truck` ဟု ပြသည်ကို သတိပြုပါ — ဖန်တီးရန် ကြိုးစားသည့် class ကို
ပြသည်။ မည်သည့် method ကျန်သည်ကိုလည်း တစ်ခါတည်း ပြသည်။ ထို့ကြောင့် ရှည်လျားသည့်
inheritance သစ်ပင်တွင် မည်သည့် child က မပြည့်စုံသည်ကို လျင်မြန်စွာ သိနိုင်သည်။

abstract method တွင် body ရှိနိုင်သည်။ ထို body ကို child က `super()` ဖြင့်
ခေါ်နိုင်သည်။

```python
from abc import ABC, abstractmethod

class Animal(ABC):
    @abstractmethod
    def speak(self):
        return "..."

class Cat(Animal):
    def speak(self):
        return "meow/" + super().speak()

print(Cat().speak())
```

```text
# → meow/...
```

`Animal.speak` သည် abstract ဖြစ်သော်လည်း `"..."` ကို ပြန်သည်။ `Cat` က
`super().speak()` ဖြင့် ထို မူရင်းကို ခေါ်နိုင်သည်။ ၎င်းကို default behaviour
ပေးရန် သုံးသည် — child က မဖြည့်လျှင် မရသော်လည်း ဖြည့်သည့်အခါ အခြေခံ အပိုင်းကို
ပြန်သုံးနိုင်သည်။

`isinstance` သည် ABC နှင့်လည်း အလုပ်လုပ်သည် — အထက်က block ၏ နောက်ဆုံး လိုင်းတွင်
`Car` object ကို `Vehicle` အမျိုးအစား အဖြစ် စစ်လျှင် `True` ရပြီး စာသားတစ်ခုကို
စစ်လျှင် `False` ရသည်။

### 4.9 inheritance ကို ဘယ်အခါ မသုံးသင့်သည်

inheritance သည် အားကောင်းသော်လည်း အမြဲ မှန်ကန်သည့် ရွေးချယ်မှု မဟုတ်ပါ။

- **ဆက်စပ်မှုက has-a ဖြစ်လျှင်** — `Car` တွင် `Engine` ရှိသည်။ `Car(Engine)`
  မဟုတ်ပါ။ `self.engine = Engine()` က မှန်သည်။
- **parent ကို ပြင်လျှင် child အားလုံး ပျက်နိုင်လျှင်** — inheritance သည်
  တင်းကျပ်သည့် ချိတ်ဆက်မှု ဖြစ်သည်။ parent ၏ attribute အမည် ပြောင်းလျှင် child
  အားလုံး လိုက်ပြင်ရသည်။ အစီအစဉ် (order) သာ မျှဝေလိုလျှင် 4.6 ၏ template
  method က ပိုသင့်လျော်သည်။

အဆုံးသတ် စည်းမျဉ်းမှာ — "is-a" ဖြစ်လျှင် inheritance၊ "has-a" ဖြစ်လျှင် attribute။
ဤ စည်းမျဉ်းကို လိုက်နာလျှင် class သစ်ပင် မရှုပ်ထွေးပါ။

## 5. အဆင့် 4 — Expert: encapsulation, property, magic method, တိုင်းတာမှု

### 5.1 encapsulation နှင့် အမည် စည်းမျဉ်း

encapsulation ဆိုသည်မှာ data နှင့် ၎င်းကို ကိုင်တွယ်သည့် method ကို တစ်ခုတည်းသော
ယူနစ်အဖြစ် ထုပ်ပိုးပြီး အတွင်းပိုင်း အခြေအနေကို ပြင်ပတွင် တိုက်ရိုက် မပြင်နိုင်စေရန်
ကန့်သတ်ခြင်း ဖြစ်သည်။ Python တွင် access modifier တင်းကျပ် မရှိပါ။ သို့သော်
အမည်ပေးသည့် စည်းမျဉ်း နှစ်ခုဖြင့် ရည်ရွယ်ချက်ကို ဖော်ပြသည်။

| ပုံစံ | အမည် | အဓိပ္ပာယ် |
|---|---|---|
| `name` | public | ပြင်ပတွင် တိုက်ရိုက် သုံးနိုင်သည် |
| `_name` | protected | အတွင်းပိုင်း သုံးရန်၊ ပြင်ပတွင် မသုံးသင့် |
| `__name` | private | name mangling ဖြင့် `_Class__name` ဖြစ်သည် |

`_name` သည် သဘောတူညီချက် (convention) သာ ဖြစ်သည်။ Python က ဘာမျှ မတားဆီးပါ။
`__name` ကို မူ class body အတွင်း compile အချိန်တွင် `_Class__name` ဟု အမည်ပြောင်း
သည်။ ထို လုပ်ဆောင်ချက်ကို name mangling ဟု ခေါ်သည်။

```python
class Wallet:
    def __init__(self):
        self._limit = 100
        self.__pin = 1234

w = Wallet()
print(w._limit)
print(w._Wallet__pin)
print(sorted(vars(w)))
try:
    print(w.__pin)
except AttributeError as exc:
    print("AttributeError:", exc)
```

```text
# → 100
# → 1234
# → ['_Wallet__pin', '_limit']
# → AttributeError: 'Wallet' object has no attribute '__pin'
```

`vars(w)` တွင် key သည် `__pin` မဟုတ်ဘဲ `_Wallet__pin` ဖြစ်သည်ကို ကြည့်ပါ။
ထို့ကြောင့် `w.__pin` ဟု ခေါ်လျှင် `AttributeError` ဖြစ်သည် — ထို အမည်ဖြင့်
attribute မရှိသဖြင့် ဖြစ်သည်။ `w._Wallet__pin` ဖြင့် ဖတ်နိုင်သည်။ ဤ အချက်က
name mangling သည် လုံခြုံရေး အာမခံချက် မဟုတ်ကြောင်း ပြသည်။

mangling သည် class တစ်ခုစီတွင် သီးခြား တွက်သည်။ child က `self.__pin` ရေးလျှင်
`_Sub__pin` ဖြစ်လာသဖြင့် parent ၏ `_Wallet__pin` နှင့် မတိုက်ခိုက်ပါ။ ဤ အချက်သည်
mangling ၏ အဓိက ရည်ရွယ်ချက် ဖြစ်သည် — မတော်တဆ ထပ်နေသည့် အမည်များကို
ကာကွယ်ခြင်း ဖြစ်သည်။

```python
class Wallet:
    def __init__(self):
        self._limit = 100
        self.__pin = 1234

class Sub(Wallet):
    def __init__(self):
        super().__init__()
        self.__pin = 999

s = Sub()
print(sorted(vars(s)))
```

```text
# → ['_Sub__pin', '_Wallet__pin', '_limit']
```

object တစ်ခုတည်းတွင် `__pin` နှစ်ခု ရှိသည်ဟု ထင်ရသော်လည်း အမှန်တွင် key နှစ်ခု
ဖြစ်သည်။ ဤ နေရာတွင် "private" ဟု ခေါ်ခြင်းသည် "ဤ attribute ကို ဤ class ၏
အတွင်းပိုင်း ကုဒ်အတွက်သာ" ဟု ဆိုလိုခြင်း ဖြစ်သည်။

### 5.2 property — attribute ကဲ့သို့ ဖတ်၊ method ကဲ့သို့ စစ်

`@property` သည် method ကို attribute ကဲ့သို့ ဖတ်နိုင်စေသည်။ အကျိုးကျေးဇူးမှာ
ဖတ်သည့် ကုဒ်ကို မပြင်ဘဲ နောက်ပိုင်းတွင် စစ်ဆေးမှု ထည့်နိုင်ခြင်း ဖြစ်သည်။

```python
class Temperature:
    def __init__(self, celsius):
        self._celsius = celsius

    @property
    def celsius(self):
        return self._celsius

    @celsius.setter
    def celsius(self, value):
        if value < -273.15:
            raise ValueError("below absolute zero")
        self._celsius = value

    @property
    def fahrenheit(self):
        return round(self._celsius * 9 / 5 + 32, 1)

t = Temperature(25)
print(t.celsius, t.fahrenheit)
t.celsius = 100
print(t.celsius, t.fahrenheit)
try:
    t.celsius = -300
except ValueError as exc:
    print("ValueError:", exc)
print(t.celsius)
```

```text
# → 25 77.0
# → 100 212.0
# → ValueError: below absolute zero
# → 100
```

`t.celsius` သည် method ကို ခေါ်နေသော်လည်း ကွင်းစ မလိုပါ။ `t.celsius = 100` ဟု
ရေးလျှင် setter ကို ခေါ်သည်။ `-300` ပေးလျှင် setter က `ValueError` မြှင့်တင်သည်။
အရေးကြီးသည့် အချက်မှာ error ဖြစ်ပြီးနောက် `t.celsius` သည် `100` တွင် ရှိနေခြင်း
ဖြစ်သည် — setter က စစ်ဆေးမှု မအောင်မြင်လျှင် မူရင်း တန်ဖိုးကို မထိပါ။
`fahrenheit` သည် တန်ဖိုး သိမ်းမထားဘဲ တွက်သည်။ ထို ကဲ့သို့ property ကို
computed property ဟု ခေါ်သည်။

setter မရှိလျှင် property သည် ဖတ်ရန် သီးသန့် ဖြစ်သည်။

```python
class Config:
    def __init__(self):
        self._name = "app"

    @property
    def name(self):
        return self._name

c = Config()
print(c.name)
try:
    c.name = "other"
except AttributeError as exc:
    print("AttributeError:", exc)
print(type(Config.name).__name__)
```

```text
# → app
# → AttributeError: property 'name' of 'Config' object has no setter
# → property
```

`type(Config.name).__name__` က `property` ဖြစ်သည်။ ဆိုလိုသည်မှာ `name` သည်
class အဆင့်တွင် ရှိသည့် descriptor တစ်ခု ဖြစ်သည်၊ instance ၏ dict ထဲတွင်
မဟုတ်ပါ။ ထို အတွက်ကြောင့် property သည် instance ၏ `__dict__` ထဲတွင် တူညီသည့်
အမည် ရှိနေလျှင်တောင် ဦးစားပေး အလုပ်လုပ်သည်။

property သည် class အဆင့်တွင် တစ်ခုတည်း ရှိသဖြင့် memory အပိုမကုန်ပါ။ သို့သော်
ဖတ်တိုင်း function ခေါ်သဖြင့် တိုက်ရိုက် attribute ဖတ်ခြင်းထက် နှေးသည်။

### 5.3 `__str__` နှင့် `__repr__`

`__str__` သည် အသုံးပြုသူ ဖတ်ရန် ဖြစ်ပြီး `__repr__` သည် developer အတွက် တိကျသည့်
ကိုယ်စားပြုမှု ဖြစ်သည်။ `print` က `__str__` ကို အရင် သုံးပြီး မရှိလျှင် `__repr__`
ကို သုံးသည်။ list ကဲ့သို့ container က element များကို ပြသည့်အခါ `__repr__` ကို
သုံးသည်။

```python
class Money:
    def __init__(self, amount, currency="MMK"):
        self.amount = amount
        self.currency = currency

    def __repr__(self):
        return f"Money({self.amount!r}, {self.currency!r})"

    def __str__(self):
        return f"{self.amount:,} {self.currency}"

print(Money(1500))
print(repr(Money(1500)))
print([Money(1500), Money(20)])
print(f"{Money(1500)!r} | {Money(1500)}")
```

```text
# → 1,500 MMK
# → Money(1500, 'MMK')
# → [Money(1500, 'MMK'), Money(20, 'MMK')]
# → Money(1500, 'MMK') | 1,500 MMK
```

ပထမ လိုင်းက `__str__` ကို သုံးသဖြင့် ကော်မာ ပါသည်။ ဒုတိယ လိုင်းက `repr()` ကို
တိုက်ရိုက် ခေါ်သဖြင့် `__repr__` ကို သုံးသည်။ တတိယ လိုင်းတွင် list က
`__repr__` ကို သုံးသည်ကို တွေ့ရသည် — list ကို print လုပ်လျှင် element ၏
`__str__` မဟုတ်ဘဲ `__repr__` ကို သုံးသည်။ ထို ကြောင့် debug လုပ်ရာတွင်
`print(obj)` ထက် `print([obj])` က ပိုတိကျသည်။

`__repr__` မရှိလျှင် Python က class အမည်နှင့် object ၏ တည်နေရာ လိပ်စာကို ပြသည်။
ထို လိပ်စာသည် run တစ်ခုနှင့် တစ်ခု မတူသဖြင့် log တွင် မသုံးသင့်ပါ။

```python
class OnlyRepr:
    def __repr__(self):
        return "OnlyRepr()"

print(str(OnlyRepr()))
print(f"{OnlyRepr()}")
```

```text
# → OnlyRepr()
# → OnlyRepr()
```

`__str__` မရှိလျှင် `str()` နှင့် f-string နှစ်ခုလုံး `__repr__` သို့ ကျသည်။
ထို့ကြောင့် `__repr__` တစ်ခုတည်း ရေးထားလျှင် အခြေခံ အားဖြင့် လုံလောက်သည်။
သို့သော် အသုံးပြုသူ မြင်ရမည့် စာသားနှင့် debug စာသား မတူလိုလျှင် နှစ်ခုလုံး
ရေးသင့်သည်။

### 5.4 `__len__` နှင့် truthiness

`len(obj)` သည် `__len__` ကို ခေါ်သည်။ `__len__` ရှိလျှင် `bool(obj)` သည်လည်း
ထို တန်ဖိုးကို သုံးသည် — `0` ဖြစ်လျှင် falsy ဖြစ်သည်။

```python
class Playlist:
    def __init__(self, songs):
        self.songs = list(songs)

    def __len__(self):
        return len(self.songs)

    def __repr__(self):
        return f"Playlist({len(self.songs)} songs)"

pl = Playlist(["a", "b", "c"])
print(len(pl), bool(pl), bool(Playlist([])))
print("truthy" if pl else "falsy")
print("truthy" if Playlist([]) else "falsy")
```

```text
# → 3 True False
# → truthy
# → falsy
```

`__len__` ကို ရေးထားသဖြင့် `if playlist:` ဟု ရေးနိုင်သည်။ `if len(playlist) > 0:`
ဟု ရေးရန် မလိုပါ။ `__len__` သည် အနုတ် ကိန်း မပြန်ရပါ။ ပြန်လျှင် `ValueError`
ဖြစ်သည်။

### 5.5 `__eq__` နှင့် `__hash__`

`__eq__` ကို ရေးလျှင် Python က `__hash__` ကို အလိုအလျောက် `None` ဖြစ်စေသည်။
ဆိုလိုသည်မှာ ထို object ကို set သို့မဟုတ် dict key အဖြစ် မသုံးနိုင်တော့ပါ။

```python
class Bad:
    def __init__(self, v):
        self.v = v

    def __eq__(self, other):
        return isinstance(other, Bad) and self.v == other.v

print(Bad.__hash__ is None)
try:
    {Bad(1)}
except TypeError as exc:
    print("TypeError:", exc)
```

```text
# → True
# → TypeError: unhashable type: 'Bad'
```

ဤ ပုံစံသည် မတော်တဆ မဟုတ်ပါ။ တန်ဖိုးအလိုက် ညီသည့် object နှစ်ခုသည် hash
တူရမည် ဟူသည့် စည်းမျဉ်း ရှိသည်။ `__eq__` ကို ရေးပြီး `__hash__` ကို မရေးလျှင်
ထို စည်းမျဉ်းကို မလိုက်နိုင်သဖြင့် Python က အသုံးမပြုနိုင်အောင် ပိတ်သည်။
လိုအပ်လျှင် `__hash__` ကို ကိုယ်တိုင် ပြန်ရေးရသည်။

```python
class Point:
    def __init__(self, x, y):
        self.x, self.y = x, y

    def __eq__(self, other):
        if not isinstance(other, Point):
            return NotImplemented
        return (self.x, self.y) == (other.x, other.y)

    def __hash__(self):
        return hash((self.x, self.y))

    def __repr__(self):
        return f"Point({self.x}, {self.y})"

p1, p2 = Point(1, 2), Point(1, 2)
print(p1 == p2, p1 is p2)
print(len({p1, p2}))
print(hash(p1) == hash(p2))
lookup = {p1: "found"}
print(lookup[p2])
print(p1 == (1, 2))
```

```text
# → True False
# → 1
# → True
# → found
# → False
```

`p1 == p2` သည် `True` ဖြစ်သော်လည်း `p1 is p2` သည် `False` ဖြစ်သည် — တန်ဖိုး တူသည်၊
object မတူပါ။ set ထဲသို့ နှစ်ခုလုံး ထည့်လျှင် အဖွဲ့ဝင် တစ်ခုသာ ရှိသည်။
`lookup[p2]` သည် `p1` ဖြင့် ထည့်ထားသည့် တန်ဖိုးကို ရသည် — hash တူပြီး `__eq__`
က `True` ပြန်သဖြင့် ဖြစ်သည်။ `p1 == (1, 2)` သည် `False` ဖြစ်သည်။ `__eq__` က
`Point` မဟုတ်လျှင် `NotImplemented` ပြန်သဖြင့် Python က tuple ၏ `__eq__` ကို
ကြိုးစားပြီး နောက်ဆုံး `False` ဖြစ်သည်။

`__eq__` ရှိသည့် object ကို dict key အဖြစ် သုံးလျှင် key ဖြစ်သည့် attribute များကို
နောက်ပိုင်း မပြင်ရပါ။

### 5.6 operator overloading

operator overloading သည် `+`၊ `-`၊ `*`၊ `==` ကဲ့သို့ operator များကို ကိုယ်ပိုင်
class အတွက် အဓိပ္ပာယ် သတ်မှတ်ခြင်း ဖြစ်သည်။ `a + b` ကို Python က
`a.__add__(b)` ဟု ပြောင်းသည်။ ၎င်းက `NotImplemented` ပြန်လျှင်
`b.__radd__(a)` ကို ကြိုးစားပြီး နှစ်ခုလုံး မရလျှင် `TypeError` ဖြစ်သည်။

```mermaid
flowchart TD
    A["a + b"] --> B{"type(a) တွင် __add__ ရှိသလား"}
    B -- "ရှိ" --> C["a.__add__(b) ခေါ်"]
    C --> D{"NotImplemented ပြန်သလား"}
    D -- "မဟုတ်" --> E["ရလဒ် ပြန်ပေး"]
    D -- "ဟုတ်" --> F{"type(b) တွင် __radd__ ရှိသလား"}
    B -- "မရှိ" --> F
    F -- "ရှိ" --> G["b.__radd__(a) ခေါ်"]
    G --> E
    F -- "မရှိ" --> H["TypeError မြှင့်တင်"]
```

**Figure 5 — `a + b` အတွက် magic method ရှာဖွေပုံ**

ပုံရှင်းလင်းချက်။ ပုံသည် `a + b` ဟူသည့် လုပ်ဆောင်ချက် တစ်ခုကို Python က မည်သို့
ဖြေရှင်းသည်ကို ပြသည်။ ပထမ စစ်ဆေးမှုတွင် `a` ၏ class ၌ `__add__` ရှိမရှိ ကြည့်သည်။
မရှိလျှင် ညာဘက်သို့ ဆက်သွားပြီး `b` ၏ `__radd__` ကို ရှာသည်။ `__add__` ရှိလျှင်
၎င်းကို ခေါ်ပြီး ရလဒ်ကို စစ်သည်။ ရလဒ်သည် `NotImplemented` မဟုတ်လျှင် ထို ရလဒ်ကို
ပြန်ပေးသည်။ `NotImplemented` ဖြစ်လျှင် `b.__radd__(a)` ကို ကြိုးစားသည်။
`__radd__` လည်း မရှိလျှင် `TypeError` မြှင့်တင်သည်။ ဤ အစီအစဉ်က `2 + vector`
ကဲ့သို့ ဘယ်/ညာ အစီအစဉ် ပြောင်းထားသည့် ခေါ်ဆိုမှုကိုပါ အလုပ်လုပ်စေသည်။
`NotImplemented` သည် `NotImplementedError` နှင့် မတူပါ — ပထမတစ်ခုသည် "ဤ operator
ကို မပံ့ပိုးပါ" ဟု ပြန်သည့် တန်ဖိုး ဖြစ်ပြီး ဒုတိယတစ်ခုသည် မြှင့်တင်သည့်
exception ဖြစ်သည်။

```python
class Vec:
    def __init__(self, x, y):
        self.x, self.y = x, y

    def __add__(self, other):
        if not isinstance(other, Vec):
            return NotImplemented
        return Vec(self.x + other.x, self.y + other.y)

    def __radd__(self, other):
        if not isinstance(other, Vec):
            return NotImplemented
        return Vec(other.x + self.x, other.y + self.y)

    def __repr__(self):
        return f"Vec({self.x}, {self.y})"

print(Vec(1, 2) + Vec(3, 4))
try:
    Vec(1, 2) + 3
except TypeError as exc:
    print("TypeError:", exc)
print(Vec(1, 2).__add__(3))
```

```text
# → Vec(4, 6)
# → TypeError: unsupported operand type(s) for +: 'Vec' and 'int'
# → NotImplemented
```

`isinstance` စစ်ပြီး `NotImplemented` ပြန်ခြင်းသည် အရေးကြီးသည်။ ထို လုပ်ဆောင်ချက်
မရှိဘဲ `other.x` ကို တိုက်ရိုက် ခေါ်လျှင် `AttributeError` ဖြစ်မည် ဖြစ်ပြီး
Python ၏ "နောက် တစ်ဖက်ကို ကြိုးစား" ယန္တရား အလုပ်မလုပ်တော့ပါ။ `NotImplemented`
ပြန်ခြင်းက ထို ယန္တရားကို ဖွင့်ပေးသည်။ နောက်ဆုံး လိုင်းက `__add__` ကို တိုက်ရိုက်
ခေါ်သည့်အခါ exception မဖြစ်ဘဲ တန်ဖိုး ပြန်သည်ကို ပြသည် — `TypeError` ကို
operator ယန္တရားက ဖန်တီးခြင်း ဖြစ်သည်။

### 5.7 CPython အတွင်းပိုင်း နှင့် တိုင်းတာမှု

`p.x` ဖတ်ခြင်းသည် bytecode နှစ်ခုဖြင့် ဖြစ်သည် — `LOAD_NAME`/`LOAD_FAST` က object
ကို ယူပြီး `LOAD_ATTR` က attribute ကို ရှာသည်။ method ခေါ်လျှင် `CALL` တစ်ခု
ထပ်လာသည်။

```python
import dis

code = compile("dog.bark()", "<demo>", "eval")
print([i.opname for i in dis.get_instructions(code)])
code2 = compile("dog.bark", "<demo>", "eval")
print([i.opname for i in dis.get_instructions(code2)])
```

```text
# → ['RESUME', 'LOAD_NAME', 'LOAD_ATTR', 'CALL', 'RETURN_VALUE']
# → ['RESUME', 'LOAD_NAME', 'LOAD_ATTR', 'RETURN_VALUE']
```

နှစ်ခုလုံးတွင် `LOAD_ATTR` တစ်ခုတည်း ပါသည်။ ကွာခြားချက်မှာ `CALL` ဖြစ်သည်။
ထို `CALL` သည် method ကို ခေါ်သည့် ကုန်ကျစရိတ် ဖြစ်သည်။ `LOAD_ATTR` က
instance dict ကို ရှာပြီး မတွေ့လျှင် class dict သို့ ဆက်သွားသည့် အလုပ်ကို
လုပ်သည်။ ထို ကြောင့် attribute ဖတ်ခြင်းသည် local variable ဖတ်ခြင်းထက်
နှေးသည်။

`__slots__` သည် instance dict ကို ဖျောက်ပြီး attribute များကို ကွက်လပ်
တိုက်ရိုက် သိမ်းသည်။ ၎င်းက object တစ်ခုစီ၏ memory ကို လျှော့သည်။

```python
import sys

class WithDict:
    def __init__(self, x=0):
        self.x = x

class WithSlots:
    __slots__ = ("x",)

    def __init__(self, x=0):
        self.x = x

d, s = WithDict(), WithSlots()
print(sys.getsizeof(d), sys.getsizeof(s))
print(sys.getsizeof(d.__dict__))
print(sys.getsizeof(d) + sys.getsizeof(d.__dict__), sys.getsizeof(s))
```

```text
# → 48 40
# → 296
# → 344 40
```

object ကိုယ်တိုင်၏ အရွယ်သည် `48` နှင့် `40` ဖြစ်ပြီး ကွာခြားချက် ရှစ် byte သာ
ဖြစ်သည်။ အမှန်တကယ် ကွာခြားချက်မှာ `__dict__` ဖြစ်သည် — `296` byte သီးခြား
ရှိသည်။ `__slots__` တွင် dict မရှိသဖြင့် ထို `296` byte လုံးဝ မကုန်ပါ။

object တစ်သိန်းအတွက် တိုင်းတာကြည့်ပါ။

```python
import tracemalloc

class WithDict:
    def __init__(self, x=0):
        self.x = x

class WithSlots:
    __slots__ = ("x",)

    def __init__(self, x=0):
        self.x = x

def measure(cls, n=100_000):
    tracemalloc.start()
    keep = [cls(i) for i in range(n)]
    peak = tracemalloc.get_traced_memory()[1]
    tracemalloc.stop()
    return peak

print(round(measure(WithDict) / 1e6, 2))
print(round(measure(WithSlots) / 1e6, 2))
```

```text
# → 11.2
# → 7.99
```

object တစ်ခုလျှင် ပျမ်းမျှ `၁၁၂` byte နှင့် `၈၀` byte ခန့် ဖြစ်သည်။ list ကိုယ်တိုင်၏
အရွယ်လည်း ပါသဖြင့် ကွာခြားချက်သည် `၃၂` byte ခန့် ဖြစ်သည်။ ထို ကိန်းဂဏန်းများသည်
Python version နှင့် platform အလိုက် ကွာနိုင်သည်။ အရေးကြီးသည်မှာ အချိုးအစား
ဖြစ်သည် — `__slots__` သည် ဤ ဥပမာတွင် 28% ခန့် လျှော့ပေးသည်။

attribute ဖတ်ခြင်း၏ အမြန်နှုန်းကို တိုင်းတာကြည့်ပါ။

```python
import timeit

setup = "class P:\n    def __init__(self):\n        self.x = 1\np = P()"
n = 2_000_000
print(round(timeit.timeit("p.x", setup=setup, number=n), 4))
print(round(timeit.timeit("getattr(p, 'x')", setup=setup, number=n), 4))
print(round(timeit.timeit("p.__dict__['x']", setup=setup, number=n), 4))
```

```text
# → 0.0134
# → 0.0294
# → 0.0334
```

အကြိမ် နှစ်သန်းအတွက် စက္ကန့် `0.0134`၊ `0.0294`၊ `0.0334` ဖြစ်သည်။ ဆိုလိုသည်မှာ
တစ်ကြိမ်လျှင် `6.7`၊ `14.7`၊ `16.7` nanosecond ခန့် ဖြစ်သည်။ ကိန်းဂဏန်းများသည်
run အလိုက် ဆယ်ရာခိုင်နှုန်း ခန့် ကွာနိုင်သည်။ ဖတ်ရှုရမည့် အချက်မှာ အစီအစဉ် ဖြစ်သည် —
`p.x` သည် အမြန်ဆုံး၊ `getattr` သည် နှစ်ဆခန့်၊ `p.__dict__['x']` သည် အဆုံးတွင်
ဆက်လက် ရှာဖွေမှု တစ်ခု ထပ်လုပ်သဖြင့် အနှေးဆုံး ဖြစ်သည်။ ထို ကွာခြားချက်များသည်
nanosecond အဆင့် ဖြစ်သဖြင့် သာမန် application တွင် မခံစားရပါ။ သန်းနှင့်ချီသည့်
object များကို loop ထဲတွင် ကိုင်တွယ်လျှင် အရေးပါလာသည်။

`__slots__` ကို object သန်းနှင့်ချီ ဖန်တီးသည့် data pipeline တွင်၊ attribute အစုံ
သတ်မှတ်ပြီး ဖြစ်ပြီး နောက်ထပ် ထပ်ဖြည့်ရန် မလိုလျှင်၊ attribute အမည် လွဲရိုက်ခြင်းကို
error ဖြစ်စေလိုလျှင် သုံးသင့်သည်။

မသင့်တော်သည့် အခြေအနေများမှာ `vars()` ဖြင့် attribute အားလုံးကို ဖတ်လိုလျှင်၊
နောက်ပိုင်း attribute ထပ်ဖြည့်လိုလျှင်၊ parent နှစ်ခုလုံးတွင် `__slots__` မရှိဘဲ
multiple inheritance သုံးလျှင် ဖြစ်သည်။

### 5.8 production ပုံစံ — abstract contract နှင့် registry

အမှန်တကယ် application တွင် class များကို config မှ ရွေးချယ်ရသည်။ အောက်ပါ ပုံစံသည်
abstract base class ကို contract အဖြစ် သုံးပြီး child class များကို အမည်ဖြင့်
မှတ်ပုံတင်သည်။

```python
from abc import ABC, abstractmethod

class Fee(ABC):
    name = "base"

    @abstractmethod
    def compute(self, amount):
        ...

    def __repr__(self):
        return f"{type(self).__name__}()"

class FlatFee(Fee):
    name = "flat"

    def __init__(self, amount=500):
        self.amount = amount

    def compute(self, amount):
        return self.amount

class PercentFee(Fee):
    name = "percent"

    def __init__(self, rate=0.02):
        self.rate = rate

    def compute(self, amount):
        return round(amount * self.rate, 2)

REGISTRY = {cls.name: cls for cls in Fee.__subclasses__()}
print(REGISTRY)

def make(kind, **kw):
    return REGISTRY[kind](**kw)

for kind in ("flat", "percent"):
    fee = make(kind)
    print(kind, fee, fee.compute(10000))
```

```text
# → {'flat': <class '__main__.FlatFee'>, 'percent': <class '__main__.PercentFee'>}
# → flat FlatFee() 500
# → percent PercentFee() 200.0
```

`Fee.__subclasses__()` သည် အောက်ခံ class များကို တိုက်ရိုက် ပြန်သည်။ registry ကို
လက်ဖြင့် မရေးရသဖြင့် class အသစ် ထပ်ထည့်လျှင် registry အလိုအလျောက်
ပါလာသည်။ `name` သည် class attribute ဖြစ်သဖြင့် instance မဖန်တီးဘဲ ဖတ်နိုင်သည်။
`make()` သည် config မှ ရသည့် စာသားကို class သို့ ပြောင်းသည်။ မရှိသည့် အမည်
ပေးလျှင် `KeyError` ဖြစ်မည် ဖြစ်သဖြင့် လက်တွေ့တွင် ထို error ကို ဖမ်းပြီး
ရှင်းလင်းသည့် စာသား ပြန်ပေးသင့်သည်။

value object တစ်ခုကို dict key အဖြစ် သုံးသည့် ပုံစံ —

```python
class Charge:
    def __init__(self, kind, amount):
        self.kind = kind
        self.amount = amount

    def __eq__(self, other):
        if not isinstance(other, Charge):
            return NotImplemented
        return (self.kind, self.amount) == (other.kind, other.amount)

    def __hash__(self):
        return hash((self.kind, self.amount))

    def __repr__(self):
        return f"Charge({self.kind!r}, {self.amount!r})"

ledger = {Charge("flat", 500): 12, Charge("percent", 10000): 3}
print(len(ledger), ledger[Charge("flat", 500)])
print(sorted(ledger, key=lambda ch: ch.amount))
```

```text
# → 2 12
# → [Charge('flat', 500), Charge('percent', 10000)]
```

`Charge("flat", 500)` ကို အသစ် ဖန်တီးပြီး ရှာလျှင်တောင် `12` ကို ရသည် — hash နှင့်
`__eq__` က တန်ဖိုးအလိုက် တူညီမှုကို သတ်မှတ်ထားသဖြင့် ဖြစ်သည်။ ဤ ပုံစံသည်
"တူညီသည့် အခကြေးငွေကို တစ်ကြိမ်တည်း ရေတွက်" ဟူသည့် လိုအပ်ချက်ကို dict
တစ်ခုတည်းဖြင့် ဖြေသည်။ `sorted` သည် object များကို `__repr__` ဖြင့် ပြသည့်အခါ
စာသား အစီအစဉ်ဖြင့် မဟုတ်ဘဲ `amount` ဖြင့် စီသည်ကို တွေ့ရသည်။

ဤ class နှစ်ခုသည် immutability ကို အာမမခံပါ။ `Charge` ၏ `amount` ကို ပြင်လျှင်
dict ထဲတွင် ရှာမတွေ့တော့ပါ။ production တွင် ထို အန္တရာယ်ကို setter မပေးဘဲ
property ဖြင့် ပိတ်ခြင်းဖြင့် လျှော့နိုင်သည်။

## 6. နှိုင်းယှဉ်ဇယား

| အချက် | dict + function | class |
|---|---|---|
| data နှင့် လုပ်ဆောင်ချက် | ကွဲနေသည် | တစ်ခုတည်း |
| မှားယွင်းမှု ကာကွယ်မှု | မရှိ | property၊ method ဖြင့် စစ်နိုင် |
| ပြန်လည် အသုံးချမှု | function ကို ခေါ်ရသည် | inheritance ဖြင့် ဆက်ခံ |
| အမျိုးအစား ခွဲခြားမှု | `if` ဖြင့် စစ် | polymorphism |
| သင့်လျော်သည့် အခြေအနေ | တန်ဖိုး အနည်းငယ်၊ ရိုးရှင်းသည့် script | အပြုအမူ ပါသည့် အရာ |

| လိုအပ်ချက် | သုံးရမည့် နည်းလမ်း | မသုံးသင့်သည့် အခြေအနေ |
|---|---|---|
| method အစီအစဉ် မျှဝေရန် | inheritance + `super()` | ဆက်စပ်မှုက has-a ဖြစ်လျှင် |
| child က မဖြစ်မနေ ဖြည့်ရန် | `ABC` + `@abstractmethod` | child တစ်ခုတည်း ရှိလျှင် |
| အမည်တူ method ရှိရုံဖြင့် တွဲသုံးရန် | duck typing | contract လိုလျှင် |
| attribute ဖတ်ချိန် စစ်ရန် | `@property` | `__init__` တွင် တစ်ကြိမ်သာ စစ်လျှင် လုံလောက်သည် |
| အတွင်းပိုင်း ဖျောက်ရန် | `_name`၊ `__name` | လုံခြုံရေး အာမခံချက် လိုလျှင် (မရပါ) |
| `print` တွင် ဖတ်လွယ်ရန် | `__str__` | log တွင် `__repr__` က ပိုသင့်သည် |
| `==` ကို တန်ဖိုးအလိုက် ဖြစ်ရန် | `__eq__` + `__hash__` | identity သာ လိုလျှင် (မရေးရ) |
| object အများအပြား memory သက်သာရန် | `__slots__` | `vars()` လိုလျှင် |

## 7. မည်သည့် အဆင့်ကို ဘယ်အချိန် သုံးရမည်

- **dict ဖြင့် လုံလောက်သည်** — data သည် တန်ဖိုး အနည်းငယ်၊ အပြုအမူ မရှိ၊ တစ်ကြိမ်သုံး
  ဖြစ်လျှင်။ config ဖတ်ခြင်း၊ JSON ကို ဖြတ်ခြင်း ကဲ့သို့ ဖြစ်သည်။
- **class ရေးသင့်သည်** — စည်းမျဉ်း တစ်ခုကို နေရာ တစ်ခုတည်းတွင် ထိန်းရမည်
  ဖြစ်လျှင်၊ object များစွာ တစ်ပြိုင်နက် ရှိလျှင်၊ အခြေအနေ ပြောင်းလဲမှုကို
  method အမည်ဖြင့် ဖော်ပြလိုလျှင်။
- **inheritance သုံးသင့်သည်** — "A သည် B တစ်မျိုး" ဖြစ်ပြီး child များသည်
  အပြုအမူ တစ်ခုကို ကိုယ်ပိုင် ပုံစံဖြင့် ဖြည့်ရမည် ဖြစ်လျှင်။
- **`abc` သုံးသင့်သည်** — child များ များပြီး method တစ်ခု မေ့ခြင်းကို run အချိန်တွင်
  မဟုတ်ဘဲ ဖန်တီးချိန်တွင် ဖမ်းလိုလျှင်။
- **property သုံးသင့်သည်** — ဖတ်/ရေး လုပ်ငန်းစဉ်တွင် စစ်ဆေးမှု သို့မဟုတ်
  တွက်ချက်မှု ပါလျှင်။ ရိုးရိုး attribute အတွက် မလိုပါ။
- **magic method ရေးသင့်သည်** — object ကို ကိန်း၊ စာသား၊ container ကဲ့သို့
  ပြုမူစေလိုလျှင်။ သာမန် method အမည် တစ်ခုဖြင့် ရနိုင်လျှင် magic method မလိုပါ။

## 8. အမှားများ နှင့် သတိပြုရန်

1. **mutable class attribute** — `items = []` ကို class body တွင် ထားလျှင်
   object အားလုံး တူညီသည့် list ကို မျှဝေမည်။ instance attribute ကို
   `__init__` ထဲတွင် သတ်မှတ်သင့်သည်။
2. **mutable default argument** — `def __init__(self, items=[])` သည်လည်း အလားတူ
   မျှဝေမှု ဖြစ်စေသည်။ `None` ကို default ထား၍ ထဲတွင် ဖန်တီးရမည်။
3. **`self` မေ့ခြင်း** — method ၏ ပထမ parameter ကို မထည့်လျှင်
   `TypeError: ... takes 0 positional arguments but 1 was given` ဖြစ်သည်။
   error ထဲရှိ `1` သည် Python က ထည့်ပေးလိုက်သည့် object ဖြစ်သည်။
4. **`super().__init__()` မခေါ်ခြင်း** — child ၏ `__init__` တွင် မေ့လျှင် parent ၏
   attribute များ မရှိတော့ပါ။ error သည် နောက်ပိုင်း နေရာတွင် ပေါ်သဖြင့်
   ရှာရ ခက်သည်။ `__init__` ၏ ပထမ စာကြောင်း အဖြစ် ရေးပါ။
5. **class attribute ကို `self.` ဖြင့် ပြင်ခြင်း** — `self.total += 1` သည်
   instance attribute အသစ် ဖန်တီးသည်။ class attribute ကို ပြင်လိုလျှင်
   `Counter.total += 1` ဟု class အမည်ဖြင့် ရေးရသည်။
6. **`__eq__` ရေးပြီး `__hash__` မရေးခြင်း** — object ကို set ထဲ ထည့်လျှင်
   `TypeError: unhashable type` ဖြစ်သည်။ နှစ်ခုကို တွဲရေးပါ။
7. **hash ပြောင်းလဲနိုင်သည့် key** — `__eq__`/`__hash__` ရှိသည့် object ကို dict
   key အဖြစ် သုံးပြီး နောက်ပိုင်း attribute ပြင်လျှင် dict ထဲတွင် ရှာမတွေ့တော့ပါ။
8. **private ကို လုံခြုံရေး အာမခံချက် ထင်ခြင်း** — name mangling သည် မတော်တဆ
   ထပ်မှုကို ကာကွယ်သည်သာ ဖြစ်သည်။ `_Class__name` ဖြင့် မည်သူမဆို ဖတ်နိုင်သည်။
9. **property ကို attribute နှင့် ရောထွေးခြင်း** — `t.celsius` သည် method ခေါ်ခြင်း
   ဖြစ်သဖြင့် ကွင်းစ မထည့်ရပါ။ `t.celsius()` ဟု ရေးလျှင် `TypeError` ဖြစ်သည်။
10. **abstract class ကို တိုက်ရိုက် ဖန်တီးခြင်း** — `@abstractmethod` ပါဝင်လျှင်
    `TypeError` ဖြစ်သည်။ child က method အားလုံးကို အကောင်အထည်ဖော်မှသာ
    ဖန်တီးနိုင်သည်။

## 9. ကိုယ်တိုင် စစ်ဆေးရန် မေးခွန်း

**မေး ၁ (Beginner)။ class နှင့် object ၏ ကွာခြားချက် ဘာနည်း။**
ဖြေ — class သည် ပုံစံ (blueprint) ဖြစ်ပြီး object သည် ထို ပုံစံမှ ဖန်တီးထားသည့်
အရာ ဖြစ်သည်။ class တစ်ခုမှ object များစွာ ဖန်တီးနိုင်ပြီး object တစ်ခုစီတွင်
ကိုယ်ပိုင် attribute တန်ဖိုး ရှိသည်။

**မေး ၂ (Beginner)။ `d1.bark` နှင့် `d1.bark()` ကွာခြားချက် ဘာနည်း။**
ဖြေ — ပထမတစ်ခုသည် method object ကို ရသည်။ ဒုတိယတစ်ခုသည် method ကို ခေါ်ပြီး
ရလဒ်ကို ရသည်။ ခေါ်ရန် ကွင်းစ မဖြစ်မနေ လိုသည်။

**မေး ၃ (Core)။ `self` သည် ဘာအတွက် လိုအပ်သနည်း။**
ဖြေ — လက်ရှိ object ကို ရည်ညွှန်းရန် ဖြစ်သည်။ `d1.bark()` ကို `Dog.bark(d1)`
ဟု ပြောင်းချိန်တွင် `d1` သည် `self` ဖြစ်လာသည်။ `self` သည် keyword မဟုတ်ဘဲ
အမည် တစ်ခုသာ ဖြစ်သည်။

**မေး ၄ (Core)။ class attribute နှင့် instance attribute ကို ဘယ်လို ခွဲသနည်း။**
ဖြေ — `vars(obj)` တွင် ပါလျှင် instance attribute ဖြစ်သည်။ `vars(ClassName)`
တွင်သာ ပါလျှင် class attribute ဖြစ်သည်။ ဖတ်သည့်အခါ instance ကို အရင် ရှာပြီး
ရေးသည့်အခါ instance တွင်သာ ရေးသည်။

**မေး ၅ (Advanced)။ `super()` သည် မည်သည့် class ကို ရည်ညွှန်းသနည်း။**
ဖြေ — parent class တစ်ခုကို တိုက်ရိုက် မဟုတ်ဘဲ MRO ထဲမှ နောက်တစ်ခုကို
ရည်ညွှန်းသည်။ `D(B, C)` တွင် `B` မှ `super()` သည် `C` ကို ရည်ညွှန်းသည်။

**မေး ၆ (Advanced)။ `NotImplementedError` နှင့် `NotImplemented` ကွာခြားချက်။**
ဖြေ — ပထမတစ်ခုသည် မြှင့်တင်သည့် exception ဖြစ်သည်။ ဒုတိယတစ်ခုသည် operator
ယန္တရားသို့ ပြန်သည့် တန်ဖိုး ဖြစ်ပြီး "ဤ အမျိုးအစားကို မပံ့ပိုးပါ" ဟု ဆိုသည်။
`__add__` တွင် `NotImplemented` ပြန်လျှင် Python က `__radd__` ကို ကြိုးစားသည်။

**မေး ၇ (Advanced)။ abstract class ကို တိုက်ရိုက် ဖန်တီး၍ ရသလား။**
ဖြေ — မရပါ။ `@abstractmethod` ပါဝင်လျှင် `TypeError` ဖြစ်သည်။ child class က
method အားလုံးကို အကောင်အထည်ဖော်မှသာ ဖန်တီးနိုင်သည်။

**မေး ၈ (Expert)။ `_name` နှင့် `__name` ကွာခြားချက် ဘာနည်း။**
ဖြေ — `_name` သည် သဘောတူညီချက် (convention) သာဖြစ်ပြီး `__name` သည်
name mangling ဖြင့် `_Class__name` သို့ ပြောင်းသည်။ နှစ်ခုလုံး တင်းကျပ်သည့်
ကာကွယ်မှု မဟုတ်ပါ။

**မေး ၉ (Expert)။ `__str__` နှင့် `__repr__` ကို မည်သို့ ခွဲခြားသနည်း။**
ဖြေ — `__str__` သည် အသုံးပြုသူ ဖတ်ရန် ဖြစ်ပြီး `__repr__` သည် developer အတွက်
တိကျသည့် ကိုယ်စားပြုမှု ဖြစ်သည်။ `print` က `__str__` ကို အရင် သုံးပြီး မရှိလျှင်
`__repr__` ကို သုံးသည်။ container ကဲ့သို့ list က element ကို ပြသည့်အခါ `__repr__`
ကို သုံးသည်။

## 10. အနှစ်ချုပ်

class သည် data နှင့် လုပ်ဆောင်ချက်ကို တစ်ခုတည်း ယူနစ်အဖြစ် ထုပ်ပိုးသည့်
ယန္တရား ဖြစ်သည်။ `__init__` သည် object ဖန်တီးချိန်တွင် attribute များကို
သတ်မှတ်ပြီး `None` ကို ပြန်ရသည်။ `self` သည် လက်ရှိ object ကို ရည်ညွှန်းသည့်
ပထမ parameter ဖြစ်သည်။ attribute သည် တန်ဖိုး၊ method သည် အပြုအမူ ဖြစ်သည်။
class attribute ကို ဖတ်လျှင် instance မှတစ်ဆင့် ရနိုင်သော်လည်း ရေးလျှင်
instance တွင်သာ ရေးသည်။

inheritance သည် "is-a" ဆက်စပ်မှုအတွက် ဖြစ်ပြီး `super()` က MRO အတိုင်း
နောက်တစ်ခုကို ခေါ်သည်။ overriding က child တွင် အပြုအမူ ပြောင်းခွင့်ပြုပြီး
polymorphism က ခေါ်သည့် ကုဒ်ကို class အလိုက် မခွဲခြားစေပါ။ `abc` က child များ
မဖြစ်မနေ ဖြည့်ရမည့် စာချုပ်ကို သတ်မှတ်သည်။

encapsulation ကို `_`၊ `__` နှင့် `property` ဖြင့် လုပ်သည်။ ၎င်းတို့သည်
အာမခံချက် မဟုတ်ဘဲ ရည်ရွယ်ချက်ကို ဖော်ပြသည့် စည်းမျဉ်းများ ဖြစ်သည်။
magic method များက object ကို ဘာသာစကား၏ အစိတ်အပိုင်းအဖြစ် ပါဝင်စေသည် —
`print`၊ `len`၊ `==`၊ `+` အားလုံး ထို method များသို့ ကျသည်။ `__eq__` ရေးလျှင်
`__hash__` ကို တွဲရေးရပြီး dict key အဖြစ် သုံးမည့် object ကို နောက်ပိုင်း
မပြင်သင့်ပါ။

နောက်ဆုံး စည်းမျဉ်း သုံးခု —
1. "is-a" ဖြစ်လျှင် inheritance၊ "has-a" ဖြစ်လျှင် attribute။
2. စည်းမျဉ်း တစ်ခုကို နေရာ တစ်ခုတည်းတွင် ထိန်းပါ — `__init__`၊ setter၊
   သို့မဟုတ် method တစ်ခု။
3. တိုင်းတာမပြဘဲ `__slots__`၊ magic method များ ထပ်မထည့်ပါ — ပထမ တိုင်းတာပါ။
