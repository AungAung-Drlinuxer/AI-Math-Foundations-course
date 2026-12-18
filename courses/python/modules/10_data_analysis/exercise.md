# Module 10 — လေ့ကျင့်ခန်း

ဤ လေ့ကျင့်ခန်းများသည် pandas ၏ လုပ်ဆောင်ချက်များကို stdlib ဖြင့် ပြန်လည်
တွက်ချက်စေသည်။ library မလိုအပ်ပါ။ အောက်ပါ CSV ကို `sales.csv` အမည်ဖြင့်
သိမ်းပြီး လေ့ကျင့်ခန်း တစ်ခုစီတွင် အသုံးပြုပါ။

```csv
date,category,product,units,unit_price,region,revenue
2024-02-01,Books,Novel,2,15,North,30
2024-02-02,Books,Cookbook,1,22,South,22
2024-02-03,Books,Novel,3,15,East,45
2024-02-04,Clothing,Jeans,2,70,North,140
2024-02-05,Clothing,Tshirt,4,25,South,100
2024-02-06,Clothing,Jeans,1,70,East,70
2024-02-07,Electronics,Phone,1,1000,North,1000
2024-02-08,Electronics,Tablet,2,450,South,900
2024-02-09,Electronics,Phone,1,1000,East,
2024-02-10,Home,Lamp,3,36,North,108
2024-02-11,Home,Blender,1,90,South,90
2024-02-12,Home,Lamp,2,36,East,72
```

## Exercise 1 — CSV ဖတ်ခြင်းနှင့် missing value

`csv.DictReader` ဖြင့် ဖိုင်ကို ဖတ်ပါ။

- အတန်း အရေအတွက်ကို print လုပ်ပါ။
- `revenue` ကွက်လပ်သည့် အတန်း အရေအတွက်ကို print လုပ်ပါ။
- ကွက်လပ် မပါသည့် `revenue` တန်ဖိုးများ၏ ပျမ်းမျှ၊ ပေါင်းလဒ်၊
  ပျမ်းမျှအလယ်ကို print လုပ်ပါ။

မျှော်လင့်ရလဒ် — အတန်း `12`၊ ကွက်လပ် `1`၊ ပျမ်းမျှ `234.27`၊ ပေါင်းလဒ် `2577.0`၊
ပျမ်းမျှအလယ် `90.0`။

## Exercise 2 — Series နှင့် DataFrame တည်ဆောက်ခြင်း

dict of list တစ်ခုမှ DataFrame နှင့် ညီသည့် တည်ဆောက်ပုံကို ရေးပါ။

- `{"Name": [...], "Age": [...], "City": [...]}` ကို သတ်မှတ်ပါ။
- ကော်လံ တစ်ခုကို ဆွဲထုတ်သည့် `column(table, name)` function ရေးပါ။
  ၎င်းသည် Series နှင့် ညီသည့် list ကို ပြန်ရမည်။
- ကော်လံအမည် အားလုံးနှင့် အတန်း အရေအတွက်ကို print လုပ်ပါ။
- `Age` ကော်လံ၏ count, mean, min, max ကို print လုပ်ပါ။

မျှော်လင့်ရလဒ် — ကော်လံ `["Name", "Age", "City"]`၊ အတန်း `3`၊ `Age` အတွက်
count `3`, mean `33.33`, min `25`, max `45`။

## Exercise 3 — groupby ဖြင့် အုပ်စုလိုက် ပျမ်းမျှ

`revenue` ကွက်လပ်ကို ကော်လံ ပျမ်းမျှဖြင့် အရင် ဖြည့်ပါ။ ထို့နောက်
`category` အလိုက် ပျမ်းမျှ `revenue` ကို တွက်ပါ။

- ရလဒ်ကို category အမည်အလိုက် စီပြီး တစ်လိုင်းစီ print လုပ်ပါ။
- ဖြည့်ပြီးနောက် `revenue` စုစုပေါင်းကိုလည်း print လုပ်ပါ။

မျှော်လင့်ရလဒ် — Books `32.33`၊ Clothing `103.33`၊ Electronics `711.42`၊
Home `90.00`၊ ဖြည့်ပြီး စုစုပေါင်း `2811.27`။
pandas တွင် ဤအလုပ်သည် `df.groupby("category")["revenue"].mean()` ဖြစ်သည်။

## Exercise 4 — အုပ်စုနှစ်ခုဖြင့် ပေါင်းလဒ်နှင့် agg

- `(product, region)` အုပ်စုတစ်ခုစီ၏ `revenue` ပေါင်းလဒ်ကို တွက်ပါ။
  အုပ်စု အရေအတွက်နှင့် `Phone`/`North` ၏ ပေါင်းလဒ်ကို print လုပ်ပါ။
- ထို့နောက် `region` အလိုက် count, sum, mean, max ကို တွက်ပြီး ဒေသတစ်ခုစီအတွက်
  တစ်လိုင်းစီ print လုပ်ပါ။

မျှော်လင့်ရလဒ် — အုပ်စု `12` ခု၊ `("Phone", "North")` သည် `1000.00`။
ဒေသ — East count `4`, sum `421.27`, mean `105.32`; North count `4`, sum `1278.00`,
mean `319.50`; South count `4`, sum `1112.00`, mean `278.00`။

## Exercise 5 — merge ဖြင့် ဇယားနှစ်ခု ပေါင်းခြင်း

အောက်ပါ ကုမ္ပဏီ စာရင်းကို သတ်မှတ်ပါ။

```text
Phone Acme, Tablet Acme, Jeans Denim Co, Tshirt Denim Co,
Novel Paper Press, Cookbook Paper Press, Lamp HomeLine,
Blender HomeLine, Kettle HomeLine
```

- `inner` ပေါင်းလျှင် အတန်း မည်မျှ ရမည်ကို print လုပ်ပါ။
- `left` ပေါင်းလျှင် အတန်း မည်မျှ ရမည်ကို print လုပ်ပါ။
- `outer` ပေါင်းလျှင် အတန်း မည်မျှ ရမည်ကို print လုပ်ပါ။
- `outer` တွင်သာ ပါပြီး sales တွင် မပါသည့် ထုတ်ကုန်ကို print လုပ်ပါ။

မျှော်လင့်ရလဒ် — inner `12`၊ left `12`၊ outer `13`၊ ပိုလျှံသည့် ထုတ်ကုန် `Kettle`။

## Exercise 6 — histogram နှင့် ဘား chart အတွက် data ပြင်

- `units` ကော်လံကို `bins=4` ဖြင့် histogram တွက်ပါ (အနိမ့်ဆုံးမှ အမြင့်ဆုံးအထိ
  တူညီသည့် အကွာအဝေး လေးခု)။ bin တစ်ခုစီ၏ အရေအတွက်ကို print လုပ်ပါ။
- `region` အလိုက် `revenue` ပေါင်းလဒ်ကို တွက်ပြီး အမြင့်ဆုံး ဒေသ၏ တန်ဖိုးကို
  အခြေခံ၍ `#` ဖြင့် ဘား (အကျယ် ၂၀) ဆွဲပါ။

မျှော်လင့်ရလဒ် — histogram `[5, 4, 2, 1]`၊ ဘား အရှည် East `7`, North `20`,
South `17`။
pandas/matplotlib တွင် ဤအလုပ်သည် `plt.hist(units, bins=4)` နှင့်
`sns.barplot(x="region", y="revenue", data=df, estimator=sum)` ဖြစ်သည်။
