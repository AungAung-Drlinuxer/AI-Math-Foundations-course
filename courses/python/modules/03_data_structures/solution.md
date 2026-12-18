# Module 03 — အဖြေများ (Data Structures)

## Exercise 1 — ဈေးနှုန်းစာရင်းတွင် လျှော့စျေး တွက်ချက်ခြင်း

```python
def exercise_1(prices):
    """ဈေးနှုန်း 100 နှင့် အထက် ပစ္စည်းများကို 10% လျှော့သည်။"""
    return [round(price * 0.9, 2) if price >= 100 else price for price in prices]
```

list comprehension ၏ ရှေ့ပိုင်းတွင် `if ... else ...` ကို ထားသဖြင့်
element တစ်ခုစီအတွက် တန်ဖိုး တစ်ခုတည်း ပြန်ရသည်။ `else` မပါလျှင် ထို
element သည် ရလဒ် list တွင် ပါမလာဘဲ ပျောက်သွားမည်။ list အသစ်
တည်ဆောက်သဖြင့် မူရင်း list မပြောင်းလဲပါ။

```python
print(exercise_1([50, 120, 99.5, 200]))
# → [50, 108.0, 99.5, 180.0]
print(exercise_1([]))
# → []
```

## Exercise 2 — tuple unpacking ဖြင့် စာရင်း အကျဉ်းချုပ်

```python
def exercise_2(rows):
    """(name, quantity, unit_price) tuple များမှ စုစုပေါင်း နှစ်ခု ပြန်ပေးသည်။"""
    total_units = 0
    total_value = 0
    for _name, quantity, unit_price in rows:
        total_units += quantity
        total_value += quantity * unit_price
    return total_units, round(total_value, 2)
```

loop ခေါင်းစဉ်တွင် tuple ကို variable သုံးခုသို့ တိုက်ရိုက် ခွဲယူသည်။
အသုံးမပြုသည့် အမည်ကို `_name` ဟု ရေးခြင်းဖြင့် ဖတ်ရှုသူအား
ရည်ရွယ်ချက် ရှင်းစေသည်။ `total_value` ကို `0` ဖြင့် စတင်သဖြင့်
စာရင်း အလွတ်အတွက် `round(0, 2)` သည် int `0` ကို ပြန်ပေးသည်။

```python
print(exercise_2([("pen", 2, 1.5), ("book", 1, 12.0)]))
# → (3, 15.0)
print(exercise_2([]))
# → (0, 0)
```

## Exercise 3 — set ဖြင့် tag နှစ်ခု နှိုင်းယှဉ်ခြင်း

```python
def exercise_3(first, second):
    """tag စာရင်း နှစ်ခုကို set operation ဖြင့် နှိုင်းယှဉ်သည်။"""
    left, right = set(first), set(second)
    return {
        "union": sorted(left | right),
        "common": sorted(left & right),
        "only_first": sorted(left - right),
    }
```

`set(first)` သည် ထပ်တူ tag များကို ဖယ်ရှားသည်။ `|`, `&`, `-` ဖြင့်
union, intersection, difference ကို တွက်ပြီး `sorted()` ဖြင့် ရလဒ်
အစီအစဉ်ကို သတ်မှတ်သည်။ `sorted()` မပါလျှင် set ၏ အစီအစဉ်ကို
အာမမခံနိုင်သဖြင့် run တစ်ကြိမ်နှင့် တစ်ကြိမ် ရလဒ် မတူနိုင်ပါ။

```python
print(exercise_3(["python", "data", "python"], ["data", "web"]))
# → {'union': ['data', 'python', 'web'], 'common': ['data'], 'only_first': ['python']}
```

## Exercise 4 — dict ဖြင့် အမှတ်စာရင်း ပေါင်းစည်းခြင်း

```python
def exercise_4(records):
    """(name, score) မှ အမည် တစ်ခုစီ၏ အမြင့်ဆုံး အမှတ်ကို စုစည်းသည်။"""
    best = {}
    for name, score in records:
        best[name] = max(best.get(name, score), score)
    return best
```

`best.get(name, score)` သည် အမည် မရှိသေးလျှင် လက်ရှိ score ကို
မူလတန်ဖိုးအဖြစ် ပြန်ပေးသည်။ ထို့နောက် `max()` ဖြင့် ယခင် အမှတ် နှင့်
လက်ရှိ အမှတ်ကို နှိုင်းယှဉ်သည်။ `if name not in best` ဖြင့် စစ်ခြင်းထက်
လိုင်း တစ်လိုင်းတည်းဖြင့် ပြီးသဖြင့် ဖတ်ရ ပိုရှင်းသည်။

```python
print(exercise_4([("a", 10), ("b", 7), ("a", 12)]))
# → {'a': 12, 'b': 7}
```

## Exercise 5 — dict comprehension ဖြင့် စကားလုံး အရေအတွက်

```python
def exercise_5(text):
    """အရေအတွက် နှစ်ကြိမ် နှင့် အထက် ရှိသည့် စကားလုံးများကို ရေတွက်သည်။"""
    counts = {}
    for word in text.lower().split():
        counts[word] = counts.get(word, 0) + 1
    return {word: count for word, count in sorted(counts.items()) if count >= 2}
```

ပထမ loop သည် စကားလုံး တစ်ခုစီ၏ အရေအတွက်ကို ရေတွက်သည်။ ဒုတိယ
အဆင့်တွင် `sorted(counts.items())` ဖြင့် key အစီအစဉ်ကို သတ်မှတ်ပြီး
`count >= 2` ဖြင့် စစ်ထုတ်သည်။ dict comprehension တွင် `for` နှင့် `if`
ကို ပေါင်းရေးနိုင်သဖြင့် လိုင်း တစ်လိုင်းဖြင့် ပြီးသည်။

```python
print(exercise_5("The cat and the dog and the bird"))
# → {'and': 2, 'the': 3}
print(exercise_5("solo"))
# → {}
```

## Exercise 6 — inventory dict ကို စီမံခြင်း

```python
def exercise_6(inventory, threshold):
    """inventory မှ ကုန်နေသည့်၊ နည်းနေသည့် ပစ္စည်းများကို ခွဲထုတ်သည်။"""
    return {
        "out": sorted(item for item, qty in inventory.items() if qty == 0),
        "low": sorted(item for item, qty in inventory.items() if 0 < qty < threshold),
        "total": sum(inventory.values()),
    }
```

`inventory.items()` သည် `(item, qty)` အတွဲများကို ပေးသဖြင့် loop တွင်
တိုက်ရိုက် unpack လုပ်နိုင်သည်။ `0 < qty < threshold` သည် Python တွင်
ခွင့်ပြုထားသည့် နှစ်ဖက်စွန်း နှိုင်းယှဉ်ချက် ဖြစ်ပြီး `qty > 0 and
qty < threshold` နှင့် တူညီသည်။ `sum(inventory.values())` သည် တန်ဖိုး
အားလုံးကို ပေါင်းသည်။

```python
print(exercise_6({"pen": 0, "book": 3, "bag": 1, "cup": 8}, 2))
# → {'out': ['pen'], 'low': ['bag'], 'total': 12}
```
