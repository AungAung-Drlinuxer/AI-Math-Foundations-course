# Module 02 — အဖြေများ

အောက်ပါ code များကို `modules/02_control_flow/lab.py` ထဲတွင်
function တစ်ခုစီအဖြစ် ထည့်သွင်းနိုင်သည်။ ရလဒ် တိုင်းကို Python 3.12 တွင်
run ပြီး စစ်ဆေးထားသည်။

## Exercise 1 — အဆင့် သတ်မှတ်ခြင်း

```python
def exercise_1(score):
    if score >= 90:
        return "A"
    if score >= 80:
        return "B"
    if score >= 70:
        return "C"
    if score >= 60:
        return "D"
    return "F"


print(exercise_1(95), exercise_1(90), exercise_1(85), exercise_1(72),
      exercise_1(65), exercise_1(40))
# → A A B C D F
```

ရှင်းလင်းချက် — အခြေအနေ တစ်ခုစီသည် အပေါ်မှ အောက်သို့ အစဉ်လိုက်
စစ်သည်။ `score >= 90` မှန် လျှင် `"A"` ကို ချက်ချင်း ပြန်ပြီး function
ပြီးဆုံးသည်။ ထို့ကြောင့် အောက်က အခြေအနေများကို မစစ်တော့ပါ။ ကျဉ်းသည့်
အခြေအနေကို အပေါ်တွင် ထားထားသည်။ `return` ကို သုံးသောကြောင့် `else`
မလိုအပ်ပါ။ နောက်ဆုံး လိုင်းသည် ၆၀ အောက် အားလုံးအတွက် `"F"` ဖြစ်သည်။

## Exercise 2 — FizzBuzz

```python
def exercise_2(limit):
    if limit < 0:
        raise ValueError("limit must not be negative")
    result = []
    for number in range(1, limit + 1):
        if number % 15 == 0:
            result.append("FizzBuzz")
        elif number % 3 == 0:
            result.append("Fizz")
        elif number % 5 == 0:
            result.append("Buzz")
        else:
            result.append(str(number))
    return result


print(exercise_2(5))
# → ['1', '2', 'Fizz', '4', 'Buzz']
print(exercise_2(15)[-1], len(exercise_2(15)))
# → FizzBuzz 15
```

ရှင်းလင်းချက် — `% 15` ကို အရင်စစ်သည်။ ၁၅ ဖြင့် စားသည် ဆိုသည်မှာ
၃ နှင့် ၅ နှစ်ခုစလုံးဖြင့် စားသည် ဟု အဓိပ္ပာယ် ရသည်။ ထို စစ်ဆေးမှုကို
အောက်သို့ ရွှေ့လိုက်လျှင် `% 3` က အရင် မှန်သွားပြီး `"FizzBuzz"` ကို
ဘယ်တော့မှ မရောက်နိုင်ပါ။ `range(1, limit + 1)` တွင် `+ 1` သည် `limit`
ကို ပါဝင်စေရန် ဖြစ်သည်။ ဤနေရာတွင် off-by-one အမှား အဖြစ်များသည်။

## Exercise 3 — ဂဏန်း တစ်လုံးချင်း ပေါင်းခြင်း

```python
def exercise_3(number):
    total = 0
    value = abs(number)
    while value > 0:
        total += value % 10
        value //= 10
    return total


print(exercise_3(12345), exercise_3(-987), exercise_3(0), exercise_3(7))
# → 15 24 0 7
```

ရှင်းလင်းချက် — `value % 10` က နောက်ဆုံး ဂဏန်းကို ပေးသည်။ `value //= 10`
က ထို ဂဏန်းကို ဖြတ်ပစ်သည်။ `while value > 0` ဖြစ်သောကြောင့်
`value` သည် သုည ဖြစ်သည့် အခါ loop ရပ်သည်။ `0` အတွက် loop သည်
တစ်ခါမျှ မ run ဘဲ `total` သည် သုည ဖြစ်နေသည်။ `abs()` က အနုတ်ကိန်း
၏ အမှတ်လက္ခဏာကို ဖယ်ရှားသည်။ မဖယ်ရှားလျှင် `-987` တွင် `value` သည်
အနုတ် ဖြစ်နေပြီး loop သည် ဘယ်တော့မှ မရပ်ပါ။

