# Module 13 — Flask ဖြင့် Web Application ရေးသားခြင်း

## 0. ဤ module ကို မည်သို့ ဖတ်ရမည်

ဤ module သည် Python function တစ်ခုကို browser မှ ခေါ်နိုင်ရန် လိုအပ်သည့် အလွှာများကို
Flask ဖြင့် ဖော်ပြသည်။ အစီအစဉ်ကို အဆင့် လေးဆင့် ခွဲထားသည်။ အဆင့်တစ်ခုစီသည်
ရှေ့အဆင့်၏ ဗဟုသုတကို အသုံးပြုပြီး အသစ်ထပ်သည့် အကြောင်းအရာကိုသာ ထည့်သည်။
ပထမဆုံး အကြိမ် ဖတ်လျှင် အဆင့် ၁ နှင့် အဆင့် ၂ ကို အပြည့်ဖတ်ပြီး၊ ကျန်အဆင့်များကို
ခေါင်းစဉ်များ ကြည့်ပြီး လိုသည့်အခါ ပြန်ဖတ်နိုင်သည်။ ဒုတိယ အကြိမ် ဖတ်လျှင်
အဆင့် ၃ နှင့် ၄ ကို အဓိက ထားရန် သင့်တော်သည်။

| အဆင့် | အခန်း | ရည်မှန်းချက် | လိုအပ်သည့် အခြေခံ |
|---|---|---|---|
| 1 — Beginner | အခန်း ၂ | request ဆိုသည်မှာ စာသားတစ်စောင် ဖြစ်ကြောင်း၊ path တစ်ခုကို function တစ်ခုနှင့် ချိတ်ကြောင်း နားလည်ရန် | မရှိ |
| 2 — Core | အခန်း ၃ | route၊ method၊ body ဖတ်ခြင်း၊ template၊ JSON ပြန်ပေးခြင်းကို လက်တွေ့ ရေးနိုင်ရန် | function၊ dict၊ string |
| 3 — Advanced | အခန်း ၄ | status code၊ error handler၊ 404/405 ခွဲခြားခြင်း၊ `url_for`၊ static file၊ request lifecycle | အခန်း ၃ |
| 4 — Expert | အခန်း ၅ | WSGI callable၊ context local၊ routing table၊ dev server ၏ thread model၊ production စဉ်းစားချက် | အခန်း ၄ |

ဤ module ၏ code များကို `~/.local/bin/python3.12` ဖြင့် run ပြီး ရရှိသည့် output ကို
`# →` comment အဖြစ် ထည့်ထားသည်။ Flask ကို မထည့်သွင်းရသေးသည့် စက်တွင်လည်း
ဖတ်ရှုနိုင်ရန် Flask ကို import လုပ်သည့် နေရာတိုင်းကို `try`/`except ImportError`
ဖြင့် ကာထားသည်။ Flask မရှိလျှင် ထို block သည် သတိပေးစာသား ပုံနှိပ်ပြီး ကျန်အပိုင်းကို
စမ်းသပ်နိုင်သည့် pure function ဖြင့် ဆက်လက် ပြသသည်။

## 1. ပြဿနာ — ရိုးရိုး Python script ကို browser မှ ခေါ်လိုလျှင်

`python3 app.py` ဖြင့် run သည့် script တစ်ခုသည် standard input မှ စာသား ဖတ်ပြီး
standard output သို့ ရလဒ် ရေးသည်။ browser တစ်ခုမှ ထို script သို့ တိုက်ရိုက်
မခေါ်နိုင်ပါ။ browser သည် HTTP စာသား (request line၊ header၊ body) ကို socket
ပေါ်တွင် ပို့ပြီး HTTP စာသား (status line၊ header၊ body) ကို ပြန်လည် မျှော်လင့်သည်။
ထို့ကြောင့် လိုအပ်သည်မှာ —

1. socket ဖွင့်ခြင်း၊ ချိတ်ဆက်မှု လက်ခံခြင်း၊ HTTP စာသား ခွဲခြမ်းဖတ်ခြင်း။
2. path နှင့် method အလိုက် မည်သည့် function ကို ခေါ်မည် ဆုံးဖြတ်ခြင်း။
3. ရလဒ်ကို status code နှင့် header ပါသည့် HTTP response အဖြစ် ပြန်ရေးခြင်း။

ပထမနှင့် တတိယအချက်ကို framework က တာဝန်ယူသည်။ ဒုတိယအချက်သည် application
၏ အလုပ်ဖြစ်ပြီး ထို အလုပ်ကို **route** ဟု ခေါ်သည်။ Flask သည် ထို အလုပ်ကို
decorator တစ်ခုဖြင့် ဖော်ပြရန် ခွင့်ပြုသည်။

အချက်နှစ်ချက် ထပ်ဖြည့်ရန် လိုသည်။ ပထမ — စာသားကို socket မှ ဖတ်သည့် အလွှာနှင့်
application ကြားတွင် စံတစ်ခု လိုသည်။ ထို စံကို **WSGI** (Web Server Gateway
Interface) ဟု ခေါ်သည်။ WSGI ရှိသဖြင့် gunicorn၊ uWSGI၊ waitress ကဲ့သို့ server
များသည် Flask၊ Django၊ Bottle ကဲ့သို့ framework များကို မခွဲခြားဘဲ ခေါ်နိုင်သည်။
ဒုတိယ — request တစ်ခုလာတိုင်း လုပ်ဆောင်ရမည့် အဆင့်များသည် အစီအစဉ်တကျ
ရှိရသည်။ ထို အစီအစဉ်ကို **request lifecycle** ဟု ခေါ်ပြီး အခန်း ၄ တွင် အသေးစိတ်
ဖတ်ရှုမည်။

Flask သည် HTTP စာသားကို ကိုယ်တိုင် မဖတ်ပါ။ ထို အလုပ်ကို WSGI server က
လုပ်ပြီး ရလဒ်ကို Python `dict` တစ်ခု (`environ`) အဖြစ် ပြောင်းပေးသည်။ Flask သည်
`environ` ထဲမှ `REQUEST_METHOD` နှင့် `PATH_INFO` ကို ယူပြီး route ဇယားနှင့်
နှိုင်းယှဉ်သည်။ ထို့ကြောင့် Flask ၏ အလုပ်သည် "text ဖတ်ခြင်း" မဟုတ်၊
"dict ထဲမှ တန်ဖိုးများကို ဆုံးဖြတ်ခြင်း" ဖြစ်သည်။ ဤအချက်ကို နားလည်ထားလျှင်
အောက်အဆင့်များတွင် ဖြစ်ပေါ်သည့် အမှား အများစု၏ အကြောင်းရင်းကို ရှာနိုင်သည်။

## 2. အဆင့် ၁ — Beginner: request တစ်ခုဆိုသည်မှာ စာသားတစ်စောင်

### 2.1 browser က ပို့သည့် စာသား

browser ၏ address bar တွင် `http://example.test/items?limit=2` ရိုက်ထည့်လျှင်
browser သည် အောက်ပါ စာသားကို TCP socket ပေါ်တွင် ရေးထုတ်သည်။ `\r\n` သည်
စာလုံးတစ်လုံးချင်းစီ အဆုံးသတ်သည့် အမှတ်အသား ဖြစ်သည်။

```text
GET /items?limit=2 HTTP/1.1\r\n
Host: example.test\r\n
User-Agent: curl/8.5.0\r\n
Accept: */*\r\n
\r\n
```

ပထမလိုင်းကို **request line** ဟု ခေါ်သည်။ အပိုင်း သုံးပိုင်း ပါသည် — method
(`GET`)၊ target (`/items?limit=2`) နှင့် protocol ဗားရှင်း (`HTTP/1.1`)။
target ကို ထပ်ခွဲလျှင် `?` ၏ ရှေ့သည် path (`/items`) ဖြစ်ပြီး နောက်သည်
**query string** (`limit=2`) ဖြစ်သည်။ ကျန်လိုင်းများသည် **header** ဖြစ်သည် —
key၊ colon၊ value ပုံစံ ဖြစ်သည်။ လိုင်းအလွတ်တစ်လိုင်း (`\r\n` နှစ်ခု ဆက်တွဲ)
သည် header အဆုံးသတ်ကြောင်း ပြသည်။ ထို လိုင်းအလွတ်နောက်တွင် **body** ရှိသည်။
GET request တွင် body မရှိသဖြင့် ဤနေရာတွင် ဘာမျှ မပါပါ။

server က ပြန်ပေးသည့် စာသားသည် ပုံစံတူ ဖြစ်သည်။

```text
HTTP/1.1 200 OK\r\n
Content-Type: text/html; charset=utf-8\r\n
Content-Length: 17\r\n
\r\n
Welcome to the index page
```

ပထမလိုင်းသည် **status line** ဖြစ်သည်။ `200` သည် status code ဖြစ်ပြီး `OK` သည်
၎င်း၏ အမည် ဖြစ်သည်။ `Content-Type` သည် body သည် ဘယ်အမျိုးအစား ဖြစ်ကြောင်း
client ကို ပြောသည်။ `Content-Length` သည် body ၏ byte အရေအတွက် ဖြစ်သည်။
client သည် ထို ဂဏန်းအတိုင်း byte ဖတ်ပြီး ရပ်သည်။ ထို့ကြောင့် ဂဏန်း မှားလျှင်
browser သည် ဆက်စောင့်နေသည် သို့မဟုတ် body ကို ဖြတ်တောက်သည်။

### 2.2 စိတ်ကူးပုံ — ဇယားတစ်ခု၊ function တစ်ခု

အရိုးရှင်းဆုံး စိတ်ကူးပုံမှာ အောက်ပါအတိုင်း ဖြစ်သည်။ ဇယားတစ်ခု ရှိသည်။ ဇယား၏
key သည် (method, path) ဖြစ်ပြီး value သည် ပြန်ပေးရမည့် စာသား ဖြစ်သည်။
request တစ်ခု လာလျှင် key ကို ရှာပြီး value ကို ပြန်ပေးသည်။ မတွေ့လျှင် 404
ပြန်ပေးသည်။ Flask ၏ `@app.route` သည် ဤဇယားကို တည်ဆောက်ပေးသည့်
အလုပ်သာ ဖြစ်သည်။

```python
ROUTES = {("GET", "/"): "home page", ("GET", "/about"): "about page"}

def handle(method, path):
    key = (method, path)
    body = ROUTES.get(key)
    print(" key =", key, "| hit:", key in ROUTES)
    if body is None:
        return 404, "not found"
    return 200, body

for method, path in [("GET", "/"), ("GET", "/about"),
                      ("GET", "/missing"), ("POST", "/")]:
    status, body = handle(method, path)
    print(" ->", status, repr(body))
# → key = ('GET', '/') | hit: True
# → -> 200 'home page'
# → key = ('GET', '/about') | hit: True
# → -> 200 'about page'
# → key = ('GET', '/missing') | hit: False
# → -> 404 'not found'
# → key = ('POST', '/') | hit: False
# → -> 404 'not found'
```

ဤဥပမာတွင် request တစ်ခုစီ၏ အဆင့်များကို လိုင်းတစ်လိုင်းချင်း ကြည့်နိုင်သည်။
ပထမ request ၏ key သည် `('GET', '/')` ဖြစ်ပြီး ဇယားထဲ ရှိသဖြင့် `200` နှင့်
`'home page'` ရသည်။ ဒုတိယ request လည်း အလားတူ ဖြစ်သည်။ တတိယ request ၏
path သည် ဇယားထဲ မပါသဖြင့် `404` ဖြစ်သည်။ စတုတ္ထ request ၏ path သည် `/`
ဖြစ်သော်လည်း method သည် `POST` ဖြစ်သဖြင့် key မကိုက်ညီပါ။ ဤဥပမာတွင်
`POST /` သည် 404 ဖြစ်သည်။ Flask ကမူ path ရှိပြီး method မကိုက်ညီကြောင်း
သိသဖြင့် 405 ပြန်ပေးသည်။ ထို ကွာခြားချက်ကို အခန်း ၄ တွင် ပြန်လည် ရှင်းလင်းမည်။

### 2.3 ပထမအပတ် မှားတတ်သည့် အမှား သုံးမျိုး

**ပထမ — path ရှေ့တွင် `/` မထည့်ခြင်း။** `@app.route("index")` ဟု ရေးလျှင်
Flask သည် ထို rule ကို လက်မခံဘဲ `ValueError` ဖြင့် ရပ်သည်။ URL တွင် အမြဲ
`/` ဖြင့် စသည်။ `@app.route("/index")` သည် မှန်ကန်သည်။

**ဒုတိယ — method ကို မသတ်မှတ်ခြင်း။** `methods` ကို မပေးလျှင် ထို route သည်
GET သာ လက်ခံသည်။ HTML form က POST ဖြင့် ပို့လျှင် 405 ရသည်။ ဤအမှားသည်
အဖြစ်အများဆုံး အမှား ဖြစ်သည်။

**တတိယ — key ၏ အစီအစဉ် မှားခြင်း။** ဇယားကို `("GET", "/")` ဖြင့် ဆောက်ပြီး
ရှာသည့်အခါ `("/", "GET")` ဖြင့် ရှာလျှင် ဘယ်တော့မှ မတွေ့ပါ။ tuple နှစ်ခုသည်
အစီအစဉ် မတူလျှင် မတူညီသည့် key ဖြစ်သည်။

