#!/usr/bin/env python3
"""Module 09 lab — iterator, generator နှင့် decorator ကို stdlib ဖြင့် စမ်းသပ်သည်။

Run:  python3 modules/09_advanced_concepts/lab.py
"""

from __future__ import annotations

import functools
import itertools


# ---------------------------------------------------------------------------
# EX_1 — iterator protocol ကို ကိုယ်တိုင် အကောင်အထည်ဖော်ခြင်း
# ---------------------------------------------------------------------------
class Countdown:
    """start မှ 1 အထိ လျှော့ပြီး ထုတ်ပေးသည့် iterator။"""

    def __init__(self, start: int) -> None:
        self.current = start

    def __iter__(self) -> "Countdown":
        return self

    def __next__(self) -> int:
        if self.current <= 0:
            raise StopIteration
        value = self.current
        self.current -= 1
        return value


def exercise_1() -> None:
    values = list(Countdown(3))
    assert values == [3, 2, 1], values

    counter = Countdown(2)
    assert iter(counter) is counter, "iterator သည် မိမိကိုယ်ကို ပြန်ပေးရမည်"
    assert next(counter) == 2
    assert next(counter) == 1
    try:
        next(counter)
    except StopIteration:
        exhausted = True
    else:
        exhausted = False
    assert exhausted, "ကုန်ဆုံးလျှင် StopIteration မြှင့်ရမည်"

    print(f"[PASS] EX_1 custom iterator {values} နှင့် StopIteration ကို စစ်ပြီး")


# ---------------------------------------------------------------------------
# EX_2 — generator function နှင့် lazy evaluation
# ---------------------------------------------------------------------------
def squares(n: int):
    """0 မှ n-1 အထိ ကိန်းတစ်ခုချင်း၏ နှစ်ထပ်ကိန်းကို ထုတ်ပေးသည်။"""
    for i in range(n):
        yield i * i


def exercise_2() -> None:
    gen = squares(4)
    assert hasattr(gen, "__next__"), "generator သည် iterator ဖြစ်ရမည်"
    assert next(gen) == 0
    assert next(gen) == 1
    assert list(gen) == [4, 9]

    def numbers():
        for n in range(1, 21):
            yield n

    lazy = numbers()
    first_three = list(itertools.islice((n * n for n in lazy if n % 2 == 1), 3))
    assert first_three == [1, 9, 25], first_three

    print(f"[PASS] EX_2 generator မှ {first_three} ကို ဆွဲထုတ်ပြီး")


# ---------------------------------------------------------------------------
# EX_3 — generator expression သည် တစ်ခုချင်း ဆွဲထုတ်ကြောင်း သက်သေပြခြင်း
# ---------------------------------------------------------------------------
def exercise_3() -> None:
    produced: list[int] = []

    def stream():
        for n in range(1, 21):
            produced.append(n)
            yield n

    pipeline = (n * n for n in stream() if n % 2 == 1)
    head = list(itertools.islice(pipeline, 3))

    assert head == [1, 9, 25], head
    assert produced == [1, 2, 3, 4, 5], produced
    assert len(produced) < 20, "generator သည် အစပိုင်းကိုသာ ဆွဲထုတ်ရမည်"

    total = sum(n * n for n in range(1, 21) if n % 2 == 1)
    assert total == 1330, total

    print(f"[PASS] EX_3 lazy pipeline {head}၊ ထုတ်လုပ်ခဲ့သည့် အရေအတွက် {len(produced)}၊ ပေါင်းလဒ် {total}")


# ---------------------------------------------------------------------------
# EX_4 — argument မပါသည့် decorator နှင့် functools.wraps
# ---------------------------------------------------------------------------
def trace(func):
    """function ခေါ်ခြင်းကို မှတ်တမ်းတင်သည့် decorator။"""

    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        calls.append(func.__name__)
        result = func(*args, **kwargs)
        return result

    return wrapper


calls: list[str] = []


@trace
def add(a: int, b: int) -> int:
    """ကိန်းနှစ်ခုကို ပေါင်းသည်။"""
    return a + b


def exercise_4() -> None:
    calls.clear()
    assert add(2, 3) == 5
    assert add(10, 5) == 15
    assert calls == ["add", "add"], calls
    assert add.__name__ == "add", "functools.wraps မပါလျှင် အမည် ပျောက်သည်"
    assert add.__doc__ == "ကိန်းနှစ်ခုကို ပေါင်းသည်။"

    print(f"[PASS] EX_4 decorator ခေါ်ခြင်း {len(calls)} ကြိမ်၊ အမည် {add.__name__!r} ထိန်းသိမ်းပြီး")


# ---------------------------------------------------------------------------
# EX_5 — argument ပါသည့် decorator
# ---------------------------------------------------------------------------
def repeat(n: int):
    """function ကို n ကြိမ် ခေါ်သည့် decorator ကို ထုတ်ပေးသည်။"""

    def decorator(func):
        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            result = None
            for _ in range(n):
                result = func(*args, **kwargs)
            return result

        return wrapper

    return decorator


lines: list[str] = []


@repeat(3)
def announce(message: str) -> str:
    lines.append(message)
    return message.upper()


def exercise_5() -> None:
    lines.clear()
    assert announce("hi") == "HI"
    assert lines == ["hi", "hi", "hi"], lines
    assert len(lines) == 3

    print(f"[PASS] EX_5 @repeat(3) ဖြင့် {len(lines)} ကြိမ် ခေါ်ပြီး")


# ---------------------------------------------------------------------------
# EX_6 — memoize decorator ဖြင့် ထပ်ခါတွက်ချက်မှု လျှော့ချခြင်း
# ---------------------------------------------------------------------------
def memoize(func):
    cache: dict[int, int] = {}

    @functools.wraps(func)
    def wrapper(n: int) -> int:
        if n not in cache:
            cache[n] = func(n)
        return cache[n]

    return wrapper


computations: list[int] = []


@memoize
def fib(n: int) -> int:
    computations.append(n)
    if n < 2:
        return n
    return fib(n - 1) + fib(n - 2)


def exercise_6() -> None:
    computations.clear()
    assert fib(12) == 144, fib(12)
    once = len(computations)
    assert fib(12) == 144
    assert len(computations) == once, "cache ထဲမှ ပြန်ယူရမည်"

    naive = len(computations)
    assert naive == 13, naive

    print(f"[PASS] EX_6 memoize ဖြင့် တွက်ချက်မှု {naive} ကြိမ်သာ ဖြစ်ပြီး")


def main() -> None:
    exercise_1()
    exercise_2()
    exercise_3()
    exercise_4()
    exercise_5()
    exercise_6()
    print(f"[PASS] All 6/6 exercises passed successfully.")


if __name__ == "__main__":
    main()
