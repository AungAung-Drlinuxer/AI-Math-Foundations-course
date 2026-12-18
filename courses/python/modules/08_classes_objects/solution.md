# အဖြေများ — Module 08 (Classes နှင့် Objects)

အဖြေ တစ်ခုစီကို `modules/08_classes_objects/lab.py` ထဲတွင် `exercise_1` …
`exercise_6` အဖြစ် ထည့်ထားသည်။ အောက်ပါ code များကို Python 3.12 တွင်
တိုက်ရိုက် run နိုင်သည်။

## Exercise 1 — class နှင့် object အခြေခံ

```python
class Book:
    currency = "MMK"

    def __init__(self, title, price):
        self.title = title
        self.price = price

    def label(self):
        return f"{self.title}: {self.price} {Book.currency}"

b1 = Book("Python", 12000)
b2 = Book("SQL", 9000)
print(b1.label())
print(b2.label())
print(b1.currency, Book.currency)
print(sorted(b1.__dict__))
b1.price = 13000
print(b1.label(), b2.label())
```

```text
Python: 12000 MMK
SQL: 9000 MMK
MMK MMK
['price', 'title']
Python: 13000 MMK SQL: 9000 MMK
```

ရှင်းလင်းချက် — `currency` သည် class attribute ဖြစ်သဖြင့် object အားလုံး
မျှဝေ သုံးသည်။ `title` နှင့် `price` သည် `__init__` ထဲတွင် `self` ဖြင့်
သတ်မှတ်သဖြင့် instance attribute ဖြစ်ပြီး object တစ်ခုစီတွင် သီးခြား
ရှိသည်။ `b1.price` ကို ပြင်လျှင် `b2` မပြောင်းလဲပါ။ `b1.__dict__` တွင်
instance attribute နှစ်ခုသာ ပါပြီး class attribute မပါပါ။

## Exercise 2 — inheritance နှင့် `super()`

```python
class Account:
    def __init__(self, owner, balance=0):
        self.owner = owner
        self.balance = balance

    def describe(self):
        return f"{self.owner}: {self.balance}"

    def deposit(self, amount):
        self.balance += amount
        return self.balance

class SavingsAccount(Account):
    def __init__(self, owner, balance, rate):
        super().__init__(owner, balance)
        self.rate = rate

    def describe(self):
        return super().describe() + f" (rate {self.rate})"

    def add_interest(self):
        self.balance = self.balance * (1 + self.rate)
        return self.balance

s = SavingsAccount("Krish", 5000, 0.05)
print(s.describe())
print(s.deposit(100))
print(s.add_interest())
print(isinstance(s, Account), issubclass(SavingsAccount, Account))
```

```text
Krish: 5000 (rate 0.05)
5100
5355.0
True True
```

ရှင်းလင်းချက် — `super().__init__(owner, balance)` က parent ၏ constructor ကို
ခေါ်သဖြင့် `owner` နှင့် `balance` ကို ထပ်မံ မရေးရပါ။ `deposit` ကို
child တွင် မရေးထားသော်လည်း parent မှ ဆက်ခံသဖြင့် အလုပ်လုပ်သည်။
`describe` ကို ပြန်ရေးပြီး `super().describe()` ဖြင့် မူရင်း စာသားကို
ယူသည်။ `5355.0` သည် `5100 * 1.05` ၏ ရလဒ် ဖြစ်သည်။

## Exercise 3 — polymorphism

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

class Triangle(Shape):
    def __init__(self, b, h):
        self.b, self.h = b, h

    def area(self):
        return self.b * self.h / 2

def total_area(shapes):
    return round(sum(shape.area() for shape in shapes), 2)

print(Rectangle(4, 5).area())
print(Circle(3).area())
print(total_area([Rectangle(4, 5), Circle(3)]))
print(total_area([Rectangle(2, 2), Triangle(6, 3), Circle(1)]))
```

```text
20
28.27
48.27
16.14
```

ရှင်းလင်းချက် — `total_area` သည် `shape.area()` ကိုသာ ခေါ်ပြီး object ၏
class ကို မစစ်ပါ။ `Triangle` ကို နောက်မှ ထပ်ထည့်သော်လည်း function ကို
မပြင်ရပါ။ `20 + 28.27` သည် `48.27` ဖြစ်ပြီး `4 + 9 + 3.14` သည် `16.14`
ဖြစ်သည်။ `Shape` ကို တိုက်ရိုက် ခေါ်လျှင် `NotImplementedError` ဖြစ်သဖြင့်
child class က မဖြည့်ထားလျှင် အမှား ချက်ချင်း ပေါ်လာသည်။

## Exercise 4 — encapsulation နှင့် property

```python
class Wallet:
    def __init__(self, owner, balance=0):
        self.owner = owner
        self.__balance = balance

    @property
    def balance(self):
        return self.__balance

    @balance.setter
    def balance(self, value):
        if not isinstance(value, (int, float)) or value < 0:
            raise ValueError("balance must be a non-negative number")
        self.__balance = value

    def deposit(self, amount):
        if amount <= 0:
            raise ValueError("amount must be positive")
        self.__balance += amount
        return self.__balance

