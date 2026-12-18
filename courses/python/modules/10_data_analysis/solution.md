# Module 10 — အဖြေ

ဤ အဖြေများသည် `exercise.md` တွင် ပေးထားသည့် `sales.csv` ကို အသုံးပြုသည်။
လေ့ကျင့်ခန်း တစ်ခုစီကို သီးခြား ဖိုင်အဖြစ် ရေးနိုင်သည်။ အောက်ပါ loader ကို
အဖြေ အားလုံးတွင် ပြန်လည် အသုံးပြုနိုင်သည်။

```python
import csv
import statistics
from collections import defaultdict


def load(path="sales.csv"):
    rows = []
    with open(path, newline="", encoding="utf-8") as file:
        for raw in csv.DictReader(file):
            rows.append(
                {
                    "date": raw["date"],
                    "category": raw["category"],
                    "product": raw["product"],
                    "units": int(raw["units"]),
                    "unit_price": float(raw["unit_price"]),
                    "region": raw["region"],
                    "revenue": float(raw["revenue"]) if raw["revenue"].strip() else None,
                }
            )
    return rows
```

`csv.DictReader` သည် ပထမအတန်းကို ကော်လံအမည် အဖြစ် ယူပြီး အတန်းတစ်ခုစီကို
dict အဖြစ် ပေးသည်။ ကွက်လပ်တန်ဖိုးကို `None` အဖြစ် ပြောင်းခြင်းသည် pandas ၏
`NaN` နှင့် ညီသည်။

## Exercise 1 — CSV ဖတ်ခြင်းနှင့် missing value

```python
rows = load()
print(len(rows))

missing = sum(1 for row in rows if row["revenue"] is None)
print(missing)

present = [row["revenue"] for row in rows if row["revenue"] is not None]
print(f"{statistics.mean(present):.2f}")
print(sum(present))
print(statistics.median(present))
```

`statistics.mean` သည် တန်ဖိုးအားလုံး၏ ပျမ်းမျှကို တွက်သည်။ ကွက်လပ်ကို
ဖယ်ထားပြီးမှ ပေးရသည်။ ဤအလုပ်ကို pandas တွင် `df["revenue"].mean()` က
ကိုယ်တိုင် လုပ်ပေးသည်။ `statistics.median` သည် ပျမ်းမျှအလယ်ကို တွက်သည်။

မျှော်လင့်ရလဒ် —

```text
12
1
234.27
2577.0
90.0
```

## Exercise 2 — Series နှင့် DataFrame တည်ဆောက်ခြင်း

```python
table = {
    "Name": ["Krish", "John", "Jack"],
    "Age": [25, 30, 45],
    "City": ["Bangalore", "New York", "Florida"],
}


def column(table, name):
    return [table[name][i] for i in range(len(table[name]))]


print(list(table))
print(len(table["Name"]))

ages = column(table, "Age")
print(len(ages))
print(f"{statistics.mean(ages):.2f}")
print(min(ages), max(ages))
```

dict of list တွင် key သည် ကော်လံအမည် ဖြစ်သည်။ `column` function သည်
ကော်လံတစ်ခုကို list အဖြစ် ပြန်ပေးသည်။ ဤ list သည် pandas Series နှင့်
အဓိပ္ပာယ် တူသည်။ pandas တွင် `pd.DataFrame(table)` နှင့် `df["Age"]` ဖြစ်သည်။
`len(ages)` သည် `count`၊ `min`/`max` သည် `describe()` ၏ min/max နှင့် ညီသည်။

မျှော်လင့်ရလဒ် —

```text
['Name', 'Age', 'City']
3
3
33.33
25 45
```

## Exercise 3 — groupby ဖြင့် အုပ်စုလိုက် ပျမ်းမျှ

```python
rows = load()
present = [row["revenue"] for row in rows if row["revenue"] is not None]
mean = statistics.mean(present)

filled = [mean if row["revenue"] is None else row["revenue"] for row in rows]

buckets = defaultdict(list)
for row, value in zip(rows, filled):
    buckets[row["category"]].append(value)

for category in sorted(buckets):
    print(f"{category:<12}{statistics.mean(buckets[category]):>8.2f}")

print(f"{sum(filled):.2f}")
```

`zip(rows, filled)` သည် အတန်းနှင့် ဖြည့်ပြီး တန်ဖိုးကို တွဲပေးသည်။
`defaultdict(list)` သည် အုပ်စုတစ်ခုစီအတွက် list အသစ်ကို အလိုအလျောက်
ဖန်တီးပေးသည်။ `sorted(buckets)` ဖြင့် category အမည်အလိုက် စီသည်။
ဤသည်မှာ `df.groupby("category")["revenue"].mean()` နှင့် ညီသည်။

မျှော်လင့်ရလဒ် —

```text
Books          32.33
Clothing      103.33
Electronics   711.42
Home           90.00
2811.27
```

## Exercise 4 — အုပ်စုနှစ်ခုဖြင့် ပေါင်းလဒ်နှင့် agg

