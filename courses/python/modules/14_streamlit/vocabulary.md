# Module 14 — Vocabulary

ဤ module တွင် သုံးထားသည့် technical term များကို English အတိုင်းထားပြီး မြန်မာလို အတိုချုပ် ရှင်းပြထားသည်။

| Term | မြန်မာ ရှင်းလင်းချက် | တွေ့ရသည့်နေရာ |
|---|---|---|
| **Streamlit** | Python script တစ်ခုကို web application အဖြစ် အလိုအလျောက် ပြောင်းပေးသည့် framework ဖြစ်သည် | 1. ပြဿနာ |
| **rerun** | widget တစ်ခု ပြောင်းတိုင်း script တစ်ခုလုံး အပေါ်မှ အောက်သို့ အစမှ ပြန် run ခြင်း ဖြစ်သည် | 2. Beginner |
| **widget** | သုံးသူ ရွေးချယ်သည့် တန်ဖိုးကို ပြန်ပေးသည့် UI အစိတ်အပိုင်း ဖြစ်သည် | 3. Core |
| **`st.text_input`** | စာသား ရိုက်သည့် widget ဖြစ်သည်။ မရိုက်ရသေးလျှင် စာသားအလွတ် `""` ပြန်ပေးသည် | 3. Core |
| **`st.slider`** | အပိုင်းအခြားအတွင်း ကိန်း ရွေးသည့် widget ဖြစ်သည်။ `int` သို့မဟုတ် `float` ပြန်ပေးသည် | 3. Core |
| **`st.selectbox`** | စာရင်းမှ တစ်ခု ရွေးသည့် widget ဖြစ်သည်။ default သည် ပထမ option ဖြစ်သည် | 3. Core |
| **`st.file_uploader`** | ဖိုင် တင်သည့် widget ဖြစ်သည်။ ဖိုင် မတင်ရသေးလျှင် `None` ပြန်ပေးသည် | 3. Core |
| **`st.button`** | နှိပ်သည့် run တစ်ကြိမ်တွင်သာ `True` ဖြစ်ပြီး နောက် run တွင် `False` သို့ ပြန်ကျသည့် event widget ဖြစ်သည် | 3. Core |
| **`st.checkbox`** | ရွေးထားသည့် အခြေအနေကို ဆက်ထိန်းသည့် widget ဖြစ်သည်။ `bool` ပြန်ပေးသည် | 3. Core |
| **`st.write`** | တန်ဖိုး၏ အမျိုးအစားကို ကြည့်ပြီး စာသား၊ ဇယား၊ JSON နှင့် ပုံ စသည်ကို သင့်တင့်စွာ ပြသည့် function ဖြစ်သည် | 3. Core |
| **`st.line_chart`** | DataFrame ၏ column တစ်ခုစီကို line တစ်ကြောင်းအဖြစ် ဆွဲသည့် chart function ဖြစ်သည် | 3. Core |
| **`st.dataframe`** | ချဲ့နိုင်ပြီး စီနိုင်သည့် ဇယားအဖြစ် DataFrame ကို ပြသည့် function ဖြစ်သည် | 3. Core |
| **layout** | element များကို container အလိုက် ခွဲထားသည့် စီစဉ်မှု ဖြစ်သည် | 3. Core |
| **`st.sidebar`** | ဘေးဘက် အကန့်တွင် element များကို ရေးသည့် container ဖြစ်သည် | 3. Core |
| **`st.columns`** | စာမျက်နှာကို အလျား အပိုင်း ခွဲသည့် container ဖြစ်သည် | 3. Core |
| **session state** | `st.session_state` ဖြစ်သည်။ run တစ်ကြိမ်နှင့် တစ်ကြိမ် ကြားတွင် browser session တစ်ခုအတွက် တန်ဖိုး ထိန်းသည့် နေရာ ဖြစ်သည် | 4. Advanced |
| **`@st.cache_data`** | argument တူညီလျှင် function ကို မခေါ်ဘဲ သိမ်းထားသည့် ရလဒ်၏ မိတ္တူ အသစ်ကို ပြန်ပေးသည့် decorator ဖြစ်သည် | 4. Advanced |
| **`@st.cache_resource`** | model နှင့် connection ကဲ့သို့ ဖန်တီးရန် ကြာသည့် object တစ်ခုတည်းကို ပြန်ပေးသည့် decorator ဖြစ်သည် | 4. Advanced |
| **cache key** | function အမည်၊ code body ၏ hash နှင့် argument များမှ တည်ဆောက်သည့် ရှာဖွေရေး အမှတ်အသား ဖြစ်သည် | 4. Advanced |
| **ScriptRunner** | session တစ်ခုစီတွင် script ကို thread တစ်ခု၌ run ပြီး element စာရင်း ထုတ်သည့် runtime အစိတ်အပိုင်း ဖြစ်သည် | 5. Expert |
| **delta** | run အသစ်နှင့် အဟောင်း၏ element စာရင်းကို နှိုင်းယှဉ်ပြီး ပြောင်းလဲသည့် အပိုင်းကိုသာ browser သို့ ပို့သည့် ပုံစံ ဖြစ်သည် | 5. Expert |
| **`seek(0)`** | file object ၏ position ကို အစသို့ ပြန်ထားသည့် လုပ်ဆောင်ချက် ဖြစ်သည်။ uploader ဖိုင်ကို နှစ်ကြိမ် ဖတ်ရန် လိုသည် | 3. Core |
