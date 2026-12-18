# Module 10 — Data Analysis (NumPy, pandas, matplotlib, seaborn)

ဤ module သည် `10-Data Analysis With Python` notebook ခြောက်ခုကို အခြေခံပြီး
data analysis ၏ အခြေခံ သံသရာဖြစ်သည့် "ဖတ် → သန့်ရှင်း → အုပ်စုဖွဲ့ → ဂရပ်"
ကို သင်ပေးသည်။ pandas မရှိသည့် စက်တွင်လည်း run နိုင်ရန် lab ကို stdlib
ဖြင့်သာ ရေးထားပြီး pandas ၏ ညီမျှသည့် ခေါ်ဆိုမှုကို ဘေးတွင် ဖော်ပြထားသည်။

## ဖုံးလွှမ်းသည့် အကြောင်းအရာ

- NumPy ndarray ၏ `shape`, `ndim`, `size`, `dtype` နှင့် vectorized operation။
- broadcasting စည်းမျဉ်း၊ universal function နှင့် Boolean indexing။
- pandas Series (1-D) နှင့် DataFrame (2-D) ၏ ဖွဲ့စည်းပုံ၊ `loc`/`iloc`။
- `read_csv`/`read_json`/`read_excel`/`read_html` ဖြင့် data ဖတ်ခြင်း။
- missing value ကိုင်တွယ်ခြင်း၊ `groupby`/`agg`၊ `merge` ၏ `how` လေးမျိုး။
- matplotlib (line, bar, hist, scatter, pie) နှင့် seaborn (box, violin, heatmap)။

## သင်ခန်းစာ စာရင်း

| အမှတ် | ခေါင်းစဉ် | အဓိက အချက် |
|---|---|---|
| 10.1 | NumPy | ndarray, vectorized, broadcasting, Boolean indexing |
| 10.2 | pandas | Series/DataFrame, `read_csv`, `head`, `describe` |
| 10.3 | Data manipulation | missing value, `apply`, `groupby`, `agg`, `merge` |
| 10.4 | Reading data | CSV, JSON, Excel, HTML, pickle |
| 10.5 | matplotlib | line, bar, hist, scatter, pie, subplot |
| 10.6 | seaborn | barplot, boxplot, violinplot, histplot, heatmap |

## ဖိုင်တစ်ခုစီ၏ အခန်းကဏ္ဍ

- `README.md` — module ၏ မိတ်ဆက်၊ သင်ခန်းစာ စာရင်း၊ run command။
- `explanation.md` — အယူအဆ အပြည့်အစုံ၊ mermaid ပုံ ၂ ခု၊ pandas/stdlib
  ညီမျှချက် ဇယား၊ အမှားများနှင့် self-check။
- `exercise.md` — ကိုယ်တိုင် ရေးရမည့် လေ့ကျင့်ခန်း ၆ ခု။
- `solution.md` — လေ့ကျင့်ခန်း ၆ ခု၏ အဖြေ၊ ရှင်းလင်းချက်နှင့် မျှော်လင့်ရလဒ်။
- `lab.py` — data ကို CSV စာသားအဖြစ် ထည့်ထားပြီး `csv`, `statistics`,
  `collections` ဖြင့်သာ တွက်သည့် အလိုအလျောက် စစ်ဆေးမှု ၆ ခု။

## Run command

```bash
python3 modules/10_data_analysis/lab.py
```

library အပို မလိုအပ်ပါ။ စစ်ဆေးမှု အားလုံး အောင်လျှင် နောက်ဆုံးလိုင်းတွင်
`[PASS] All 6/6 exercises passed successfully.` ကို ပြပြီး exit code 0 ဖြင့်
ပြီးဆုံးသည်။ ရလဒ်သည် run တစ်ကြိမ်နှင့် တစ်ကြိမ် ထပ်တူ ဖြစ်သည်။
