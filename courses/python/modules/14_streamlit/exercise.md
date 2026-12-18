# Module 14 — လေ့ကျင့်ခန်း

ဤလေ့ကျင့်ခန်းများသည် Streamlit widget ၏ logic ကို standard library ဖြင့်
ပြန်လည် တည်ဆောက်ပြီး စမ်းသပ်သည်။ Streamlit install မလုပ်ထားလည်း run နိုင်သည်။
`lab.py` ရှိ `exercise_1` … `exercise_6` နှင့် တစ်ခုချင်း ကိုက်ညီသည်။

## Exercise 1 — Widget ၏ default တန်ဖိုးများ

widget တစ်ခုစီသည် သုံးသူ မရွေးရသေးလျှင် သတ်မှတ်ထားသည့် တန်ဖိုး ပြန်ရမည်။
`text_input(label, state, key)`၊ `clamp_slider(value, low, high, step)` နှင့်
`selectbox(label, options, state, key)` function သုံးခု ရေးပါ။
`state` သည် widget တန်ဖိုးများ သိမ်းထားသည့် dict ဖြစ်သည်။

စစ်ဆေးရန် —

- `state` မပါလျှင် `text_input` သည် `""` ပြန်ရမည်။
- `state` တွင် တန်ဖိုး ရှိလျှင် ထို တန်ဖိုး ပြန်ရမည်။
- `clamp_slider(25, 0, 100)` သည် 25 ပြန်ရမည်။
- `selectbox` သည် တန်ဖိုးနှင့် မှန်ကန်မှု အမှတ်အသား နှစ်ခု ပြန်ရမည်။

## Exercise 2 — Slider ၏ အပိုင်းအခြားနှင့် step

`clamp_slider` ကို ပြီးစေပါ။ တန်ဖိုးသည် `low` နှင့် `high` အတွင်း ဖြစ်ရမည်။
ထို့အပြင် `step` ၏ ဆတိုးကိန်း ဖြစ်ရမည်။ `step` သည် သုည သို့မဟုတ် အနုတ်
ဖြစ်လျှင် `ValueError` ကို မြှင့်ရမည်။

စစ်ဆေးရန် —

- `clamp_slider(150, 0, 100, 5)` သည် 100 ဖြစ်ရမည်။
- `clamp_slider(-10, 0, 100, 5)` သည် 0 ဖြစ်ရမည်။
- `clamp_slider(23, 0, 100, 5)` သည် 25 ဖြစ်ရမည်။
- `clamp_slider(22, 0, 100, 5)` သည် 20 ဖြစ်ရမည်။
- `clamp_slider(1.5, 0.0, 10.0, 0.5)` သည် 1.5 ဖြစ်ရမည်။
- `step=0` ဖြစ်လျှင် `ValueError` ဖြစ်ရမည်။

## Exercise 3 — Selectbox ၏ ရွေးချယ်မှု စစ်ဆေးခြင်း

`selectbox` သည် option စာရင်းထဲမှ တန်ဖိုးကိုသာ လက်ခံရမည်။ စာရင်း ပြင်ပ
တန်ဖိုး ရောက်လာလျှင် ပထမ option သို့ ပြန်ချပြီး မှန်ကန်မှုကို `False` ဟု
ပြန်ရမည်။ option စာရင်း အလွတ် ဖြစ်လျှင် `ValueError` မြှင့်ရမည်။

စစ်ဆေးရန် —

- `"Rust"` သည် စာရင်းထဲ မပါလျှင် `"Python"` နှင့် `False` ပြန်ရမည်။
- `state` အလွတ် ဖြစ်လျှင်လည်း `"Python"` နှင့် `False` ဖြစ်ရမည်။
- `"C++"` သည် စာရင်းထဲ ပါလျှင် `"C++"` နှင့် `True` ဖြစ်ရမည်။
- option စာရင်း အလွတ် ဖြစ်လျှင် `ValueError` ဖြစ်ရမည်။

## Exercise 4 — Script ပြန်လည် run ခြင်းနှင့် state

