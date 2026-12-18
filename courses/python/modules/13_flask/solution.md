# Module 13 — အဖြေများ

ဤဖိုင်ရှိ code များသည် `lab.py` ၏ logic နှင့် တူညီသည်။ Flask install မလိုအပ်ပါ။
အပိုင်းတစ်ခုစီကို ယခင် အပိုင်း၏ code ပေါ်တွင် ဆက်တည်ဆောက်ထားသည်။

## Exercise 1 — Route ဇယား တည်ဆောက်ခြင်း

```python
class Router:
    def __init__(self):
        self.routes = []

    def add(self, method, pattern, handler):
        self.routes.append((method.upper(), pattern, handler))

    def match(self, path):
        wanted = [part for part in path.split("/") if part]
        found = []
        for method, pattern, handler in self.routes:
            parts = [part for part in pattern.split("/") if part]
            if len(parts) != len(wanted):
                continue
            params = {}
            matched = True
            for piece, value in zip(parts, wanted):
                if piece.startswith("<") and piece.endswith(">"):
                    converter, name = piece[1:-1].split(":")
                    if converter == "int":
                        if not value.isdigit():
                            matched = False
                            break
                        params[name] = int(value)
                    else:
                        params[name] = value
                elif piece != value:
                    matched = False
                    break
            if matched:
                found.append((method, params, handler))
        return found
```

ရှင်းလင်းချက် —

- `wanted` သည် path ၏ အပိုင်းများ ဖြစ်သည်။ အလွတ် အပိုင်းများကို
  ဖယ်ထားသဖြင့် `/items/` နှင့် `/items` သည် တူညီသည်။
- အပိုင်း အရေအတွက် မတူလျှင် ကျော်လိုက်သည်။ ဤစစ်ဆေးမှုက
  ကွက်လပ်ဖြည့် matching ကို ရိုးရှင်းစေသည်။
- `<int:item_id>` ကို `[1:-1]` ဖြင့် ဖြုတ်ပြီး `:` ဖြင့် ခွဲသည်။
- `value.isdigit()` မှားလျှင် route ကို မကိုက်ညီဟု သတ်မှတ်သည်။ ဤအချက်က
  Exercise 3 ၏ အဓိက အချက် ဖြစ်သည်။
- `match` သည် route တစ်ခုတည်းကို မဟုတ်ဘဲ ကိုက်ညီသမျှ အားလုံးကို
  ပြန်ပေးသည်။ ထို့ကြောင့် 405 ကို ခွဲခြားနိုင်သည်။

`ToDoApp` အပိုင်း —

```python
class ToDoApp:
    def __init__(self, items=None):
        source = DEFAULT_ITEMS if items is None else items
        self.items = [dict(row) for row in source]
        self.router = Router()
        self.router.add("GET", "/", self.home)
        self.router.add("GET", "/items", self.list_items)
        self.router.add("POST", "/items", self.create_item)
        self.router.add("GET", "/items/<int:item_id>", self.read_item)
        self.router.add("PUT", "/items/<int:item_id>", self.update_item)
        self.router.add("DELETE", "/items/<int:item_id>", self.delete_item)

    def home(self, params, request):
        return 200, "Welcome To The Sample To DO List App"

    def dispatch(self, method, path, request=None):
        candidates = self.router.match(path)
        if not candidates:
            return 404, {"error": "not found"}
        for candidate_method, params, handler in candidates:
            if candidate_method == method.upper():
                return handler(params, request)
        return 405, {"error": "method not allowed"}
```

မျှော်လင့်ရလဒ် —

```text
GET /            → (200, 'Welcome To The Sample To DO List App')
GET /missing     → (404, {'error': 'not found'})
route အရေအတွက်   → 6
```

## Exercise 2 — JSON response နှင့် list endpoint

```python
import json

def as_json(payload):
    if isinstance(payload, str):
        return payload
    return json.dumps(payload, sort_keys=True)

def list_items(self, params, request):
    return 200, [dict(row) for row in self.items]
```

`dict(row)` ဖြင့် မိတ္တူ ပြန်ပေးသည်။ မူရင်း dict ကို တိုက်ရိုက် ပြန်ပေးလျှင်
handler အပြင်ဘက်မှ ပြောင်းလဲမှုက ဒေတာကို ထိခိုက်နိုင်သည်။

မျှော်လင့်ရလဒ် —

```text
GET /items → (200, [{'id': 1, ...}, {'id': 2, ...}])
as_json    → '[{"description": "This is item 1", "id": 1, "name": "Item 1"}, ...]'
အလျား      → 2
```

## Exercise 3 — Variable rule နှင့် 404

```python
def read_item(self, params, request):
    item = next((row for row in self.items if row["id"] == params["item_id"]), None)
    if item is None:
        return 404, {"error": "item not found"}
    return 200, dict(item)
```

`next` ၏ ဒုတိယ argument သည် default ဖြစ်သည်။ မပေးလျှင် `StopIteration`
ဖြစ်သည်။ `params["item_id"]` သည် `match` က ဖြုတ်ပေးလိုက်သည့် ကိန်းပြည့်
ဖြစ်သည်။ `/items/abc` သည် `match` အဆင့်တွင် ကျဆင်းသဖြင့် ဤ handler သို့
မရောက်ပါ။

မျှော်လင့်ရလဒ် —

```text
GET /items/2   → (200, {'id': 2, 'name': 'Item 2', 'description': 'This is item 2'})
GET /items/99  → (404, {'error': 'item not found'})
GET /items/abc → (404, {'error': 'not found'})
```

