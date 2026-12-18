#!/usr/bin/env python3
"""Module 10 lab — pandas မရှိဘဲ stdlib ဖြင့် အတူတူ တွက်ချက်သည်။

notebook များတွင် pandas/numpy/matplotlib ကို အသုံးပြုသည်။ ဤ lab သည်
library မလိုအပ်ဘဲ တူညီသည့် ရလဒ်ကို csv, statistics, collections ဖြင့်
ထုတ်ပေးသည်။ exercise တစ်ခုစီတွင် ညီမျှသည့် pandas ခေါ်ဆိုမှုကို
print ဖြင့် ဖော်ပြထားသည်။

Run:  python3 modules/10_data_analysis/lab.py
"""

from __future__ import annotations

import csv
import io
import statistics
from collections import defaultdict

try:  # pandas ရှိပါက ဤ lab သည် တူညီသည့် ရလဒ်ကို ပေးကြောင်း သတိပြုရန်
    import pandas as _pandas  # noqa: F401
    HAS_PANDAS = True
except ImportError:  # မရှိလျှင် stdlib ဖြင့် သာ တွက်သည်
    HAS_PANDAS = False

SALES_CSV = """date,category,product,units,unit_price,region,revenue
2024-01-01,Electronics,Phone,2,1000,North,2000
2024-01-02,Home,Vacuum,1,500,East,500
2024-01-03,Clothing,Jeans,3,70,South,210
2024-01-04,Books,Novel,2,15,West,30
2024-01-05,Electronics,Laptop,1,1300,East,1300
2024-01-06,Clothing,Tshirt,5,25,North,125
2024-01-07,Home,Lamp,4,36,South,144
2024-01-08,Books,Cookbook,3,22,West,66
2024-01-09,Electronics,Tablet,2,450,South,900
2024-01-10,Clothing,Jacket,1,120,East,120
2024-01-11,Home,Blender,2,90,North,180
2024-01-12,Books,Novel,4,15,South,60
2024-01-13,Electronics,Phone,1,1000,West,1000
2024-01-14,Clothing,Jeans,2,70,North,140
2024-01-15,Home,Vacuum,1,500,South,500
2024-01-16,Books,Cookbook,2,22,East,44
2024-01-17,Electronics,Laptop,1,1300,West,
2024-01-18,Clothing,Tshirt,6,25,South,150
2024-01-19,Home,Lamp,3,36,East,108
2024-01-20,Books,Novel,5,15,North,75
2024-01-21,Electronics,Tablet,1,450,North,450
2024-01-22,Clothing,Jacket,2,120,West,240
2024-01-23,Home,Blender,1,90,West,
2024-01-24,Books,Cookbook,1,22,South,22
"""

PRODUCT_MASTER = [
    ("Phone", "Acme"),
    ("Laptop", "Acme"),
    ("Tablet", "Acme"),
    ("Jeans", "Denim Co"),
    ("Tshirt", "Denim Co"),
    ("Jacket", "Denim Co"),
    ("Novel", "Paper Press"),
    ("Cookbook", "Paper Press"),
    ("Lamp", "HomeLine"),
    ("Vacuum", "HomeLine"),
    ("Blender", "HomeLine"),
    ("Kettle", "HomeLine"),
]


def load_sales() -> list[dict]:
    """CSV ကို list of dict အဖြစ် ဖတ်ပြီး ကိန်းဂဏန်း column များကို ပြောင်းသည်။"""
    rows = []
    for raw in csv.DictReader(io.StringIO(SALES_CSV)):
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


def fill_mean(rows: list[dict], column: str) -> float:
    """column ၏ ပျမ်းမျှဖြင့် ကွက်လပ်ကို ဖြည့်ပြီး ထို ပျမ်းမျှကို ပြန်ပေးသည်။"""
    present = [row[column] for row in rows if row[column] is not None]
    mean = statistics.mean(present)
    for row in rows:
        if row[column] is None:
            row[column] = mean
    return mean


