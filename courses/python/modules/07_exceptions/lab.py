#!/usr/bin/env python3
"""Module 07 lab — exception handling.

standard library သာ သုံးသည်။ deterministic ဖြစ်ပြီး ပြင်ပ resource မလိုအပ်ပါ။
run: python3 modules/07_exceptions/lab.py
"""


class AppError(Exception):
    """အပလီကေးရှင်း အမှားအားလုံး၏ အခြေခံ class။"""


class InvalidInput(AppError):
    """ထည့်သွင်းမှု တစ်ခု မမှန်ကန်ခြင်း။"""

    def __init__(self, field, message):
        super().__init__(f"{field}: {message}")
        self.field = field


class NotFound(AppError):
    """လိုအပ်သည့် key မရှိခြင်း။"""

    def __init__(self, key):
        super().__init__(f"missing key: {key}")
        self.key = key


class ValidationReport(AppError):
    """အမှား အများအပြားကို တစ်ကြိမ်တည်း သယ်ဆောင်သည်။"""

    def __init__(self, errors):
        super().__init__(f"{len(errors)} error(s)")
        self.errors = tuple(errors)


def exercise_1():
    """EX_1 — ValueError ကိုသာ ဖမ်းပြီး TypeError ကို လွှဲပြောင်းခြင်း။"""

    def safe_int(raw):
        try:
            return int(raw)
        except ValueError:
            return None

    assert safe_int("42") == 42
    assert safe_int("4.2") is None
    assert safe_int(" 7 ") == 7
    try:
        safe_int(None)
    except TypeError:
        pass
    else:
        raise AssertionError("TypeError must propagate to the caller")
    assert safe_int("") is None
    print("PASS [EX_1] ValueError only, TypeError propagates")


def exercise_2():
    """EX_2 — try/except/else/finally ၏ အစီအစဉ်။"""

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

    value, stages = divide(10, 4)
    assert value == 2.5
    assert stages == ["try", "else", "finally"]

    value, stages = divide(1, 0)
    assert value is None
    assert stages == ["try", "except:ZeroDivisionError", "finally"]

    value, stages = divide(-9, 3)
    assert value == -3.0
    assert stages[-1] == "finally"
    print("PASS [EX_2] try -> else/finally ordering")


def exercise_3():
    """EX_3 — int၊ float၊ text ကို အစဉ်လိုက် ခွဲခြားခြင်း။"""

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

    assert classify("10") == "int"
    assert classify("2.5") == "float"
    assert classify("1e3") == "float"
    assert classify("abc") == "text"
    assert classify("-4") == "int"
    print("PASS [EX_3] int / float / text classification")


def exercise_4():
    """EX_4 — custom exception အဆင့်ဆင့် နှင့် except အစီအစဉ်။"""

    def handle(kind):
        try:
            if kind == "missing":
                raise NotFound("id")
            raise InvalidInput("age", "must be positive")
        except InvalidInput as exc:
            return "invalid", exc.field
        except AppError as exc:
            return "app", type(exc).__name__

    assert handle("bad") == ("invalid", "age")
    assert handle("missing") == ("app", "NotFound")
    assert issubclass(InvalidInput, AppError)
    assert issubclass(NotFound, AppError)
    assert isinstance(NotFound("id"), AppError)

    caught = []
    for exc in (InvalidInput("age", "bad"), NotFound("id")):
        try:
            raise exc
        except AppError as err:
            caught.append(type(err).__name__)
    assert caught == ["InvalidInput", "NotFound"]
    print("PASS [EX_4] hierarchy: NotFound and InvalidInput under AppError")


def exercise_5():
    """EX_5 — raise ... from ... ဖြင့် အကြောင်းရင်း ထိန်းသိမ်းခြင်း။"""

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
        assert str(exc) == "level: not an integer"
        assert isinstance(exc.__cause__, ValueError)
        assert exc.__suppress_context__ is True
    else:
        raise AssertionError("InvalidInput expected for non-numeric input")

    try:
        load_level("0")
    except InvalidInput as exc:
        assert str(exc) == "level: must be >= 1"
        assert exc.__cause__ is None
    else:
        raise AssertionError("InvalidInput expected for a level below one")

    assert load_level("3") == 3
    print("PASS [EX_5] cause preserved, second raise has no cause")


def exercise_6():
    """EX_6 — အမှား စုစည်းခြင်း နှင့် finally counter။"""
    stats = {"checks": 0}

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
            stats["checks"] += 1

    try:
        validate({"name": "", "quantity": "x"})
    except ValidationReport as exc:
        assert exc.errors == ("name: required", "quantity: integer required")
    else:
        raise AssertionError("ValidationReport expected for two bad fields")

    try:
        validate({"name": "pen", "quantity": "0"})
    except ValidationReport as exc:
        assert exc.errors == ("quantity: must be positive",)
    else:
        raise AssertionError("ValidationReport expected for a zero quantity")

    try:
        validate({"quantity": "2"})
    except ValidationReport as exc:
        assert exc.errors == ("name: required",)
    else:
        raise AssertionError("ValidationReport expected when name is absent")

    assert validate({"name": "pen", "quantity": "3"}) is True
    assert stats["checks"] == 4
    print("PASS [EX_6] aggregated errors and finally counter")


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
