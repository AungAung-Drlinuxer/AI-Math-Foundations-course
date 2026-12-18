# Module 14 — Streamlit ဖြင့် Data Application ဖန်တီးခြင်း

## ဤ module က ဘာကို ဖုံးလွှမ်းသည်

Script တစ်ခုတည်းကို web application အဖြစ် ပြောင်းပေးသည့် Streamlit ၏
ပုံစံကို ဖော်ပြသည်။ အဓိက အချက်မှာ script သည် အပေါ်မှ အောက်သို့ တစ်ကြိမ်ချင်း
run ပြီး widget တစ်ခု ပြောင်းတိုင်း အစမှ ပြန် run ခြင်း ဖြစ်သည်။ ထို ပုံစံ၏
အကျိုးဆက်များ — state ထိန်းသိမ်းခြင်း၊ cache ဖြင့် ထပ်တူ တွက်ချက်မှု ရှောင်ခြင်း —
ကို လက်တွေ့ code ဖြင့် ရှင်းပြသည်။

## လုပ်နိုင်လာမည့် အရာများ

- `streamlit run` ဖြင့် script တစ်ခုကို web app အဖြစ် run နိုင်မည်။
- `st.text_input`၊ `st.slider`၊ `st.selectbox`၊ `st.file_uploader` တို့၏
  ပြန်ပေးသည့် တန်ဖိုးကို နားလည်ပြီး အသုံးပြုနိုင်မည်။
- `st.sidebar` နှင့် `st.columns` ဖြင့် layout ခွဲနိုင်မည်။
- `st.write` နှင့် `st.line_chart` ဖြင့် DataFrame နှင့် ဂရပ် ပြနိုင်မည်။
- `@st.cache_data` ဖြင့် ကြီးမားသည့် တွက်ချက်မှုကို တစ်ကြိမ်သာ လုပ်နိုင်မည်။
- Widget logic ကို pure function အဖြစ် ခွဲထုတ်ပြီး framework မပါဘဲ
  စမ်းသပ်နိုင်မည်။

## သင်ခန်းစာ စာရင်း

1. ပြဿနာ — notebook code ကို အခြားသူ သုံးနိုင်စေရန်။
2. Script သည် အပေါ်မှ အောက်သို့ တစ်ကြိမ်ချင်း run ခြင်း။
3. ပထမ app — `st.title`၊ `st.write`၊ DataFrame နှင့် line chart။
4. Widget များ — `text_input`၊ `slider`၊ `selectbox`၊ `file_uploader`။
5. Layout — `st.sidebar` နှင့် `st.columns`။
6. Model နှင့် cache — `@st.cache_data`၊ `predict`၊ `target_names`။
7. အမှားများ — ပြန် run သံသရာ၊ global state၊ run တိုင်း ဖိုင် ရေးခြင်း။

## ဖိုင်တစ်ခုစီ၏ အခန်းကဏ္ဍ

| ဖိုင် | အခန်းကဏ္ဍ |
|---|---|
| `README.md` | module ၏ ရည်မှန်းချက်၊ သင်ခန်းစာ စာရင်း၊ run နည်း |
| `explanation.md` | Streamlit ၏ run ပုံစံ၊ မူရင်း app သုံးခုကို လိုင်းအလိုက် ရှင်းပြချက်၊ ပုံ ၆ ခု |
| `exercise.md` | လေ့ကျင့်ခန်း ၆ ခု၏ လိုအပ်ချက် |
| `solution.md` | လေ့ကျင့်ခန်း ၆ ခု၏ code၊ ရှင်းလင်းချက်၊ မျှော်လင့်ရလဒ် |
| `lab.py` | stdlib သာ ဖြင့် widget logic ကို စမ်းသပ်သည့် အလိုအလျောက် စစ်ဆေးမှု |

## Run လုပ်ခြင်း

```text
python3 modules/14_streamlit/lab.py
# → [PASS] All 6/6 exercises passed successfully.
```

`lab.py` သည် Streamlit ကို မခေါ်ပါ။ ထို့ကြောင့် `pip install streamlit`
မလုပ်ထားလည်း run နိုင်သည်။ explanation.md ထဲရှိ app code များကို run ရန်မူ
`pip install streamlit pandas numpy` လိုအပ်ပြီး `streamlit run app.py` ဖြင့်
စတင်ရသည်။ `classification.py` အတွက် `scikit-learn` လည်း လိုအပ်သည်။

## လိုအပ်သည့် ဗားရှင်း

Python 3.10 အထက်။ `lab.py` တွင် package အပို မလိုအပ်ပါ။
