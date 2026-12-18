#!/usr/bin/env python3
"""Module 08 lab — classes and objects.

standard library သာ သုံးသည်။ deterministic ဖြစ်ပြီး ပြင်ပ resource မလိုအပ်ပါ။
run: python3 modules/08_classes_objects/lab.py
"""

from abc import ABC, abstractmethod


def exercise_1():
    """EX_1 — class attribute နှင့် instance attribute။"""

    class Book:
        currency = "MMK"

        def __init__(self, title, price):
            self.title = title
            self.price = price

        def label(self):
            return f"{self.title}: {self.price} {Book.currency}"

    b1 = Book("Python", 12000)
    b2 = Book("SQL", 9000)
    assert b1.label() == "Python: 12000 MMK"
    assert b2.label() == "SQL: 9000 MMK"
    assert b1.currency == "MMK"
    assert Book.currency == "MMK"
    assert sorted(b1.__dict__) == ["price", "title"]

    b1.price = 13000
    assert b1.label() == "Python: 13000 MMK"
    assert b2.price == 9000
    assert b1 is not b2
    print("PASS [EX_1] class attribute and per-instance state")


def exercise_2():
    """EX_2 — inheritance၊ super() နှင့် overriding။"""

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

    savings = SavingsAccount("Krish", 5000, 0.05)
    assert savings.describe() == "Krish: 5000 (rate 0.05)"
    assert savings.owner == "Krish"
    assert isinstance(savings, Account)
    assert issubclass(SavingsAccount, Account)
    assert savings.deposit(100) == 5100
    assert savings.add_interest() == 5355.0
    assert Account("Krish", 5000).describe() == "Krish: 5000"
    print("PASS [EX_2] super().__init__ and overriding")


def exercise_3():
    """EX_3 — polymorphism နှင့် isinstance မလိုဘဲ dispatch လုပ်ခြင်း။"""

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

    assert Rectangle(4, 5).area() == 20
    assert Circle(3).area() == 28.27
    assert total_area([Rectangle(4, 5), Circle(3)]) == 48.27
    assert total_area([Rectangle(2, 2), Triangle(6, 3), Circle(1)]) == 16.14
    assert total_area([]) == 0

    try:
        Shape().area()
    except NotImplementedError:
        pass
    else:
        raise AssertionError("base area() must raise NotImplementedError")
    print("PASS [EX_3] polymorphic dispatch without isinstance")


def exercise_4():
    """EX_4 — private attribute၊ property နှင့် name mangling။"""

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

    wallet = Wallet("Krish", 100)
    assert wallet.balance == 100
    wallet.balance = 250
    assert wallet.balance == 250

    for bad in (-5, "250"):
        try:
            wallet.balance = bad
        except ValueError:
            pass
        else:
            raise AssertionError("setter must reject invalid values")
    assert wallet.balance == 250

    try:
        wallet.deposit(0)
    except ValueError:
        pass
    else:
        raise AssertionError("deposit must reject non-positive amounts")

    assert wallet.deposit(50) == 300
    assert sorted(wallet.__dict__) == ["_Wallet__balance", "owner"]
    assert getattr(wallet, "_Wallet__balance") == 300
    print("PASS [EX_4] property guard and name mangling")


def exercise_5():
    """EX_5 — abstract base class ဖြင့် စာချုပ် ချခြင်း။"""

    class Vehicle(ABC):
        @abstractmethod
        def start_engine(self):
            ...

        def describe(self):
            return type(self).__name__

    class Car(Vehicle):
        def start_engine(self):
            return "Car engine started"

    class Broken(Vehicle):
        pass

    assert Car().start_engine() == "Car engine started"
    assert Car().describe() == "Car"
    assert sorted(Vehicle.__abstractmethods__) == ["start_engine"]
    assert issubclass(Car, Vehicle)

    for cls in (Vehicle, Broken):
        try:
            cls()
        except TypeError:
            pass
        else:
            raise AssertionError(f"{cls.__name__} must not be instantiable")
    print("PASS [EX_5] abstract contract enforced")


def exercise_6():
    """EX_6 — magic methods နှင့် operator overloading။"""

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
    assert (v1 + v2) == Vector(6, 8)
    assert repr(v1 + v2) == "Vector(6, 8)"
    assert (v1 * 3) == Vector(6, 9)
    assert (3 * v1) == Vector(6, 9)
    assert v1 == Vector(2, 3)
    assert (v1 == v2) is False
    assert (v1 == "vector") is False
    assert len(v1) == 2
    assert repr(v1) == "Vector(2, 3)"
    assert str(v1) == "(2, 3)"
    assert Vector.__hash__ is None
    print("PASS [EX_6] magic methods and overloaded operators")


def main():
    exercise_1()
    exercise_2()
    exercise_3()
    exercise_4()
    exercise_5()
    exercise_6()
    print(f"[PASS] All 6/6 exercises passed successfully.")


if __name__ == "__main__":
    main()