```python
WRONG = {("/", "GET"): "home page"}
print(("GET", "/") in WRONG)
# → False
print(("/", "GET") in WRONG)
# → True
```

ဤ သုံးမျိုးသည် စာလုံးအမှား မဟုတ်ပါ။ စည်းမျဉ်းကို မသိခြင်းကြောင့် ဖြစ်သည်။
ထို့ကြောင့် စည်းမျဉ်းကို ဦးစွာ မှတ်ရသည် — path သည် `/` ဖြင့် စရမည်၊ method ကို
တိတိကျကျ သတ်မှတ်ရမည်၊ key ၏ အစီအစဉ်ကို တစ်သမတ်တည်း ထားရမည်။

```mermaid
sequenceDiagram
  participant B as Browser
  participant S as WSGI Server
  participant A as Flask app
  participant H as Route handler
  participant T as Jinja2 template
  B->>S: GET /index HTTP/1.1
  S->>A: environ နှင့် start_response
  A->>A: path ကို rule များနှင့် နှိုင်းယှဉ်သည်
  A->>H: index() ကို ခေါ်သည်
  H->>T: render_template("index.html")
  T-->>H: HTML စာသား
  H-->>A: status 200 နှင့် body
  A-->>S: header နှင့် body
  S-->>B: HTTP response
```

**Figure 1 — Web request တစ်ခု၏ ခရီးစဉ်**

ပုံရှင်းလင်းချက်။ browser သည် `GET /index` ကို ပို့သည်။ WSGI server က
ထို စာသားကို `environ` dict အဖြစ် ခွဲပြီး Flask application သို့ ပေးသည်။
Flask က `PATH_INFO` နှင့် `REQUEST_METHOD` ကို route ဇယားနှင့် နှိုင်းယှဉ်သည်။
ကိုက်ညီသည့် rule ရှိလျှင် သက်ဆိုင်ရာ handler ကို ခေါ်သည်။ handler က
`render_template` ဖြင့် template ကို ဖတ်ပြီး ကွက်လပ်များကို တန်ဖိုးဖြင့်
ဖြည့်သည်။ ရလဒ် စာသားကို status code နှင့် header နှင့် တွဲပြီး server သို့
ပြန်ပေးသည်။ server က HTTP စာသားအဖြစ် browser သို့ ရေးသည်။ ဤသံသရာတွင်
handler သည် ပြန်ပေးသည့် တန်ဖိုး တစ်ခုတည်းကိုသာ ထိန်းချုပ်သည်။
socket နှင့် HTTP စာသားကို framework က ကိုင်တွယ်သည်။

## 3. အဆင့် ၂ — Core: နေ့စဉ် အသုံးပြုသည့် အလုပ်ငန်း တစ်ခုလုံး

### 3.1 `Flask(__name__)` နှင့် `@app.route`

Flask သည် Python အတွက် micro web framework ဖြစ်သည်။ micro ဆိုသည်မှာ
database layer၊ user authentication စသည်တို့ မပါဘဲ request ကို function သို့
ပို့ခြင်း၊ template ဖြင့် HTML ထုတ်ခြင်း၊ JSON ပြန်ပေးခြင်း ဟူသည့် အခြေခံ
အလုပ်များကိုသာ တာဝန်ယူသည် ဟု ဆိုလိုသည်။ ကြီးမားသည့် framework များတွင်
ပါသည့် အပိုအလွှာများ မရှိသဖြင့် သင်ယူရန် လွယ်ကူသည်။

`app = Flask(__name__)` ဆိုသည်မှာ WSGI application object တစ်ခု ဖန်တီးခြင်း
ဖြစ်သည်။ `__name__` ကို ပေးရသည့် အကြောင်းမှာ Flask သည် ထို module ၏
တည်နေရာကို အခြေခံပြီး `templates/` နှင့် `static/` folder များကို ရှာသည်။
module တစ်ခုကို script အဖြစ် run လျှင် `__name__` သည် `"__main__"` ဖြစ်ပြီး
import လုပ်လျှင် module ၏ အမည် ဖြစ်သည်။ ထို ကွာခြားချက်သည် `app.run()` ကို
`if __name__ == "__main__":` အောက်တွင် ထားရသည့် အကြောင်းရင်း ဖြစ်သည် —
gunicorn က ဖိုင်ကို import လုပ်သည့်အခါ server က ထပ်မံ မစတင်ရန် ဖြစ်သည်။

```python
try:
    from flask import Flask
except ImportError:
    Flask = None

if Flask is None:
    print("[skip] flask မထည့်သွင်းရသေးပါ — pip install flask လိုအပ်သည်")
else:
    app = Flask(__name__)

    @app.route("/")
    def welcome():
        return "Welcome to this best Flask course."

    print(sorted((rule.rule, rule.endpoint) for rule in app.url_map.iter_rules()))
```

Flask မရှိသည့် စက်တွင် ဤ block သည် `[skip] ...` ကို ပုံနှိပ်ပြီး ရပ်သည်။
ထို စာသားသည် အမှား မဟုတ်ပါ။ ဤ module ၏ ဥပမာများကို package မလိုဘဲ
ဖတ်ရှုနိုင်ရန် ထည့်ထားသည့် ကာကွယ်မှု ဖြစ်သည်။ Flask ရှိသည့် စက်တွင်
ထို block သည် route ဇယားကို `[('/', 'welcome')]` ပုံစံ ပြန်ပေးသည်။
`rule.endpoint` သည် function ၏ အမည် ဖြစ်ပြီး `url_for("welcome")` အတွက်
အသုံးပြုသည့် အမည် ဖြစ်သည်။

Framework ကို `pip install flask` ဖြင့် ထည့်ပြီး `python3 app.py` ဖြင့် run သည်။
`app.run(debug=True)` ဖြစ်လျှင် ဖိုင် ပြောင်းတိုင်း server က အလိုအလျောက်
ပြန်စပြီး အမှား ဖြစ်လျှင် browser တွင် traceback ကို ပြသည်။ debug mode ကို
production တွင် မသုံးရသည့် အကြောင်းကို အခန်း ၅ တွင် ဖတ်ရှုမည်။

decorator သည် function ကို မခေါ်ပါ။ ဇယားထဲ မှတ်ပုံတင်ပြီး function ကို
မပြောင်းဘဲ ပြန်ပေးသည်။ ထို အချက်ကို framework မပါဘဲ အောက်ပါအတိုင်း စမ်းနိုင်သည်။

```python
ROUTES = {}

def route(path, methods=("GET",)):
    def decorator(fn):
        ROUTES[(path, tuple(methods))] = fn
        return fn      # function ကို မခေါ်၊ မပြောင်း — ပြန်ပေးသည်
    return decorator

@route("/")
def welcome():
    return "Welcome to this best Flask course."

@route("/about")
def about():
    return "about page"

print([(path, methods, fn.__name__) for (path, methods), fn in ROUTES.items()])
# → [('/', ('GET',), 'welcome'), ('/about', ('GET',), 'about')]
```

### 3.2 GET နှင့် POST — တူညီသည့် path၊ မတူညီသည့် အလုပ်

HTTP တွင် method သည် "ဘာလုပ်မည်" ကို ပြောသည်။ ဤသင်ခန်းစာတွင် နှစ်ခုကို
အဓိက အသုံးပြုသည်။ GET သည် အချက်အလက် ဖတ်ရန် ဖြစ်ပြီး parameter များသည်
URL တွင် ပါသည်။ POST သည် အချက်အလက် ပို့ရန် ဖြစ်ပြီး parameter များသည်
body တွင် ပါသည်။

| အချက် | GET | POST |
|---|---|---|
| Parameter ပါသည့် နေရာ | URL ၏ query string | request body |
| ပြန်လည် ခေါ်နိုင်ခြင်း | ထပ်ခေါ်လျှင် ရလဒ် တူသည် | ထပ်ခေါ်လျှင် ဒေတာ ထပ်တိုးနိုင်သည် |
| Browser history / bookmark | ပါသည် | မပါပါ |
| Cache | ရနိုင်သည် | မရပါ |
| ဒေတာ ပမာဏ | URL အရှည် ကန့်သတ်ချက် | ကန့်သတ်ချက် မတင်းကျပ်ပါ |
| Body | မရှိ | ရှိနိုင်သည် |

"ထပ်ခေါ်လျှင် ရလဒ် တူသည်" ဟူသည့် ဂုဏ်သတ္တိကို **idempotent** ဟု ခေါ်သည်။
GET သည် idempotent ဖြစ်သည်။ POST သည် မဖြစ်ပါ — တူညီသည့် POST ကို နှစ်ကြိမ်
ပို့လျှင် item နှစ်ခု ဖန်တီးနိုင်သည်။ ထို ကွာခြားချက်ကို နားလည်ထားလျှင်
"refresh လုပ်တိုင်း order နှစ်ခု ဖြစ်နေသည်" ကဲ့သို့ ပြဿနာကို ရှာနိုင်သည်။

```python
try:
    from flask import Flask, request
except ImportError:
    Flask = request = None

if Flask is None:
    print("[skip] flask မရှိပါ — အောက်တွင် pure function ဖြင့် စမ်းသပ်သည်")
else:
    app = Flask(__name__)

    @app.route("/form", methods=["GET", "POST"])
    def form():
        if request.method == "POST":
            name = request.form.get("name", "")
            return f"Hello {name}!"
        return "<form method='post'><input name='name'></form>"

    @app.route("/items", methods=["GET"])
    def items():
        return "item list"
```

`methods` ကို မပေးလျှင် default သည် GET သာ ဖြစ်သည်။ Flask သည် HEAD နှင့်
OPTIONS ကို အလိုအလျောက် ထည့်ပေးသည် — HEAD သည် GET ၏ body မပါသည့်
ဗားရှင်း ဖြစ်ပြီး OPTIONS သည် route တစ်ခု လက်ခံသည့် method များကို ပြန်ပေးသည်။
ထို့ကြောင့် `methods=["GET"]` ဟု ရေးသော်လည်း `OPTIONS` နှင့် `HEAD` သည်
405 မဖြစ်ပါ။

`request.method == "POST"` သည် တူညီသည့် path တွင် GET နှင့် POST ကို
ခွဲခြားသည့် ပုံစံ ဖြစ်သည်။ ပထမ လာလျှင် form ကို ပြသည်။ ဒုတိယ အကြိမ်
(form submit) တွင် စာသား ပြန်ပေးသည်။ route နှစ်ခု ခွဲရန် မလိုပါ။ သို့သော်
လုပ်ဆောင်ချက် ကွဲပြားလွန်းလျှင် route နှစ်ခု ခွဲခြင်းက ဖတ်ရ ပိုလွယ်သည်။

### 3.3 `request` object — args၊ form၊ json

handler ထဲတွင် `request` သည် **context local** ဖြစ်သည်။ parameter အဖြစ်
မလွှဲပါ။ Flask သည် လက်ရှိ request ကို ကြိုတင် သိမ်းထားသဖြင့် `request` ဟု
ရေးလိုက်လျှင် ထို request ကို ရည်ညွှန်းသည်။ အခန်း ၅ တွင် ထို အလုပ်လုပ်ပုံကို
အသေးစိတ် ဖတ်ရှုမည်။ ယခု အဆင့်တွင် ဖတ်သည့် နေရာ သုံးခုကို မှတ်ရန် လိုသည်။

| ဖတ်သည့် နေရာ | အရာဝတ္ထု | ဥပမာ |
|---|---|---|
| URL ၏ `?` နောက်ပိုင်း | `request.args` | `/search?q=flask&page=2` |
| HTML form body | `request.form` | `name=Su+Su&age=30` |
| JSON body | `request.json` / `request.get_json()` | `{"name": "Item 3"}` |
| နှစ်ခုလုံး ရော | `request.values` | args ကို ဦးစားပေးသည် |

`request.args` သည် `MultiDict` ဖြစ်သည်။ key တစ်ခုတည်းကို နှစ်ကြိမ် ပို့နိုင်သည် —
`?tag=python&tag=flask`။ ထိုအခါ `args["tag"]` သည် ပထမ တန်ဖိုးကိုသာ ပြန်ပေးသည်။
အားလုံးကို ရရန် `args.getlist("tag")` ကို သုံးသည်။ တန်ဖိုးများသည် အမြဲ
**string** ဖြစ်သည်။ `page=2` သည် ကိန်း မဟုတ်၊ `"2"` ဖြစ်သည်။ ကိန်းအဖြစ်
လိုလျှင် `int()` ဖြင့် ပြောင်းရသည်။

```python
from urllib.parse import parse_qs

def args_view(query):
    args = parse_qs(query)
    def get(key, default=None, cast=str):
        if key not in args:
            return default
        return cast(args[key][0])
    return {"q": get("q", ""), "page": get("page", 1, int), "limit": get("limit", 20, int)}

print(args_view("q=flask&page=2"))
# → {'q': 'flask', 'page': 2, 'limit': 20}
print(args_view(""))
# → {'q': '', 'page': 1, 'limit': 20}
try:
    args_view("page=two")
except ValueError as exc:
    print("ValueError:", exc)
# → ValueError: invalid literal for int() with base 10: 'two'
```