`Script` class တစ်ခု ရေးပါ။ `run(changes=None)` ကို ခေါ်တိုင်း script သည်
အပေါ်မှ အောက်သို့ တစ်ကြိမ် run သည်ဟု မှတ်ပြီး `runs` ကို ၁ တိုးရမည်။
`changes` ထဲမှ widget တန်ဖိုးများကို `state` တွင် သိမ်းရမည်။ သိမ်းထားသည့်
တန်ဖိုးသည် နောက် run တွင်လည်း ကျန်ရမည်။

script ၏ body သည် အောက်ပါ စာသားများကို အစီအစဉ်လိုက် ထုတ်ရမည် —

1. `Your age is <slider တန်ဖိုး>.` (default 25၊ အပိုင်းအခြား 0–100)
2. `You selected <selectbox တန်ဖိုး>.` (default Python)
3. `Hello, <name>` — အမည် ရိုက်ထားမှသာ ထုတ်ရမည်။

စစ်ဆေးရန် —

- ပထမ run တွင် output နှစ်ကြောင်း ရပြီး `runs` သည် 1 ဖြစ်ရမည်။
- `{"age": 120}` ပို့လျှင် slider က 100 သို့ ဖိရမည်။
- တတိယ run တွင် `{"name": "Aung"}` ပို့လျှင် အမည် စာသား တိုးလာရမည်။
- ယခင် run ၏ `language` တန်ဖိုး ကျန်ရမည်။

## Exercise 5 — Cache ဖြင့် ထပ်တူ တွက်ချက်မှု ရှောင်ခြင်း

`CachedLoader` class တစ်ခု ရေးပါ။ `load(rows)` ကို ခေါ်တိုင်း cache တွင်
ရလဒ် ရှိလျှင် ထို ရလဒ်ကိုသာ ပြန်ပေးပြီး function ကို ထပ်မခေါ်ရ။
မရှိလျှင် တွက်ချက်ပြီး သိမ်းရမည်။ ခေါ်သည့် အကြိမ်အရေအတွက်ကို `calls`
တွင် မှတ်ရမည်။

စစ်ဆေးရန် —

- တူညီသည့် input ကို နှစ်ကြိမ် ခေါ်လျှင် `calls` သည် 1 ဖြစ်ရမည်။
- ရလဒ် object သည် တူညီရမည် (မိတ္တူ အသစ် မဟုတ်)။
- `Age` column ၏ ပျမ်းမျှသည် 31.75 ဖြစ်ရမည်။
- မတူသည့် input ဖြစ်လျှင် `calls` သည် 2 ဖြစ်ရမည်။

## Exercise 6 — File uploader မှ CSV နှင့် chart series

`load_rows(text)` function ကို `csv` module ဖြင့် ရေးပါ။ `exercise.md` တွင်
ပေးထားသည့် CSV စာသားသည် header တွင် index column အလွတ် တစ်ခု ပါသည်။
row တစ်ခုစီကို dict အဖြစ် ပြန်ရမည်။

စစ်ဆေးရန် —

- row အရေအတွက်သည် ၄ ခု ဖြစ်ရမည်။
- ပထမ row ၏ `Name` သည် `John` ဖြစ်ရမည်။
- `Age` series သည် `[28, 24, 35, 40]` ဖြစ်ရမည်။
- အများဆုံးသည် 40၊ အနည်းဆုံးသည် 24 ဖြစ်ရမည်။
- `City` တစ်ခုစီသည် တစ်ကြိမ်သာ ပါသဖြင့် မတူသည့် city ၄ ခု ရှိရမည်။
- စာသား အလွတ် ဖြစ်လျှင် row စာရင်း အလွတ် ပြန်ရမည်။

CSV စာသား —

```text
,Name,Age,City
0,John,28,New York
1,Jane,24,Los Angeles
2,Jake,35,Chicago
3,Jill,40,Houston
```

## Run လုပ်ခြင်း

```text
python3 modules/14_streamlit/lab.py
# → [PASS] All 6/6 exercises passed successfully.
```

output သည် run တစ်ကြိမ်နှင့် တစ်ကြိမ် တူညီရမည်။ မတူလျှင် dictionary
အစီအစဉ် သို့မဟုတ် အချိန် ပါဝင်နေသည်ဟု သံသယ ရှိရမည်။