```python
rows = load()
present = [row["revenue"] for row in rows if row["revenue"] is not None]
mean = statistics.mean(present)
filled = [mean if row["revenue"] is None else row["revenue"] for row in rows]

totals = defaultdict(float)
for row, value in zip(rows, filled):
    totals[(row["product"], row["region"])] += value

print(len(totals))
print(f"{totals[('Phone', 'North')]:.2f}")

by_region = defaultdict(list)
for row, value in zip(rows, filled):
    by_region[row["region"]].append(value)

for region in sorted(by_region):
    values = by_region[region]
    print(f"{region:<6} {len(values)} {sum(values):>9.2f} "
          f"{statistics.mean(values):>8.2f} {max(values):>9.2f}")
```

အုပ်စု key ကို tuple အဖြစ် သုံးခြင်းသည် `groupby(["product", "region"])`
နှင့် ညီသည်။ `defaultdict(float)` သည် ပထမ တန်ဖိုး မရှိသေးလျှင် `0.0` မှ
စပေးသည်။ ဒုတိယအပိုင်းသည် `agg(["count", "sum", "mean", "max"])` နှင့်
ညီသည်။ ကော်လံအနေအထားများ ညီအောင် format string ဖြင့် ချိန်ထားသည်။

မျှော်လင့်ရလဒ် —

```text
12
1000.00
East   4    421.27   105.32    234.27
North  4   1278.00   319.50   1000.00
South  4   1112.00   278.00    900.00
```

## Exercise 5 — merge ဖြင့် ဇယားနှစ်ခု ပေါင်းခြင်း

```python
rows = load()
master = [
    ("Phone", "Acme"),
    ("Tablet", "Acme"),
    ("Jeans", "Denim Co"),
    ("Tshirt", "Denim Co"),
    ("Novel", "Paper Press"),
    ("Cookbook", "Paper Press"),
    ("Lamp", "HomeLine"),
    ("Blender", "HomeLine"),
    ("Kettle", "HomeLine"),
]

supplier = dict(master)
sales_products = {row["product"] for row in rows}
master_products = {product for product, _ in master}

inner = [row for row in rows if row["product"] in master_products]
left = [row for row in rows if row["product"] in master_products]
extra = [product for product in master_products if product not in sales_products]

print(len(inner))
print(len(left))
print(len(rows) + len(extra))
print(extra[0])
```

`inner` သည် နှစ်ဖက်လုံးတွင် ရှိသည့် key ကိုသာ ယူသည်။ `left` သည် ဘယ်ဖက်
အတန်းအားလုံးကို ယူပြီး ညာဖက် မတွေ့လျှင် `None` ထည့်သည်။ ဤနမူနာတွင်
sales ထုတ်ကုန် အားလုံး စာရင်းထဲ ပါသည့်အတွက် `inner` နှင့် `left` သည်
အတူတူ ဖြစ်သည်။ `outer` သည် နှစ်ဖက်စလုံး၏ key ကို ယူသည့်အတွက် စာရင်းတွင်သာ
ပါသည့် `Kettle` ကို ထပ်တိုးသည်။ pandas တွင် `pd.merge(sales, master,
on="product", how="outer")` ဖြစ်သည်။

မျှော်လင့်ရလဒ် —

```text
12
12
13
Kettle
```

## Exercise 6 — histogram နှင့် ဘား chart အတွက် data ပြင်

```python
rows = load()
units = [row["units"] for row in rows]

low, high = min(units), max(units)
bin_count = 4
width = (high - low) / bin_count
counts = [0] * bin_count
for value in units:
    index = int((value - low) / width)
    if index >= bin_count:
        index = bin_count - 1
    counts[index] += 1

print(counts)

present = [row["revenue"] for row in rows if row["revenue"] is not None]
mean = statistics.mean(present)
totals = defaultdict(float)
for row in rows:
    totals[row["region"]] += mean if row["revenue"] is None else row["revenue"]

peak = max(totals.values())
for region in sorted(totals):
    bar = "#" * round(totals[region] / peak * 20)
    print(f"{region:<6} {bar}")
```

histogram သည် အနိမ့်ဆုံးနှင့် အမြင့်ဆုံးကြားကို အကွာအဝေး တူညီသည့် အပိုင်း
လေးခုအဖြစ် ခွဲသည်။ တန်ဖိုးတစ်ခုစီသည် မည်သည့် အပိုင်းထဲ ကျသည်ကို
`(value - low) / width` ဖြင့် တွက်သည်။ အမြင့်ဆုံး တန်ဖိုးသည် နောက်ဆုံး
အပိုင်းထဲ ပါအောင် `index >= bin_count` ကို ကန့်သတ်သည်။ ဒုတိယအပိုင်းသည်
`sns.barplot(..., estimator=sum)` နှင့် ညီသည့် ဒေသအလိုက် ပေါင်းလဒ်ကို
အမြင့်ဆုံး တန်ဖိုးနှင့် နှိုင်းယှဉ်ပြီး `#` အရေအတွက် အဖြစ် ပြသည်။
matplotlib တွင် ဤအလုပ်သည် `plt.hist(units, bins=4)` ဖြစ်သည်။

မျှော်လင့်ရလဒ် —

```text
[5, 4, 2, 1]
East   #######
North  ####################
South  #################
```
