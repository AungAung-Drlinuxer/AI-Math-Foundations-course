# လေ့ကျင့်ခန်း — Module 08 (Classes နှင့် Objects)

လေ့ကျင့်ခန်း တစ်ခုစီကို `modules/08_classes_objects/lab.py` ထဲတွင်
`exercise_1` … `exercise_6` အမည်ဖြင့် ရေးပါ။ စမ်းသပ်မှု အောင်မြင်လျှင်
`PASS [EX_n] ...` ကို print လုပ်ပြီး မအောင်မြင်လျှင် `AssertionError`
မြှင့်တင်ပါ။ standard library သာ သုံးရမည်။

## Exercise 1 — class နှင့် object အခြေခံ

**EX_1**

`Book` ဟူသည့် class ကို ရေးပါ။

လိုအပ်ချက်များ —

- class attribute `currency = "MMK"` ကို သတ်မှတ်ရမည်။
- `__init__(self, title, price)` က `title` နှင့် `price` ကို instance
  attribute အဖြစ် သိမ်းရမည်။
- `label(self)` က `"<title>: <price> MMK"` ပုံစံ စာသားကို ပြန်ပေးရမည်။
- object နှစ်ခု ဖန်တီးပြီး တစ်ခု၏ `price` ကို ပြင်လျှင် အခြားတစ်ခု
  မပြောင်းလဲကြောင်း စစ်ရမည်။

စမ်းသပ်ရမည့် တန်ဖိုးများ — `Book("Python", 12000).label()` →
`"Python: 12000 MMK"`၊ `b1.currency` → `"MMK"`၊ `b1.__dict__` ၏ key များ →
`["price", "title"]`။

မျှော်လင့်ရသည့် output —

```text
PASS [EX_1] class attribute and per-instance state
```

## Exercise 2 — inheritance နှင့် `super()`

**EX_2**

`Account` နှင့် `SavingsAccount` ဟူသည့် class နှစ်ခုကို ရေးပါ။

လိုအပ်ချက်များ —

- `Account.__init__(self, owner, balance=0)` က attribute နှစ်ခု သတ်မှတ်ရမည်။
- `Account.describe(self)` က `"<owner>: <balance>"` ကို ပြန်ပေးရမည်။
- `Account.deposit(self, amount)` က `balance` ကို တိုးပြီး တန်ဖိုးအသစ်ကို
  ပြန်ပေးရမည်။
- `SavingsAccount(Account)` က `__init__(self, owner, balance, rate)` တွင်
  `super().__init__(owner, balance)` ကို ခေါ်ရမည်။
- `SavingsAccount.describe` က parent ၏ ရလဒ်နောက်တွင်
  `" (rate 0.05)"` ကို ထပ်ဖြည့်ရမည်။ `super().describe()` ကို သုံးရမည်။
- `SavingsAccount.add_interest(self)` က `balance` ကို `(1 + rate)` ဖြင့်
  မြှောက်ပြီး တန်ဖိုးအသစ် ပြန်ပေးရမည်။

စမ်းသပ်ရမည့် တန်ဖိုးများ — `SavingsAccount("Krish", 5000, 0.05).describe()`
→ `"Krish: 5000 (rate 0.05)"`၊ `deposit(100)` → `5100`၊ `add_interest()` →
`5355.0`။

မျှော်လင့်ရသည့် output —

```text
PASS [EX_2] super().__init__ and overriding
```

## Exercise 3 — polymorphism

**EX_3**

`Shape`၊ `Rectangle` နှင့် `Circle` ဟူသည့် class သုံးခု နှင့်
`total_area(shapes)` ဟူသည့် function တစ်ခုကို ရေးပါ။

လိုအပ်ချက်များ —

- `Shape.area(self)` က `NotImplementedError` ကို မြှင့်တင်ရမည်။
- `Rectangle(w, h)` ၏ `area()` က `w * h` ကို ပြန်ပေးရမည်။
- `Circle(r)` ၏ `area()` က `3.14159 * r ** 2` ကို ဒသမ နှစ်နေရာအထိ
  ဝိုင်းရမည်။
- `total_area(shapes)` က object တစ်ခုစီ၏ `area()` ကို ခေါ်ပြီး စုစုပေါင်းကို
  ဒသမ နှစ်နေရာအထိ ဝိုင်းရမည်။ `isinstance` ဖြင့် ခွဲခြားခြင်း မလုပ်ရ။
- `Triangle(b, h)` ဟူသည့် class အသစ် ထပ်ထည့်လျှင်လည်း `total_area` က
  ပြင်ဆင်မှု မလိုဘဲ အလုပ်လုပ်ရမည်။

စမ်းသပ်ရမည့် တန်ဖိုးများ — `Rectangle(4, 5).area()` → `20`၊
`Circle(3).area()` → `28.27`၊ `total_area([Rectangle(4, 5), Circle(3)])` →
`48.27`။

