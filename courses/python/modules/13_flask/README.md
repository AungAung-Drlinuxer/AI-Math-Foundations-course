# Module 13 — Flask ဖြင့် Web Application ရေးသားခြင်း

## ဤ module က ဘာကို ဖုံးလွှမ်းသည်

Python function တစ်ခုကို browser မှ ခေါ်နိုင်ရန် လိုအပ်သည့် အလွှာများကို
Flask ဖြင့် ဖော်ပြသည်။ request တစ်ခု ရောက်လာသည့် အချိန်မှ response ပြန်သည့်
အချိန်အထိ ဖြစ်ပေါ်သည့် အဆင့်များ၊ route ဇယား၏ ဆုံးဖြတ်ချက်၊ GET နှင့် POST
ကို ခွဲခြားခြင်း၊ Jinja2 template ဖြင့် HTML ထုတ်ခြင်း၊ `jsonify` ဖြင့်
JSON API ဖန်တီးခြင်းတို့ ပါဝင်သည်။

## လုပ်နိုင်လာမည့် အရာများ

- `app = Flask(__name__)` နှင့် `@app.route` ဖြင့် endpoint တစ်ခု
  ဖန်တီးနိုင်မည်။
- `request.form` နှင့် `request.json` မှ အချက်အလက် ဖတ်ပြီး GET/POST
  ကို ခွဲခြားနိုင်မည်။
- `<int:item_id>` ကဲ့သို့ variable rule ဖြင့် URL အပိုင်းကို parameter
  အဖြစ် လက်ခံနိုင်မည်။
- `render_template` နှင့် `{{ }}`၊ `{% %}` ဖြင့် HTML ကို ဒေတာနှင့်
  ပေါင်းစပ်နိုင်မည်။
- `jsonify` နှင့် status code (200/201/400/404/405) ကို တွဲဖက် အသုံးပြုနိုင်မည်။
- Framework မပါဘဲ route logic ကို pure function အဖြစ် ခွဲထုတ်ပြီး
  စမ်းသပ်နိုင်မည်။

## သင်ခန်းစာ စာရင်း

1. ပြဿနာ — script တစ်ခုကို browser မှ ခေါ်လိုလျှင် ဘာလိုအပ်သနည်း။
2. Flask နှင့် WSGI — `app = Flask(__name__)` ၏ အဓိပ္ပာယ်။
3. Route ဇယား၏ ဆုံးဖြတ်ချက် — 404၊ 405၊ variable converter။
4. GET နှင့် POST — `request.method`၊ `request.form`။
5. Jinja2 — `render_template`၊ `{{ }}`၊ `{% %}`၊ `{# #}`။
6. JSON API — `jsonify`၊ status code၊ CRUD endpoint လေးခု။
7. အမှားများ — debug server၊ float နှင့် `<int:...>`၊ ဖိုင် အမည် ထိပ်တိုက်မှု။

## ဖိုင်တစ်ခုစီ၏ အခန်းကဏ္ဍ

| ဖိုင် | အခန်းကဏ္ဍ |
|---|---|
| `README.md` | module ၏ ရည်မှန်းချက်၊ သင်ခန်းစာ စာရင်း၊ run နည်း |
| `explanation.md` | အယူအဆ ရှင်းလင်းချက်၊ မူရင်း Flask code ကို လိုင်းအလိုက် ရှင်းပြချက်၊ ပုံ ၅ ခု |
| `exercise.md` | လေ့ကျင့်ခန်း ၆ ခု၏ လိုအပ်ချက် |
| `solution.md` | လေ့ကျင့်ခန်း ၆ ခု၏ code၊ ရှင်းလင်းချက်၊ မျှော်လင့်ရလဒ် |
| `lab.py` | stdlib သာ ဖြင့် route logic ကို စမ်းသပ်သည့် အလိုအလျောက် စစ်ဆေးမှု |

## Run လုပ်ခြင်း

```text
python3 modules/13_flask/lab.py
# → [PASS] All 6/6 exercises passed successfully.
```

`lab.py` သည် Flask ကို မခေါ်ပါ။ ထို့ကြောင့် `pip install flask` မလုပ်ထားလည်း
run နိုင်သည်။ explanation.md ထဲရှိ Flask code များကို run ရန်မူ
`pip install flask` လိုအပ်သည်။

## လိုအပ်သည့် ဗားရှင်း

Python 3.10 အထက်။ `lab.py` တွင် package အပို မလိုအပ်ပါ။
