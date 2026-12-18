# Module 14 — Streamlit ဖြင့် Data Application ဖန်တီးခြင်း

## 0. ဤ module ကို မည်သို့ ဖတ်ရမည်

ဤ module သည် Python script တစ်ခုကို web application အဖြစ် ပြောင်းလဲပေးသည့်
Streamlit ၏ ပုံစံကို အဆင့် လေးဆင့်ဖြင့် ရှင်းလင်းသည်။ အဆင့်တစ်ခုစီသည်
မေးခွန်း တစ်ခုစီကို ဖြေသည် — Beginner သည် "script တစ်ခုကို run လျှင် ဘာဖြစ်သနည်း"၊
Core သည် "widget နှင့် layout ကို ဘယ်လို ရေးသနည်း"၊ Advanced သည် "run တစ်ကြိမ်နှင့်
တစ်ကြိမ် ကြားတွင် ဘာကျန်သနည်း၊ ဘာပျက်သနည်း"၊ Expert သည် "runtime က
အမှန်တကယ် ဘာလုပ်သနည်း၊ မည်သည့်အခါ Streamlit သည် မှားသည့် ရွေးချယ်မှု ဖြစ်သနည်း"
ဟူသော မေးခွန်းများ ဖြစ်သည်။ အဆင့်တစ်ခုကို ကျော်လျှင် နောက်အဆင့်၏
ရှင်းလင်းချက်သည် အကြောင်းအရာ မပြည့်စုံသဖြင့် အစဉ်လိုက် ဖတ်ရန် အကြံပြုသည်။

| အဆင့် | ဖြေသည့် မေးခွန်း | အခန်း | ဖတ်ပြီးလျှင် လုပ်နိုင်မည့် အရာ |
|---|---|---|---|
| Beginner | script တစ်ခုကို run လျှင် ဘာဖြစ်သနည်း | 2 | run သံသရာကို လက်ဖြင့် ခြေရာခံနိုင်မည် |
| Core | widget နှင့် layout ကို ဘယ်လို ရေးသနည်း | 3 | widget ငါးမျိုးနှင့် layout နှစ်မျိုးကို အသုံးပြုနိုင်မည် |
| Advanced | run များအကြား ဘာကျန်သနည်း | 4 | state ထိန်းခြင်း၊ cache ခွဲခြားခြင်း |
| Expert | runtime က ဘာလုပ်သနည်း | 5 | ကုန်ကျမှုကို တွက်ချက်ခြင်း၊ မှားသည့် ကိရိယာ ရွေးချယ်မှုကို ရှောင်ခြင်း |

Code block များနှင့် ပတ်သက်၍ စည်းမျဉ်း နှစ်ခု ရှိသည်။ ပထမ — block တိုင်းသည်
Python 3.12 တွင် run နိုင်ရမည်၊ output ကို `# →` comment အဖြစ် တိုက်ရိုက်
ထည့်ထားသည်။ ဒုတိယ — `streamlit` package လိုအပ်သည့် block များတွင်
`try: import streamlit` / `except ImportError:` guard ပါသည်။ ထို block များကို
Streamlit မတင်ထားသည့် စက်တွင် run လျှင် `[skip] ...` ဟူသည့် စာသားသာ
ထွက်လာမည် ဖြစ်ပြီး၊ app ၏ အလုပ်လုပ်ပုံကို ရှင်းလင်းသည့် တွက်ချက်မှု အပိုင်းများကို
standard library ဖြင့် သီးခြား run ပြထားသည်။ ဤနည်းဖြင့် package မရှိသည့်
စက်တွင်လည်း module ၏ အဓိက အချက်များကို လက်တွေ့ စမ်းသပ်နိုင်သည်။

## 1. ပြဿနာ — ခွဲခြမ်းစိတ်ဖြာမှု code ကို အခြားသူ သုံးနိုင်စေရန်

Jupyter notebook တွင် ရေးထားသည့် ခွဲခြမ်းစိတ်ဖြာမှု code ကို အခြားသူတစ်ဦး
သုံးလိုလျှင် ၎င်းသည် Python ကို run တတ်ရသည်၊ cell အစီအစဉ်ကို နားလည်ရသည်၊
ဖိုင် လမ်းကြောင်းကို ပြင်ရသည်။ parameter တစ်ခု ပြောင်းလိုတိုင်း cell ကို ပြင်ရသည်။
ရလဒ်ကို ပြန်ရရန် cell များကို အစဉ်လိုက် ပြန် run ရသည်။ ထို အခက်အခဲကို
ဖြေရှင်းရန် နည်းလမ်း သုံးခု ရှိသည်။

1. **HTML/CSS/JavaScript ဖြင့် front-end ရေးပြီး HTTP API ဖြင့် ချိတ်ခြင်း** —
   အပြည့်အစုံ ထိန်းချုပ်နိုင်သော်လည်း ဘာသာစကား နှစ်ခု၊ framework နှစ်ခုကို
   တစ်ပြိုင်နက် ရေးရသည်။ ဒေတာ သိပ္ပံပညာရှင်တစ်ဦးအတွက် အလုပ်များသည်။
2. **Flask ကဲ့သို့ server framework ဖြင့် route နှင့် template ရေးခြင်း** —
   module 13 တွင် လေ့လာခဲ့သည့် နည်းလမ်း ဖြစ်သည်။ route တစ်ခုစီအတွက် function
   တစ်ခု၊ HTML template တစ်ခု ရေးရသည်။ ထိန်းချုပ်မှု ကောင်းသော်လည်း ရိုးရိုး
   dashboard တစ်ခုအတွက် ပိုလျှံသည့် အလုပ်များ ပါဝင်သည်။
3. **Script တစ်ခုတည်းကို web app အဖြစ် အလိုအလျောက် ပြောင်းပေးသည့် framework
   သုံးခြင်း** — Streamlit သည် ဤနည်းလမ်း ဖြစ်သည်။ route မရေးရ၊ callback မရေးရ၊
   HTML မရေးရ။ ရိုးရိုး Python လိုင်းများကို အစဉ်လိုက် ရေးလိုက်ရုံဖြင့်
   စာမျက်နှာတွင် ခေါင်းစဉ်၊ ဇယား၊ ဂရပ်၊ widget များ ပေါ်လာသည်။

Streamlit ၏ အကျိုးကျေးဇူးကို နားလည်ရန် "app" တစ်ခုတွင် မဖြစ်မနေ ပါဝင်သည့်
အပိုင်း လေးခုကို ရှေးဦး ခွဲထုတ်ရသည်။

- **input** — သုံးသူ ရွေးချယ်သည့် တန်ဖိုး (ကိန်း၊ စာသား၊ ဖိုင်)။
- **compute** — ထို တန်ဖိုးဖြင့် တွက်ချက်သည့် logic။
- **display** — ရလဒ်ကို စာမျက်နှာတွင် ပြခြင်း။
- **state** — အခြေအနေတစ်ရပ် (ရွေးချယ်ထားသည့် filter၊ ဖွင့်ထားသည့် ဖိုင်)
  ကို သတိရထားခြင်း။

Flask တွင် ဤ လေးခုကို ကိုယ်တိုင် ချိတ်ရသည် — form မှ တန်ဖိုး ဖတ်ရန်
`request.args`၊ ပြရန် template၊ state ထိန်းရန် session cookie သို့မဟုတ်
database။ Streamlit တွင် widget တစ်ခုသည် input နှင့် state ကို
ကိုင်တွယ်ပေးသဖြင့် compute နှင့် display ကိုသာ ရေးရသည်။

`st.title(...)` ဟု ရေးလိုက်လျှင် စာမျက်နှာတွင် ခေါင်းစဉ် ပေါ်လာသည်။
`st.slider(...)` ဟု ရေးလိုက်လျှင် slider တစ်ခု ပေါ်လာပြီး ၎င်း၏ တန်ဖိုးကို
function ၏ ပြန်ပေးသည့် တန်ဖိုးအဖြစ် ရရှိသည်။ ဤ အလုပ်လုပ်ပုံသည် ရိုးရှင်းသော်လည်း
အလွန်ကွဲပြားသည့် အကျိုးဆက် တစ်ခုကို ဖြစ်ပေါ်စေသည် — **script တစ်ခုလုံးသည်
widget တန်ဖိုး ပြောင်းတိုင်း အစမှ ပြန် run သည်**။ ထို အကျိုးဆက်ကို နားမလည်ဘဲ
ရေးထားသည့် app သည် မြင်သာသည့် အမှားများ (ဖိုင် run တိုင်း ရေးခြင်း၊ ကိန်း
တစ်ခု ပြန်စခြင်း) နှင့် မမြင်သာသည့် ကုန်ကျမှုများ (model ကို run တိုင်း
ပြန် train ခြင်း) ကို ဖြစ်စေသည်။ ထို့ကြောင့် ဤ module သည် run သံသရာကို
အခြေခံအကျဆုံး အဆင့်မှ စတင်၍ တည်ဆောက်ထားသည်။

ဤ module သည် မေးခွန်း နှစ်ခုကို အစဉ်လိုက် ဖြေသည် —
widget တန်ဖိုးသည် run တစ်ကြိမ်နှင့် တစ်ကြိမ် ဘယ်လို ကျန်နေသနည်း (အခန်း 4)၊
ကြီးမားသည့် တွက်ချက်မှုကို အကြိမ်တိုင်း ပြန်မလုပ်ရန် ဘယ်လို ကာကွယ်မည်နည်း
(အခန်း 4)။

## 2. အဆင့် ၁ — Beginner: script တစ်ခုတည်း၊ အပေါ်မှ အောက်သို့

### 2.1 စိတ်ကူး တစ်ခုတည်း — စာမျက်နှာသည် function တစ်ခု၏ ရလဒ် ဖြစ်သည်

Beginner အဆင့်တွင် မှတ်ထားရန် စိတ်ကူး တစ်ခုသာ ရှိသည်။

> **Streamlit app တစ်ခုသည် `page = f(widget state)` ဟူသည့် function တစ်ခုနှင့်
> တူသည်။ widget တစ်ခု ပြောင်းတိုင်း Streamlit သည် function ကို အစမှ ခေါ်သည်။**

function တစ်ခုကို နှစ်ကြိမ် ခေါ်လျှင် အတွင်းရှိ လိုင်းတိုင်း နှစ်ကြိမ် run သည်။
Streamlit တွင် script သည် ထို function ၏ body နှင့် တူသည်။ ထို့ကြောင့် —

- `print("hello")` ကို script အပေါ်တွင် ရေးထားလျှင် widget ရွှေ့တိုင်း terminal
  တွင် "hello" ထပ်ပေါ်သည်။
- `df = pd.read_csv("big.csv")` ကို ထိပ်တွင် ရေးထားလျှင် widget ရွှေ့တိုင်း
  ဖိုင်ကို ပြန်ဖတ်သည်။
- `count = 0` ဟု ထိပ်တွင် ရေးထားလျှင် run တိုင်း သုညမှ ပြန်စသည်။

ဤ အချက်သည် ပထမ တစ်ပတ်တွင် အများဆုံး ရှုပ်ထွေးစေသည့် အချက် ဖြစ်သည်။
အကြောင်းမှာ Python အခြေခံ တွင်ကျင့်ခဲ့သည့် "variable သည် ကျန်သည်" ဟူသည့်
အလေ့အထနှင့် ဆန့်ကျင်နေသကဲ့သို့ ထင်ရသည်။ ကျန်သည်မှာ variable မဟုတ်ဘဲ
Streamlit ၏ session သို့မဟုတ် cache ထဲတွင် သိမ်းထားသည့် အရာသာ ဖြစ်သည်။

### 2.2 Run သံသရာကို လိုက်ကြည့်ခြင်း

```mermaid
sequenceDiagram
    participant U as သုံးသူ
    participant B as Browser
    participant R as Streamlit runtime
    participant S as သင့် script
    U->>B: slider ကို ရွှေ့သည်
    B->>R: widget အပြောင်းအလဲ ပို့သည် (WebSocket)
    R->>R: session တွင် တန်ဖိုး အသစ် သိမ်းသည်
    R->>S: script ကို အပေါ်မှ အောက်သို့ ပြန် run
    S->>R: st.slider သည် တန်ဖိုး အသစ်ကို ပြန်ပေးသည်
    S->>R: st.write ဖြင့် element အသစ် မှတ်သည်
    R->>R: run အဟောင်းနှင့် နှိုင်းယှဉ်ပြီး delta ထုတ်သည်
    R-->>B: ပြောင်းလဲသည့် အပိုင်းများကိုသာ ပို့သည်
    B-->>U: စာမျက်နှာ အသစ် ပေါ်လာသည်
```

**Figure 1 — Widget အပြောင်းအလဲတစ်ခုက script ကို ပြန် run စေသည့် သံသရာ**

ပုံရှင်းလင်းချက်။ သုံးသူက browser တွင် slider ကို ရွှေ့သည်။ browser က
တန်ဖိုး အသစ်ကို WebSocket ချိတ်ဆက်မှုမှတစ်ဆင့် runtime သို့ ပို့သည်။
runtime က ထို တန်ဖိုးကို session တွင် သိမ်းပြီး script ကို အစမှ ပြန် run သည်။
ဤအဆင့်တွင် script ထဲရှိ code အားလုံး — ဖိုင် ဖတ်ခြင်း၊ model training၊
ပုံ ဆွဲခြင်း — ထပ်မံ လုပ်ဆောင်သည်။ `st.slider` ခေါ်သည့် နေရာသို့ ရောက်လျှင်
runtime က သိမ်းထားသည့် တန်ဖိုးကို ပြန်ပေးသဖြင့် variable သည် တန်ဖိုး အသစ်
ရရှိသည်။ ထို့နောက် script သည် ကျန်သည့် အပိုင်းကို ဆက်လက် run ပြီး output အသစ်များကို
မှတ်သည်။ အဆုံးတွင် runtime က မပြောင်းလဲသည့် အပိုင်းများကို မပို့ဘဲ
ပြောင်းလဲသည့် အပိုင်းများကိုသာ browser သို့ ပို့သည်။ ထို့ကြောင့် မြန်ဆန်သည်။
သို့သော် script ကိုယ်တိုင်မူ အကြိမ်တိုင်း အစမှ run သည်သာ ဖြစ်သည်။
ပုံ၏ အဓိက အချက်မှာ ဤနေရာတွင် ဖြစ်သည် — browser သို့ ပို့သည့် အပိုင်းသည်
လျှော့ချထားသော်လည်း server ပေါ်ရှိ တွက်ချက်မှုသည် မလျော့ပါ။