## Exercise 4 — 405 Method Not Allowed

```python
def dispatch(self, method, path, request=None):
    candidates = self.router.match(path)
    if not candidates:
        return 404, {"error": "not found"}
    for candidate_method, params, handler in candidates:
        if candidate_method == method.upper():
            return handler(params, request)
    return 405, {"error": "method not allowed"}
```

အစီအစဉ်သည် အရေးကြီးသည်။ ပထမ `match` က path ကို စစ်သည်။ ရလဒ် အလွတ်
ဖြစ်လျှင် 404 ဖြစ်သည်။ ရလဒ် ရှိသော်လည်း method တစ်ခုမျှ မကိုက်ညီလျှင်
loop ပြီးဆုံးပြီး 405 သို့ ရောက်သည်။ `method.upper()` ကြောင့် `"get"` နှင့်
`"GET"` သည် တူညီသည်။

မျှော်လင့်ရလဒ် —

```text
POST /          → (405, {'error': 'method not allowed'})
DELETE /items    → (405, {'error': 'method not allowed'})
PUT /items/1     → (200, {'id': 1, ...})
/items/1 method  → ['DELETE', 'GET', 'PUT']
```

## Exercise 5 — POST ဖြင့် item ဖန်တီးခြင်း

```python
def create_item(self, params, request):
    payload = (request or {}).get("json") or {}
    if "name" not in payload:
        return 400, {"error": "name is required"}
    new_item = {
        "id": self.items[-1]["id"] + 1 if self.items else 1,
        "name": payload["name"],
        "description": payload.get("description", ""),
    }
    self.items.append(new_item)
    return 201, dict(new_item)
```

- `(request or {}).get("json") or {}` — request မပါလျှင် သို့မဟုတ် body
  မပါလျှင် dict အလွတ် ဖြစ်သည်။ ထို့ကြောင့် `None` ကို မခေါ်မိပါ။
- `self.items[-1]["id"] + 1 if self.items else 1` — စာရင်း အလွတ် ဖြစ်လျှင်
  `IndexError` မဖြစ်စေရန် ကာကွယ်သည်။
- `description` ကို `.get` ဖြင့် ဖတ်သဖြင့် မပါလျှင် အလွတ် စာသား ဖြစ်သည်။
  မူရင်း `api.py` တွင် တိုက်ရိုက် ဖတ်သဖြင့် 500 အမှား ဖြစ်နိုင်သည်။
- အောင်မြင်လျှင် 201 — HTTP တွင် ဖန်တီးမှု အောင်မြင်သည့် အခါ သုံးသည့်
  status ဖြစ်သည်။

မျှော်လင့်ရလဒ် —

```text
POST /items {'name': 'Item 3', 'description': 'added'} → (201, {'id': 3, 'name': 'Item 3', 'description': 'added'})
POST /items {}                                        → (400, {'error': 'name is required'})
GET /items (ထည့်ပြီးနောက်)                              → အလျား 3
```

## Exercise 6 — PUT နှင့် DELETE

```python
def update_item(self, params, request):
    item = next((row for row in self.items if row["id"] == params["item_id"]), None)
    if item is None:
        return 404, {"error": "item not found"}
    payload = (request or {}).get("json") or {}
    item["name"] = payload.get("name", item["name"])
    item["description"] = payload.get("description", item["description"])
    return 200, dict(item)

def delete_item(self, params, request):
    before = len(self.items)
    self.items = [row for row in self.items if row["id"] != params["item_id"]]
    if len(self.items) == before:
        return 404, {"error": "item not found"}
    return 200, {"result": "item deleted"}
```

`payload.get("name", item["name"])` သည် မပါသည့် field အတွက် မူလ တန်ဖိုးကို
ပြန်ပေးသည်။ ထို့ကြောင့် တစ်ပိုင်းတည်း ပြင်ဆင်မှု (partial update) ဖြစ်သည်။
`delete_item` တွင် ဖျက်ပြီးနောက် အရေအတွက် မပြောင်းလျှင် မရှိသည့် item
ဖြစ်သည်ဟု သတ်မှတ်ပြီး 404 ပြန်ပေးသည်။ မူရင်း code သည် မည်သည့် အခြေအနေ
တွင်မဆို အောင်မြင်သည်ဟု ပြန်ပေးသဖြင့် client က မှားယွင်း နားလည်နိုင်သည်။

မျှော်လင့်ရလဒ် —

```text
PUT /items/1 {'name': 'Updated Item'} → (200, {'id': 1, 'name': 'Updated Item', 'description': 'This is item 1'})
DELETE /items/2                      → (200, {'result': 'item deleted'})
GET /items/2                         → (404, {'error': 'item not found'})
DELETE /items/2 (ဒုတိယအကြိမ်)         → (404, {'error': 'item not found'})
GET /items                           → အလျား 1
```

## ပေါင်းစပ် စမ်းသပ်ခြင်း

```text
python3 modules/13_flask/lab.py
# → [OK] EX_1 ... [OK] EX_6
# → [PASS] All 6/6 exercises passed successfully.
```

အဖြေတစ်ခုစီသည် သီးခြား `ToDoApp()` object ဖြင့် စမ်းသပ်သဖြင့်
exercise တစ်ခု၏ ပြောင်းလဲမှုက နောက်တစ်ခုကို မထိခိုက်ပါ။