w = Wallet("Krish", 100)
print(w.balance)
w.balance = 250
print(w.balance)
try:
    w.balance = -5
except ValueError as exc:
    print(exc)
print(w.balance)
print(w.deposit(50))
print(sorted(w.__dict__))
```

```text
100
250
balance must be a non-negative number
250
300
['_Wallet__balance', 'owner']
```

ရှင်းလင်းချက် — setter က အနုတ်တန်ဖိုးကို ငြင်းပယ်သဖြင့် `-5` သတ်မှတ်လိုက်ချိန်
တွင် `ValueError` ဖြစ်ပြီး လက်ကျန်ငွေသည် `250` ပင် ဖြစ်နေသည်။
`__balance` ကို `_Wallet__balance` အဖြစ် name mangling လုပ်ထားသဖြင့်
`w.__dict__` တွင် ထို အမည်ဖြင့် တွေ့ရသည်။

## Exercise 5 — abstract base class

```python
from abc import ABC, abstractmethod

class Vehicle(ABC):
    @abstractmethod
    def start_engine(self):
        ...

class Car(Vehicle):
    def start_engine(self):
        return "Car engine started"

class Broken(Vehicle):
    pass

print(Car().start_engine())
for cls in (Vehicle, Broken):
    try:
        cls()
    except TypeError as exc:
        print("TypeError:", str(exc).split(" without")[0])
print(sorted(Vehicle.__abstractmethods__))
print(issubclass(Car, Vehicle))
```

```text
Car engine started
TypeError: Can't instantiate abstract class Vehicle
TypeError: Can't instantiate abstract class Broken
['start_engine']
True
```

ရှင်းလင်းချက် — `Vehicle` တွင် `start_engine` သည် abstract ဖြစ်သဖြင့်
ဖန်တီး၍ မရပါ။ `Broken` က ၎င်းကို မဖြည့်ထားသဖြင့် အလားတူ ဖန်တီး၍
မရပါ။ `Car` က ဖြည့်ထားသဖြင့် ဖန်တီးနိုင်သည်။ `str(exc).split(" without")[0]`
က စာသား၏ ပထမ အပိုင်းကိုသာ ပြသဖြင့် output ကို တိုတောင်းစေသည်။
`__abstractmethods__` သည် `frozenset` ဖြစ်သဖြင့် `sorted()` ဖြင့်
စာရင်းအဖြစ် ပြောင်းပြီး ပြသည်။

## Exercise 6 — magic methods နှင့် operator overloading

```python
class Vector:
    def __init__(self, x, y):
        self.x, self.y = x, y

    def __add__(self, other):
        return Vector(self.x + other.x, self.y + other.y)

    def __mul__(self, k):
        return Vector(self.x * k, self.y * k)

    def __rmul__(self, k):
        return self.__mul__(k)

    def __eq__(self, other):
        if not isinstance(other, Vector):
            return False
        return (self.x, self.y) == (other.x, other.y)

    def __len__(self):
        return 2

    def __repr__(self):
        return f"Vector({self.x}, {self.y})"

    def __str__(self):
        return f"({self.x}, {self.y})"

v1, v2 = Vector(2, 3), Vector(4, 5)
print(v1 + v2)
print(v1 * 3, 3 * v1)
print(v1 == Vector(2, 3), v1 == v2, v1 == "vector")
print(len(v1))
print(repr(v1), str(v1))
print(Vector.__hash__ is None)
```

```text
(6, 8)
Vector(6, 9) Vector(6, 9)
True False False
2
Vector(2, 3) (2, 3)
True
```

ရှင်းလင်းချက် — `v1 + v2` က `__add__` ကို ခေါ်ပြီး `Vector` အသစ် ပြန်သည်။ `print` က
`__str__` ကို သုံးသဖြင့် `(6, 8)` ဟု ပြသည်။
`3 * v1` တွင် ဘယ်ဘက်သည် `int` ဖြစ်သဖြင့် `int.__mul__` က
`NotImplemented` ပြန်ကာ `Vector.__rmul__` သို့ ရောက်သည်။ `__eq__` က
`Vector` မဟုတ်သည့် အရာနှင့် နှိုင်းယှဉ်လျှင် `False` ပြန်သည်။
`__eq__` ကို သတ်မှတ်လိုက်ခြင်းက `__hash__` ကို `None` ဖြစ်စေသဖြင့်
`Vector` ကို set ထဲ ထည့်၍ မရတော့ပါ။