### 2.3 လေးလိုင်းတာ app တစ်ခုကို အဆင့်ဆင့် ခြေရာခံခြင်း

အောက်ပါ app သည် slider တစ်ခုနှင့် စာသား တစ်ကြောင်းသာ ရှိသည်။

```python
try:
    import streamlit as st
except ImportError:
    st = None
    print("[skip] fourline.py: streamlit is not installed")

if st is not None:
    age = st.slider("အသက်", 0, 100, 25)
    band = "senior" if age >= 60 else "adult"
    st.write(f"အသက် {age} → {band}")
# → [skip] fourline.py: streamlit is not installed
```

ပထမ run တွင် ဖြစ်သည့် အစီအစဉ်ကို ဇယားဖြင့် ချရေးထားသည်။

| အဆင့် | လုပ်ဆောင်ချက် | ထို အဆင့်ပြီးနောက် အခြေအနေ |
|---|---|---|
| 1 | `import streamlit as st` | `st` သည် module object ကို ညွှန်သည် |
| 2 | `st.slider("အသက်", 0, 100, 25)` | session တွင် `25` သိမ်းသည်၊ `age = 25` |
| 3 | `band = ...` | `band = "adult"` |
| 4 | `st.write(...)` | `"အသက် 25 → adult"` ဟူသည့် element တစ်ခု မှတ်သည် |
| 5 | script အဆုံး | runtime က element များကို browser သို့ ပို့သည် |

သုံးသူက slider ကို 61 သို့ ရွှေ့လျှင် အဆင့် 2 မှစ၍ အသစ် ပြန် run သည်။
`age` သည် `61` ဖြစ်လာပြီး `band` သည် `"senior"` ဖြစ်လာသည်။ မှတ်ရန် အချက်
နှစ်ခု ရှိသည်။ ပထမ — `age` သည် ပြောင်းလဲသည်မှာ `st.slider` ၏ ပြန်ပေးသည့်
တန်ဖိုး အသစ်ကြောင့် ဖြစ်သည်၊ variable ကို သိမ်းထားသဖြင့် မဟုတ်ပါ။
ဒုတိယ — `band` ကဲ့သို့သော အလယ်တန်ဖိုးများသည် run တိုင်း အသစ် တွက်ချက်သည်။
ထို အချက်ကို မှတ်ထားလျှင် နောက်ပိုင်း cache နှင့် state ၏ လိုအပ်မှုကို
အလွယ်တကူ နားလည်နိုင်သည်။

အောက်ပါ code သည် အထက်ပါ အစီအစဉ်ကို standard library ဖြင့် ပြန်လည်
တည်ဆောက်ထားသည်။ `streamlit` မလိုအပ်သဖြင့် တိုက်ရိုက် run နိုင်သည်။

```python
STATUS = {"age": 25, "threshold": 0.5}


def app(state, log):
    log.append("1 title        : Streamlit demo")
    log.append(f"2 read state   : {dict(state)}")
    age = state["age"]                       # st.slider က ပြန်ပေးသည့် တန်ဖိုး
    log.append(f"3 slider value : {age}")
    band = "senior" if age >= 60 else "adult"
    log.append(f"4 computed     : {band}")
    log.append(f"5 wrote output : 'age {age} → {band}'")
    return band


for change in ({"age": 25}, {"age": 61}):
    STATUS.update(change)
    log = []
    print(f"--- run for change {change}")
    app(STATUS, log)
    print("\n".join(log))
# → --- run for change {'age': 25}
# → 1 title        : Streamlit demo
# → 2 read state   : {'age': 25, 'threshold': 0.5}
# → 3 slider value : 25
# → 4 computed     : adult
# → 5 wrote output : 'age 25 → adult'
# → --- run for change {'age': 61}
# → 1 title        : Streamlit demo
# → 2 read state   : {'age': 61, 'threshold': 0.5}
# → 3 slider value : 61
# → 4 computed     : senior
# → 5 wrote output : 'age 61 → senior'
```

ဤ code သည် run တစ်ခုစီတွင် အစမှ စပြီး အဆင့် 1 မှ 5 အထိ အတူတူ ဖြတ်သန်း
ကြောင်း ပြသည်။ ပြောင်းလဲသည်မှာ `state` ထဲရှိ တန်ဖိုးတစ်ခုသာ ဖြစ်ပြီး
ကျန်သည့် အဆင့်များသည် ထို တန်ဖိုးအပေါ် မှီခိုပြီး အသစ် တွက်ချက်သည်။
`log` သည် run တိုင်း အသစ် ဖန်တီးသဖြင့် run အဟောင်း၏ မှတ်တမ်းကို မဆက်ခံပါ။
Streamlit ၏ script သည်လည်း ထိုနည်းတူ ဖြစ်သည်။

### 2.4 Run များအကြား ဘာကို ဘယ်နေရာတွင် ထားသနည်း

```text
+----------------------------+
| session (one browser)      |
|  widget: age = 61          |
|  session_state: {}         |
+----------------------------+
             |
             | each rerun reads it
             v
+----------------------------+
| script run N               |
|  age  = 61 (from widget)   |
|  band = "senior"           |
|  log  = []                 |
+----------------------------+
             |
             | run ends: locals dropped
             v
+----------------------------+
| process-wide (all sessions)|
|  cache store: {}           |
|  imported modules          |
|  model weights             |
+----------------------------+
```

**Figure 2 — Run တစ်ခု၏ local variable များ၊ session နှင့် process သည် တည်ရှိသည့် နေရာ**

ပုံရှင်းလင်းချက်။ အပေါ်ဆုံး အကွက်သည် browser တစ်ခုနှင့် ချိတ်ထားသည့် session
ဖြစ်သည်။ widget တန်ဖိုးများနှင့် `session_state` သည် ဤနေရာတွင် တည်ရှိပြီး
run အသစ် တစ်ခု စတိုင်း ပြန်လည် အသုံးပြုသည်။ မြှားဖြင့် ဆက်ထားသည့်
ဒုတိယ အကွက်သည် script run တစ်ခု ဖြစ်သည်။ `age`၊ `band`၊ `log` ကဲ့သို့သော
variable များသည် ထို run အတွင်းသာ တည်ရှိပြီး run ပြီးဆုံးလျှင် ပျက်သွားသည်။
"run ends: locals dropped" ဟု ရေးထားသည့် မြှားသည် ထို ပျက်သွားခြင်းကို
ကိုယ်စားပြုသည်။ အောက်ဆုံး အကွက်သည် process တစ်ခုလုံး မျှဝေသည့် နေရာ ဖြစ်ပြီး
cache store၊ import ပြီးသား module များ၊ model weight များ ပါဝင်သည်။
ဤ အကွက် သုံးခုကို ခွဲခြားမှတ်ထားလျှင် "ဘယ်အရာက run တစ်ခုနှင့် တစ်ခု ကြား
ကျန်သနည်း" ဟူသည့် မေးခွန်းကို အမြဲ ဖြေနိုင်သည် — session အကွက်ထဲ ရေးထားသည့်
အရာနှင့် process အကွက်ထဲ ရောက်နေသည့် အရာသာ ကျန်သည်။ အလယ် အကွက်ထဲရှိ
အရာအားလုံး run အဆုံးတွင် ပျက်သွားသည်။

### 2.5 ပထမ widget — တန်ဖိုး ပြန်ရခြင်း

Streamlit ၏ widget တိုင်းသည် function တစ်ခု ဖြစ်ပြီး တန်ဖိုး တစ်ခု ပြန်ပေးသည်။
ပြန်ပေးသည့် တန်ဖိုးကို variable တွင် သိမ်းလျှင် ကျန် script တွင် သာမန်
တန်ဖိုးကဲ့သို့ပင် အသုံးပြုနိုင်သည်။

```python
try:
    import streamlit as st
except ImportError:
    st = None
    print("[skip] slider.py: streamlit is not installed")

if st is not None:
    st.title("တန်ဖိုး ပြန်ပေးသည့် widget")
    age = st.slider("အသက်", 0, 100, 25)      # int ပြန်ပေး
    st.write(f"အသက် {age} နှစ်")
    st.write(f"နောက် နှစ်တွင် {age + 1} နှစ်")
# → [skip] slider.py: streamlit is not installed
```

ဤ block ကို Streamlit မတင်ထားသည့် စက်တွင် run လျှင် အပေါ်ပါ စာသားသာ
ထွက်လာသည်။ Streamlit ရှိသည့် စက်တွင် `streamlit run` ဖြင့် run လျှင်
slider ပေါ်လာပြီး `st.write` နှစ်ကြောင်း သည် slider တန်ဖိုးအပေါ် မှီခိုသည့်
စာသား ဖြစ်လာသည်။ အဓိက သတိထားရမှာ `age` သည် int ဖြစ်သည်၊ စာသား
မဟုတ်ပါ။ ထို့ကြောင့် `age + 1` ကဲ့သို့သော သင်္ချာ တွက်ချက်မှုကို တိုက်ရိုက်
လုပ်နိုင်သည်။ `st.text_input` မှ ရသည့် တန်ဖိုးမှာမူ `str` ဖြစ်သဖြင့်
`int(...)` ဖြင့် ပြောင်းရသည်။ ဤ ကွာခြားချက်ကို အခန်း 3 ၏ ဇယားတွင်
အပြည့်အစုံ ဖော်ပြထားသည်။

### 2.6 ပထမ တစ်ပတ်တွင် တွေ့ရသည့် အမှား သုံးမျိုး

**အမှား ၁ — `python3 app.py` ဖြင့် run ခြင်း။** ဘာမျှ မပေါ်ပါ။ Streamlit app ကို
`streamlit run app.py` ဖြင့်သာ run ရသည်။ ထို command က local web server ကို
စတင်ပြီး browser ကို ဖွင့်ပေးသည်။

**အမှား ၂ — global variable ကို state အဖြစ် သုံးခြင်း။** `count = 0` ကို script
အပေါ်တွင် ထားပြီး `count += 1` လုပ်လျှင် run တိုင်း 0 မှ ပြန်စသည်။
state လိုလျှင် `st.session_state["count"]` ကို သုံးရမည်။

**အမှား ၃ — run တိုင်း ဖိုင် ရေးခြင်း။** `df.to_csv("sampledata.csv")` ကဲ့သို့သော
လိုင်းသည် widget တစ်ခု ရွှေ့တိုင်း disk ရေးမှု ဖြစ်သည်။ ထို ဘေးထွက်သက်ရောက်မှု
(side effect) ကို script ၏ အပေါ်ပိုင်းတွင် မထားသင့်ပါ။

## 3. အဆင့် ၂ — Core: widget များ၊ layout နှင့် ဒေတာ ပြခြင်း

### 3.1 ပထမ app — `app.py`

```python
try:
    import streamlit as st
except ImportError:
    st = None
    print("[skip] app.py: streamlit is not installed")

if st is not None:
    import numpy as np
    import pandas as pd

    st.title("Hello Streamlit")
    st.write("This is a simple text")

    df = pd.DataFrame({
        "first column": [1, 2, 3, 4],
        "second column": [10, 20, 30, 40],
    })

    st.write("Here is the dataframe")
    st.write(df)

    np.random.seed(42)                       # run တိုင်း ပုံ တူရန်
    chart_data = pd.DataFrame(
        np.random.randn(20, 3), columns=["a", "b", "c"]
    )
    st.line_chart(chart_data)
# → [skip] app.py: streamlit is not installed
```

လိုင်းအလိုက် ရှင်းလင်းချက် —

- `import streamlit as st` — `st` သည် အမည်တို ဖြစ်ပြီး နောက်ပိုင်း ခေါ်တိုင်း
  ဤအမည်ကို သုံးသည်။ module တစ်ခုလုံးတွင် တူညီသည့် အမည်တိုကို သုံးခြင်းသည်
  စံဖြစ်သည်။
- `st.title("Hello Streamlit")` — စာမျက်နှာ၏ ခေါင်းစဉ် (HTML ၏ `<h1>`)။
  `st.header` နှင့် `st.subheader` သည် အဆင့် နိမ့်သည့် ခေါင်းစဉ်များ ဖြစ်သည်။
- `st.write("This is a simple text")` — စာသား ပြသည်။ `st.write` သည်
  စာသား၊ DataFrame၊ dict၊ list၊ matplotlib figure စသည်ကို အမျိုးအစား
  အလိုက် သင့်တင့်စွာ ပြသည့် တစ်ခုတည်းသော function ဖြစ်သည်။
- `pd.DataFrame({...})` — column နှစ်ခု ပါသည့် ဇယား ဖန်တီးသည်။
- `st.write(df)` — DataFrame ကို ဇယားအဖြစ် ပြသည်။ စာမျက်နှာတွင် column
  အမည်ကို နှိပ်၍ စီနိုင်သည်။
- `np.random.seed(42)` — `np.random.randn(20, 3)` သည် ကျပန်း ကိန်း 20×3
  ဖန်တီးသည်။ seed မသတ်မှတ်လျှင် run တိုင်း ဂရပ် မတူပါ။ သင်ခန်းစာ သရုပ်ပြ
  အတွက် ပြဿနာ မရှိသော်လည်း ရလဒ် ထပ်တူ လိုလျှင် seed ကို ရှေ့တွင် ထည့်ရသည်။
  ဤ အချက်သည် နောက်ပိုင်း cache နှင့် ဆက်စပ်သည် — ကျပန်း ကိန်းဖြင့်
  ဖန်တီးထားသည့် ရလဒ်ကို cache လုပ်လျှင် run တိုင်း ကိန်း အသစ် မရတော့ပါ။
- `st.line_chart(chart_data)` — column တစ်ခုစီကို line တစ်ကြောင်းအဖြစ်
  ဆွဲသည်။ x ဝင်ရိုးသည် row index ဖြစ်သည်။

Run ရန် —

```text
pip install streamlit pandas numpy
streamlit run app.py
# → Local URL: http://localhost:8501
```

