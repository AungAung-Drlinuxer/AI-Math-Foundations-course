# Module 10 — Exercises

Lab ဖိုင် — `lab.py`။ Course root မှ `python3 modules/10_feature_engineering/lab.py` ဖြင့် run ရမည်။ Standard library သာ သုံးရမည်။ Randomness အားလုံးသည် `random.Random(42)` instance မှ လာရမည်။

## Exercise 1 — onehot_and_scaling

**ရည်ရွယ်ချက်** — One-hot encoding၊ min-max scaling၊ standardization ကို သုညမှ implement လုပ်ပြီး လက်တွက်တန်ဖိုးများနှင့် တိုက်စစ်ရန်။

**ပေးထားသည့် data** — Color list `["red", "blue", "green", "red", "blue"]` နှင့် numerical list `[10, 20, 30, 40, 50]`။

**implement လုပ်ရမည့်အရာ**
1. Category များကို sorted set ဖြင့် စုပြီး row တစ်ခုလျှင် binary vector တစ်ခု ထုတ်ခြင်း
2. Min-max scaling `(v − min)/(max − min)`
3. Standardization `(v − mean)/std` (population std — n ဖြင့် စား)

**အောင်မြင်မှုကို စစ်သည့် နည်းလမ်း** — Categories သည် `["blue", "green", "red"]` ဖြစ်ရမည်။ "red" သည် `[0, 0, 1]` ဖြစ်ရမည်။ Row တိုင်း၏ bit ပေါင်းလဒ် = 1။ Min-max ရလဒ်သည် `[0, 0.25, 0.5, 0.75, 1.0]` နှင့် 1e-12 အတွင်း တူရမည်။ Z-score ၏ mean = 0, variance = 1 ဖြစ်ပြီး ပထမတန်ဖိုးသည် `(10 − 30)/√200` နှင့် တူရမည်။

## Exercise 2 — target_encoding_leakage

**ရည်ရွယ်ချက်** — Naive target encoding ၏ leakage ကို leave-fold encoding နှင့် နှိုင်းယှဉ်၍ ကိန်းဂဏန်းဖြင့် သက်သေပြရန်။

**ပေးထားသည့် data** — Category list: "common" ၈ ခု + "rare" ၁ ခု။ Target list: 0.0 ရှစ်ခု + 100.0 တစ်ခု။ Rare row သည် index 8 (fold 2) တွင် ရှိသည်။

**implement လုပ်ရမည့်အရာ**
1. Naive encoding — category mean ကို row အားလုံး (own target အပါအဝင်) မှ တွက်ခြင်း
2. Leave-fold encoding — fold 3 ခု ခွဲပြီး row ၏ fold အပြင်ဘက်ရှိ row များမှသာ category statistics တွက်ခြင်း
3. Out-of-fold data မရှိလျှင် global mean fallback သုံးခြင်း

**အောင်မြင်မှုကို စစ်သည့် နည်းလမ်း** — Naive encoding တွင် rare row သည် 100.0 (own target အတိအကျ) ရရမည် — leakage သက်သေ။ Leave-fold တွင် rare row သည် global mean 11.1111 ရရမည်။ နှစ်ခု၏ ကွာခြားချက် > 50 ဖြစ်ရမည်။ Common row များ၏ leave-fold တန်ဖိုးသည် 30 အောက်တွင်သာ ရှိရမည်။

## Exercise 3 — binning_and_interactions

**ရည်ရွယ်ချက်** — Quantile binning နှင့် feature cross (interaction) ကို implement လုပ်ပြီး bucket balance နှင့် dimension မှန်ကန်မှု စစ်ရန်။

**ပေးထားသည့် data** — `random.Random(42)` ဖြင့် uniform(18, 80) မှ age 40 ခု၊ city list `["yangon", "mandalay"]` ၂၀ ကြိမ် ထပ်ထားသော 40 ခု။

**implement လုပ်ရမည့်အရာ**
1. Quantile bin — value အလိုက် sort ပြီး rank ကို bin 4 ခုသို့ ညီမျှ ခွဲခြင်း
2. Feature cross — `agebin{b}_{city}` key ဖန်တီးခြင်း
3. Crossed category ကို one-hot encode လုပ်ခြင်း

**အောင်မြင်မှုကို စစ်သည့် နည်းလမ်း** — Bin 4 ခု၏ count သည် `[10, 10, 10, 10]` ဖြစ်ရမည်။ Bin အစဉ်သည် value အစဉ်ကို လေးစားရမည် (အထက် bin ၏ အနည်းဆုံးတန်ဖိုး ≥ အောက် bin ၏ အများဆုံးတန်ဖိုး)။ Crossed category 8 ခု (4 bin × 2 city) ရှိရမည်၊ one-hot row တိုင်း၏ bit ပေါင်းလဒ် = 1။

## Exercise 4 — missing_value_strategies

**ရည်ရွယ်ချက်** — Mean/median/constant imputation ၏ downstream mean အပေါ် သက်ရောက်မှုကို တွက်ပြရန်။

**ပေးထားသည့် data** — Observed `[10, 12, 14, 16, 100]` (mean 30.4, median 14) နှင့် `None` ၃ ခု — စုစုပေါင်း 8 တန်ဖိုး။

**implement လုပ်ရမည့်အရာ**
1. Mean imputation — present တန်ဖိုးများ၏ mean ဖြင့် ဖြည့်ခြင်း
2. Median imputation — sorted present ၏ median ဖြင့် ဖြည့်ခြင်း
3. Constant imputation — 0.0 ဖြင့် ဖြည့်ခြင်း
4. Missing indicator column ထုတ်ခြင်း

**အောင်မြင်မှုကို စစ်သည့် နည်းလမ်း** — Mean fill ပြီးနောက် downstream mean သည် 30.4 အတိုင်း ကျန်ရမည်။ Median fill (14.0) ပြီးနောက် mean သည် 24.25 သို့ ကျဆင်းရမည် (30.4 ထက် ငယ်ရမည်)။ Constant 0 fill ပြီးနောက် mean သည် 152/8 = 19.0 ဖြစ်ရမည်။ Indicator သည် `[0,0,0,0,0,1,1,1]` ဖြစ်ရမည်။