ပထမ ခေါ်ဆိုမှုတွင် `page` ကို `"2"` မှ `2` အဖြစ် ပြောင်းထားသည်။ ဒုတိယ
ခေါ်ဆိုမှုတွင် query string မပါသဖြင့် default တန်ဖိုးများ ရသည်။ တတိယ
ခေါ်ဆိုမှုတွင် `int("two")` က `ValueError` ကို မြှင့်တင်သည်။ Flask တွင် ထို
exception ကို မကိုင်တွယ်လျှင် 500 ဖြစ်သည်။ ထို့ကြောင့် အသုံးပြုသူ ပို့သည့်
တန်ဖိုးကို ကိန်းအဖြစ် မပြောင်းမီ စစ်ဆေးရသည် —

```python
def to_int(raw, default=None):
    try:
        return int(raw)
    except (TypeError, ValueError):
        return default

print(to_int("2"), to_int("two"), to_int(None, 1))
# → 2 None 1
```

HTML form မှ လာသည့် body ကို `request.form` ဖြင့် ဖတ်သည်။ form body သည်
`application/x-www-form-urlencoded` ဖြစ်ပြီး query string နှင့် ပုံစံတူသည်။
ကွာခြားချက်မှာ `+` သည် space ကို ကိုယ်စားပြုခြင်း ဖြစ်သည်။

```python
from urllib.parse import parse_qs

form = parse_qs("name=Su+Su&age=30")
print(form.get("name", [""])[0], form.get("age", ["0"])[0])
# → Su Su 30
print(parse_qs("name=Su%20Su")["name"][0])
# → Su Su
```

`request.form["name"]` သည် field မပါလျှင် `BadRequestKeyError` ကို မြှင့်တင်သည်။
ထို exception သည် 400 ၏ အုပ်စုဝင် ဖြစ်သည်။ လုံခြုံသည့် ပုံစံမှာ
`request.form.get("name", "")` ဖြစ်သည်။ `get` သည် မတွေ့လျှင် default ကို
ပြန်ပေးသည်။ သို့သော် default ကို မပေးလျှင် `None` ရသည် — `""` မဟုတ်ပါ။
ထို `None` ကို string နှင့် ပေါင်းလျှင် `TypeError` ဖြစ်သည်။

JSON body ကို `request.json` ဖြင့် ဖတ်သည်။ ၎င်းသည် `dict` ကို ပြန်ပေးသည်။
`Content-Type` တွင် `application/json` မပါလျှင် Flask 2.1 မှစပြီး 415
(`UnsupportedMediaType`) ကို မြှင့်တင်သည်။ Flask 2.0 နှင့် အောက်တွင်မူ `None`
ပြန်ပေးသည်။ JSON မမှန်လျှင် 400 ဖြစ်သည်။ ထို ကွာခြားချက်ကြောင့် version
မတူသည့် စက်များတွင် အပြုအမူ မတူနိုင်သည်။ `get_json(silent=True)` သည်
exception မမြှင့်ဘဲ `None` ပြန်ပေးသဖြင့် နှစ်မျိုးလုံးတွင် တူညီသည်။

```python
import json

def json_view(content_type, raw):
    if content_type.split(";")[0].strip() != "application/json":
        return 415, {"error": "unsupported media type"}
    try:
        payload = json.loads(raw)
    except json.JSONDecodeError:
        return 400, {"error": "invalid json"}
    if not isinstance(payload, dict):
        return 400, {"error": "object expected"}
    return 200, payload

print(json_view("application/json; charset=utf-8", '{"name": "Item 3"}'))
# → (200, {'name': 'Item 3'})
print(json_view("text/plain", '{"name": "Item 3"}'))
# → (415, {'error': 'unsupported media type'})
print(json_view("application/json", "{bad"))
# → (400, {'error': 'invalid json'})
print(json_view("application/json", "[1, 2]"))
# → (400, {'error': 'object expected'})
```

`content_type.split(";")[0].strip()` သည် `application/json; charset=utf-8` ကို
`application/json` အဖြစ် ဖြတ်သည်။ `content_type == "application/json"` ဟု
တိုက်ရိုက် နှိုင်းယှဉ်လျှင် charset ပါသည့် request များ မကိုက်ညီပါ။ ဤအမှားသည်
လက်တွေ့တွင် အလွန် အဖြစ်များသည်။

### 3.4 `render_template` နှင့် Jinja2

handler ထဲတွင် HTML စာသားကို တိုက်ရိုက် ရေးလျှင် ရှည်လျားလာသည်။ template
engine က HTML ကို သီးခြားဖိုင် ထားပြီး ကွက်လပ်များကို တန်ဖိုးဖြင့် ဖြည့်ရန်
ခွင့်ပြုသည်။ Flask တွင် Jinja2 ပါဝင်သည်။ syntax သုံးမျိုး ရှိသည်။

- `{{ ... }}` — တန်ဖိုးကို HTML ထဲ ရေးထည့်သည်။
- `{% ... %}` — `if`၊ `for` ကဲ့သို့ ထိန်းချုပ်မှု တည်ဆောက်ပုံ။
- `{# ... #}` — comment ဖြစ်ပြီး output တွင် မပါပါ။

```python
try:
    from flask import Flask, render_template
except ImportError:
    Flask = render_template = None

if Flask is None:
    print("[skip] render_template အတွက် flask လိုအပ်သည်")
else:
    app = Flask(__name__)

    @app.route("/success/<int:score>")
    def success(score):
        res = "PASSED" if score >= 50 else "FAILED"
        return render_template("result.html", results=res)
```

`templates/result.html` သည် အောက်ပါအတိုင်း ဖြစ်သည်။

```html
<h1>Based on the marks you have {{ results }}</h1>
{% if results == "PASSED" %}
    <h1>You have passed</h1>
{% else %}
    <h2>You have failed</h2>
{% endif %}
```

score 60 ဖြင့် ခေါ်လျှင် `results` သည် `"PASSED"` ဖြစ်သဖြင့် ပထမ ခွဲထွက်ကို
ရွေးသည်။ HTML output တွင် `{{ results }}` နေရာတွင် `PASSED` ထည့်ထားသည်။
`{% if %}` နှင့် `{% endif %}` ကြားရှိ စာသားသည် ရွေးချယ်မှုအပေါ် မူတည်ပြီး
ပါဝင်သည် သို့မဟုတ် မပါဝင်ပါ။ Jinja သည် Python ၏ `if` နှင့် တူညီသည့်
အဓိပ္ပာယ်ကို သုံးသည်။ ကွာခြားချက်မှာ `{% endif %}` ဖြင့် ပိတ်ရခြင်း ဖြစ်သည်။

dict ကို ပတ်ရန် `{% for key, value in results.items() %}` နှင့် `{% endfor %}`
ကို အသုံးပြုသည်။

```html
<ul>
{% for key, value in results.items() %}
    <li>{{ key }}: {{ value }}</li>
{% endfor %}
</ul>
```

**Autoescape —** `render_template` သည် `.html` template များအတွက် autoescape ကို
ပုံမှန် ဖွင့်ထားသည်။ ထို့ကြောင့် `{{ name }}` တွင် `<script>` ပါလျှင် `&lt;script&gt;`
အဖြစ် ပြောင်းပြီး ရေးသည်။ ဤအချက်သည် XSS တိုက်ခိုက်မှုကို တားသည်။
ထို အလုပ်ကို အောက်ပါအတိုင်း စမ်းနိုင်သည်။

```python
import html

def render(template, ctx, autoescape=True):
    out = template
    for key, value in ctx.items():
        text = str(value)
        out = out.replace("{{ " + key + " }}", html.escape(text) if autoescape else text)
    return out

evil = '<script>alert("x")</script>'
print(render("<p>Hello {{ name }}</p>", {"name": evil}))
# → <p>Hello &lt;script&gt;alert(&quot;x&quot;)&lt;/script&gt;</p>
print(render("<p>Hello {{ name }}</p>", {"name": evil}, autoescape=False))
# → <p>Hello <script>alert("x")</script></p>
```

ပထမ output တွင် စာလုံးများ ပြောင်းထားသဖြင့် browser က script အဖြစ် မဖတ်တော့ပါ။
ဒုတိယ output တွင် script အဖြစ် ဖတ်နိုင်သဖြင့် အန္တရာယ် ရှိသည်။ `|safe` filter
သည် autoescape ကို ပိတ်သည်။ ထို filter ကို အသုံးပြုလျှင် တန်ဖိုးသည် ယုံကြည်
ရသည့် နေရာမှ လာကြောင်း ကိုယ်တိုင် အာမခံရသည်။

**Template အမွေ —** header နှင့် footer ကို template တိုင်းတွင် ပြန်မရေးရန်
`base.html` ကို တည်ဆောက်ပြီး အခြား template များက `extends` လုပ်သည်။

```html
<!-- templates/base.html -->
<html><body>
    <h1>{% block title %}My Site{% endblock %}</h1>
    {% block content %}{% endblock %}
</body></html>
```

```html
<!-- templates/items.html -->
{% extends "base.html" %}
{% block title %}Items{% endblock %}
{% block content %}
    <p>Item count: {{ items|length }}</p>
{% endblock %}
```

`{% block %}` သည် အမည်တူ block ကို အစားထိုးရန် နေရာ ချန်ထားသည်။ `|length`
ကဲ့သို့ filter သည် တန်ဖိုးကို ပြောင်းသည်။ `{{ items|length }}` သည် list ၏
အရေအတွက်ကို ရေးသည်။ အသုံးများသည့် filter များမှာ `length`၊ `upper`၊ `lower`၊
`join`၊ `default`၊ `round` ဖြစ်သည်။

template ထဲတွင် URL ကို လက်ဖြင့် မရေးရပါ။ `url_for` ကို သုံးသည်။

```html
<a href="{{ url_for('success', score=60) }}">result</a>
<a href="{{ url_for('static', filename='style.css') }}">css</a>
```

`url_for` သည် route ၏ function အမည်နှင့် parameter မှ URL ကို တည်ဆောက်သည်။
path ကို နောက်ပိုင်း ပြောင်းလျှင် template များကို ပြင်ရန် မလိုပါ။ ဤအချက်သည်
`url_for` ၏ အဓိက တန်ဖိုး ဖြစ်သည်။

```mermaid
flowchart TD
  R["request: method + path"] --> M{"path နှင့် ကိုက်ညီသည့် rule ရှိသလား"}
  M -- "မရှိ" --> N404["404 Not Found"]
  M -- "ရှိ" --> A{"method ပါဝင်သလား"}
  A -- "မပါ" --> N405["405 Method Not Allowed"]
  A -- "ပါ" --> C{"variable ပါသလား"}
  C -- "ပါ" --> P["converter ဖြင့် တန်ဖိုးဖြုတ်သည်: int, float, path"]
  C -- "မပါ" --> H["handler(params) ကို ခေါ်သည်"]
  P --> H
  H --> O{"ပြန်ပေးသည့် အမျိုးအစား"}
  O -- "str" --> S200["200 + text/html"]
  O -- "dict / list" --> J200["200 + application/json"]
  O -- "tuple status ပါ" --> T["သတ်မှတ် status + body"]
```

**Figure 2 — Route ဇယားက request တစ်ခုကို ဖြေရှင်းသည့် အစီအစဉ်**

ပုံရှင်းလင်းချက်။ ထိပ်ရှိ ကွက်တွင် request ၏ အချက်နှစ်ချက် — method နှင့်
path — ကို ပြသည်။ ပထမ ဆုံးဖြတ်ချက်က path ကို နှိုင်းယှဉ်ခြင်း ဖြစ်သည်။
မတွေ့လျှင် 404 သို့ တိုက်ရိုက် ရောက်သည်။ ဤအဆင့်ကို မကျော်ရပါ။
ထို့နောက် method ကို စစ်သည်။ `/form` သည် GET နှင့် POST နှစ်ခုလုံးကို
ခွင့်ပြုသော်လည်း `/items` တွင် GET နှင့် POST သာ ပါပြီး PUT မပါပါ။
PUT ပို့လျှင် 405 ဖြစ်သည် — path မှန်သော်လည်း method မမှန်ခြင်း ဖြစ်သည်။
method ကိုက်ညီလျှင် variable ပါသည့် rule ဖြစ်လျှင် converter က စာသားကို
`int` သို့ ပြောင်းသည်။ `/items/abc` ကို `<int:item_id>` နှင့် မကိုက်ညီသဖြင့်
404 သို့ ပြန်ရောက်သည်။ နောက်ဆုံး အဆင့်တွင် ပြန်ပေးသည့် တန်ဖိုး၏
အမျိုးအစားက response ၏ အသွင်ကို ဆုံးဖြတ်သည်။ စာသား ဖြစ်လျှင် HTML၊
dict သို့မဟုတ် list ဖြစ်လျှင် JSON ဖြစ်သည်။

### 3.5 `jsonify` နှင့် response ၏ အသွင်သုံးမျိုး

handler က ပြန်ပေးသည့် တန်ဖိုးကို Flask က response အဖြစ် ပြောင်းသည်။
ပုံစံ သုံးမျိုး ရှိသည်။

| ပြန်ပေးသည့် ပုံစံ | အဓိပ္ပာယ် | ဥပမာ |
|---|---|---|
| `"text"` | body သာ၊ status 200၊ `text/html` | `return "ok"` |
| `jsonify(data)` | JSON body၊ `application/json` | `return jsonify(items)` |
| `(body, status)` | status ကို ကိုယ်တိုင် သတ်မှတ် | `return jsonify(err), 404` |
| `(body, status, headers)` | header ပါ ထပ်ထည့် | `return data, 201, {"Location": "/items/3"}` |
| `Response` object | အားလုံး ကိုယ်တိုင် ထိန်းချုပ် | `make_response(...)` |