`python3 app.py` ဖြင့် run လျှင် ဘာမျှ မပေါ်ပါ။ Streamlit app ကို
`streamlit run` ဖြင့်သာ run ရသည်။ ထို command က local web server ကို
စတင်ပြီး browser ကို ဖွင့်ပေးသည်။ terminal တွင် `Local URL` နှင့်
`Network URL` နှစ်ကြောင်း ပေါ်လာမည် ဖြစ်ပြီး ပထမတစ်ခုကို browser တွင်
ဖွင့်ရသည်။

### 3.2 `st.write` နှင့် သူ၏ ဆွေမျိုးများ

`st.write` သည် တန်ဖိုး၏ Python အမျိုးအစားကို ကြည့်ပြီး သင့်တင့်သည့်
element ကို ရွေးသည်။ ထို ရွေးချယ်မှုကို သိထားလျှင် "ဘာကြောင့် DataFrame
တစ်ခု ဇယား ဖြစ်လာပြီး dict တစ်ခု စာသား ဖြစ်လာသနည်း" ဟူသည့်
မေးခွန်းကို ဖြေနိုင်သည်။

| တန်ဖိုး၏ အမျိုးအစား | `st.write` က ပြသည့် ပုံစံ | ပိုမို ထိန်းချုပ်လိုလျှင် |
|---|---|---|
| `str` | markdown စာသား | `st.markdown`၊ `st.text` |
| `int`၊ `float` | ကိန်း စာသား | `st.metric` |
| `list`၊ `tuple`၊ `dict` | ချဲ့နိုင်သည့် JSON အကွက် | `st.json` |
| `pandas.DataFrame` | ဇယား (စီနိုင်၊ ရှာနိုင်) | `st.dataframe`၊ `st.table` |
| `pandas.Series` | ဇယား တစ်ကော်လံ | `st.dataframe` |
| matplotlib `Figure` | ပုံ | `st.pyplot` |
| `None` | မည်သည့် အရာမျှ မ (ကွက်လပ်) | — |

ဇယားတွင် နောက်ဆုံး အတန်းကို သတိထားရသည်။ `None` ကို ပေးလျှင်
Streamlit သည် element တစ်ခု မှတ်သော်လည်း မည်သည့် အရာမျှ မပြပါ။

`st.write` ကို ခေါ်တိုင်း "element တစ်ခု ထပ်တိုးသည်" ဆိုသည့် အချက်ကို
လက်တွေ့ မြင်ရန် အောက်ပါ code သည် `st` ၏ အလုပ်ကို အတုယူထားသည်။
class တစ်ခုတည်းဖြင့် ရေးထားသဖြင့် `streamlit` မလိုအပ်ဘဲ run နိုင်သည်။

```python
class Container:
    def __init__(self, st, path):
        self.st, self.path = st, path

    def __enter__(self):
        self.st.current = self.path
        return self

    def __exit__(self, *exc):
        self.st.current = "main"


class St:
    def __init__(self):
        self.elements = []
        self.current = "main"

    def _add(self, kind, **payload):
        self.elements.append({"path": self.current, "type": kind, **payload})

    def title(self, text):
        self._add("heading", body=text, level=1)

    def write(self, value):
        if isinstance(value, str):
            self._add("markdown", body=value)
        elif isinstance(value, (list, tuple, dict)):
            self._add("json", body=value)
        else:
            self._add("text", body=repr(value))

    def markdown(self, text):
        self._add("markdown", body=text)

    def dataframe(self, rows, columns):
        self._add("dataframe", rows=len(rows), columns=list(columns))

    def metric(self, label, value):
        self._add("metric", label=label, value=value)

    def line_chart(self, series):
        self._add("line_chart", points=len(series))

    def columns(self, n):
        return [Container(self, f"{self.current}/col-{i}") for i in range(n)]

    @property
    def sidebar(self):
        return Container(self, "sidebar")


st = St()
st.title("Sales dashboard")

with st.sidebar:
    st.markdown("Filters")
    st.metric("periods", 4)

left, right = st.columns(2)
with left:
    st.dataframe([(1, 120), (2, 140)], ["month", "total"])
with right:
    st.line_chart([120, 140, 155, 160])

st.write("total rows 4")
st.write({"unit": "kyat", "scale": 1000})

for element in st.elements:
    print(element)
print("count →", len(st.elements))
# → {'path': 'main', 'type': 'heading', 'body': 'Sales dashboard', 'level': 1}
# → {'path': 'sidebar', 'type': 'markdown', 'body': 'Filters'}
# → {'path': 'sidebar', 'type': 'metric', 'label': 'periods', 'value': 4}
# → {'path': 'main/col-0', 'type': 'dataframe', 'rows': 2, 'columns': ['month', 'total']}
# → {'path': 'main/col-1', 'type': 'line_chart', 'points': 4}
# → {'path': 'main', 'type': 'markdown', 'body': 'total rows 4'}
# → {'path': 'main', 'type': 'json', 'body': {'unit': 'kyat', 'scale': 1000}}
# → count → 7
```

ဤ output သည် Streamlit ၏ အဓိက စိတ်ကူးကို တိုက်ရိုက် ပြသည်။ စာမျက်နှာ
တစ်ခုသည် element ခုနစ်ခု၏ စာရင်း ဖြစ်ပြီး element တစ်ခုစီတွင် ကိုယ်ပိုင်
`path` ရှိသည်။ `path` သည် ထို element ကို ဘယ် container ထဲတွင် ဆွဲရမည်ကို
ပြသည် — `sidebar`၊ `main`၊ `main/col-0`။ `st.write("total rows 4")` သည်
markdown element ဖြစ်လာပြီး `st.write({...})` သည် json element ဖြစ်လာသည်။
အမျိုးအစား အလိုက် ရွေးချယ်မှုကို ဤ နှစ်လိုင်းတွင် မြင်နိုင်သည်။
Expert အဆင့်တွင် ဤ စာရင်းကို run နှစ်ခု နှိုင်းယှဉ်ပြီး ပြောင်းလဲသည့်
element များကိုသာ browser သို့ ပို့ကြောင်း တွေ့ရမည်။

`st.dataframe` နှင့် `st.table` ၏ ကွာခြားချက်ကို မှတ်ထားရသည်။
`st.dataframe` သည် ချဲ့နိုင်သည့်၊ စီနိုင်သည့် ဇယား ဖြစ်ပြီး row များပြားလျှင်
သင့်တင့်သည်။ `st.table` သည် ဇယားတစ်ခုလုံးကို တစ်ခါတည်း ပြသဖြင့်
row အနည်းငယ် ရှိသည့် အနှစ်ချုပ် ဇယားအတွက် သင့်တင့်သည်။

### 3.3 Widget များ — `widgets.py`

widget တစ်ခုစီသည် function တစ်ခု ဖြစ်ပြီး သုံးသူ ရွေးချယ်သည့် တန်ဖိုးကို
ပြန်ပေးသည်။ ထို တန်ဖိုးကို variable တွင် သိမ်းပြီး ဆက်လက် အသုံးပြုသည်။

```python
try:
    import streamlit as st
except ImportError:
    st = None
    print("[skip] widgets.py: streamlit is not installed")

if st is not None:
    import pandas as pd

    st.title("Streamlit Text Input")

    name = st.text_input("Enter your name:")
    age = st.slider("Select your age:", 0, 100, 25)
    st.write(f"Your age is {age}.")

    options = ["Python", "Java", "C++", "JavaScript"]
    choice = st.selectbox("Choose your favorite language:", options)
    st.write(f"You selected {choice}.")

    if name:
        st.write(f"Hello, {name}")

    data = {
        "Name": ["John", "Jane", "Jake", "Jill"],
        "Age": [28, 24, 35, 40],
        "City": ["New York", "Los Angeles", "Chicago", "Houston"],
    }
    df = pd.DataFrame(data)
    st.write(df)

    uploaded_file = st.file_uploader("Choose a CSV file", type="csv")
    if uploaded_file is not None:
        df = pd.read_csv(uploaded_file)
        st.write(df)
# → [skip] widgets.py: streamlit is not installed
```

- `st.text_input("Enter your name:")` — စာသား ရိုက်သည့် ကွက်။ မရိုက်ရသေးလျှင်
  `""` ပြန်ပေးသည်။ ထို့ကြောင့် `if name:` ဖြင့် စစ်ရသည်။ စာသား အလွတ်သည်
  falsy ဖြစ်သဖြင့် ဤ စစ်ဆေးမှု လုံလောက်သည်။
- `st.slider(label, min, max, default)` — အပိုင်းအခြားအတွင်း ကိန်း ရွေးသည်။
  တန်ဖိုးသည် အပိုင်းအခြား ပြင်ပ မရောက်နိုင်ပါ။ default မပေးလျှင်
  min နှင့် max ၏ အလယ်တန်ဖိုးကို သုံးသည်။
- `st.selectbox(label, options)` — စာရင်းမှ တစ်ခု ရွေးသည်။ default သည်
  ပထမ option ဖြစ်သည်။ ရွေးချယ်မှုသည် စာရင်းထဲမှသာ ဖြစ်နိုင်သည်။
- `st.write(df)` — ဤနေရာတွင် `df.to_csv("sampledata.csv")` ကဲ့သို့သော
  လိုင်း မထည့်ထားပါ။ ထည့်ထားလျှင် script run တိုင်း — widget တစ်ခု
  ရွှေ့တိုင်း — disk ရေးမှု ဖြစ်မည်။ ထို ကဲ့သို့ ဘေးထွက်သက်ရောက်မှု
  (side effect) ကို ဤနေရာတွင် မထားသင့်ပါ။
- `st.file_uploader("Choose a CSV file", type="csv")` — ဖိုင် တင်သည့် ကွက်။
  ဖိုင် မတင်ရသေးလျှင် `None` ဖြစ်သည်။ တင်ပြီးလျှင် file-like object
  ဖြစ်သဖြင့် `pd.read_csv` သို့ တိုက်ရိုက် ပေးနိုင်သည်။

Widget တစ်ခုစီ၏ ပြန်ပေးသည့် တန်ဖိုး —

| Widget | ပြန်ပေးသည့် အမျိုးအစား | မရွေးရသေးလျှင် |
|---|---|---|
| `st.text_input` | `str` | `""` |
| `st.slider` | `int` သို့မဟုတ် `float` | သတ်မှတ်သည့် default |
| `st.selectbox` | ရွေးထားသည့် အရာ | ပထမ option |
| `st.file_uploader` | `UploadedFile` သို့မဟုတ် `None` | `None` |
| `st.checkbox` | `bool` | `False` |
| `st.button` | `bool` | `False` |

`st.button` သည် အခြား widget များနှင့် ကွာသည်။ ၎င်းသည် နှိပ်သည့် run
တစ်ကြိမ်တွင်သာ `True` ဖြစ်ပြီး နောက် run တွင် `False` သို့ ပြန်ကျသည်။
ထို့ကြောင့် နှိပ်မှုကို အမှတ်တရ ထားလိုလျှင် `st.session_state` ကို သုံးရသည်။
`st.checkbox` မှာမူ ရွေးထားသည့် အခြေအနေကို ဆက်ထိန်းသည် — run တစ်ခုတွင်
`True` ဖြစ်လျှင် သုံးသူ ပြန်မဖြုတ်မချင်း `True` ဖြစ်နေသည်။ ဤ ကွာခြားချက်သည်
အခန်း 4 ၏ state ဆွေးနွေးချက်နှင့် တိုက်ရိုက် ဆက်စပ်သည်။

အောက်ပါ code သည် widget ခြောက်မျိုး၏ ပြန်ပေးသည့် တန်ဖိုးကို
standard library ဖြင့် ပြသည်။

```python
def text_input(state, key):
    return state.get(key, "")

def slider(state, key, low, high, default):
    return state.get(key, default)

def selectbox(state, key, options):
    choice = state.get(key)
    return choice if choice in options else options[0]

def checkbox(state, key):
    return state.get(key, False)

def button(state, key):
    return state.pop(key, False)      # True သည် တစ်ကြိမ်သာ

state = {}
print("text_input   →", repr(text_input(state, "name")))
print("slider       →", repr(slider(state, "age", 0, 100, 25)))
print("selectbox    →", repr(selectbox(state, "lang", ["Python", "Java"])))
print("checkbox     →", repr(checkbox(state, "agree")))
print("button       →", repr(button(state, "go")))

state.update(name="Aung", age=31, lang="Java", agree=True, go=True)
print("after input  →", repr((text_input(state, "name"), slider(state, "age", 0, 100, 25),
                                selectbox(state, "lang", ["Python", "Java"]),
                                checkbox(state, "agree"), button(state, "go"))))
print("button again →", repr(button(state, "go")))
# → text_input   → ''
# → slider       → 25
# → selectbox    → 'Python'
# → checkbox     → False
# → button       → False
# → after input  → ('Aung', 31, 'Java', True, True)
# → button again → False
```

output ကို အပေါ်မှ အောက်သို့ ဖတ်လျှင် widget တစ်ခုစီ၏ "မရွေးရသေး" တန်ဖိုး
ပေါ်လာသည် — စာသားအလွတ်၊ default ကိန်း၊ ပထမ option၊ `False` နှစ်ခု။
`after input` လိုင်းတွင် တန်ဖိုးများ အားလုံး ပြောင်းသွားပြီး
`button again` လိုင်းတွင် `False` သို့ ပြန်ကျသည်ကို တွေ့ရသည်။
ထို နောက်ဆုံး လိုင်းသည် "button သည် event တစ်ခု ဖြစ်သည်၊ state တစ်ခု
မဟုတ်ပါ" ဟူသည့် အချက်ကို သက်သေပြသည်။

### 3.4 slider ၏ ကန့်သတ်ချက် — ကိန်းများ ဘယ်လို ဖိသနည်း

slider သည် သုံးသူ ပေးသည့် တန်ဖိုးကို တိုက်ရိုက် မယူပါ။ အနည်းဆုံးနှင့်
အများဆုံး အတွင်း ဖိပြီး (clamp) `step` အတိုင်း ချိန်ညှိသည်။
ဤ တွက်ချက်မှုကို နားလည်လျှင် "ကျွန်ုပ် ထည့်လိုက်သည့် 23 သည် ဘာကြောင့် 25
ဖြစ်သွားသနည်း" ဟူသည့် မေးခွန်း မပေါ်တော့ပါ။

