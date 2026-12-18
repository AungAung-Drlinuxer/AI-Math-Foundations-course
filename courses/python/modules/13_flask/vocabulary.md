# Module 13 — Vocabulary

ဤ module တွင် သုံးထားသည့် technical term များကို English အတိုင်းထားပြီး မြန်မာလို အတိုချုပ် ရှင်းပြထားသည်။

| Term | မြန်မာ ရှင်းလင်းချက် | တွေ့ရသည့်နေရာ |
|---|---|---|
| **Flask** | Python အတွက် micro web framework ဖြစ်သည်။ route၊ template နှင့် JSON ဟူသည့် အခြေခံ အလုပ်များကိုသာ တာဝန်ယူသည် | 1. ပြဿနာ |
| **WSGI** | Web Server Gateway Interface ဖြစ်သည်။ HTTP စာသားကို server မှ ဖတ်ပြီး `environ` dict အဖြစ် application သို့ ပေးသည့် စံ ဖြစ်သည် | 1. ပြဿနာ |
| **route** | (method, path) အတွဲကို ပြန်ပေးရမည့် function နှင့် ချိတ်ဆက်သည့် မှတ်ပုံတင်ချက် ဖြစ်သည် | 1. ပြဿနာ |
| **decorator-based routing** | `@app.route("/path")` ကဲ့သို့ decorator ဖြင့် function ကို route ဇယားထဲ မှတ်ပုံတင်သည့် နည်းလမ်း ဖြစ်သည် | 3. Core |
| **endpoint** | route ၏ function အမည် ဖြစ်ပြီး `url_for` နှင့် routing table အတွက် အသုံးပြုသည် | 3. Core |
| **request object** | လက်ရှိ request ကို ရည်ညွှန်းသည့် context local ဖြစ်သည်။ parameter အဖြစ် မလွှဲဘဲ handler ထဲတွင် တိုက်ရိုက် သုံးသည် | 3. Core |
| **request lifecycle** | request တစ်ခု အတွင်း run သည့် အဆင့် ငါးခု — routing၊ `before_request`၊ view၊ `after_request`၊ `teardown_request` ဖြစ်သည် | 4. Advanced |
| **GET** | အချက်အလက် ဖတ်သည့် method ဖြစ်သည်။ parameter များသည် URL ၏ query string တွင် ပါပြီး ထပ်ခေါ်လျှင် ရလဒ် တူညီသည် | 3. Core |
| **POST** | အချက်အလက် ပို့သည့် method ဖြစ်သည်။ parameter များသည် request body တွင် ပါပြီး ထပ်ခေါ်လျှင် ဒေတာ ထပ်တိုးနိုင်သည် | 3. Core |
| **query string** | URL ၏ `?` နောက်ပိုင်း စာသား ဖြစ်ပြီး `request.args` ဖြင့် ဖတ်သည် | 2. Beginner |
| **HTTP status code** | response ၏ ပထမလိုင်းတွင် ပါသည့် ဂဏန်း သုံးလုံး ဖြစ်သည်။ 2xx အောင်မြင်မှု၊ 4xx client အမှား၊ 5xx server အမှား ကို ပြသည် | 4. Advanced |
| **405 Method Not Allowed** | path ရှိသော်လည်း ထို method ကို ခွင့်မပြုသည့် အခါ ပြန်ပေးသည့် status ဖြစ်သည် | 4. Advanced |
| **`Allow` header** | 405 response တွင် ခွင့်ပြုသည့် method များကို ရေးသည့် header ဖြစ်သည် | 4. Advanced |
| **`request.args`** | URL ၏ query parameter များကို ဖတ်သည့် `MultiDict` ဖြစ်သည်။ တန်ဖိုးများသည် အမြဲ `str` ဖြစ်သည် | 3. Core |
| **`request.form`** | HTML form body ကို ဖတ်သည့် နေရာ ဖြစ်သည်။ `application/x-www-form-urlencoded` ပုံစံ ဖြစ်သည် | 3. Core |
| **`request.json`** | JSON body ကို `dict` အဖြစ် ဖတ်သည့် နေရာ ဖြစ်သည်။ `get_json(silent=True)` သည် exception မမြှင့်ဘဲ `None` ပြန်ပေးသည် | 3. Core |
| **Jinja2 template** | HTML ကို သီးခြားဖိုင်ထားပြီး `{{ }}`၊ `{% %}` နှင့် `{# #}` ဖြင့် ဒေတာနှင့် ပေါင်းသည့် template engine ဖြစ်သည် | 3. Core |
| **`render_template`** | template ဖိုင်ကို ဖတ်ပြီး ကွက်လပ်များကို တန်ဖိုးဖြင့် ဖြည့်ကာ HTML ထုတ်သည့် function ဖြစ်သည် | 3. Core |
| **autoescape** | `{{ }}` ထဲရှိ `<` နှင့် `>` ကဲ့သို့ စာလုံးများကို escape လုပ်သဖြင့် XSS တိုက်ခိုက်မှုကို တားသည့် အလုပ်ဖြစ်သည် | 3. Core |
| **`jsonify`** | `dict` သို့မဟုတ် `list` ကို `application/json` header ပါသည့် `Response` object အဖြစ် ပြောင်းသည် | 3. Core |
| **`url_for`** | endpoint အမည်နှင့် parameter မှ URL ကို တည်ဆောက်သည့် function ဖြစ်သည် | 4. Advanced |
| **converter** | `<int:item_id>`၊ `<float:amount>` နှင့် `<path:name>` ကဲ့သို့ URL အပိုင်းကို မည်သို့ ဖတ်မည် ဆုံးဖြတ်သည့် အပိုင်း ဖြစ်သည် | 4. Advanced |
| **`environ`** | WSGI server မှ တည်ဆောက်သည့် request dict ဖြစ်သည်။ `REQUEST_METHOD` နှင့် `PATH_INFO` ကဲ့သို့ key များ ပါသည် | 5. Expert |
| **`start_response`** | WSGI application က status နှင့် header ကို သတ်မှတ်ရန် server မှ ရရှိသည့် callback ဖြစ်သည် | 5. Expert |