# ---------------------------------------------------------------------------
# EX_1 — CSV ဖတ်ခြင်း၊ missing value နှင့် numpy စာရင်းအင်း
# ---------------------------------------------------------------------------
def exercise_1() -> None:
    rows = load_sales()
    assert len(rows) == 24, len(rows)

    missing = {column: sum(1 for row in rows if row[column] is None)
               for column in ("units", "revenue")}
    assert missing == {"units": 0, "revenue": 2}, missing

    present = [row["revenue"] for row in rows if row["revenue"] is not None]
    mean = statistics.mean(present)
    std = statistics.pstdev(present)
    var = statistics.pvariance(present)

    assert len(present) == 22
    assert round(mean, 2) == 380.18, mean
    assert round(std, 2) == 489.81, std
    assert round(var, 2) == 239917.51, var

    filled_mean = fill_mean(rows, "revenue")
    assert round(filled_mean, 4) == round(mean, 4)
    assert all(row["revenue"] is not None for row in rows)

    print("[PASS] EX_1 CSV 24 ကြောင်း ဖတ်ပြီး၊ missing revenue 2 ခု၊ "
          f"mean {mean:.2f}၊ std {std:.2f} (ddof=0)")
    print("       pandas: df.isnull().sum() နှင့် np.mean/np.std(data, ddof=0)")


# ---------------------------------------------------------------------------
# EX_2 — category အလိုက် ပျမ်းမျှ (groupby().mean())
# ---------------------------------------------------------------------------
def exercise_2() -> None:
    rows = load_sales()
    fill_mean(rows, "revenue")

    buckets: dict[str, list[float]] = defaultdict(list)
    for row in rows:
        buckets[row["category"]].append(row["revenue"])

    means = {key: statistics.mean(values) for key, values in sorted(buckets.items())}
    assert set(means) == {"Books", "Clothing", "Electronics", "Home"}, means
    assert round(means["Books"], 2) == 49.50
    assert round(means["Clothing"], 2) == 164.17
    assert round(means["Electronics"], 2) == 1005.03
    assert round(means["Home"], 2) == 302.03

    for category in sorted(means):
        print(f"       {category:<12} {means[category]:>9.2f}")
    print("[PASS] EX_2 category 4 ခု၏ ပျမ်းမျှ revenue ကို တွက်ပြီး")
    print('       pandas: df.groupby("category")["revenue"].mean()')


# ---------------------------------------------------------------------------
# EX_3 — column နှစ်ခုဖြင့် အုပ်စုဖွဲ့ ပေါင်းခြင်း
# ---------------------------------------------------------------------------
def exercise_3() -> None:
    rows = load_sales()
    fill_mean(rows, "revenue")

    totals: dict[tuple[str, str], float] = defaultdict(float)
    for row in rows:
        totals[(row["product"], row["region"])] += row["revenue"]

    assert len(totals) == 24, len(totals)
    assert round(totals[("Phone", "North")], 2) == 2000.00
    assert round(totals[("Laptop", "West")], 2) == 380.18
    assert round(totals[("Vacuum", "East")], 2) == 500.00

    grand = sum(totals.values())
    assert round(grand, 2) == round(sum(row["revenue"] for row in rows), 2)
    assert round(grand, 2) == 9124.36, grand

    print(f"[PASS] EX_3 (product, region) အုပ်စု {len(totals)} ခု၊ စုစုပေါင်း {grand:.2f}")
    print('       pandas: df.groupby(["product", "region"])["revenue"].sum()')