```python
def clamp(value, low, high, step=1):
    bounded = min(max(value, low), high)
    snapped = low + round((bounded - low) / step) * step
    return min(max(snapped, low), high)

print("clamp 150 →", clamp(150, 0, 100, 5))
print("clamp -10 →", clamp(-10, 0, 100, 5))
print("clamp 23  →", clamp(23, 0, 100, 5))
print("clamp 22  →", clamp(22, 0, 100, 5))
# → clamp 150 → 100
# → clamp -10 → 0
# → clamp 23  → 25
# → clamp 22  → 20
```

ဤ function သည် အဆင့် သုံးဆင့်ဖြင့် အလုပ်လုပ်သည်။ ပထမ —
`min(max(value, low), high)` က တန်ဖိုးကို အကွာအဝေး အတွင်း ဖိသည်။
ဒုတိယ — `round((bounded - low) / step)` က အနီးဆုံး step ကိန်းကို ရှာသည်။
တတိယ — ထပ် ဖိခြင်းဖြင့် ချိန်ညှိမှုကြောင့် အကွာအဝေး ပြင်ပ ရောက်ခြင်းကို
တားသည်။ `23` မှ `25` သို့ နှင့် `22` မှ `20` သို့ ချိန်ညှိခြင်းသည်
`round` ၏ ဘက် ရွေးချယ်မှုကို ပြသည် — `.5` ကို အနီးဆုံး ကိန်းသို့
ရွှေ့သည့် အတွက် `22.5` သည် `22` ဖြစ်သည်။ `step <= 0` ဖြစ်လျှင်
`ValueError` ပေးရမည်။ ထို စစ်ဆေးမှုကို `lab.py` ၏ `clamp_slider`
တွင် ထည့်ထားသည်။

### 3.5 ဖိုင် တင်ခြင်း — `seek(0)` လိုအပ်သည့် အကြောင်း

`st.file_uploader` သည် ဖိုင် တင်ပြီးလျှင် file-like object တစ်ခု ပြန်ပေးသည်။
ထို object သည် `read()` နှင့် `seek()` ရှိသည့် buffer တစ်ခု ဖြစ်သည်။
buffer တစ်ခုကို တစ်ကြိမ် ဖတ်ပြီးလျှင် position သည် အဆုံးတွင် ရှိသည်။
ဒုတိယ အကြိမ် ဖတ်လျှင် စာသား အလွတ်သာ ရသည်။

```python
import io

upload = io.StringIO("Name,Age\nAung,31\nSu,28\n")
print("first read  →", repr(upload.read()))
print("second read →", repr(upload.read()))
upload.seek(0)
print("after seek  →", repr(upload.read(4)))
print("type        →", type(upload).__name__, "has read/seek:",
      hasattr(upload, "read"), hasattr(upload, "seek"))
# → first read  → 'Name,Age\nAung,31\nSu,28\n'
# → second read → ''
# → after seek  → 'Name'
# → type        → StringIO has read/seek: True True
```

ဤ output သည် module ၏ အမှား စာရင်းတွင် ပါသည့် "uploader ဖိုင်ကို နှစ်ကြိမ်
ဖတ်ခြင်း" ကို ရှင်းလင်းစွာ ပြသည်။ ပထမ ဖတ်ပြီးနောက် `read()` သည် `''`
ပြန်ပေးသည်။ `seek(0)` ခေါ်ပြီးမှသာ ပြန် ဖတ်နိုင်သည်။ app တွင်
"preview" နှင့် "process" ဟု နှစ်ကြိမ် ဖတ်သည့် အပိုင်း ရှိလျှင်
ဒုတိယ အပိုင်း၏ အစတွင် `uploaded_file.seek(0)` ကို ထည့်ရသည်။
ထို့အပြင် Streamlit သည် upload တစ်ခုလျှင် object တစ်ခု ဖန်တီးသဖြင့်
run တစ်ခုအတွင်း နှစ်ကြိမ် ဖတ်မှသာ ပြဿနာ ဖြစ်သည်။

### 3.6 Layout — sidebar နှင့် columns

Streamlit တွင် layout ကို code ဖြင့် သတ်မှတ်သည်။ `st.sidebar` သည်
ဘေးဘက် အကန့်သို့ ရေးသည်။ `st.columns` သည် စာမျက်နှာကို အလျား အပိုင်း
ခွဲသည်။

```python
try:
    import streamlit as st
except ImportError:
    st = None
    print("[skip] layout.py: streamlit is not installed")

if st is not None:
    st.title("Layout")

    left, right = st.columns(2)
    with left:
        st.write("ဘယ်ဘက် အကန့်")
    with right:
        st.write("ညာဘက် အကန့်")

    st.sidebar.title("Input Features")
    threshold = st.sidebar.slider("Threshold", 0.0, 1.0, 0.5)
    st.write(f"Threshold is {threshold}")
# → [skip] layout.py: streamlit is not installed
```

`with left:` block ထဲ ရေးသည့် အရာအားလုံး ဘယ်ဘက် ကော်လံတွင် ပေါ်သည်။
`st.sidebar.slider(...)` သည် ဘေးဘက် အကန့်တွင် slider ကို ဆွဲပြီး
အခြား widget များကဲ့သို့ တန်ဖိုး ပြန်ပေးသည်။ `st.sidebar.slider` နှင့်
`with st.sidebar:` သည် အတူတူပင် ဖြစ်သည် — ပထမသည် အတိုကောက်၊
ဒုတိယသည် အကန့်တစ်ခုလုံးအတွက် အသုံးဝင်သည်။

```mermaid
flowchart TD
    P["page"] --> S["sidebar"]
    P --> M["main"]
    M --> C0["col-0"]
    M --> C1["col-1"]
    S --> S1["title + slider"]
    C0 --> E1["st.write (ဘယ်ဘက်)"]
    C1 --> E2["st.write (ညာဘက်)"]
    M --> E3["st.write (threshold)"]
```

**Figure 3 — Layout သည် element များကို container တစ်ခုစီသို့ ခွဲထားသည့် ပုံစံ**

ပုံရှင်းလင်းချက်။ အပေါ်ဆုံး `page` သည် စာမျက်နှာ တစ်ခုလုံး ဖြစ်သည်။
၎င်းအောက်တွင် container နှစ်ခု ရှိသည် — `sidebar` နှင့် `main`။
`st.sidebar.title` နှင့် `st.sidebar.slider` ခေါ်သည့် အရာများသည်
`sidebar` အောက်သို့ ရောက်သည်။ `main` အောက်တွင် `col-0` နှင့် `col-1`
ဟု ကော်လံ နှစ်ခု ခွဲထားပြီး `with left:` ထဲရှိ `st.write` သည် `col-0` သို့၊
`with right:` ထဲရှိ အရာသည် `col-1` သို့ ရောက်သည်။ ကော်လံများ၏
အပြင်ဘက်တွင် ရေးသည့် `st.write(f"Threshold is {threshold}")` သည်
`main` အောက်သို့ တိုက်ရိုက် ရောက်သည်။ ဤ ပုံသည် အခန်း 3.2 ၏ output တွင်
တွေ့ခဲ့သည့် `path` တန်ဖိုးများနှင့် တစ်ထပ်တည်း ဖြစ်သည်။
`st.columns(2)` သည် ညီတူညီမျှ အကျယ် နှစ်ခု ဖန်တီးသည်။
မညီသည့် အကျယ် လိုလျှင် `st.columns([2, 1])` ဟု အလေးချိန် ပေးရသည်။

## 4. အဆင့် ၃ — Advanced: run တစ်ကြိမ်နှင့် တစ်ကြိမ် အခြေအနေ ထိန်းသိမ်းခြင်း

### 4.1 state ဟူသည် run နှစ်ခုအကြား ရှင်သန်သည့် တန်ဖိုး

အခန်း 2 တွင် local variable သည် run အဆုံးတွင် ပျက်သွားကြောင်း တွေ့ခဲ့သည်။
app တစ်ခုတွင် "နှိပ်သည့် အကြိမ်ရေ"၊ "ရွေးထားသည့် filter"၊ "login ဖြစ်သည့်
အသုံးပြုသူ" ကဲ့သို့သော တန်ဖိုးများကို run များအကြား သိမ်းလိုသည်။
ထို နေရာတွင် `st.session_state` ကို သုံးရသည်။ ၎င်းသည် dict တစ်ခုနှင့်
တူပြီး browser တစ်ခု၏ session တစ်ခုအတွက် သီးခြား တည်ရှိသည်။

အောက်ပါ code သည် run ငါးကြိမ်ကို အတုယူပြီး local variable နှင့်
session state ကို နှိုင်းယှဉ်သည်။

```python
STATE = {}          # st.session_state ကို အတုယူသည်
runs = 0


def app(click=False, label="reset"):
    global runs, local_count
    runs += 1
    local_count = 0                    # run တိုင်း ဤနေရာမှ ပြန်စသည်
    if "count" not in STATE:           # ပထမ run တွင်သာ ဖြစ်သည်
        STATE["count"] = 0
    local_count += 1
    if click:
        STATE["count"] += 1            # button နှိပ်သည့် run တွင်သာ
    print(f"run {runs:>2} ({label:<9}) local={local_count} session={STATE['count']}")


app(label="first")
app(label="slider")
app(click=True, label="click")
app(label="slider")
app(click=True, label="click")
print("final session →", STATE)
# → run  1 (first    ) local=1 session=0
# → run  2 (slider   ) local=1 session=0
# → run  3 (click    ) local=1 session=1
# → run  4 (slider   ) local=1 session=1
# → run  5 (click    ) local=1 session=2
# → final session → {'count': 2}
```

output တွင် `local=1` သည် လိုင်း ငါးလိုင်းစလုံးတွင် မပြောင်းလဲဘဲ ရှိသည်။
`session` ကမူ `0, 0, 1, 1, 2` ဟု တိုးလာသည်။ ဤ နှိုင်းယှဉ်မှုသည်
`st.session_state` ၏ တစ်ခုတည်းသော တာဝန်ကို ပြသည် — run တစ်ခုအတွင်း
သာမဟုတ်ဘဲ run များ အားလုံးအတွက် တန်ဖိုးကို သိမ်းထားခြင်း။
`session` သည် click ဖြစ်သည့် run နှစ်ခုတွင်သာ တိုးသည်။ slider ရွှေ့သည့်
run များတွင် မတိုးပါ။ ထို အချက်သည် "event နှင့် state ကို ခွဲခြားခြင်း" ၏
လက်တွေ့ သရုပ်ပြချက် ဖြစ်သည်။

`st.session_state` ကို အသုံးပြုသည့် ပုံစံ သုံးမျိုး ရှိသည်။

```python
try:
    import streamlit as st
except ImportError:
    st = None
    print("[skip] counter.py: streamlit is not installed")

if st is not None:
    # ၁။ မရှိသေးလျှင် အစတန်ဖိုး သတ်မှတ်ခြင်း
    if "count" not in st.session_state:
        st.session_state["count"] = 0

    # ၂။ attribute ပုံစံဖြင့် ဖတ်ခြင်း၊ ရေးခြင်း
    if st.button("တစ်ကြိမ် တိုးရန်"):
        st.session_state.count += 1

    st.write(f"နှိပ်သည့် အကြိမ်ရေ — {st.session_state.count}")

    # ၃။ widget တစ်ခုကို key ဖြင့် session state နှင့် ချိတ်ခြင်း
    st.text_input("အမည်", key="name")
# → [skip] counter.py: streamlit is not installed
```

ပထမ ပုံစံသည် အရေးအကြီးဆုံး ဖြစ်သည်။ `if "count" not in st.session_state:`
ဟု မစစ်ဘဲ `st.session_state["count"] += 1` ဟု တိုက်ရိုက် ရေးလျှင်
ပထမ run တွင် `KeyError` ဖြစ်သည်။ ဒုတိယ ပုံစံတွင် `st.session_state.count`
ဟု attribute အဖြစ် ရေးနိုင်သည်၊ dict key နှင့် အတူတူပင် ဖြစ်သည်။
တတိယ ပုံစံသည် အနုစိတ်ဆုံး ဖြစ်သည် — `key="name"` ပေးလိုက်လျှင်
widget ၏ တန်ဖိုးကို `st.session_state["name"]` မှတစ်ဆင့် ဖတ်နိုင်၊
ပြင်နိုင်သည်။ ထို နည်းဖြင့် အခြား button တစ်ခုက widget တန်ဖိုးကို
"ပြန်လည် သတ်မှတ်" နိုင်သည်။

`st.session_state` ၏ အပြုအမူ သုံးခုကို မှတ်ထားရသည်။

- ၎င်းသည် browser session တစ်ခုအတွက်သာ ဖြစ်သည်။ အခြား သုံးသူသည်
  မိမိ၏ တန်ဖိုးများကို မမြင်နိုင်ပါ။
- `del st.session_state["key"]` ဖြင့် ဖျက်နိုင်သည်။ ဖျက်ပြီးနောက်
  `"key" in st.session_state` သည် `False` ဖြစ်သည်။
- widget တစ်ခုကို key ဖြင့် ချိတ်ထားလျှင် ၎င်း၏ တန်ဖိုးကို
  session state ထဲတွင် တွေ့နိုင်သည်။

`st.session_state` သည် process တစ်ခုလုံးအတွက် မဟုတ်သဖြင့်
ကြီးမားသည့် object (model၊ DataFrame ကြီး) ကို ဤနေရာတွင် မထားသင့်ပါ။
သုံးသူ တစ်ဦးစီအတွက် မိတ္တူ တစ်ခုစီ ဖြစ်လာသဖြင့် memory ကို
သုံးသူ အရေအတွက်နှင့် ပြိုင်း တိုးစေသည်။ ထို ကဲ့သို့ object များအတွက်
cache (အခန်း 4.3) ကို သုံးရသည်။

### 4.2 button နှင့် checkbox — event နှင့် state