အရေးကြီးသည့် အချက်မှာ dict သို့မဟုတ် list ကို တိုက်ရိုက် ပြန်ပေးလျှင်
Flask က အလိုအလျောက် JSON အဖြစ် ပြောင်းသည် (Flask 1.1 မှစပြီး)။ ထို့ကြောင့်
`return {"id": 1}` သည် `jsonify({"id": 1})` နှင့် တူညီသည်။ သို့သော်
`jsonify` ကို တိုက်ရိုက် ရေးခြင်းက ဖတ်ရ ပိုရှင်းသည်။

```python
import json

def normalize(result):
    status, headers, body = 200, {}, result
    if isinstance(result, tuple):
        body = result[0]
        if len(result) > 1:
            status = result[1]
        if len(result) > 2:
            headers = result[2]
        if isinstance(status, str):
            code, _, phrase = status.partition(" ")
            status = int(code)
    if isinstance(body, (dict, list)):
        return status, {"Content-Type": "application/json", **headers}, json.dumps(body, sort_keys=True)
    return status, {"Content-Type": "text/html; charset=utf-8", **headers}, body

print(normalize("hello"))
# → (200, {'Content-Type': 'text/html; charset=utf-8'}, 'hello')
print(normalize({"id": 1, "name": "Item 1"}))
# → (200, {'Content-Type': 'application/json'}, '{"id": 1, "name": "Item 1"}')
print(normalize(({"error": "name is required"}, 400)))
# → (400, {'Content-Type': 'application/json'}, '{"error": "name is required"}')
print(normalize(({"id": 3}, 201, {"Location": "/items/3"})))
# → (201, {'Content-Type': 'application/json', 'Location': '/items/3'}, '{"id": 3}')
print(normalize(("accepted", "202 ACCEPTED")))
# → (202, {'Content-Type': 'text/html; charset=utf-8'}, 'accepted')
```

ဤ function သည် Flask ၏ အတွင်းပိုင်း ဆုံးဖြတ်ချက်ကို ရိုးရှင်းစွာ ပြသည်။
tuple ဖြစ်လျှင် ဒုတိယ အရာသည် status ဖြစ်ပြီး တတိယ အရာသည် header ဖြစ်သည်။
status ကို `"202 ACCEPTED"` ကဲ့သို့ စာသားဖြင့် ပေးနိုင်သည်။ ထို စာသားတွင်
code နှင့် အမည် နှစ်ခုလုံး ပါသည်။ dict ဖြစ်လျှင် `application/json` header
ကို အလိုအလျောက် ထည့်သည်။

`jsonify` ၏ output သည် key အစီအစဉ်ကို စီသည်။ ထို အချက်သည် test ရေးသည့်အခါ
အသုံးဝင်သည် — dict ၏ အစီအစဉ် ပြောင်းလျှင်လည်း output မပြောင်းပါ။

```python
import json
print(json.dumps({"name": "Item 3", "id": 3, "description": ""}, sort_keys=True))
# → {"description": "", "id": 3, "name": "Item 3"}
print(json.dumps([{"id": 1}, {"id": 2}], separators=(",", ":"), sort_keys=True))
# → [{"id":1},{"id":2}]
```

ပထမ လိုင်းသည် default separator (`, ` နှင့် `: `) ကို သုံးသည်။ ဒုတိယ လိုင်းသည်
ကွက်လပ် မပါသည့် ပုံစံ ဖြစ်သည်။ Flask ၏ default JSON provider သည် debug
မဟုတ်သည့် အခါ ကွက်လပ် မပါသည့် ပုံစံကို သုံးသည်။ ထို ကွာခြားချက်သည်
byte အရေအတွက်ကို လျှော့ချသည်။

### 3.6 စုစည်းမှု — CRUD endpoint လေးခု

ယခု အစိတ်အပိုင်းများကို ပေါင်းပြီး item စာရင်းကို စီမံသည့် endpoint များ
ရေးမည်။ framework မပါဘဲ logic ကို အရင် စမ်းသပ်သည်။

```python
ITEMS = [{"id": 1, "name": "Item 1", "description": "This is item 1"}]

def create(payload):
    if "name" not in payload:
        return 400, {"error": "name is required"}
    new = {"id": max((row["id"] for row in ITEMS), default=0) + 1,
           "name": payload["name"],
           "description": payload.get("description", "")}
    ITEMS.append(new)
    return 201, new

def read(item_id):
    row = next((r for r in ITEMS if r["id"] == item_id), None)
    return (200, row) if row else (404, {"error": "item not found"})

def delete(item_id):
    before = len(ITEMS)
    ITEMS[:] = [r for r in ITEMS if r["id"] != item_id]
    if len(ITEMS) == before:
        return 404, {"error": "item not found"}
    return 204, ""

print(create({"name": "Item 2"}))
# → (201, {'id': 2, 'name': 'Item 2', 'description': ''})
print(create({"description": "no name"}))
# → (400, {'error': 'name is required'})
print(read(2))
# → (200, {'id': 2, 'name': 'Item 2', 'description': ''})
print(read(9))
# → (404, {'error': 'item not found'})
print(delete(2))
# → (204, '')
print(delete(2))
# → (404, {'error': 'item not found'})
```

`create` သည် အောင်မြင်လျှင် 201 ပြန်ပေးသည်။ 201 သည် "အရာ အသစ် ဖန်တီးပြီး"
ဟု အဓိပ္ပာယ် ရသည်။ `read` သည် generator မှ ပထမ ကိုက်ညီသည့် အရာကို ယူသည်။
မတွေ့လျှင် `None` ဖြစ်ပြီး 404 ပြန်ပေးသည်။ `delete` သည် မဖျက်နိုင်လျှင် 404
ပြန်ပေးသည်။ ထို အချက်သည် အရေးကြီးသည် — မရှိသည့် အရာကို ဖျက်သည့် request
သည် အောင်မြင်မှု မဟုတ်ပါ။

ထို function များကို Flask route များအဖြစ် ချိတ်လျှင် အောက်ပါအတိုင်း ဖြစ်သည်။

```python
try:
    from flask import Flask, jsonify, request
except ImportError:
    Flask = jsonify = request = None

if Flask is None:
    print("[skip] flask မရှိပါ — အထက်ပါ pure function များက logic ကို ပြသသည်")
else:
    app = Flask(__name__)

    @app.route("/items", methods=["GET"])
    def get_items():
        return jsonify(ITEMS)

    @app.route("/items/<int:item_id>", methods=["GET"])
    def get_item(item_id):
        status, payload = read(item_id)
        return jsonify(payload), status

    @app.route("/items", methods=["POST"])
    def create_item():
        status, payload = create(request.get_json(silent=True) or {})
        if status == 201:
            return jsonify(payload), 201, {"Location": f"/items/{payload['id']}"}
        return jsonify(payload), status

    @app.route("/items/<int:item_id>", methods=["DELETE"])
    def delete_item(item_id):
        status, payload = delete(item_id)
        if status == 204:
            return "", 204
        return jsonify(payload), status
```

route က body ကို မဖတ်ပါ။ `read`၊ `create`၊ `delete` ကဲ့သို့ function များက
ဖတ်သည်။ ထို ခွဲခြားမှုသည် စမ်းသပ်ရန် လွယ်ကူသည် — request object မလိုဘဲ
function ကို တိုက်ရိုက် ခေါ်နိုင်သည်။ ဤ module ၏ `lab.py` သည် ထို ပုံစံကို
အပြည့်အဝ အသုံးပြုသည်။

```text
+--------------------------------+
| browser: GET /items/7          |
+---------------+----------------+
                | HTTP text
+---------------v----------------+
| WSGI server: bytes -> environ  |
+---------------+----------------+
                | environ dict
+---------------v----------------+
| Flask: path -> rule, method    |
+---------------+----------------+
                | call view(params)
+---------------v----------------+
| view: status + headers + body  |
+---------------+----------------+
                | iterable of bytes
+---------------v----------------+
| server: writes HTTP response   |
+--------------------------------+
```

**Figure 3 — အလွှာငါးခု ဖြတ်သန်းသည့် request တစ်ခု**

ပုံရှင်းလင်းချက်။ ထိပ်ဆုံး ကွက်သည် browser ဖြစ်ပြီး ၎င်းက စာသားကို TCP
ပေါ်တွင် ပို့သည်။ ဒုတိယ ကွက်သည် WSGI server ဖြစ်ပြီး byte များကို ဖတ်၊
header များကို ခွဲ၊ `environ` dict တစ်ခု တည်ဆောက်သည်။ တတိယ ကွက်သည်
Flask ဖြစ်ပြီး `PATH_INFO` ကို rule များနှင့် နှိုင်းယှဉ်ကာ method ကို စစ်သည်။
စတုတ္ထ ကွက်သည် view function ဖြစ်ပြီး status၊ header နှင့် body ကို ဆုံးဖြတ်သည်။
ပဉ္စမ ကွက်တွင် server သည် ထို အချက်များကို HTTP စာသားအဖြစ် ပြန်ရေးသည်။
မြှားတစ်ခုစီသည် လက်ခံသည့် အမျိုးအစား ပြောင်းလဲသည့် နေရာကို ပြသည် —
byte မှ dict၊ dict မှ function ခေါ်ဆိုမှု၊ function ၏ ရလဒ် မှ byte သို့။
အမှား ဖြစ်သည့်အခါ မည်သည့် ကွက်တွင် ဖြစ်သည်ကို သိလျှင် ရှာရ လွယ်သည်။

## 4. အဆင့် ၃ — Advanced: status၊ အမှား၊ URL နှင့် lifecycle

### 4.1 status code — client က ဖတ်သည့် ပထမ အချက်

response ၏ ပထမလိုင်းတွင် ပါသည့် ဂဏန်း သုံးလုံးသည် status code ဖြစ်သည်။
client သည် body ကို မဖတ်မီ ထို ဂဏန်းကို ဖတ်ပြီး ဘာလုပ်ရမည် ဆုံးဖြတ်သည်။
ထို့ကြောင့် status မှားလျှင် body မှန်နေသော်လည်း client က မှားစွာ
ပြုမူနိုင်သည်။ ဂဏန်း၏ ပထမ လုံးက အုပ်စုကို ပြသည်။

| အုပ်စု | အဓိပ္ပာယ် | အသုံးများသည့် code |
|---|---|---|
| 2xx | အောင်မြင်သည် | 200 OK၊ 201 Created၊ 204 No Content |
| 3xx | အခြား နေရာသို့ ရွှေ့သည် | 301 Moved Permanently၊ 302 Found၊ 304 Not Modified၊ 308 Permanent Redirect |
| 4xx | client ၏ request မှာ မှန်ကန်သည် | 400 Bad Request၊ 401 Unauthorized၊ 403 Forbidden၊ 404 Not Found၊ 405 Method Not Allowed၊ 409 Conflict၊ 415 Unsupported Media Type၊ 422 Unprocessable Entity၊ 429 Too Many Requests |
| 5xx | server ၏ အမှား | 500 Internal Server Error၊ 502 Bad Gateway၊ 503 Service Unavailable |

ဤ module တွင် အသုံးပြုသည့် ငါးခုကို တိကျစွာ ခွဲခြားရန် လိုသည်။

- **200** — request အောင်မြင်ပြီး body တွင် ရလဒ် ပါသည်။ GET တိုင်း၏ default
 ဖြစ်သည်။
- **201** — အရာ အသစ် ဖန်တီးပြီး။ `Location` header တွင် အရာ အသစ်၏ URL ကို
 ထည့်ရန် သင့်တော်သည်။
- **204** — အောင်မြင်သော်လည်း body မရှိ။ DELETE တွင် အသုံးများသည်။
 body ထည့်လျှင် client အချို့က လျစ်လျူရှုသည်။
- **400** — client ပို့သည့် ဒေတာ မမှန်။ ဥပမာ JSON မမှန်၊ field မပါ။
- **404** — path နှင့် ကိုက်ညီသည့် resource မရှိ။
- **405** — path ရှိသော်လည်း ထို method ကို ခွင့်မပြု။ `Allow` header တွင်
 ခွင့်ပြုသည့် method များ ပါသည်။

404 နှင့် 405 ကို မခွဲခြားခြင်းသည် လက်တွေ့တွင် အဖြစ်များသည့် အမှား ဖြစ်သည်။
client သည် 405 ရလျှင် `Allow` header ကို ဖတ်ပြီး မှန်ကန်သည့် method ဖြင့်
ထပ်ခေါ်နိုင်သည်။ 404 ရလျှင် ထို လမ်းကြောင်း မရှိကြောင်း သိသည်။ နှစ်ခုလုံးကို
404 ဟု ပြန်လျှင် client သည် method ပြောင်းရမည်ကို မသိနိုင်ပါ။

```python
RULES = [
    ("GET", "/"),
    ("GET", "/items"),
    ("POST", "/items"),
    ("GET", "/items/<int:item_id>"),
    ("PUT", "/items/<int:item_id>"),
    ("DELETE", "/items/<int:item_id>"),
]

def candidates(path):
    wanted = [p for p in path.split("/") if p]
    hits = []
    for method, rule in RULES:
        parts = [p for p in rule.split("/") if p]
        if len(parts) != len(wanted):
            continue
        ok = True
        for piece, value in zip(parts, wanted):
            if piece.startswith("<") and piece.endswith(">"):
                if "int:" in piece and not value.isdigit():
                    ok = False
                    break
            elif piece != value:
                ok = False
                break
        if ok:
            hits.append(method)
    return hits

def status_for(method, path):
    allowed = candidates(path)
    if not allowed:
        return 404, None
    if method not in allowed:
        return 405, {"Allow": ", ".join(sorted(allowed))}
    return 200, None

print(status_for("DELETE", "/items/7"))
# → (200, None)
print(status_for("PATCH", "/items/7"))
# → (405, {'Allow': 'DELETE, GET, PUT'})
print(status_for("GET", "/items/abc"))
# → (404, None)
```