# ---------------------------------------------------------------------------
# EX_4 — agg ဖြင့် function အများအပြား (mean/sum/count/max)
# ---------------------------------------------------------------------------
def exercise_4() -> None:
    rows = load_sales()
    fill_mean(rows, "revenue")

    buckets: dict[str, list[float]] = defaultdict(list)
    for row in rows:
        buckets[row["region"]].append(row["revenue"])

    summary = {}
    for region, values in sorted(buckets.items()):
        summary[region] = {
            "count": len(values),
            "mean": statistics.mean(values),
            "sum": sum(values),
            "max": max(values),
        }

    assert summary["East"]["count"] == 5
    assert round(summary["East"]["sum"], 2) == 2072.00
    assert round(summary["North"]["mean"], 2) == 495.00
    assert round(summary["South"]["mean"], 2) == 283.71
    assert summary["North"]["max"] == 2000.00

    for region in sorted(summary):
        item = summary[region]
        print(f"       {region:<6} count={item['count']} sum={item['sum']:>9.2f} "
              f"mean={item['mean']:>8.2f} max={item['max']:>8.2f}")

    print("[PASS] EX_4 region 4 ခုအတွက် count/sum/mean/max ကို တွက်ပြီး")
    print('       pandas: df.groupby("region")["revenue"].agg(["count","sum","mean","max"])')


# ---------------------------------------------------------------------------
# EX_5 — DataFrame နှစ်ခု ပေါင်းခြင်း (merge how=inner/left/outer)
# ---------------------------------------------------------------------------
def exercise_5() -> None:
    rows = load_sales()
    fill_mean(rows, "revenue")
    supplier = dict(PRODUCT_MASTER)

    inner = [row for row in rows if row["product"] in supplier]
    left = list(rows)
    right_keys = {row["product"] for row in rows}
    outer_extra = [product for product, _ in PRODUCT_MASTER if product not in right_keys]

    assert len(inner) == 24
    assert len(left) == 24
    assert outer_extra == ["Kettle"], outer_extra
    assert len(inner) + len(outer_extra) == 25

    unmatched_left = [row for row in left if row["product"] not in supplier]
    assert unmatched_left == []
    assert supplier["Kettle"] == "HomeLine"
    assert round(sum(row["revenue"] for row in inner), 2) == 9124.36

    print(f"[PASS] EX_5 inner={len(inner)} left={len(left)} outer={len(inner) + len(outer_extra)} "
          f"၊ ပေါင်းမရသည့် {outer_extra[0]} ကို outer တွင်သာ ထည့်ပြီး")
    print('       pandas: pd.merge(df, master, on="product", how="inner" | "left" | "outer")')


# ---------------------------------------------------------------------------
# EX_6 — ဂရပ်အတွက် data ပြင်ဆင်ခြင်း (histogram နှင့် bar chart)
# ---------------------------------------------------------------------------
def exercise_6() -> None:
    rows = load_sales()
    fill_mean(rows, "revenue")

    units = [row["units"] for row in rows]
    low, high = min(units), max(units)
    bin_count = 5
    width = (high - low) / bin_count
    counts = [0] * bin_count
    for value in units:
        index = int((value - low) / width)
        if index >= bin_count:
            index = bin_count - 1
        counts[index] += 1

    assert low == 1 and high == 6
    assert counts == [9, 7, 3, 2, 3], counts
    assert sum(counts) == 24

    region_totals: dict[str, float] = defaultdict(float)
    for row in rows:
        region_totals[row["region"]] += row["revenue"]
    peak = max(region_totals.values())

    print("       units histogram (bins=5): " + " ".join(str(c) for c in counts))
    for region in sorted(region_totals):
        bar = "#" * round(region_totals[region] / peak * 30)
        print(f"       {region:<6} {region_totals[region]:>9.2f} {bar}")

    assert round(region_totals["North"], 2) == 2970.00
    assert round(region_totals["West"], 2) == 2096.36
    assert sum(counts) == len(rows)

    print("[PASS] EX_6 histogram 5 bin နှင့် region bar 4 ခုကို ပြင်ဆင်ပြီး")
    print("       matplotlib: plt.hist(units, bins=5); seaborn: sns.barplot(x=region, y=revenue)")


def main() -> None:
    print(f"[INFO] pandas {'ရှိသည်' if HAS_PANDAS else 'မရှိပါ'} — lab သည် stdlib ဖြင့် တွက်သည်")
    exercise_1()
    exercise_2()
    exercise_3()
    exercise_4()
    exercise_5()
    exercise_6()
    print(f"[PASS] All 6/6 exercises passed successfully.")


if __name__ == "__main__":
    main()