အခန်း 3 ၏ ဇယားတွင် `st.button` သည် နှိပ်သည့် run တစ်ကြိမ်တွင်သာ `True`
ဖြစ်ကြောင်း တွေ့ခဲ့သည်။ ထို အပြုအမူသည် မှားယွင်းမှု မဟုတ်ပါ။
button သည် "လုပ်ဆောင်ချက် တစ်ခု စတင်ရန်" ဖြစ်ပြီး checkbox သည်
"ရွေးချယ်မှု တစ်ရပ် ထိန်းထားရန်" ဖြစ်သည်။

```python
try:
    import streamlit as st
except ImportError:
    st = None
    print("[skip] toggle.py: streamlit is not installed")

if st is not None:
    show_table = st.checkbox("ဇယား ပြရန်", value=True)
    if show_table:
        st.write("ဇယား ဤနေရာတွင် ပေါ်သည်")

    if st.button("ဖိုင် သိမ်းရန်"):
        st.write("သိမ်းခြင်း လုပ်ဆောင်နေသည်")   # နှိပ်သည့် run တွင်သာ
# → [skip] toggle.py: streamlit is not installed
```

`checkbox` ၏ တန်ဖိုးသည် သုံးသူ ပြန်မဖြုတ်မချင်း `True` ဖြစ်နေသဖြင့်
`if show_table:` သည် run တိုင်း အလုပ်လုပ်သည်။ `button` ၏ `True` သည်
တစ်ကြိမ်သာ ဖြစ်သဖြင့် နှိပ်သည့် run တစ်ခုတည်းတွင် run သည်။
ထို ကွာခြားချက်ကို ရောထွေးလျှင် "button က တစ်ခါတည်း နှစ်ကြိမ်
အလုပ်လုပ်သည်" ကဲ့သို့သော လက္ခဏာ ပေါ်လာသည်။ button နှိပ်ပြီးနောက်
ရလဒ် ဆက်လက် ပြလိုလျှင် ရလဒ်ကို `st.session_state` ထဲ သိမ်းရသည်။

### 4.3 `@st.cache_data` — ထပ်တူ တွက်ချက်မှုကို ရှောင်ခြင်း

cache ၏ အလုပ်ကို စာကြောင်း တစ်ကြောင်းဖြင့် ချုပ်လျှင် —
**argument တူညီလျှင် function ကို မခေါ်ဘဲ သိမ်းထားသည့် ရလဒ်ကို ပြန်ပေးသည်။**

cache key တွင် ပါဝင်သည့် အရာများ —

- function ၏ အမည်နှင့် code အပိုင်း (body) ၏ hash။ code ပြင်လျှင် key ပြောင်းသဖြင့်
  ရလဒ် အဟောင်းကို မသုံးတော့ပါ။
- ခေါ်သည့် positional နှင့် keyword argument များ၏ တန်ဖိုး။
- `ttl` သတ်မှတ်ထားလျှင် ထို အချိန်ကာလ။

cache key မတူလျှင် ရလဒ် အသစ် တွက်သည်။ key တူလျှင် သိမ်းထားသည့် ရလဒ်ကို
ပြန်ပေးသည်။ ဤ ယန္တရားကို ကိုယ်တိုင် ရေးကြည့်နိုင်သည်။

```mermaid
flowchart TD
    A["function ကို ခေါ်သည်"] --> B["argument များကို hash လုပ်သည်"]
    B --> C{"key သည် store တွင် ရှိသလား"}
    C -- "ရှိ" --> D["သိမ်းထားသည့် ရလဒ်ကို ပြန် (copy)"]
    C -- "မရှိ" --> E["function ကို တကယ် ခေါ်သည်"]
    E --> F["ရလဒ်ကို store တွင် သိမ်း"]
    F --> D
    D --> G["script က ဆက်လက် run"]
```

**Figure 4 — `cache_data` ၏ key ရှာခြင်း နှင့် ရလဒ် ပြန်ပေးခြင်း**

ပုံရှင်းလင်းချက်။ function ကို ခေါ်သည့် အခါတိုင်း Streamlit သည် ပထမ
argument များကို hash လုပ်ပြီး key တစ်ခု တည်ဆောက်သည်။ ထို key သည်
store ထဲတွင် ရှိပြီးသား ဖြစ်လျှင် function ၏ code အပိုင်းကို လုံးဝ မ run ဘဲ
သိမ်းထားသည့် ရလဒ်ကို ပြန်ပေးသည်။ မရှိသေးလျှင် function ကို တကယ်
ခေါ်ပြီး ရလဒ်ကို store ထဲ သိမ်းသည်။ မြှား နှစ်ခုစလုံးသည် "script က
ဆက်လက် run" သို့ ရောက်သည် — ဆိုလိုသည်မှာ cache သည် script ၏
အစီအစဉ်ကို မပြောင်းလဲဘဲ တွက်ချက်မှု ကုန်ကျမှုကိုသာ လျှော့ချသည်။
ပုံ၏ ညာဘက် အကွက် "copy" ဟူသည့် စာသားကို သတိထားရသည် —
`cache_data` သည် ရလဒ်ကို serialize လုပ်ပြီး ခေါ်သူတိုင်းအတွက် မိတ္တူ
အသစ် ပြန်ပေးသည်။ ထို့ကြောင့် ခေါ်သူက ရလဒ်ကို ပြင်လျှင် cache ထဲရှိ
မိတ္တူ မပျက်ပါ။

ဤ ယန္တရားကို standard library ဖြင့် တည်ဆောက်ထားသည့် version
နှစ်ခုဖြင့် စမ်းသပ်နိုင်သည်။ `cache_data` သည် မိတ္တူ ပြန်ပေးသည်၊
`cache_resource` သည် object တစ်ခုတည်းကို ပြန်ပေးသည်။

```python
import copy
import functools
import hashlib
import json
import pickle


def cache_key(args, kwargs):
    blob = json.dumps([args, sorted(kwargs.items())], default=str, sort_keys=True)
    return hashlib.sha256(blob.encode()).hexdigest()[:10]


def cache_data(fn):
    """ရလဒ်ကို သိမ်းပြီး ခေါ်တိုင်း မိတ္တူ (copy) ပြန်ပေးသည်။"""
    store, stats = {}, {"calls": 0, "hits": 0}

    @functools.wraps(fn)
    def wrapper(*args, **kwargs):
        key = cache_key(args, kwargs)
        if key in store:
            stats["hits"] += 1
            return copy.deepcopy(store[key])
        stats["calls"] += 1
        store[key] = fn(*args, **kwargs)
        return copy.deepcopy(store[key])
    wrapper.stats = stats
    return wrapper


def cache_resource(fn):
    """object တစ်ခုတည်းကို ပြန်ပေးသည် — model, connection အတွက်။"""
    store, stats = {}, {"calls": 0, "hits": 0}

    @functools.wraps(fn)
    def wrapper(*args, **kwargs):
        key = repr((args, sorted(kwargs.items())))
        if key in store:
            stats["hits"] += 1
            return store[key]
        stats["calls"] += 1
        store[key] = fn(*args, **kwargs)
        return store[key]
    wrapper.stats = stats
    return wrapper


@cache_data
def load_rows(city, limit=3):
    return {"city": city, "rows": [{"id": i, "city": city} for i in range(limit)]}


print("key A       →", cache_key(("Yangon",), {}))
print("same args   →", cache_key(("Yangon",), {}) == cache_key(("Yangon",), {}))
print("other arg   →", cache_key(("Yangon",), {}) != cache_key(("Mandalay",), {}))
print("default arg →", cache_key(("Yangon",), {"limit": 3}) != cache_key(("Yangon",), {}))

a = load_rows("Yangon")
a["rows"].append({"id": 99, "city": "caller mutation"})
b = load_rows("Yangon")
print("rows in copy →", len(b["rows"]))
print("last row     →", b["rows"][-1])
print("same object  →", a is b, "| equal →", a == b)
print("stats        →", load_rows.stats)

print("new argument →", load_rows("Mandalay")["city"], load_rows.stats)


@cache_resource
def get_model(name):
    return {"name": name, "weights": [0.1, 0.2]}


m1, m2 = get_model("rf"), get_model("rf")
print("resource same object →", m1 is m2, "| stats →", get_model.stats)


@cache_data
def summarize(city, limit=3):
    return len([i for i in range(limit)])


print("5 reruns     →", [summarize("Yangon") for _ in range(5)])
print("calls/hits   →", summarize.stats)

uncached = 0
for _ in range(5):
    uncached += 1
print("uncached     →", uncached)

print("pickle bytes →", len(pickle.dumps({"city": "Yangon"})) > 0)
handle = open(__file__, encoding="utf-8")
try:
    pickle.dumps(handle)
except TypeError as exc:
    print("file object  →", type(exc).__name__, exc)
handle.close()

try:
    hash(["Yangon"])
except TypeError as exc:
    print("hash list    →", type(exc).__name__, exc)
# → key A       → b6e7ec95aa
# → same args   → True
# → other arg   → True
# → default arg → True
# → rows in copy → 3
# → last row     → {'id': 2, 'city': 'Yangon'}
# → same object  → False | equal → False
# → stats        → {'calls': 1, 'hits': 1}
# → new argument → Mandalay {'calls': 2, 'hits': 1}
# → resource same object → True | stats → {'calls': 1, 'hits': 1}
# → 5 reruns     → [3, 3, 3, 3, 3]
# → calls/hits   → {'calls': 1, 'hits': 4}
# → uncached     → 5
# → pickle bytes → True
# → file object  → TypeError cannot pickle 'TextIOWrapper' instances
# → hash list    → TypeError unhashable type: 'list'
```

output ကို အပိုင်း သုံးပိုင်းဖြင့် ဖတ်ရသည်။ ပထမ — key နှင့် ပတ်သက်သည့်
လိုင်း လေးလိုင်း။ argument တူညီလျှင် key တူသည်၊ argument မတူလျှင် key
မတူပါ။ စိတ်ဝင်စားဖွယ် အကောင်းဆုံး လိုင်းမှာ နောက်ဆုံး လိုင်း ဖြစ်သည် —
`limit=3` ကို တိတိကျကျ ပေးလျှင် `limit` မပါဘဲ ခေါ်သည့် key နှင့်
မတူပါ။ Streamlit တွင် ဤ ကွာခြားချက်ကို default တန်ဖိုးများကို
ပေါင်းစပ်ပြီး ဖြေရှင်းထားသဖြင့် `load_rows("Yangon")` နှင့်
`load_rows("Yangon", 3)` သည် တူညီသည့် key ကို ရသည်။ ဤ အတုယူမှုတွင်မူ
မပေါင်းစပ်သဖြင့် `True` ထွက်သည် — ဤ ကွာခြားချက်ကို သိထားခြင်းဖြင့်
"cache က အလုပ်မလုပ်ပါ" ဟူသည့် ပြဿနာ ဖြေရှင်းရာတွင် argument ပုံစံကို
စစ်ရမည်ကို သိနိုင်သည်။

ဒုတိယ အပိုင်း — `rows in copy → 3` သည် အရေးအကြီးဆုံး လိုင်း ဖြစ်သည်။
ခေါ်သူက ရလဒ်ထဲသို့ row တစ်ခု ထပ်ထည့်ပြီးနောက် ဒုတိယ အကြိမ် ခေါ်လျှင်
row သုံးခုသာ ပြန်ရသည်။ ဆိုလိုသည်မှာ ခေါ်သူ၏ ပြင်ဆင်မှုသည် cache ထဲသို့
မရောက်ပါ။ `same object → False` နှင့် `equal → False` သည် ဤ အချက်ကို
ထပ်မံ အတည်ပြုသည် — မိတ္တူ အသစ် ဖြစ်သဖြင့် object တူမဟုတ်၊
ခေါ်သူက ပြင်ထားသဖြင့် တန်ဖိုးလည်း မတူ။ တတိယ အပိုင်း —
`calls/hits → {'calls': 1, 'hits': 4}` သည် rerun ငါးကြိမ်အတွင်း function
ကို တစ်ကြိမ်သာ ခေါ်ကြောင်း ပြသည်။

`cache_resource` နှင့် နှိုင်းယှဉ်ချက် လိုင်းသည် `True` ဖြစ်သည် —
object တစ်ခုတည်းကို ပြန်ပေးသည်။ ထို ကွာခြားချက်သည်သာ
`cache_data` နှင့် `cache_resource` ကို ရွေးချယ်သည့် အခြေခံ ဖြစ်သည်။

| အချက် | `@st.cache_data` | `@st.cache_resource` |
|---|---|---|
| ဘာကို သိမ်းသနည်း | ရလဒ် တန်ဖိုး (DataFrame၊ dict၊ list) | object တစ်ခု (model၊ connection၊ client) |
| ပြန်ပေးသည့် အရာ | မိတ္တူ အသစ် (serialize ဖြတ်) | object တူ |
| လိုအပ်ချက် | argument နှင့် ရလဒ် pickle လုပ်နိုင်ရမည် | pickle မလိုအပ် |
| သင့်တင့်သည့် အရာ | ဖတ်ခြင်း၊ တွက်ချက်ခြင်း၊ ပြောင်းလဲခြင်း | ဖန်တီးရန် ကြာသည့် object |
| ဥပမာ | `pd.read_csv(...)` | `RandomForestClassifier()`၊ DB connection |

### 4.4 cache ၏ ထောင်ချောက် ငါးခု

**ထောင်ချောက် ၁ — pickle မလုပ်နိုင်သည့် argument။** `cache_data` သည်
argument နှင့် ရလဒ်ကို serialize လုပ်သည်။ ဖိုင် handle၊ database connection၊
thread lock ကဲ့သို့သော object များသည် pickle မလုပ်နိုင်ပါ။ output ၏
`file object → TypeError cannot pickle 'TextIOWrapper' instances` လိုင်းသည်
ထို အခြေအနေကို ပြသည်။ ထို အခြေအနေတွင် `cache_resource` ကို သုံးရသည်
သို့မဟုတ် ဖိုင် handle ကို argument အဖြစ် မပေးဘဲ function အတွင်းတွင်
ဖွင့်ရသည်။