`PATCH /items/7` တွင် path ကိုက်ညီသော်လည်း method မပါသဖြင့် 405 ဖြစ်ပြီး
`Allow` header တွင် ခွင့်ပြုသည့် သုံးခုကို စာလုံးအစီအစဉ်ဖြင့် ရေးထားသည်။
`/items/abc` တွင် `int` မကိုက်ညီသဖြင့် 404 ဖြစ်သည်။ ဤ နှစ်မျိုးကို
မတူညီသည့် လမ်းကြောင်းဖြင့် ပြန်ပေးခြင်းသည် client အတွက် အသုံးဝင်သည်။

### 4.2 `abort` နှင့် error handler

handler ထဲတွင် အမှား တွေ့လျှင် response တစ်ခု ကိုယ်တိုင် တည်ဆောက်နိုင်သည်။
သို့မဟုတ် `abort(code)` ဖြင့် အမှားကို မြှင့်တင်နိုင်သည်။ `abort(404)` သည်
`NotFound` exception ကို မြှင့်တင်ပြီး Flask က default 404 page ကို ပြန်ပေးသည်။
`abort` ၏ အကျိုးမှာ handler ၏ ကျန်လိုင်းများ မလုပ်ဆောင်တော့ခြင်း ဖြစ်သည်။

```python
def get_item(item_id, items):
    item = next((row for row in items if row["id"] == item_id), None)
    if item is None:
        raise LookupError(404)
    return item

items = [{"id": 1, "name": "Item 1"}]
try:
    get_item(9, items)
except LookupError as exc:
    print("aborted with", exc.args[0])
# → aborted with 404
```

error handler သည် ထို exception များကို ဖမ်းပြီး response အဖြစ် ပြောင်းသည်။
Flask တွင် ပုံစံ နှစ်မျိုး ရှိသည် — status code အလိုက် ဖမ်းခြင်း နှင့် exception
အမျိုးအစား အလိုက် ဖမ်းခြင်း။

```python
try:
    from flask import Flask, jsonify
except ImportError:
    Flask = jsonify = None

if Flask is None:
    print("[skip] error handler အတွက် flask လိုအပ်သည်")
else:
    app = Flask(__name__)

    @app.errorhandler(404)
    def not_found(error):
        return jsonify({"error": "not found", "path": "hidden"}), 404

    @app.errorhandler(405)
    def not_allowed(error):
        response = jsonify({"error": "method not allowed"})
        response.headers["Allow"] = ", ".join(sorted(error.valid_methods or []))
        return response, 405

    @app.errorhandler(Exception)
    def unhandled(error):
        return jsonify({"error": "internal error"}), 500
```

`@app.errorhandler(404)` သည် `NotFound` exception ကို ဖမ်းသည်။ parameter
`error` သည် exception object ဖြစ်ပြီး `error.description`၊ `error.code` ကို ဖတ်နိုင်သည်။
405 handler တွင် `error.valid_methods` မှ ခွင့်ပြုသည့် method များကို ရသည်။
ထို တန်ဖိုးကို `Allow` header အဖြစ် ပြန်ထည့်ခြင်းသည် စံနှင့် ကိုက်ညီသည်။

`@app.errorhandler(Exception)` သည် `HTTPException` များကို မဖမ်းပါ။ ထို
အချက်သည် မကြာခဏ ရှုပ်ထွေးစေသည် — 404 ကို ဖမ်းလိုလျှင် 404 handler ကို
သီးခြား ရေးရသည်။ `HTTPException` အားလုံးကို ဖမ်းလိုလျှင်
`@app.errorhandler(HTTPException)` ကို သုံးရသည်။ `Exception` handler သည်
ကိုယ်တိုင် မျှော်လင့်မထားသည့် bug များအတွက်သာ ဖြစ်သည်။

```mermaid
flowchart TD
  V["view function"] --> Q{"ဘာဖြစ်သနည်း"}
  Q -- "ပုံမှန် return" --> OK["status + body"]
  Q -- "abort(404)" --> N["NotFound မြှင့်တင်သည်"]
  Q -- "abort(405)" --> M["MethodNotAllowed + Allow"]
  Q -- "မမျှော်လင့်သည့် exception" --> E["500 handler သို့မဟုတ် default 500"]
  N --> H1["errorhandler(404)"]
  M --> H2["errorhandler(405)"]
  E --> H3["errorhandler(Exception)"]
  H1 --> R["Response object"]
  H2 --> R
  H3 --> R
  R --> A["after_request"]
```

**Figure 4 — အမှား တစ်ခု response အဖြစ် ပြောင်းသည့် လမ်းကြောင်း**

ပုံရှင်းလင်းချက်။ ဘယ်ဘက် ကွက်သည် view function ဖြစ်သည်။ ၎င်းက ပုံမှန်
တန်ဖိုး ပြန်ပေးလျှင် ညာဘက်သို့ တိုက်ရိုက် ရောက်သည်။ `abort(404)` ခေါ်လျှင်
`NotFound` ဖြစ်ပြီး 404 handler သို့ ရောက်သည်။ `abort(405)` ခေါ်လျှင်
`MethodNotAllowed` ဖြစ်ပြီး `Allow` header ပါသည့် handler သို့ ရောက်သည်။
မမျှော်လင့်သည့် exception ဖြစ်လျှင် `Exception` handler သို့ ရောက်သည်။
ထို handler မရှိလျှင် Flask ၏ default 500 page ကို ရသည်။ လမ်းကြောင်း သုံးခုလုံး
နောက်ဆုံးတွင် `Response` object တစ်ခုကို ဖန်တီးပြီး `after_request` သို့ ပို့သည်။
ထို့ကြောင့် header တစ်ခု ထပ်ထည့်လိုလျှင် handler တစ်ခုစီတွင် မရေးဘဲ
`after_request` တစ်နေရာတည်းတွင် ရေးနိုင်သည်။

### 4.3 converter နှင့် `url_for`

URL ၏ အပိုင်းတစ်ခုကို variable အဖြစ် သတ်မှတ်လျှင် `<converter:name>` ပုံစံ
ကို သုံးသည်။ converter သည် စာသားကို မည်သို့ ဖတ်မည်ကို ဆုံးဖြတ်သည်။

| converter | လက်ခံသည့် ပုံစံ | ဥပမာ |
|---|---|---|
| `string` (default) | `/` မပါသည့် စာသား | `/user/su-su` |
| `int` | ကိန်းပြည့် (အနုတ် မပါ) | `/items/7` |
| `float` | ဒသမ ပါသည့် ကိန်း | `/price/9.5` |
| `path` | `/` ပါနိုင်သည့် စာသား | `/files/a/b/c.txt` |
| `uuid` | UUID ပုံစံ | `/job/123e4567-e89b-12d3-a456-426614174000` |
| `any(a, b)` | ပေးထားသည့် တန်ဖိုး တစ်ခု | `/lang/<any(en, my):code>` |

`int` သည် ကိန်းပြည့် ဖြစ်ရမည်။ `-1` ကို လက်မခံပါ။ လိုအပ်လျှင် rule တွင်
`<int(signed=True):n>` ဟု ရေးနိုင်သည်။ `float` သည် `9.5` ကို လက်ခံပြီး
`9` ကို လက်မခံပါ။ ထို အချက်သည် မကြာခဏ မေ့လျော့ခံရသည်။

```python
import re
CONV = {"int": r"\d+", "path": r".+", "string": r"[^/]+", "float": r"\d+\.\d+"}

def compile_rule(rule):
    pattern, params, i = "", [], 0
    for m in re.finditer(r"<(?:(\w+):)?(\w+)>", rule):
        pattern += re.escape(rule[i:m.start()])
        conv = m.group(1) or "string"
        params.append((m.group(2), conv))
        pattern += "(?P<%s>%s)" % (m.group(2), CONV[conv])
        i = m.end()
    pattern += re.escape(rule[i:])
    return re.compile("^" + pattern + "$"), params

for rule in ["/items/<int:item_id>", "/files/<path:name>", "/price/<float:amount>"]:
    rx, params = compile_rule(rule)
    print(rule, "->", rx.pattern, params)
# → /items/<int:item_id> -> ^/items/(?P<item_id>\d+)$ [('item_id', 'int')]
# → /files/<path:name> -> ^/files/(?P<name>.+)$ [('name', 'path')]
# → /price/<float:amount> -> ^/price/(?P<amount>\d+\.\d+)$ [('amount', 'float')]

rx, params = compile_rule("/items/<int:item_id>")
print(bool(rx.match("/items/7")), bool(rx.match("/items/abc")), bool(rx.match("/items/7/x")))
# → True False False
```

Flask သည် rule တစ်ခုစီကို regex တစ်ခုအဖြစ် ကြိုတင် ပြောင်းထားသည်။ request
တစ်ခု လာတိုင်း ထို regex များကို တစ်ခုချင်း စမ်းသည်။ ထို့ကြောင့် `\d+`
နှင့် မကိုက်ညီသည့် `abc` သည် handler သို့ မရောက်ဘဲ 404 ဖြစ်သည်။
`/items/7/x` သည် အပိုင်း အရေအတွက် မကိုက်ညီသဖြင့် မကိုက်ညီပါ။

`url_for(endpoint, **values)` သည် ထို rule မှ URL ကို ပြန်တည်ဆောက်သည်။
`build` လုပ်သည့် အခါ converter က တန်ဖိုးကို စစ်သည်။ `int` route သို့
`"abc"` ပေးလျှင် `BuildError` ဖြစ်သည်။

```python
from urllib.parse import urlencode, quote

print("/items/%d" % 7)
# → /items/7
print("/files/" + "/".join(quote(p, safe="") for p in ["a b", "c.txt"]))
# → /files/a%20b/c.txt
print("/search?" + urlencode({"q": "flask route", "page": 2}))
# → /search?q=flask+route&page=2
print("http://example.test" + "/items/7")
# → http://example.test/items/7
```

ပထမ လိုင်းသည် variable ကို path အပိုင်းအဖြစ် ထည့်သည်။ ဒုတိယ လိုင်းသည်
အပိုင်းတစ်ခုစီကို သီးခြား quote လုပ်သည် — `/` ကို `safe=""` ဖြင့် ကာကွယ်သည်။
တတိယ လိုင်းသည် query string ကို `urlencode` ဖြင့် တည်ဆောက်သည်။
စတုတ္ထ လိုင်းသည် `_external=True` ၏ ရလဒ်ကို ပြသည်။

`url_for` တွင် အသုံးဝင်သည့် parameter များ ရှိသည်။

- `_external=True` — scheme နှင့် host ပါသည့် URL အပြည့်။
- `_anchor="top"` — `#top` ကို ထည့်သည်။
- `_method="GET"` — `METHOD` ကို ပြောင်းသည်။ form ကို GET ဖြင့် ပို့လိုလျှင်
 သုံးသည်။
- မသိသည့် parameter — query string အဖြစ် ထည့်သည်။ `url_for("items", page=2)`
 သည် `/items?page=2` ဖြစ်သည်။

**Trailing slash —** rule ကို `/items/` ဟု အဆုံးသတ်ထားလျှင် `/items` သို့
လာသည့် request ကို 308 ဖြင့် `/items/` သို့ ရွှေ့သည်။ rule ကို `/items` ဟု
အဆုံးမသတ်ထားလျှင် `/items/` သည် 404 ဖြစ်သည်။ ဤ ကွာခြားချက်သည်
စတင်လေ့လာသူကို မကြာခဏ ရှုပ်ထွေးစေသည်။ 308 ကို ရွေးရသည့် အကြောင်းမှာ
method နှင့် body ကို မပြောင်းဘဲ ထိန်းထားသဖြင့် ဖြစ်သည်။ 301 ဖြစ်လျှင်
client အချို့က POST ကို GET အဖြစ် ပြောင်းနိုင်သည်။

**Post/Redirect/Get —** form submit ပြီးနောက် response ကို တိုက်ရိုက်
မပြဘဲ `redirect(url_for(...))` ဖြင့် ပြန်ပို့ခြင်းသည် refresh လုပ်လျှင်
ထပ်မံ submit မဖြစ်စေရန် တားသည်။ `redirect` ၏ default status သည် 302 ဖြစ်သည်။
အမြဲတမ်း ရွှေ့လိုလျှင် 301 ကို သုံးသည်။

### 4.4 static file

CSS၊ JavaScript၊ ပုံ များကို `static/` folder ထဲတွင် ထားသည်။ Flask သည်
`/static/<path:filename>` route ကို အလိုအလျောက် မှတ်ပုံတင်ပေးသည်။
`url_for("static", filename="style.css")` သည် `/static/style.css` ကို ပြန်ပေးသည်။

```python
import mimetypes
for name in ["style.css", "app.js", "logo.png", "data.json", "notes.unknown"]:
    print(name, "->", mimetypes.guess_type(name)[0])
# → style.css -> text/css
# → app.js -> text/javascript
# → logo.png -> image/png
# → data.json -> application/json
# → notes.unknown -> None
```