မျှော်လင့်ရသည့် output —

```text
PASS [EX_3] polymorphic dispatch without isinstance
```

## Exercise 4 — encapsulation နှင့် property

**EX_4**

`Wallet` ဟူသည့် class ကို ရေးပါ။

လိုအပ်ချက်များ —

- `__init__(self, owner, balance=0)` က လက်ကျန်ငွေကို `self.__balance`
  (private) အဖြစ် သိမ်းရမည်။
- `balance` ဟူသည့် `@property` က လက်ကျန်ငွေကို ပြန်ပေးရမည်။
- `@balance.setter` က အနုတ်တန်ဖိုး သို့မဟုတ် `int`/`float` မဟုတ်သည့်
  တန်ဖိုး လာလျှင် `ValueError` မြှင့်တင်ရမည်။ တန်ဖိုး မပြောင်းလဲရ။
- `deposit(self, amount)` က အနုတ်တန်ဖိုးကို ငြင်းပယ်ပြီး မှန်ကန်လျှင်
  လက်ကျန်ငွေကို တိုးရမည်။
- `"_Wallet__balance"` သည် `w.__dict__` ထဲတွင် ရှိကြောင်း စစ်ရမည်။

စမ်းသပ်ရမည့် တန်ဖိုးများ — `Wallet("Krish", 100).balance` → `100`၊
`w.balance = 250` → `250`၊ `w.balance = -5` → `ValueError` ဖြစ်ပြီး
`balance` သည် `250` ပင် ဖြစ်နေရမည်။

မျှော်လင့်ရသည့် output —

```text
PASS [EX_4] property guard and name mangling
```

## Exercise 5 — abstract base class

**EX_5**

`abc` module ကို သုံးပြီး `Vehicle` ဟူသည့် abstract class ကို ရေးပါ။

လိုအပ်ချက်များ —

- `Vehicle(ABC)` တွင် `@abstractmethod` ပါသည့် `start_engine(self)` ကို
  သတ်မှတ်ရမည်။
- `Vehicle` ကို တိုက်ရိုက် ဖန်တီးလျှင် `TypeError` ဖြစ်ရမည်။
- `Car(Vehicle)` က `start_engine` ကို အကောင်အထည်ဖော်ရမည်။
- `start_engine` ကို မဖြည့်ထားသည့် `Broken(Vehicle)` ကိုလည်း
  ဖန်တီး၍ မရကြောင်း စစ်ရမည်။
- `sorted(Vehicle.__abstractmethods__)` သည် `["start_engine"]` ဖြစ်ရမည်။

စမ်းသပ်ရမည့် တန်ဖိုးများ — `Car().start_engine()` →
`"Car engine started"`၊ `Vehicle()` → `TypeError`။

မျှော်လင့်ရသည့် output —

```text
PASS [EX_5] abstract contract enforced
```

## Exercise 6 — magic methods နှင့် operator overloading

**EX_6**

`Vector` ဟူသည့် class ကို ရေးပါ။ ၎င်းသည် နှစ်ဘက် ကိုဩဒိနိတ် (x, y)
ကို ကိုယ်စားပြုသည်။

လိုအပ်ချက်များ —

- `__add__(self, other)` က vector နှစ်ခုကို ပေါင်းပြီး `Vector` အသစ်
  ပြန်ပေးရမည်။
- `__mul__(self, other)` နှင့် `__rmul__(self, other)` က ကိန်းပြည့်ဖြင့်
  မြှောက်ခြင်းကို နှစ်ဘက်စလုံးမှ ပံ့ပိုးရမည်။
- `__eq__(self, other)` က x နှင့် y နှစ်ခုလုံး တူမှ `True` ပြန်ရမည်။
  `Vector` မဟုတ်သည့် အရာနှင့် နှိုင်းယှဉ်လျှင် `False` ဖြစ်ရမည်။
- `__len__(self)` က `2` ပြန်ရမည်။
- `__repr__(self)` က `"Vector(x, y)"` ပြန်ရမည်။ `__str__(self)` က
  `"(x, y)"` ပြန်ရမည်။
- `__eq__` ရေးထားသဖြင့် `Vector.__hash__` သည် `None` ဖြစ်ကြောင်း
  စစ်ရမည်။

စမ်းသပ်ရမည့် တန်ဖိုးများ — `Vector(2, 3) + Vector(4, 5)` →
`Vector(6, 8)`၊ `3 * Vector(2, 3)` → `Vector(6, 9)`၊
`Vector(2, 3) == Vector(2, 3)` → `True`၊ `len(Vector(2, 3))` → `2`။

မျှော်လင့်ရသည့် output —

```text
PASS [EX_6] magic methods and overloaded operators
```