**ထောင်ချောက် ၂ — list ကဲ့သို့သော တန်ဖိုးကို hash လုပ်ခြင်း။** Python တွင်
list သည် unhashable ဖြစ်သည် (`hash list → TypeError unhashable type: 'list'`)။
Streamlit သည် pickle ဖြင့် hash လုပ်သဖြင့် list ကို ပေးနိုင်သည်။
သို့သော် list ကို တိုက်ရိုက် ပြင်လျှင် — `rows.append(...)` ကဲ့သို့ —
key ပြောင်းသွားသဖြင့် cache အသစ် တစ်ခု ဖြစ်လာသည်။ ထို အခြေအနေကို
"cache က အလုပ်မလုပ်တော့ပါ" ဟု ထင်တတ်သည်။ အမှန်မှာ key ပြောင်းနေခြင်း
ဖြစ်သည်။

**ထောင်ချောက် ၃ — cache လုပ်ထားသည့် function ထဲတွင် ဘေးထွက်သက်ရောက်မှု။**
cache လုပ်ထားသည့် function သည် argument အပေါ်သာ မှီခိုရမည်။ ပြင်ပ ဖိုင်
သို့မဟုတ် အချိန်ကို ဖတ်လျှင် ရလဒ် ဟောင်းကို ပြန်ရနိုင်သည်။
ဥပမာ — `read_csv("data.csv")` ကို cache လုပ်ထားပြီး ဖိုင်ကို ပြင်လျှင်
app သည် ဖိုင် အသစ်ကို မမြင်ပါ။ ထို အခြေအနေတွင် `ttl` သတ်မှတ်ခြင်း
သို့မဟုတ် cache ကို ရှင်းခြင်း လိုအပ်သည်။

**ထောင်ချောက် ၄ — `ttl` နှင့် `max_entries` ကို မသတ်မှတ်ခြင်း။**
`@st.cache_data(ttl=600)` သည် စက္ကန့် 600 ပြည့်လျှင် ရလဒ်ကို ဖျက်သည်။
`@st.cache_data(max_entries=100)` သည် entry အရေအတွက်ကို ကန့်သတ်သည်။
မသတ်မှတ်လျှင် cache သည် process ၏ memory တွင် ဆက်လက် ကြီးထွားနိုင်သည်။
သုံးသူ များသည့် app တွင် ဤ နှစ်ခုကို သတ်မှတ်ခြင်းသည် လုံခြုံသည်။

**ထောင်ချောက် ၅ — cache သည် session တစ်ခုအတွက် မဟုတ်ခြင်း။**
`cache_data` နှင့် `cache_resource` သည် process တစ်ခုလုံးအတွက် မျှဝေသည်။
သုံးသူ A ၏ ရလဒ်ကို သုံးသူ B လည်း ရနိုင်သည်။ ထို့ကြောင့် သုံးသူ တစ်ဦးစီ၏
ကိုယ်ရေး ဒေတာ (token၊ ကိုယ်ပိုင် filter) ကို cache key ထဲ ထည့်ရမည်
သို့မဟုတ် cache မလုပ်သင့်ပါ။ ဤ အချက်သည် လုံခြုံရေး ပြဿနာ ဖြစ်နိုင်သည်။

### 4.5 ကြီးမားသည့် တွက်ချက်မှုကို ဘယ်နေရာတွင် ထားသနည်း

အခန်း 2 ၏ ပုံတွင် script သည် run တိုင်း အစမှ စကြောင်း တွေ့ခဲ့သည်။
ထို အချက်ကို ကိန်းဂဏန်းဖြင့် တွက်ကြည့်လျှင် ကုန်ကျမှု ထင်ရှားလာသည်။
slide တစ်ခုကို အကြိမ် 20 ရွှေ့လျှင် script သည် အကြိမ် 20 run သည်။
`model.fit(...)` သည် cache မပါဘဲ script အလယ်တွင် ရှိလျှင် training
သည် အကြိမ် 20 ဖြစ်သည်။ training တစ်ကြိမ်လျှင် row 150 သာ ရှိသည့်
iris ဒေတာတွင် ပြဿနာ မရှိသော်လည်း row သန်းနှင့်ချီ ရှိသည့် ဒေတာ
သို့မဟုတ် deep model တွင် ဤ ကုန်ကျမှုသည် အသုံးမပြုနိုင်သည့် app ကို
ဖြစ်စေသည်။

ဖြေရှင်းနည်း သုံးမျိုး ရှိပြီး အစဉ်လိုက် စဉ်းစားရသည်။

1. **ဒေတာ ဖတ်ခြင်းကို `cache_data` ဖြင့် ကာကွယ်ခြင်း** — ဖိုင် ဖတ်ခြင်း၊
   query လုပ်ခြင်း၊ သန့်ရှင်းခြင်း ကဲ့သို့သော အဆင့်များ။
2. **model ကဲ့သို့ object ကို `cache_resource` ဖြင့် တစ်ကြိမ်သာ ဖန်တီးခြင်း** —
   training လုပ်ပြီးသား model ကို သိမ်းထားခြင်း။
3. **အလွန် ကြာသည့် အလုပ်ကို script မှ ထုတ်ပယ်ခြင်း** — ကြိုတင် တွက်ထားသည့်
   ရလဒ်ကို ဖိုင်တွင် သိမ်းခြင်း သို့မဟုတ် background job သို့ ပို့ခြင်း။
   ဤ အဆင့်ကို ရောက်လျှင် Streamlit သည် မှန်ကန်သည့် ကိရိယာ မဟုတ်တော့ပါ
   (အခန်း 5.5)။

အောက်ပါ ပုံစံသည် iris app ၏ model ကို cache_resource ဖြင့်
တစ်ကြိမ်သာ ဖန်တီးသည်။

```python
try:
    import streamlit as st
except ImportError:
    st = None
    print("[skip] classification.py: streamlit is not installed")

try:
    import pandas as pd
    from sklearn.datasets import load_iris
    from sklearn.ensemble import RandomForestClassifier
except ImportError:
    pd = None
    print("[skip] classification.py: pandas and scikit-learn are required")

if st is not None and pd is not None:
    @st.cache_data
    def load_data():
        iris = load_iris()
        df = pd.DataFrame(iris.data, columns=iris.feature_names)
        df["species"] = iris.target
        return df, iris.target_names

    @st.cache_resource
    def train_model():
        df, _ = load_data()
        model = RandomForestClassifier(random_state=0)
        model.fit(df.iloc[:, :-1], df["species"])
        return model

    df, target_names = load_data()
    model = train_model()

    st.sidebar.title("Input Features")
    sepal_length = st.sidebar.slider("Sepal length", float(df["sepal length (cm)"].min()),
                                     float(df["sepal length (cm)"].max()))
    sepal_width = st.sidebar.slider("Sepal width", float(df["sepal width (cm)"].min()),
                                    float(df["sepal width (cm)"].max()))
    petal_length = st.sidebar.slider("Petal length", float(df["petal length (cm)"].min()),
                                     float(df["petal length (cm)"].max()))
    petal_width = st.sidebar.slider("Petal width", float(df["petal width (cm)"].min()),
                                    float(df["petal width (cm)"].max()))

    input_data = [[sepal_length, sepal_width, petal_length, petal_width]]
    prediction = model.predict(input_data)
    predicted_species = target_names[prediction[0]]

    st.write("Prediction")
    st.write(f"The predicted species is: {predicted_species}")
# → [skip] classification.py: streamlit is not installed
# → [skip] classification.py: pandas and scikit-learn are required
```

- `@st.cache_data` — function ၏ argument နှင့် ရလဒ်ကို သိမ်းထားသည်။
  argument တူညီလျှင် function ကို မခေါ်ဘဲ သိမ်းထားသည့် ရလဒ်ကို ပြန်ပေးသည်။
  `load_iris()` ကို run တိုင်း ပြန်ခေါ်ခြင်းမှ ကာကွယ်သည်။
- `@st.cache_resource` — training လုပ်ပြီးသား model ကို object တစ်ခုတည်းအဖြစ်
  သိမ်းသည်။ slider ရွှေ့တိုင်း ပြန် train ခြင်း မရှိတော့ပါ။
- `df.iloc[:, :-1]` — နောက်ဆုံး column မှ လွဲပြီး ကျန်အားလုံး (feature ၄ ခု)။
  `df['species']` သည် အမှတ်အသား (label) ဖြစ်သည်။
- `float(...min())` — slider သည် ကိန်းအမျိုးအစား တူညီစွာ လိုအပ်သဖြင့်
  `float` သို့ ပြောင်းသည်။ NumPy ၏ ကိန်းအမျိုးအစားကို တိုက်ရိုက်
  မပေးသင့်ပါ။
- `target_names[prediction[0]]` — `predict` သည် array ပြန်ပေးသဖြင့်
  ပထမ အရာကို ယူပြီး အမည် ပြောင်းသည်။

ဤ ဥပမာတွင် ရှေ့ ဗားရှင်း၏ ပြဿနာကို ဖြေရှင်းထားသည်။ ရှေ့ ဗားရှင်းတွင်
`model.fit(...)` သည် cache မပါဘဲ script အလယ်တွင် ရှိသဖြင့် widget
ရွှေ့တိုင်း model ကို ပြန် train သည်။ `cache_resource` သို့ ရွှေ့လိုက်ခြင်းဖြင့်
training သည် ပထမ run တစ်ကြိမ်တည်း ဖြစ်သည်။ သတိထားရမှာ
`cache_resource` ၏ argument ကို hash လုပ်ရသည်။ `train_model()` ကဲ့သို့
argument မပါသည့် function တွင် hash လုပ်စရာ မရှိသဖြင့် အလျင်မြန်ဆုံး
ဖြစ်သည်။

## 5. အဆင့် ၄ — Expert: rerun က အမှန်တကယ် ဘာလုပ်သည်

### 5.1 Script runner ၏ သက်တမ်း

Beginner အဆင့်တွင် "script ကို အစမှ ပြန် run သည်" ဟု ရိုးရှင်းစွာ မှတ်ခဲ့သည်။
ဤအဆင့်တွင် ထို စကားလုံး၏ နောက်ကွယ်ရှိ အစိတ်အပိုင်းများကို ခွဲကြည့်သည်။
Streamlit server သည် process တစ်ခုတည်းအဖြစ် run ပြီး browser တစ်ခုစီအတွက်
session object တစ်ခု ဖန်တီးသည်။ session တစ်ခုစီတွင် `ScriptRunner` ဟု
ခေါ်သည့် အစိတ်အပိုင်း တစ်ခု ရှိပြီး ၎င်းသည် သင့် script ကို thread တစ်ခုတွင်
run သည်။

```mermaid
flowchart TD
    A["browser: widget event"] --> B["WebSocket message"]
    B --> C["session: widget တန်ဖိုး သိမ်း"]
    C --> D["ScriptRunner: script ကို အစမှ run"]
    D --> E["st.* ခေါ်တိုင်း element စာရင်းထဲ ထည့်"]
    E --> F["run ပြီး: element စာရင်း အပြည့်"]
    F --> G["run အဟောင်း၏ စာရင်းနှင့် နှိုင်းယှဉ်"]
    G --> H["delta ကို protobuf ဖြင့် encode"]
    H --> I["browser: ပြောင်းသည့် element ကို အစားထိုး"]
```

**Figure 5 — ScriptRunner သည် element စာရင်းကို ဖန်တီးပြီး delta အဖြစ် ပို့သည့် လမ်းကြောင်း**

ပုံရှင်းလင်းချက်။ လမ်းကြောင်း၏ ပထမ အဆင့်သည် browser မှ လာသည့်
widget event ဖြစ်သည်။ ထို event ကို WebSocket message အဖြစ် server သို့
ပို့ပြီး session က widget တန်ဖိုးကို အသစ် သိမ်းသည်။ ထို့နောက်
`ScriptRunner` က သင့် script ကို အစမှ run သည်။ script ထဲတွင် `st.title`၊
`st.write`၊ `st.slider` စသည့် ခေါ်မှု တစ်ခုစီသည် element တစ်ခုကို
စာရင်းထဲ ထည့်သည်။ run ပြီးဆုံးလျှင် element စာရင်း အပြည့်အစုံ ရှိသည်။
ထို စာရင်းကို run အဟောင်း၏ စာရင်းနှင့် တစ်ခုချင်း နှိုင်းယှဉ်ပြီး
မတူသည့် အပိုင်းများကိုသာ delta အဖြစ် ထုတ်သည်။ delta ကို protobuf
ဖြင့် encode ပြီး browser သို့ ပို့သည်။ browser က ပြောင်းသည့် element ကို
အစားထိုးသဖြင့် စာမျက်နှာသည် အသစ် ဖြစ်လာသည်။ ဤ လမ်းကြောင်းတွင်
အလုပ်အများဆုံး အဆင့်သည် D နှင့် E ဖြစ်သည် — script တစ်ခုလုံး ပြန် run
ခြင်း။ browser သို့ ပို့သည့် အပိုင်း (H နှင့် I) သည် သေးငယ်သော်လည်း
server ၏ တွက်ချက်မှုကို မလျှော့ချပါ။

session တစ်ခုအတွင်း run နှစ်ခုကို တစ်ပြိုင်နက် မလုပ်ပါ။ event အသစ်
ရောက်လာလျှင် လက်ရှိ run ကို ရပ်ရန် တောင်းဆိုပြီး run အသစ် စတင်သည်။
ထို အပြုအမူသည် အရေးကြီးသည့် အကျိုးဆက် တစ်ခုကို ဖြစ်စေသည် —
**script ၏ အလယ်တွင် ရပ်တန့်နိုင်သည်**။ ထို့ကြောင့် ဖိုင် ရေးခြင်း၊
transaction ဖွင့်ခြင်း ကဲ့သို့သော အလုပ်များကို အာမခံချက် ရှိသည့်
နေရာတွင် မထားသင့်ပါ။ ထို အချက်သည် "run တိုင်း ဖိုင် မရေးသင့်ခြင်း" ၏
နောက်ထပ် အကြောင်းရင်း ဖြစ်သည်။

### 5.2 rerun ကို စတင်စေသည့် အကြောင်းရင်းများ

script ပြန် run ခြင်းကို widget အပြောင်းအလဲ တစ်ခုတည်းက မဖြစ်စေပါ။
အကြောင်းရင်း ငါးခု ရှိသည်။