server သည် ဖိုင်၏ extension မှ `Content-Type` ကို ဆုံးဖြတ်သည်။ မသိသည့်
extension အတွက် `None` ရပြီး Flask က `application/octet-stream` ကို သုံးသည်။
ထို အခါ browser က ဖိုင်ကို download လုပ်သည်၊ မဖွင့်ပါ။ ထို့ကြောင့် ဖိုင် အမည်
တွင် extension မှန်ရန် လိုသည်။

`static/` folder သည် application module ရှိသည့် folder ၏ အတွင်း တိုက်ရိုက်
ဖြစ်ရသည်။ `Flask(__name__, static_folder="assets")` ဖြင့် ပြောင်းနိုင်သည်။
ဖိုင်ကို ကိုယ်တိုင် ပြန်ပို့လိုလျှင် `send_from_directory(folder, filename)` ကို
သုံးသည်။ ၎င်းသည် path traversal (`../`) ကို တားသည်။ ဖိုင် လမ်းကြောင်းကို
လက်ဖြင့် ပေါင်းခြင်း မပြုရပါ။

### 4.5 request lifecycle

request တစ်ခုသည် handler တစ်ခုတည်းကို မဖြတ်ပါ။ အဆင့် ငါးခု ရှိသည်။

| အဆင့် | function | ဘယ်အခါ run သနည်း |
|---|---|---|
| 1 | routing | `environ` မှ path နှင့် method ကို ဆုံးဖြတ်သည် |
| 2 | `before_request` | handler မတိုင်မီ၊ မှတ်ပုံတင်သည့် အစီအစဉ်အတိုင်း |
| 3 | view | route ၏ handler |
| 4 | `after_request` | response ဖန်တီးပြီးနောက်၊ ပြောင်းပြန် အစီအစဉ် |
| 5 | `teardown_request` | အမှား ဖြစ်သည့်အခါပါ အမြဲ run သည် |

```python
LOG = []

def before_request():
    LOG.append("before")

def view():
    LOG.append("view")

def after_request():
    LOG.append("after")

def teardown_request():
    LOG.append("teardown")

before_request(); view(); after_request(); teardown_request()
print(" -> ".join(LOG))
# → before -> view -> after -> teardown
print(len(LOG))
# → 4
```

`before_request` က response တစ်ခုကို ပြန်ပေးလျှင် handler ကို မခေါ်တော့ပါ။
ထို ဂုဏ်သတ္တိကို authentication စစ်ဆေးရာတွင် သုံးသည် — token မမှန်လျှင်
`before_request` ထဲမှ 401 ကို ပြန်ပေးပြီး handler သို့ မရောက်ပါ။
`after_request` သည် response object ကို လက်ခံပြီး ပြန်ပေးရသည်။ မပြန်ပေးလျှင်
`None` ဖြစ်ပြီး အမှား ဖြစ်သည်။

`after_request` သည် မကိုင်တွယ်ရသေးသည့် exception ဖြစ်လျှင် မ run ပါ။
`teardown_request` ကမူ run သည်။ ထို့ကြောင့် ဖိုင်ပိတ်ခြင်း၊ lock ဖြေခြင်း
စသည့် သန့်ရှင်းရေး အလုပ်များကို `teardown_request` တွင် ထားရသည်။
`teardown_request` သည် exception object ကို parameter အဖြစ် လက်ခံသည်။
exception မရှိလျှင် ထို တန်ဖိုးသည် `None` ဖြစ်သည်။

### 4.6 စာသား၊ byte နှင့် Content-Length

Python ၏ `str` သည် စာလုံး အရေအတွက် ဖြစ်ပြီး HTTP ၏ `Content-Length` သည်
byte အရေအတွက် ဖြစ်သည်။ မြန်မာစာလုံးတစ်လုံးသည် UTF-8 တွင် သုံး byte ရှိသည်။
ထို့ကြောင့် နှစ်ခု မတူပါ။

```python
text = "မြန်မာ"
print(len(text), len(text.encode("utf-8")))
# → 6 18
print(len("hello"), len(b"hello"))
# → 5 5
```

စာလုံး ခြောက်လုံးသည် byte ဆယ့်ရှစ်လုံး ဖြစ်သည်။ `Content-Length` ကို
စာလုံး အရေအတွက်ဖြင့် သတ်မှတ်လျှင် client သည် byte များကို ဖြတ်တောက်လိမ့်မည်။
Flask သည် ဤတွက်ချက်မှုကို ကိုယ်တိုင် လုပ်ပေးသည်။ သို့သော် WSGI level တွင်
ကိုယ်တိုင် ရေးလျှင် byte အရေအတွက်ကို ကိုယ်တိုင် တွက်ရသည်။

`PATH_INFO` သည် server မှ percent-decode ပြီး ဖြစ်သည်။ `/a%20b` သည်
`/a b` အဖြစ် Flask သို့ ရောက်သည်။ ထို့ကြောင့် path variable ထဲတွင် `%20`
မတွေ့ပါ။ `+` ကို path တွင် decode မလုပ်ပါ — `+` သည် query string တွင်သာ
space ကို ကိုယ်စားပြုသည်။

```python
from urllib.parse import unquote
print(unquote("/a%20b/c"))
# → /a b/c
print(unquote("/a+b"))
# → /a+b
print(unquote("q=a+b"))
# → q=a+b
```

## 5. အဆင့် ၄ — Expert: WSGI၊ context နှင့် production

### 5.1 WSGI callable — framework ၏ အောက်ခံ စာချုပ်

WSGI application သည် function တစ်ခု ဖြစ်သည်။ parameter နှစ်ခု လက်ခံပြီး
iterable တစ်ခု ပြန်ပေးသည်။

- `environ` — request ၏ အချက်အလက်များ ပါသည့် `dict`။ key များသည် သတ်မှတ်
 ထားသည့် အမည်များ ဖြစ်သည်။
- `start_response(status, headers, exc_info=None)` — server က ပေးသည့်
 callback။ status နှင့် header ကို ထို function ဖြင့် အစောဆုံး သတ်မှတ်သည်။
- ပြန်ပေးသည့် iterable — `bytes` များကို yield လုပ်ရသည်။ `str` မရပါ။

| `environ` key | အဓိပ္ပာယ် | ဥပမာ |
|---|---|---|
| `REQUEST_METHOD` | method | `"GET"` |
| `PATH_INFO` | decode ပြီး path | `"/items/7"` |
| `QUERY_STRING` | `?` နောက်ပိုင်း မပြောင်းထားသည့် စာသား | `"limit=2"` |
| `CONTENT_TYPE` | body ၏ အမျိုးအစား | `"application/json"` |
| `CONTENT_LENGTH` | body ၏ byte အရေအတွက် | `"27"` |
| `HTTP_HOST` | `Host` header | `"example.test"` |
| `wsgi.input` | body ဖတ်သည့် file-like object | `BytesIO` |
| `wsgi.errors` | အမှား ရေးသည့် stream | `sys.stderr` |
| `wsgi.url_scheme` | `http` သို့မဟုတ် `https` | `"http"` |
| `wsgi.multithread` | thread များဖြင့် run ခြင်း | `True` |

header တစ်ခုစီသည် `HTTP_` ရှေ့ဆက်၊ စာလုံးအကြီး၊ `-` ကို `_` ပြောင်းသည့် key
အဖြစ် ရောက်သည်။ `User-Agent` သည် `HTTP_USER_AGENT` ဖြစ်သည်။ `Host` နှင့်
`Content-Type` သည် အထူးကိစ္စ ဖြစ်သဖြင့် `HTTP_` မပါပါ။

```python
import io

def application(environ, start_response):
    if (environ["REQUEST_METHOD"], environ["PATH_INFO"]) == ("GET", "/hello"):
        body = b"hello from wsgi\n"
        start_response("200 OK", [("Content-Type", "text/plain; charset=utf-8"),
                                  ("Content-Length", str(len(body)))])
        return [body]
    body = b"not found\n"
    start_response("404 NOT FOUND", [("Content-Type", "text/plain; charset=utf-8"),
                                      ("Content-Length", str(len(body)))])
    return [body]

ENVIRON = {
    "REQUEST_METHOD": "GET", "PATH_INFO": "/hello", "QUERY_STRING": "",
    "SERVER_NAME": "example.test", "SERVER_PORT": "80",
    "SERVER_PROTOCOL": "HTTP/1.1", "wsgi.version": (1, 0),
    "wsgi.url_scheme": "http", "wsgi.input": io.BytesIO(b""),
    "wsgi.errors": io.StringIO(), "wsgi.multithread": True,
    "wsgi.multiprocess": False, "wsgi.run_once": False,
}

captured = {}
def start_response(status, headers, exc_info=None):
    captured["status"], captured["headers"] = status, headers
    return lambda data: None

chunks = application(ENVIRON, start_response)
print(captured["status"])
# → 200 OK
print(captured["headers"])
# → [('Content-Type', 'text/plain; charset=utf-8'), ('Content-Length', '16')]
print(b"".join(chunks))
# → b'hello from wsgi\n'
ENVIRON["PATH_INFO"] = "/missing"
captured.clear()
application(ENVIRON, start_response)
print(captured["status"])
# → 404 NOT FOUND
```

ဤ function သည် Flask မပါဘဲ အလုပ်လုပ်သည်။ server က `environ` ကို တည်ဆောက်ပြီး
ထို function ကို ခေါ်သည်။ status နှင့် header ကို `start_response` ဖြင့်
သတ်မှတ်ပြီး body ကို `bytes` အဖြစ် ပြန်ပေးသည်။ `Content-Length` သည်
`len(body)` ဖြစ်သည် — byte အရေအတွက် ဖြစ်သည်။ Flask ၏ `app` object သည်
ဤစာချုပ်ကို ဖြည့်ဆည်းသည့် callable တစ်ခု ဖြစ်သည်။ `app(environ, start_response)`
ဟု တိုက်ရိုက် ခေါ်နိုင်သည်။ ထို အချက်ကို middleware ရေးသည့်အခါ သုံးသည်။

```python
def logging_middleware(app):
    def wrapped(environ, start_response):
        print("before", environ["PATH_INFO"])
        return app(environ, start_response)
    return wrapped

def fake_app(environ, start_response):
    start_response("200 OK", [("Content-Type", "text/plain")])
    return [b"ok"]

wrapped = logging_middleware(fake_app)
print(b"".join(wrapped({"PATH_INFO": "/x"}, lambda s, h, e=None: None)))
# → before /x
# → b'ok'
```

### 5.2 context local — `request` သည် ဘယ်လို ရှာသနည်း

handler တွင် `request` ကို parameter အဖြစ် မလွှဲပါ။ global variable လည်း
မဟုတ်ပါ။ `request` သည် `LocalProxy` တစ်ခု ဖြစ်သည်။ ၎င်းကို ဖတ်သည့်
အချိန်တိုင်း လက်ရှိ thread ၏ context ထဲမှ တန်ဖိုးကို ရှာသည်။ ထို သိမ်းဆည်းမှုကို
`ContextVar` ဖြင့် လုပ်သည်။ thread တစ်ခုစီတွင် ကိုယ်ပိုင် context ရှိသဖြင့်
request နှစ်ခု တစ်ပြိုင်နက် လာလျှင်လည်း တစ်ခုနှင့် တစ်ခု မရောပါ။

```text
thread-1          thread-2
+-------------+   +-------------+
| request ctx |   | request ctx |
| /items/1    |   | /items/2    |
+------+------+   +------+------+
       |                 |
   ContextVar        ContextVar
       |                 |
  +----+-----------------+----+
  | LocalProxy: request       |
  | read -> current ctx value |
  +---------------------------+
```

**Figure 5 — thread တစ်ခုစီ၏ request context**

ပုံရှင်းလင်းချက်။ ဘယ်ဘက် နှင့် ညာဘက် ကွက်နှစ်ခုသည် thread နှစ်ခု ဖြစ်သည်။
thread တစ်ခုစီတွင် ကိုယ်ပိုင် request context ရှိပြီး path တန်ဖိုး မတူပါ။
အလယ်ရှိ `LocalProxy` သည် တန်ဖိုး တစ်ခုကို ကိုယ်တိုင် မကိုင်ထားပါ။ ၎င်းကို
ဖတ်သည့် အချိန်တွင် လက်ရှိ thread ၏ `ContextVar` မှ တန်ဖိုးကို ယူသည်။
ထို့ကြောင့် `request.path` ဟု ရေးလိုက်သည့် code တစ်ခုတည်းသည် thread တစ်ခုတွင်
`/items/1` ကို ရပြီး အခြား thread တွင် `/items/2` ကို ရသည်။ အောက်ဆုံး ကွက်
တစ်ခုတည်းရှိခြင်းသည် code ကို ရိုးရှင်းစေသည်။ context မရှိသည့် နေရာတွင်
ဖတ်လျှင် `RuntimeError` ဖြစ်သည်။

```python
try:
    from flask import Flask, request
except ImportError:
    Flask = request = None

if Flask is None:
    print("[skip] context local ကို flask ဖြင့်သာ စမ်းနိုင်သည်")
else:
    app = Flask(__name__)

    @app.route("/who")
    def who():
        return request.path

    with app.test_request_context("/who"):
        print(request.path)
```