## Exercise 4 — ကြယ်ပွင့် တြိဂံ

```python
def exercise_4(rows):
    if rows < 0:
        raise ValueError("rows must not be negative")
    lines = []
    for row in range(1, rows + 1):
        line = ""
        for _ in range(row):
            line += "*"
        lines.append(line)
    return lines


print(exercise_4(3))
# → ['*', '**', '***']
print(exercise_4(0))
# → []
```

ရှင်းလင်းချက် — အပြင် loop သည် လိုင်း နံပါတ်ကို `row` အဖြစ် ယူသည်။
`range(1, rows + 1)` ဖြစ်သောကြောင့် ပထမ လိုင်းတွင် `row` သည် ၁ ဖြစ်သည်။
အတွင်း loop သည် `row` အကြိမ် လည်ပြီး `*` ကို စုပုံသည်။ အတွင်း loop
ပြီးတိုင်း `lines` ထဲ ထည့်သည်။ အတွင်း loop ၏ ကောင်တာ ကို မလိုအပ်သော
ကြောင့် `_` ဟု အမည်ပေးထားသည်။

## Exercise 5 — prime ဂဏန်းများ

```python
def exercise_5(limit):
    primes = []
    for candidate in range(2, limit):
        for divisor in range(2, candidate):
            if candidate % divisor == 0:
                break
        else:
            primes.append(candidate)
    return primes


print(exercise_5(20))
# → [2, 3, 5, 7, 11, 13, 17, 19]
print(exercise_5(2), exercise_5(3))
# → [] [2]
```

ရှင်းလင်းချက် — `else` သည် အတွင်း `for` နှင့် တွဲနေသည်။ `if` နှင့်
မတွဲပါ။ အတွင်း loop သည် `break` မပါဘဲ သဘာဝအတိုင်း ပြီးဆုံးလျှင်
`else` က run သည်။ ထို အခါ `candidate` သည် စားကိန်း မရှိသောကြောင့်
prime ဖြစ်သည်။ `break` ဖြစ်လျှင် `else` ကို ကျော်သွားသည်။
`range(2, candidate)` သည် ဂဏန်း တစ်လုံးတည်း အတွက် အလွတ် ဖြစ်သည်။
ထို့ကြောင့် `2` သည် prime အဖြစ် အလိုအလျောက် ရောက်သည်။

## Exercise 6 — Collatz အဆင့်ရေ

```python
def exercise_6(start):
    if start < 1:
        raise ValueError("start must be a positive integer")
    value = start
    steps = 0
    while value != 1:
        value = value // 2 if value % 2 == 0 else 3 * value + 1
        steps += 1
    return steps


print(exercise_6(10), exercise_6(1), exercise_6(27))
# → 6 0 111
```

ရှင်းလင်းချက် — `while value != 1` သည် ထိန်းချုပ်ကိန်း `value` ကို
အဆင့်တိုင်း ပြောင်းသောကြောင့် တစ်ချိန်ချိန် ရပ်သည်။ ternary expression
သည် စုံ/မစုံ ကို တစ်လိုင်းတည်း ခွဲသည်။ `steps` သည် accumulator ဖြစ်ပြီး
loop မတိုင်မီ သတ်မှတ်ထားသည်။ `start` သည် ၁ ဖြစ်လျှင် loop မ run ဘဲ
`0` ပြန်သည်။

## စမ်းသပ်မှု အားလုံးကို တစ်ကြိမ်တည်း run ခြင်း

```bash
python3 modules/02_control_flow/lab.py
```

မျှော်လင့်ရလဒ် —

```text
[PASS] EX_1 -- grade_classifier
[PASS] EX_2 -- fizz_buzz
[PASS] EX_3 -- digit_sum
[PASS] EX_4 -- star_triangle
[PASS] EX_5 -- primes_below
[PASS] EX_6 -- collatz_steps
[PASS] All 6/6 exercises passed successfully.
```