| အကြောင်းရင်း | ဖြစ်ပေါ်သည့် အခြေအနေ |
|---|---|
| widget event | slider၊ text_input၊ button စသည်ကို သုံးသူ ပြောင်းခြင်း |
| `st.rerun()` | code ထဲမှ တမင်တကာ ပြန် run စေခြင်း |
| `st.stop()` ပြီးနောက် | run ကို ရပ်ပြီး နောက် event ကို စောင့်ခြင်း |
| code ပြောင်းခြင်း | `runOnSave` ဖွင့်ထားလျှင် ဖိုင် သိမ်းတိုင်း |
| browser ပြန်ချိတ်ခြင်း | tab ပြန်ဖွင့်ခြင်း၊ network ပြန်ရခြင်း |

`st.rerun()` သည် လက်ရှိ run ကို ချက်ချင်း ရပ်ပြီး run အသစ် တစ်ခု
စတင်သည်။ `st.stop()` သည် ကျန်သည့် code ကို မ run တော့ဘဲ ရပ်သည်။
ထို နှစ်ခုသည် exception ဖြင့် အကောင်အထည်ဖော်ထားသဖြင့်
`except Exception:` ဖြင့် ဖမ်းမိလျှင် အလုပ်မလုပ်တော့ပါ။

### 5.3 delta protocol — ဘာကို ပို့သနည်း

run တစ်ခုစီသည် element စာရင်း တစ်ခုစီ ထုတ်သည်။ Streamlit သည်
စာရင်း နှစ်ခုကို တစ်ခုချင်း နှိုင်းယှဉ်ပြီး မတူသည့် အပိုင်းကိုသာ ပို့သည်။
အောက်ပါ ဇယားသည် run နှစ်ခုကို နှိုင်းယှဉ်ထားသည်။

```text
id element   run N-1    run N      sent
-- --------- ---------- ---------- ----
0  title     Sales      Sales      no
1  markdown  Period: Q3 Period: Q4 yes
2  metric    1520       1604       yes
3  table     4 rows     4 rows     no
4  chart     4 points   4 points   no
```

**Figure 6 — element ငါးခုအနက် နှစ်ခုသာ ပြောင်းလဲသည့် delta တွက်ချက်မှု**

ပုံရှင်းလင်းချက်။ ဇယား၏ ပထမ column သည် element ၏ အစဉ်လိုက် အမှတ်
ဖြစ်သည်။ ဒုတိယ column သည် element အမျိုးအစား၊ တတိယနှင့် စတုတ္ထ
column သည် run နှစ်ခုတွင် ထို element ၏ အနှစ်သာရ ဖြစ်သည်။
နောက်ဆုံး column က "ပို့သလား" ကို ပြသည်။ `id 0` (ခေါင်းစဉ်)၊
`id 3` (ဇယား)၊ `id 4` (ဂရပ်) သည် run နှစ်ခုတွင် လုံးဝ တူသဖြင့်
မပို့ပါ။ `id 1` နှင့် `id 2` သာ ပြောင်းသဖြင့် ပို့သည်။ ဤ နည်းဖြင့်
payload သည် ငါးခုအနက် နှစ်ခုသာ ဖြစ်သည်။ သတိထားရမှာ နှိုင်းယှဉ်မှုသည်
အစဉ်လိုက် အနေအထား အပေါ် မှီခိုသည် — script ထဲတွင် element အသစ်
တစ်ခုကို အလယ်တွင် ထည့်လျှင် နောက်ပိုင်း element များ၏ အနေအထား
ပြောင်းသဖြင့် အားလုံး ပြောင်းသည်ဟု သတ်မှတ်ခံရနိုင်သည်။ ထို့ကြောင့်
`if` ဖြင့် element များ ပေါ်လိုက် ပျောက်လိုက် ဖြစ်စေခြင်းသည်
delta အရေအတွက် မြင့်တက်စေသည်။

ထို delta ၏ အရွယ်အစားကို standard library ဖြင့် တိုင်းနိုင်သည်။
အောက်ပါ code သည် run နှစ်ခုကို ဖန်တီးပြီး ပို့သည့် byte အရေအတွက်ကို
နှိုင်းယှဉ်သည်။

```python
import json


def render(period, total):
    return [
        {"id": 0, "type": "title", "body": "Sales"},
        {"id": 1, "type": "markdown", "body": f"Period: {period}"},
        {"id": 2, "type": "metric", "body": f"total {total}"},
        {"id": 3, "type": "dataframe", "body": "4 rows x 3 cols"},
        {"id": 4, "type": "line_chart", "body": "series: 4 points"},
    ]


def delta(old, new):
    return [(after["id"], "unchanged" if before == after else "replace")
            for before, after in zip(old, new)]


script_runs = 0
state = {"period": "2026-Q3"}


def script(state):
    global script_runs
    script_runs += 1
    total = 1520 if state["period"] == "2026-Q3" else 1604
    return render(state["period"], total)


old = script(state)
state["period"] = "2026-Q4"
new = script(state)

print("script runs   →", script_runs)
print("delta         →", delta(old, new))
print("forwarded     →", [d for d in delta(old, new) if d[1] != "unchanged"])
print("full bytes    →", len(json.dumps(new).encode()))
sent = [item for item, kind in zip(new, delta(old, new)) if kind[1] != "unchanged"]
print("delta bytes   →", len(json.dumps({"elements": sent}).encode()))
print("elements sent →", len(sent), "of", len(new))
# → script runs   → 2
# → delta         → [(0, 'unchanged'), (1, 'replace'), (2, 'replace'), (3, 'unchanged'), (4, 'unchanged')]
# → forwarded     → [(1, 'replace'), (2, 'replace')]
# → full bytes    → 274
# → delta bytes   → 123
# → elements sent → 2 of 5
```

output တွင် `script runs → 2` သည် အရေးအကြီးဆုံး လိုင်း ဖြစ်သည်။
event တစ်ခုအတွက် script နှစ်ကြိမ် run ခဲ့ပြီး `delta` လိုင်းက
element ငါးခုအနက် နှစ်ခုသာ ပြောင်းကြောင်း ပြသည်။ `full bytes → 274` နှင့်
`delta bytes → 123` ကို နှိုင်းယှဉ်လျှင် payload သည် ထက်ဝက်ခန့်
လျော့ကြောင်း တွေ့ရသည်။ ဤ ကိန်းဂဏန်းများသည် ဤ ဥပမာ၏ သေးငယ်သည့်
element များအတွက် ဖြစ်သည်။ ဇယား ကြီးတစ်ခု ပါဝင်လျှင် payload ၏
အများစုသည် ထို ဇယား၏ binary data ဖြစ်ပြီး delta သည် ထို ဒေတာကို
မပြောင်းလျှင် မပို့ပါ။ ထို့ကြောင့် widget တစ်ခုက ဇယားကို မထိခိုက်လျှင်
ပို့သည့် ဒေတာ ပမာဏ နည်းသည်။ သို့သော် script ကိုယ်တိုင်မူ အကြိမ်တိုင်း
run သည်သာ ဖြစ်သည် — ဤ နှစ်ခုကို ခွဲခြားမှတ်ထားခြင်းသည်
Streamlit ၏ ကုန်ကျမှု model ကို နားလည်ခြင်း ဖြစ်သည်။

### 5.4 serialization နှင့် ကုန်ကျမှု တွက်ချက်ခြင်း

Streamlit ၏ အလုပ်လုပ်ပုံတွင် serialization သည် သုံးနေရာတွင် ပါဝင်သည်။

1. **cache key အတွက် hashing** — `cache_data` လုပ်ထားသည့် function ကို
   ခေါ်တိုင်း argument များကို serialize လုပ်ပြီး hash ရသည်။ ကြီးမားသည့်
   DataFrame တစ်ခုကို argument အဖြစ် ပေးလျှင် run တိုင်း ထို ဒေတာကို
   hash လုပ်ရသဖြင့် cache ၏ အကျိုးကျေးဇူး လျော့သည်။ ဤ အချက်သည်
   အခန်း 4.5 ၏ "argument မပါသည့် function" ပုံစံကို အကြံပြုရသည့်
   အကြောင်းရင်း ဖြစ်သည်။
2. **cache ရလဒ် မိတ္တူ ဖန်တီးခြင်း** — `cache_data` သည် သိမ်းထားသည့်
   ရလဒ်ကို serialize လုပ်ပြီး ခေါ်သူတိုင်းအတွက် မိတ္တူ အသစ် ပြန်ပေးသည်
   (အခန်း 4.3 ၏ `rows in copy → 3` လိုင်း)။ မိတ္တူ ဖန်တီးခြင်းသည်
   ဒေတာ အရွယ်အစားနှင့် အချိုးကျ ကုန်ကျသည်။
3. **browser သို့ ပို့သည့် delta encode လုပ်ခြင်း** — element များကို
   protobuf message အဖြစ် ပြောင်းသည်။ ဇယားနှင့် DataFrame များအတွက်
   column အလိုက် binary format (Arrow) ကို သုံးသဖြင့် row တစ်ခုချင်း
   JSON ပြောင်းခြင်းထက် သိသိသာသာ သေးငယ်သည်။

ဤ သုံးခုကို သိထားလျှင် "app သည် ဘာကြောင့် နှေးသနည်း" ဟူသည့်
မေးခွန်းကို ခွဲခြမ်းနိုင်သည်။ အဖြေသည် အမြဲတမ်း တစ်နေရာတည်းတွင်
မရှိပါ။

| လက္ခဏာ | ဖြစ်နိုင်သည့် အကြောင်းရင်း | စစ်ဆေးရန် |
|---|---|---|
| widget ရွှေ့တိုင်း နှေး | script run တိုင်း ကြာသည့် အလုပ် ရှိ | `print` ဖြင့် အဆင့်တိုင်း အမှတ်အသား ထည့်ခြင်း |
| ပထမ run သာ နှေး | ဒေတာ ဖတ်ခြင်း၊ model training | cache ထည့်ခြင်း |
| run တိုင်း နှေး၊ တွက်ချက်မှု မရှိ | cache ၏ မိတ္တူ ဖန်တီးမှု ကြီးခြင်း | ပြန်ပေးသည့် ဒေတာ လျှော့ခြင်း |
| element များ များလွန်း | row တစ်ခုချင်း `st.write` | `st.dataframe` တစ်ခုတည်း သုံးခြင်း |

traceback နှင့် ပတ်သက်၍ အချက် တစ်ခု ရှိသည်။ script ထဲတွင် exception
ဖြစ်လျှင် browser နှင့် terminal နှစ်နေရာစလုံးတွင် traceback ပေါ်လာသည်။
traceback ၏ လိုင်းနံပါတ်သည် သင့် script ၏ လိုင်းနံပါတ် ဖြစ်ပြီး
Streamlit ၏ အတွင်းပိုင်း frame များသည် အောက်တွင် ဆက်လက် ပါဝင်နိုင်သည်။
ထို့ကြောင့် အမှား ရှာရာတွင် သင့် ဖိုင် အမည် ပါသည့် frame ကို ရှာရသည်။

### 5.5 Streamlit သည် မှန်ကန်သည့် ကိရိယာ မဟုတ်သည့် အခြေအနေများ

Streamlit သည် "ဒေတာ app" အတွက် ကောင်းသည်။ သို့သော် အောက်ပါ
လိုအပ်ချက်များ ရှိလျှင် အခြား ကိရိယာ ရွေးချယ်သင့်သည်။

| လိုအပ်ချက် | Streamlit ၏ အားနည်းချက် | သင့်တင့်သည့် ချဉ်းကပ်မှု |
|---|---|---|
| REST API (JSON ပြန်ပေးရန်) | route မရှိ၊ UI အတွက် ဖြစ်သည် | Flask သို့မဟုတ် FastAPI |
| သုံးသူ အကောင့်၊ အခန်းကဏ္ဍ၊ ခွင့်ပြုချက် | built-in မပါ | Flask + auth library |
| မိနစ် များစွာ ကြာသည့် background job | run ကို ရပ်နိုင်သည် | job queue + worker |
| အနုစိတ် UI (drag-drop၊ custom widget) | ကန့်သတ်ထားသည် | React/Vue + API |
| များပြားသည့် သုံးသူ အတွက် ကုန်ကျမှု ထိန်းချုပ်မှု | session တစ်ခုစီ script run | worker + cache layer |
| SEO လိုအပ်သည့် အများပြည်သူ စာမျက်နှာ | JavaScript ဖြင့် render | static site / SSR |

ဤ ဇယား၏ အနှစ်သာရမှာ Streamlit သည် "ဒေတာ ပြသခြင်း" နှင့်
"parameter စမ်းသပ်ခြင်း" အတွက် အကောင်းဆုံး ဖြစ်ပြီး "စနစ် တစ်ခုလုံး၏
အစိတ်အပိုင်း" အဖြစ် တည်ဆောက်ရန် မသင့်တင့်ခြင်း ဖြစ်သည်။
ထို အခြေအနေများတွင် Streamlit ကို prototype အဖြစ် သုံးပြီး နောက်ပိုင်း
Flask API သို့ ရွှေ့ခြင်းသည် လက်တွေ့ကျသည့် လမ်းကြောင်း ဖြစ်သည်။
module 13 တွင် ရေးခဲ့သည့် Flask app သည် ထို ရွှေ့ပြောင်းမှု၏
အခြေခံ ဖြစ်သည်။

### 5.6 ထုတ်လုပ်မှု ပုံစံ တစ်ခု

အောက်ပါ အစီအစဉ်သည် ဒေတာ app တစ်ခုကို ထုတ်လုပ်မှုတွင် ထားသည့်
ပုံစံ ဖြစ်သည်။ အဆင့်တိုင်းသည် ဤ module တွင် လေ့လာခဲ့သည့် အချက်တစ်ခုကို
အသုံးချသည်။

1. **ဒေတာ ဖတ်ခြင်းကို `cache_data(ttl=...)` ဖြင့် ကာကွယ်ခြင်း** —
   ဒေတာ ရင်းမြစ် ပြောင်းလဲမှုကို မိနစ် အနည်းငယ်အတွင်း လိုက်နိုင်ရန်
   `ttl` သတ်မှတ်သည်။
2. **model နှင့် connection ကို `cache_resource` ဖြင့် တစ်ကြိမ်သာ
   ဖန်တီးခြင်း** — ၎င်းတို့သည် process တစ်ခုလုံးအတွက် မျှဝေသဖြင့်
   memory ကို ထိန်းနိုင်သည်။