context မရှိဘဲ `request.path` ကို ဖတ်လျှင်
`RuntimeError: Working outside of request context.` ဟူသည့် အမှား ရသည်။
ထို အမှား၏ အဓိပ္ပာယ်မှာ "ဤ code သည် request တစ်ခု ကိုင်တွယ်နေသည့်
အချိန်တွင် မ run ပါ" ဖြစ်သည်။ အကြောင်းရင်း နှစ်မျိုး ရှိသည် — background
thread တွင် `request` ကို ဖတ်ခြင်း၊ သို့မဟုတ် module level တွင် ဖတ်ခြင်း။
ဖြေရှင်းချက်မှာ လိုအပ်သည့် တန်ဖိုးကို handler ထဲတွင် ကြိုတင် ယူပြီး
function သို့ parameter အဖြစ် လွှဲခြင်း ဖြစ်သည်။

`current_app` နှင့် `g` လည်း အလားတူ ဖြစ်သည်။ `current_app` သည် လက်ရှိ
application object ကို ရည်ညွှန်းသည်။ `g` သည် request တစ်ခုအတွင်း ဒေတာ
သိမ်းရန် နေရာ ဖြစ်သည် — request ပြီးလျှင် ပျက်သည်။ database connection ကို
`g` တွင် ထားပြီး `teardown_request` တွင် ပိတ်သည့် ပုံစံသည် ရိုးရာ ဖြစ်သည်။
`g` ကို global variable အဖြစ် မသုံးရပါ။ thread တစ်ခုစီတွင် မတူညီသည့်
တန်ဖိုး ရှိသဖြင့် module level ၏ list သို့မဟုတ် dict နှင့် အလုပ်မလုပ်ပါ။

### 5.3 routing table ၏ အတွင်းပိုင်း

Flask သည် route များကို Werkzeug ၏ `Map` ထဲတွင် `Rule` object အဖြစ်
သိမ်းသည်။ rule တစ်ခုစီတွင် path၊ method များ၊ endpoint နှင့် converter
များ ပါသည်။ request တစ်ခု လာလျှင် `Map.bind(...).match(path, method)` က
အောက်ပါ အလုပ်ကို လုပ်သည်။

1. path ကို အပိုင်းများ ခွဲသည်။
2. rule များကို အလေးချိန် (weight) အလိုက် စီထားသည့် အစီအစဉ်အတိုင်း စမ်းသည်။
 ကိန်းသေ အပိုင်း များသည့် rule သည် variable များသည့် rule ထက် ရှေ့တွင် ရှိသည်။
3. ကိုက်ညီလျှင် converter ဖြင့် တန်ဖိုးများကို ဖြုတ်သည်။
4. path ကိုက်သော်လည်း method မကိုက်လျှင် `MethodNotAllowed` ကို
 မြှင့်တင်သည်။ ထို exception တွင် `valid_methods` ပါသည်။
5. မည်သည့် rule မှ မကိုက်လျှင် `NotFound` ကို မြှင့်တင်သည်။

`/items/7` သည် static rule နှစ်ခု (`/` နှင့် `/items`) ကို မကိုက်ညီပါ။
`/items/<int:item_id>` သုံးခု (GET၊ PUT၊ DELETE) ကို ကိုက်ညီသည်။ ထို
သုံးခုထဲမှ method ကိုက်သည့် တစ်ခုကို ရွေးသည်။ ထို့ကြောင့် route တစ်ခုတည်း
မဟုတ်ဘဲ (path, method) အတွဲကို ရှာသည် ဟု နားလည်ရသည်။

rule အရေအတွက် များလာလျှင် ကုန်ကျစရိတ် မည်သို့ ပြောင်းသည်ကို
တိုင်းတာနိုင်သည်။

```python
table = {("GET", f"/r{i}"): f"/r{i}" for i in range(50)}
rules = list(table)

def by_dict():
    return table.get(("GET", "/r49"))

def by_scan():
    for method, path in rules:
        if method == "GET" and path == "/r49":
            return path

import timeit
n = 20000
td = timeit.timeit(by_dict, number=n)
ts = timeit.timeit(by_scan, number=n)
print("scan much slower than dict:", ts > td * 10)
# → scan much slower than dict: True
print(len(rules), "rules x", n, "calls")
# → 50 rules x 20000 calls
```

dict lookup သည် key ၏ hash ဖြင့် တိုက်ရိုက် ရှာသဖြင့် rule အရေအတွက်နှင့်
မသက်ဆိုင်ပါ။ linear scan သည် rule တစ်ခုချင်း နှိုင်းယှဉ်သဖြင့် အရေအတွက်
တိုးလျှင် အချိန် တိုးသည်။ တိုင်းတာရရှိသည့် အချိုးသည် ဆယ်ဆကျော် ဖြစ်သည်။
အချိန်တို ဂဏန်းကို ဤစာတမ်းတွင် မရေးထားပါ — ၎င်းသည် စက်၊ Python
ဗားရှင်း နှင့် rule အရေအတွက် အပေါ် မူတည်သဖြင့် မိမိ စက်တွင် ပြန်
run ကြည့်ရန် လိုသည်။ သို့သော် ဦးတည်ချက်သည် အတူတူ ဖြစ်သည် — ရှာသည့်
အလုပ်သည် တိုက်ရိုက် ဖြစ်လျှင် အရေအတွက် မကြီးလျှင် မြန်သည်။ Werkzeug သည်
static နှင့် dynamic ကို ခွဲထားသဖြင့် လက်တွေ့တွင် scan သည် rule
အနည်းငယ်အတွင်းသာ ဖြစ်သည်။

### 5.4 dev server ၏ thread model

`app.run()` သည် Werkzeug ၏ development server ကို စတင်သည်။ Flask 1.0 မှစပြီး
`threaded=True` သည် default ဖြစ်သည်။ ထို့ကြောင့် request တစ်ခုစီကို thread
တစ်ခုဖြင့် ကိုင်တွယ်သည်။ thread အရေအတွက်သည် တစ်ပြိုင်နက် လာသည့် request
အရေအတွက်အပေါ် မူတည်သည်။

thread များ ရှိခြင်းသည် module level ၏ ဒေတာကို အန္တရာယ် ဖြစ်စေသည်။
`items.append(...)` ကဲ့သို့ လုပ်ဆောင်မှုသည် atomic မဟုတ်ပါ။ thread နှစ်ခု
တစ်ပြိုင်နက် ရောက်လျှင် တစ်ခု၏ ပြောင်းလဲမှု ပျောက်နိုင်သည်။ ထို ပြဿနာကို
ဖြေရှင်းရန် `threading.Lock` ကို သုံးသည်။

```python
import threading

local = threading.local()
shared = []

def worker(value):
    local.value = value
    shared.append((threading.current_thread().name, local.value))

threads = [threading.Thread(target=worker, args=(i,), name=f"worker-{i}") for i in range(3)]
for t in threads:
    t.start()
for t in threads:
    t.join()
print(shared)
# → [('worker-0', 0), ('worker-1', 1), ('worker-2', 2)]
print(hasattr(local, "value"))
# → False
```

`local` သည် thread တစ်ခုစီတွင် ကိုယ်ပိုင် `value` ကို ထိန်းထားသည်။
thread သုံးခုက မတူညီသည့် တန်ဖိုး ရသည်။ main thread တွင် `value` မရှိပါ —
thread တစ်ခုတည်းအတွက် သိမ်းထားသဖြင့် ဖြစ်သည်။ ထို ဂုဏ်သတ္တိကြောင့်
Flask သည် request တစ်ခုစီ၏ ဒေတာကို မရောစေဘဲ ထိန်းနိုင်သည်။

သို့သော် `shared` သည် thread အားလုံး မြင်သည့် list ဖြစ်သည်။ ထို list ကို
ပြင်သည့် code သည် lock မပါလျှင် ပြိုင်ဆိုင်မှု ဖြစ်နိုင်သည်။ GIL သည်
bytecode တစ်ခုချင်းစီကို တစ်ပြိုင်နက် တစ်ခုသာ run စေသည်။ သို့သော်
လုပ်ဆောင်မှု တစ်ခုလုံးကို atomic မဖြစ်စေပါ။ `x += 1` သည် read၊ add၊
write သုံးဆင့် ဖြစ်ပြီး ကြားတွင် thread ပြောင်းနိုင်သည်။ ထို့ကြောင့်
ရေတွက်သည့် code တွင် lock လိုသည်။

dev server သည် production အတွက် မသင့်တော်ပါ။ အကြောင်းရင်း သုံးခု ရှိသည်။
ပထမ — ၎င်းသည် request အရေအတွက် များလျှင် မြန်မလာပါ။ ဒုတိယ — debug
mode တွင် browser မှ code run နိုင်သည့် console ပါသည်။ တတိယ — reloader သည်
ဖိုင် နှစ်ကြိမ် run စေသဖြင့် module level ၏ side effect များ နှစ်ကြိမ် ဖြစ်သည်။

### 5.5 production စဉ်းစားချက်

| အချက် | dev server | production |
|---|---|---|
| server | `app.run()` | gunicorn၊ uWSGI၊ waitress |
| process | တစ်ခု | worker များစွာ |
| debug | `True` | `False` အမြဲ |
| static file | Flask က ပို့သည် | nginx က ပို့သည် |
| TLS | မပါ | reverse proxy တွင် ရှိသည် |
| body အရေအတွက် | ကန့်သတ်ချက် မရှိ | `MAX_CONTENT_LENGTH` ဖြင့် ကန့်သတ်သည် |

gunicorn ဖြင့် run ရန် module တွင် `app` ဟူသည့် အမည်ဖြင့် object ကို
ထုတ်ထားရသည်။ command သည် `gunicorn -w 4 app:app` ပုံစံ ဖြစ်သည်။ `-w 4`
သည် worker လေး ခု ဖြစ်သည်။ worker တစ်ခုစီသည် process တစ်ခု ဖြစ်သဖြင့်
module level ၏ ဒေတာကို မျှမယူပါ။ ထို့ကြောင့် memory ထဲတွင် သိမ်းသည့်
`items` list သည် worker တစ်ခုစီတွင် သီးခြား ဖြစ်သည်။ ဒေတာကို မျှဝေလိုလျှင်
database သို့မဟုတ် cache ကို သုံးရသည်။ ဤအချက်သည် ဤ module ၏ ဥပမာများ
memory list ကို သုံးထားသဖြင့် production သို့ တိုက်ရိုက် မယူရသည့်
အကြောင်းရင်း ဖြစ်သည်။

`debug=True` ကို production တွင် ထားလျှင် traceback ကို browser တွင်
ပြသသဖြင့် code နှင့် လမ်းကြောင်း ပေါ်လွင်သည်။ ထို့အပြင် debugger သည်
PIN ဖြင့် ကာကွယ်ထားသော်လည်း PIN ကို ခန့်မှန်းနိုင်လျှင် server ပေါ်တွင်
code run နိုင်သည်။ ထို့ကြောင့် `debug` ကို ပတ်ဝန်းကျင် variable မှ ဖတ်ပြီး
production တွင် အမြဲ ပိတ်ထားရသည်။

`MAX_CONTENT_LENGTH` ကို သတ်မှတ်ခြင်းသည် ကြီးမားသည့် body ဖြင့်
memory ကို ဖြည့်သည့် တိုက်ခိုက်မှုကို တားသည်။ တန်ဖိုးထက် ကျော်လျှင် 413
ဖြစ်သည်။ JSON API တွင် `request.get_json()` ကို အသုံးပြုပြီး content type
မမှန်လျှင် 415 ပြန်ပေးခြင်းသည် client အမှားကို ရှင်းလင်းစွာ ပြသည်။

## 6. နှိုင်းယှဉ်ဇယား

### 6.1 Flask route နှင့် pure function router

| အချက် | Flask ဖြင့် | `lab.py` ၏ pure function |
|---|---|---|
| Route မှတ်ပုံတင်ခြင်း | `@app.route("/x")` decorator | `Router.add("GET", "/x", handler)` |
| Path variable | `<int:item_id>` | pattern ထဲ `<int:item_id>` ကို ခွဲဖတ်သည် |
| Method စစ်ဆေးခြင်း | Flask က 405 ပြန်ပေးသည် | `dispatch` က 405 ပြန်ပေးသည် |
| Response ဖန်တီးခြင်း | `jsonify`၊ `render_template` | `(status, payload)` tuple |
| Header | Framework က သတ်မှတ်သည် | ကိုယ်တိုင် သတ်မှတ်ရသည် |
| Server | `app.run()` | မလိုအပ်ပါ |
| လိုအပ်သည့် package | `pip install flask` | မရှိ (stdlib သာ) |

ဇယားပါ ညာဘက် ကော်လံသည် framework ကို အစားထိုးခြင်း မဟုတ်ပါ။
route ဆုံးဖြတ်ချက်၏ logic ကို framework မပါဘဲ စမ်းသပ်နိုင်ကြောင်း
ပြသခြင်း ဖြစ်သည်။ logic မှန်လျှင် framework ထဲ ထည့်သည့် အခါလည်း
မှန်သည်။ logic မှားလျှင် framework က ပြဿနာကို မဖျောက်နိုင်ပါ။

### 6.2 response အသွင်သုံးမျိုး နှိုင်းယှဉ်ချက်

| လိုအပ်ချက် | သုံးရန် | header | ဥပမာ |
|---|---|---|---|
| browser တွင် HTML ပြ | `render_template` | `text/html` | စာမျက်နှာ |
| program တစ်ခုသို့ ဒေတာ | `jsonify` | `application/json` | REST API |
| အခြား URL သို့ ရွှေ့ | `redirect(url_for(...))` | `Location` | form ပြီးနောက် |
| ဖိုင် ပို့ | `send_from_directory` | extension အလိုက် | ပုံ၊ PDF |
| ဘာမျှ မပို့ | `("", 204)` | မရှိ | DELETE အောင်မြင်မှု |
| အမှား | `abort(404)` | `text/html` သို့မဟုတ် JSON | မရှိသည့် အရာ |

ဤဇယားသည် "ဘယ်အခါ ဘာကို ပြန်ပေးမည်" ဆိုသည့် ဆုံးဖြတ်ချက်ကို အတိုချုံး
ပြသည်။ browser အတွက် ရေးသည့် route နှင့် API အတွက် ရေးသည့် route ကို
မရောစေရန် ဤခွဲခြားမှုကို သုံးသည်။ API route များတွင် HTML မပြန်ရပါ။
အမှား ဖြစ်လျှင်လည်း JSON ပြန်ရသည်။

### 6.3 request မှ ဖတ်သည့် နေရာ

| မေးခွန်း | ဖတ်သည့် နေရာ | တန်ဖိုး အမျိုးအစား |
|---|---|---|
| URL ၏ query parameter | `request.args` | `str` (list လည်း ရ) |
| form field | `request.form` | `str` |
| JSON body | `request.get_json()` | `dict`၊ `list`၊ `None` |
| ကုန်ကြမ်း body | `request.data` | `bytes` |
| header | `request.headers` | case-insensitive dict |
| cookie | `request.cookies` | `str` |
| ဖိုင် upload | `request.files` | `FileStorage` |

## 7. မည်သည့် အဆင့်ကို ဘယ်အချိန် သုံးရမည်

- **Beginner တွင် ရပ်ရန်** — script တစ်ခုကို browser မှ ခေါ်လိုက်ရုံ ဖြစ်လျှင် —
 route တစ်ခု၊ `return "..."` တစ်ခုဖြင့် လုံလောက်သည်။ status code နှင့်
 template ကို မလိုအပ်သေးပါ။
- **Core သို့ တက်ရန်** — အသုံးပြုသူထံမှ ဒေတာ လက်ခံရန် လိုလျှင်၊ သို့မဟုတ်
 HTML ကို ဒေတာနှင့် ပေါင်းရန် လိုလျှင် — form တစ်ခု ရှိသည်နှင့် `methods`၊
 `request.form`၊ `redirect` သုံးမျိုး လိုအပ်လာသည်။
- **Advanced သို့ တက်ရန်** — client အခြား (mobile app၊ JavaScript) က ခေါ်မည်
 ဆိုလျှင် — ထို အခါ status code နှင့် error body သည် စာချုပ် ဖြစ်လာသည်။
 URL ကို နေရာအမျိုးမျိုးတွင် တည်ဆောက်ရလျှင် `url_for` မဖြစ်မနေ လိုသည်။
- **Expert သို့ တက်ရန်** — တကယ့် အသုံးပြုသူ ရှိလာလျှင်၊ သို့မဟုတ်
 request များ တစ်ပြိုင်နက် လာလျှင် — ထို အခါ thread နှင့် process model၊
 context local၊ production server သုံးမျိုးကို နားလည်ရန် လိုသည်။

အဆင့်ကို ကျော်တက်၍ မရပါ။ status code ကို မသိဘဲ error handler ရေးလျှင်
အမှား နှစ်ဆ ဖြစ်သည်။

## 8. အမှားများ နှင့် သတိပြုရန်

- **404 နှင့် 405 ကို မခွဲခြားခြင်း** — path မရှိလျှင် 404၊ path ရှိပြီး
 method မကိုက်ညီလျှင် 405 ဖြစ်သည်။ နှစ်ခုလုံးကို 404 ဟု ပြန်လျှင် client က
 မှန်ကန်သည့် method ကို ရှာမတွေ့နိုင်ပါ။
- **`request.form['x']` ကို တိုက်ရိုက် သုံးခြင်း** — field မပါလျှင် 400 ဖြစ်သည်။
 `.get('x', '')` ဖြင့် ကာကွယ်ရမည်။ `get` ၏ default ကို မပေးလျှင် `None`
 ရကြောင်း သတိပြုရသည်။
- **`request.json` ကို content type မတိုက်ဆိုင်ဘဲ သုံးခြင်း** — `Content-Type`
 မမှန်လျှင် Flask 2.1 မှစပြီး 415 ဖြစ်သည်။ client အချို့က JSON ကို
 `text/plain` ဖြင့် ပို့သဖြင့် ထို အမှား ဖြစ်တတ်သည်။ `get_json(silent=True) or {}`
 ဖြင့် ကာကွယ်ခြင်း သို့မဟုတ် 415 ကို error handler ဖြင့် ရှင်းလင်းစွာ
 ပြန်ခြင်း လိုသည်။
- **`debug=True` ကို production တွင် ထားခြင်း** — traceback ကို browser တွင်
 ပြသသဖြင့် code နှင့် လမ်းကြောင်း ပေါ်လွင်သည်။ ထို့အပြင် debugger သည်
 အဝေးမှ code run နိုင်သည့် အန္တရာယ် ရှိသည်။
- **`redirect(url_for(...))` တွင် float ပေးခြင်း** — `<int:score>` နှင့်
 မကိုက်ညီလျှင် `BuildError` ဖြစ်သည်။ `int(total_score)` ဖြင့် ပြောင်းရမည်။
- **module အမည် `flask.py` ဖြစ်နေခြင်း** — `import flask` က ကိုယ့်ဖိုင်ကို
 ပြန်တွေ့သဖြင့် `ImportError` ဖြစ်သည်။ ဖိုင်အမည်ကို `app.py` ဟု ပေးရမည်။
- **`templates/` ကို နေရာမှားထားခြင်း** — `templates/` သည် application module
 ရှိသည့် folder ၏ အတွင်း တိုက်ရိုက် ဖြစ်ရသည်။ `app.py` ရှိသည့် နေရာတွင်
 မဟုတ်ဘဲ parent folder သို့မဟုတ် subfolder ထဲ ထားလျှင် `TemplateNotFound`
 ဖြစ်သည်။
- **`/items` နှင့် `/items/` ကို တူသည်ဟု ယူခြင်း** — rule ကို `/items` ဟု
 ရေးထားလျှင် `/items/` သည် 404 ဖြစ်သည်။ rule ကို `/items/` ဟု ရေးထားလျှင်
 `/items` ကို 308 ဖြင့် ရွှေ့သည်။ နှစ်ခုလုံးကို လိုလျှင် rule နှစ်ခု ရေးရသည်။
- **`errorhandler(Exception)` က 404 ကို ဖမ်းမည် ဟု ယူခြင်း** — ၎င်းသည်
 `HTTPException` ကို မဖမ်းပါ။ 404 ကို ဖမ်းလိုလျှင် `errorhandler(404)` ကို
 သီးခြား ရေးရသည်။
- **int နှင့် float ကို မခွဲခြားခြင်း** — `<int:score>` သည် `60.0` ကို
 လက်မခံပါ။ `/success/60.0` သည် 404 ဖြစ်သည်။
- **server ကို မရပ်ခြင်း** — development server သည် single process ဖြစ်ပြီး
 production အတွက် မသင့်တော်ပါ။ gunicorn ကဲ့သို့ WSGI server ကို သုံးရသည်။
- **မျှဝေ ဒေတာကို lock မပါဘဲ ပြင်ခြင်း** — thread များဖြင့် run သည့်
 dev server တွင် module level ၏ list ကို ပြိုင်တူ ပြင်လျှင် အချက်အလက်
 ပျောက်နိုင်သည်။ production တွင်လည်း worker တစ်ခုစီတွင် ဒေတာ သီးခြား
 ဖြစ်သဖြင့် memory list ကို ဒေတာသိုလှောင်ရာ အဖြစ် မသုံးရပါ။

## 9. ကိုယ်တိုင် စစ်ဆေးရန် မေးခွန်း

1. **(Beginner)** `@app.route` သည် function ကို ချက်ချင်း ခေါ်သလား။
 မခေါ်ပါ။ route ဇယားထဲ မှတ်ပုံတင်သာ ဖြစ်သည်။ request လာမှ ခေါ်သည်။
2. **(Beginner)** `@app.route("index")` သည် အဘယ်ကြောင့် အမှား ဖြစ်သနည်း။
 path သည် `/` ဖြင့် စရသည်။ `/` မပါလျှင် Flask က `ValueError` ဖြင့် ရပ်သည်။
3. **(Core)** GET နှင့် POST ကို route တစ်ခုတည်းတွင် ခွဲခြားနည်းကား အဘယ်နည်း။
 `methods=["GET", "POST"]` ပေးပြီး `request.method` ကို စစ်သည်။
4. **(Core)** `request.args` မှ ရသည့် တန်ဖိုးသည် ဘယ် အမျိုးအစား ဖြစ်သနည်း။
 `str` ဖြစ်သည်။ `?page=2` မှ `"2"` ရသည်။ ကိန်းအဖြစ် လိုလျှင် ကိုယ်တိုင်
 ပြောင်းရသည်။
5. **(Core)** `jsonify` နှင့် `json.dumps` ကွာခြားချက်ကား အဘယ်နည်း။
 `jsonify` သည် `Response` object ဖန်တီးပြီး `application/json` header ကို
 သတ်မှတ်သည်။ `json.dumps` သည် စာသားသာ ပြန်ပေးသည်။
6. **(Advanced)** `/items/abc` ကို `<int:item_id>` route သို့ ပို့လျှင် ဘာဖြစ်သနည်း။
 converter မကိုက်ညီသဖြင့် 404 ဖြစ်သည်။ handler ကို မခေါ်ပါ။
7. **(Advanced)** 405 response တွင် မည်သည့် header ပါရမည်နည်း။
 `Allow` header ပါရသည်။ ၎င်းတွင် ခွင့်ပြုသည့် method များကို ရေးသည်။
8. **(Advanced)** `after_request` နှင့် `teardown_request` ၏ ကွာခြားချက်ကား
 အဘယ်နည်း။ `after_request` သည် response ကို ပြင်ရန် ဖြစ်ပြီး exception
 ဖြစ်လျှင် မ run ပါ။ `teardown_request` သည် သန့်ရှင်းရေးအတွက် ဖြစ်ပြီး
 အမှား ဖြစ်လျှင်လည်း အမြဲ run သည်။
9. **(Expert)** WSGI application သည် ဘာကို ပြန်ပေးသနည်း။
 `bytes` များ ပါသည့် iterable ကို ပြန်ပေးသည်။ `str` မရပါ။ status နှင့်
 header ကို `start_response` ဖြင့် သတ်မှတ်သည်။
10. **(Expert)** thread တစ်ခုတွင် `request` ကို တိုက်ရိုက် ဖတ်နိုင်သော်လည်း
 background thread တွင် မဖတ်နိုင်သည့် အကြောင်းရင်းကား အဘယ်နည်း။
 `request` သည် လက်ရှိ thread ၏ context မှ တန်ဖိုးကို ယူသည့် `LocalProxy`
 ဖြစ်သည်။ background thread တွင် request context မရှိသဖြင့်
 `RuntimeError` ဖြစ်သည်။ လိုအပ်သည့် တန်ဖိုးကို ကြိုတင် ယူပြီး parameter
 အဖြစ် လွှဲရသည်။

## 10. အနှစ်ချုပ်

Flask သည် HTTP စာသားကို မဖတ်ပါ။ WSGI server က ဖတ်ပြီး `environ` dict
အဖြစ် ပြောင်းပေးသည်။ Flask ၏ အလုပ်သည် ထို dict ထဲမှ method နှင့် path ကို
ယူပြီး ကိုက်ညီသည့် function ကို ခေါ်ခြင်း ဖြစ်သည်။ `@app.route` သည်
function ကို မခေါ်ဘဲ ဇယားထဲ မှတ်ပုံတင်သည်။ request တစ်ခု လာမှ ခေါ်သည်။

Core အဆင့်တွင် လိုအပ်သည့် အစိတ်အပိုင်း ငါးခု ရှိသည် — `methods` ဖြင့်
GET/POST ကို ခွဲခြားခြင်း၊ `request.args`/`form`/`json` ဖြင့် ဒေတာ ဖတ်ခြင်း၊
`render_template` ဖြင့် HTML ထုတ်ခြင်း၊ `jsonify` ဖြင့် JSON ပြန်ခြင်း၊
status code ဖြင့် ရလဒ်၏ အဓိပ္ပာယ်ကို ပြခြင်း ဖြစ်သည်။ ဤငါးခုကို
တစ်ကြိမ် ရေးပြီးလျှင် route အသစ် တစ်ခုစီသည် ပုံစံတူ ဖြစ်သည်။

နောက်အဆင့်အနေဖြင့် `exercise.md` ရှိ လေ့ကျင့်ခန်း ခြောက်ခုကို
`lab.py` နှင့် နှိုင်းယှဉ်ပြီး ကိုယ်တိုင် ရေးကြည့်ရန် အကြံပြုသည်။
ထို့နောက် `templates/` နှင့် `static/` ကို အသုံးပြုသည့် စာမျက်နှာ နှစ်ခုကို
ထပ်ထည့်ပြီး browser မှ ဖွင့်ကြည့်လျှင် ဤ module ၏ အစိတ်အပိုင်း အားလုံး
တစ်ကြိမ် ပြန်လည် အသုံးချခံရသည်။