3. **သုံးသူ သီးသန့် တန်ဖိုးကို `st.session_state` တွင်သာ ထားခြင်း** —
   token၊ ရွေးချယ်ထားသည့် filter ကဲ့သို့သော အရာများ။
4. **run တိုင်း ဖိုင် မရေးခြင်း** — ရေးရန် လိုအပ်လျှင် button တစ်ခုနှင့်
   တွဲပြီး တစ်ကြိမ်သာ ရေးသည်။
5. **ဗားရှင်း သတ်မှတ်ခြင်း** — `requirements.txt` တွင် `streamlit==...` ဟု
   ဗားရှင်း ချုပ်ထားခြင်းဖြင့် upgrade တစ်ခုက app ကို မပျက်စေရန်
   ကာကွယ်သည်။
6. **အမှား များကို `logging` ဖြင့် မှတ်တမ်းတင်ခြင်း** — `print` သည်
   server ပေါ်တွင် ပျောက်ကွယ်နိုင်သည်။

## 6. နှိုင်းယှဉ်ဇယား

### 6.1 Flask နှင့် Streamlit

| အချက် | Flask | Streamlit |
|---|---|---|
| စတင်သည့် နေရာ | route တစ်ခုစီ function တစ်ခု | script တစ်ခုတည်း |
| Run ပုံစံ | request လာမှ သက်ဆိုင်ရာ function | widget ပြောင်းတိုင်း script တစ်ခုလုံး |
| UI ဖန်တီးခြင်း | HTML template ကို ကိုယ်တိုင် ရေးသည် | `st.write`၊ `st.slider` စသည်ဖြင့် ရေးသည် |
| State | request တစ်ခုစီ သီးခြား | `st.session_state` တွင် ကျန်သည် |
| ပြန်ပေးသည့် အရာ | HTML သို့မဟုတ် JSON | delta (element အပြောင်းအလဲ) |
| Widget တန်ဖိုး | `request.args`/`request.form` မှ ဖတ်သည် | widget ၏ ပြန်ပေးသည့် တန်ဖိုး |
| cache | ကိုယ်တိုင် တည်ဆောက်ရသည် | `@st.cache_data`၊ `@st.cache_resource` |
| အဓိက အသုံး | REST API၊ ရိုးရာ web app | ဒေတာ dashboard၊ model demo |
| Run command | `flask run` | `streamlit run app.py` |
| စမ်းသပ်ခြင်း | route function ကို တိုက်ရိုက် ခေါ်နိုင် | logic ကို pure function အဖြစ် ခွဲရသည် |

နောက်ဆုံး အတန်းသည် ဤ module ၏ lab နှင့် တိုက်ရိုက် ဆက်စပ်သည်။
Streamlit ၏ widget သည် browser နှင့် ချိတ်ထားသဖြင့် တိုက်ရိုက်
စမ်းသပ်ရန် ခက်သည်။ ထို့ကြောင့် တွက်ချက်သည့် logic ကို
`clamp_slider`၊ `selectbox`၊ `load_rows` ကဲ့သို့သော pure function များအဖြစ်
ခွဲထုတ်ပြီး စမ်းသပ်ခြင်းသည် စံဖြစ်သည်။

### 6.2 ရလဒ် ထိန်းသိမ်းသည့် နေရာ သုံးခု

| နေရာ | သက်တမ်း | ဘယ်သူ မြင်နိုင်သနည်း | သင့်တင့်သည့် အရာ |
|---|---|---|---|
| local variable | run တစ်ခု | ထို run သာ | အလယ်တန်ဖိုး၊ ရေတွက် |
| `st.session_state` | session တစ်ခု | browser တစ်ခု | သုံးသူ ရွေးချယ်မှု၊ token |
| `st.cache_data` / `cache_resource` | process တစ်ခု | session အားလုံး | ဒေတာ၊ model၊ connection |

ဤ ဇယားသည် "တန်ဖိုး တစ်ခုကို ဘယ်နေရာတွင် ထားရမည်" ဟူသည့်
မေးခွန်းကို တစ်ခါတည်း ဖြေသည်။ မှားသည့် နေရာတွင် ထားလျှင်
အမှား နှစ်မျိုး ဖြစ်နိုင်သည် — လိုသည်ထက် ပိုကြာခြင်း သို့မဟုတ်
သုံးသူ ဒေတာကို cache ထဲ ထည့်မိခြင်း (လုံခြုံရေး)။

## 7. မည်သည့် အဆင့်ကို ဘယ်အချိန် သုံးရမည်

- **Beginner အဆင့်သာ လိုသည့် အခြေအနေ** — မိမိ ကိုယ်တိုင် အတွက်
  parameter တစ်ခု စမ်းသပ်သည့် app။ widget တစ်ခု၊ `st.write` တစ်ခုဖြင့်
  လုံလောက်သည်။ state နှင့် cache မလိုအပ်ပါ။
- **Core အဆင့် လိုသည့် အခြေအနေ** — အခြားသူ သုံးမည့် dashboard။
  input များစွာ၊ layout ခွဲခြင်း၊ ဇယားနှင့် ဂရပ် ပြခြင်း လိုအပ်သည်။
  cache မပါဘဲ စတင်နိုင်သည်။
- **Advanced အဆင့် လိုသည့် အခြေအနေ** — ဒေတာ ဖတ်ခြင်း သို့မဟုတ်
  model training ပါဝင်သည့် app။ ဤအဆင့်တွင် cache နှင့်
  `session_state` မပါလျှင် app သည် အသုံးမပြုနိုင်လောက်အောင် နှေးသည်။
- **Expert အဆင့် လိုသည့် အခြေအနေ** — သုံးသူ များသည့်၊ ဒေတာ ကြီးသည့်
  သို့မဟုတ် လုံခြုံရေး လိုအပ်သည့် app။ ဤအဆင့်တွင် "Streamlit သည်
  မှန်ကန်သည့် ကိရိယာ ဖြစ်ပါသလား" ဟူသည့် မေးခွန်းကို မေးရသည်။

လက်တွေ့ စည်းမျဉ်း တစ်ခု — **ပထမ run နှင့် ဒုတိယ run ၏ အချိန်ကွာခြားချက်
ကို ခံစားနိုင်လျှင် cache လိုအပ်သည်**။ ခံစားနိုင်ခြင်း မရှိလျှင် cache
ထည့်ခြင်းသည် ရှုပ်ထွေးမှုကို မလိုအပ်ဘဲ တိုးစေသည်။

## 8. အမှားများနှင့် သတိပြုရန်

- **`python3 app.py` ဖြင့် run ခြင်း** — ဘာမျှ မပေါ်ပါ။ `streamlit run app.py`
  ကို သုံးရမည်။
- **Global variable ကို state အဖြစ် သုံးခြင်း** — `count = 0` ကို script
  အပေါ်တွင် ထားပြီး `count += 1` လုပ်လျှင် run တိုင်း 0 မှ ပြန်စသည်။
  state လိုလျှင် `st.session_state["count"]` ကို သုံးရမည်။
- **Run တိုင်း ဖိုင် ရေးခြင်း** — `df.to_csv(...)` ကဲ့သို့ လိုင်းသည်
  widget တစ်ခု ရွှေ့တိုင်း disk ရေးသည်။ ရလဒ်ကို cache လုပ်ခြင်း
  သို့မဟုတ် button တစ်ခုနှင့် တွဲခြင်းဖြင့် ရှောင်ရမည်။
- **Cache ထဲတွင် ခေါ်သည့် function ကို မသန့်ရှင်းခြင်း** — cache လုပ်ထားသည့်
  function သည် argument အပေါ် သာ မှီခိုရမည်။ ပြင်ပ ဖိုင် သို့မဟုတ် အချိန်ကို
  ဖတ်လျှင် ရလဒ် ဟောင်းကို ပြန်ရနိုင်သည်။
- **`cache_data` နှင့် `cache_resource` ကို ရောထွေးခြင်း** — ရလဒ် တန်ဖိုးအတွက်
  ပထမ၊ object တစ်ခုအတွက် ဒုတိယ။ မှားလျှင် pickle အမှား သို့မဟုတ်
  object မိတ္တူ ပြဿနာ ဖြစ်သည်။
- **`st.file_uploader` ၏ ဖိုင်ကို နှစ်ကြိမ် ဖတ်ခြင်း** — ပထမ ဖတ်ပြီးနောက်
  position သည် အဆုံးတွင် ရှိသည်။ ထပ်ဖတ်လိုလျှင် `uploaded_file.seek(0)`
  ကို ခေါ်ရမည်။
- **`st.write(df)` နှင့် `st.dataframe(df)` ကို ရောထွေးခြင်း** — နှစ်ခုလုံး
  ဇယား ပြသည်။ `st.dataframe` သည် အပြင်အဆင် ပို၍ ထိန်းနိုင်သည်။
- **loop ထဲတွင် element များ များလွန်း ထုတ်ခြင်း** — row တစ်ခုချင်း
  `st.write` လုပ်လျှင် delta နှင့် စာမျက်နှာ နှစ်ခုစလုံး ကြီးလာသည်။
  `st.dataframe` တစ်ခုတည်းဖြင့် ပြရမည်။

## 9. ကိုယ်တိုင် စစ်ဆေးရန် မေးခွန်း

1. **(Beginner)** Streamlit တွင် route ကို ဘယ်လို သတ်မှတ်သနည်း။
   မသတ်မှတ်ပါ။ script တစ်ခုတည်းကို အပေါ်မှ အောက်သို့ run သည်။
2. **(Beginner)** widget တစ်ခု ရွှေ့လိုက်လျှင် ဘာဖြစ်သနည်း။
   script တစ်ခုလုံး အစမှ ပြန် run ပြီး widget သည် တန်ဖိုး အသစ် ပြန်ပေးသည်။
3. **(Core)** `st.text_input` နှင့် `st.slider` ၏ ပြန်ပေးသည့် အမျိုးအစား
   ကွာခြားချက်ကို ပြောပါ။ ပထမသည် `str` (မရိုက်ရသေးလျှင် `""`)၊
   ဒုတိယသည် `int` သို့မဟုတ် `float`။
4. **(Core)** `with left:` block က ဘာကို ထိန်းချုပ်သနည်း။
   ထို block ထဲရှိ element များ ဘယ်ဘက် ကော်လံတွင် ပေါ်သည်ကို ထိန်းချုပ်သည်။
5. **(Core)** `st.file_uploader` မှ ရသည့် object ကို နှစ်ကြိမ် ဖတ်လိုလျှင်
   ဘာလုပ်ရမည်နည်း။ `seek(0)` ခေါ်ရသည်။
6. **(Advanced)** `@st.cache_data` က ဘာကို ကာကွယ်သနည်း။
   argument တူညီသည့် function ကို ထပ်ခေါ်ခြင်းမှ ကာကွယ်သည်။
7. **(Advanced)** run တစ်ကြိမ်နှင့် တစ်ကြိမ် ကျန်နေရန် လိုသည့် တန်ဖိုးကို
   ဘယ်တွင် သိမ်းသနည်း။ `st.session_state` တွင် သိမ်းသည်။
8. **(Advanced)** `cache_data` နှင့် `cache_resource` ၏ အဓိက ကွာခြားချက်ကို
   ပြောပါ။ ပထမသည် ရလဒ် မိတ္တူ ပြန်ပေးသည်၊ ဒုတိယသည် object တူ ပြန်ပေးသည်။
9. **(Expert)** browser သို့ ပို့သည့် ဒေတာ လျော့သော်လည်း app နှေးနေလျှင်
   အကြောင်းရင်း ဘာဖြစ်နိုင်သနည်း။ script ကိုယ်တိုင် run တိုင်း ကြာနေခြင်း
   ဖြစ်သည် — cache သို့မဟုတ် အလုပ်ကို ခွဲထုတ်ခြင်း လိုအပ်သည်။
10. **(Expert)** Streamlit သည် မည်သည့် အခြေအနေတွင် မှားသည့် ကိရိယာ
    ဖြစ်သနည်း။ REST API၊ အကောင့် စနစ်၊ ကြာမြင့်သည့် background job၊
    အနုစိတ် UI လိုအပ်သည့် အခြေအနေများတွင် ဖြစ်သည်။

ဤအခြေခံများ ရရှိပြီးနောက် `exercise.md` ရှိ လေ့ကျင့်ခန်း ၆ ခုကို
`lab.py` နှင့် နှိုင်းယှဉ်ပြီး ကိုယ်တိုင် ရေးကြည့်ရန် အကြံပြုသည်။
`lab.py` သည် Streamlit မပါဘဲ widget logic ကို pure function အဖြစ်
စမ်းသပ်သည်။

## 10. အနှစ်ချုပ်

- Streamlit app သည် `page = f(widget state)` နှင့် တူသည်။ widget တစ်ခု
  ပြောင်းတိုင်း script သည် အပေါ်မှ အောက်သို့ အစမှ ပြန် run သည်။
- widget တိုင်းသည် တန်ဖိုး ပြန်ပေးသည်။ `button` သည် event တစ်ခု
  (တစ်ကြိမ်သာ `True`) ဖြစ်ပြီး `checkbox` သည် state တစ်ခု ဖြစ်သည်။
- layout သည် element များကို container (`sidebar`၊ `main`၊ `col-N`) သို့
  ခွဲထားသည်။ `path` သည် ထို နေရာကို မှတ်ထားသည်။
- run များအကြား တန်ဖိုး ထိန်းရန် `st.session_state`၊ ထပ်တူ တွက်ချက်မှု
  ရှောင်ရန် `@st.cache_data` (ရလဒ်) နှင့် `@st.cache_resource` (object)။
- runtime သည် script ကို thread တစ်ခုတွင် run ပြီး element စာရင်းကို
  delta အဖြစ် browser သို့ ပို့သည်။ ပို့သည့် ဒေတာ လျော့သော်လည်း
  server ၏ တွက်ချက်မှု မလျော့ပါ။
- ဒေတာ dashboard နှင့် model demo အတွက် Streamlit သည် အကောင်းဆုံး
  ဖြစ်သည်။ စနစ် တစ်ခုလုံး၏ အစိတ်အပိုင်းအဖြစ် မသင့်တင့်ပါ။
