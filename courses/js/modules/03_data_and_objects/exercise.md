# Module 03 — လေ့ကျင့်ခန်းများ

ဤလေ့ကျင့်ခန်း ၄ ခုသည် `explanation.md` ၏ သဘောတရားများကို Python ဖြင့် ပြန်လည် တည်ဆောက်စေသည်။ JavaScript engine မလိုပါ — Python stdlib သာ သုံးသည် (`copy`၊ `json`)။ အဖြေများကို `solution.md` တွင် ဖော်ပြထားပြီး `lab.py` တွင် run စစ်ထားသည်။ JS demo များသည် `code/src/` ထဲတွင် ရှိသည်။

## Exercise 1 — array methods: mutating vs non-mutating

**ရည်ရွယ်ချက်** — `map`၊ `filter`၊ `reduce` ၏ non-mutating သဘောတရားနှင့် mutating method ၏ ကွာခြားချက်ကို နားလည်ရန်။

`scores = [72, 88, 95, 61, 88]` ကို အသုံးပြုပါ။

1. **Mutating** — `stack = [1, 2]` ပေါ်တွင် `append(3)` (push)၊ `pop()` လုပ်ပါ။ Stack သည် `[1, 2]` ပြန်ဖြစ်ပြီး popped သည် `3` ဖြစ်ရမည်။
2. **Non-mutating** — `scores[1:3]` (slice)၊ `[s * 2 for s in scores]` (map)၊ `[s for s in scores if s >= 70]` (filter)၊ `sum(passed)` (reduce) ကို လုပ်ပါ။ ရလဒ်များသည် `[88, 95]`၊ `[144, 176, 190, 122, 176]`၊ `[72, 88, 95, 88]`၊ `343` ဖြစ်ရမည်။ မူရင်း `scores` သည် မပြောင်းလဲဘဲ ကျန်ရမည်။
3. **Search/test** — `next((s for s in scores if s > 90), None)` (find)၊ `any(s < 65 ...)` (some)၊ `all(s >= 60 ...)` (every) ကို လုပ်ပါ။ ရလဒ် `95`၊ `True`၊ `True` ဖြစ်ရမည်။

အောင်မြင်မှုကို စစ်သည့် နည်းလမ်း — `[OK] exercise_1 — array methods passed` ပေါ်လာရမည်။ Slice `[88, 95]`၊ map `[144, 176, 190, 122, 176]`၊ filter `[72, 88, 95, 88]`၊ total `343` ဖြစ်ပြီး မူရင်း `scores` မပြောင်းလဲရပါ။

## Exercise 2 — object properties, statics, computed keys, references

**ရည်ရွယ်ချက်** — Object ၏ key-value သဘောတရား၊ missing key၊ computed key နှင့် reference မျှဝေမှုကို နားလည်ရန်။

`user = {"name": "Aung", "role": "student"}` ကို အသုံးပြုပါ။

1. `user["name"]` သည် `"Aung"` (dot access)၊ `user.get("missing")` သည် `None` (JS undefined ကိုယ်စား) ဖြစ်ရမည်။
2. Add (`user["level"] = 2`)၊ update (`user["role"] = "mentor"`)၊ delete (`del user["level"]`) လုပ်ပါ။ ရလဒ်သည် `{"name": "Aung", "role": "mentor"}` ဖြစ်ရမည်။
3. `list(user.keys())`၊ `list(user.values())`၊ `[list(pair) for pair in user.items()]` သည် `["name", "role"]`၊ `["Aung", "mentor"]`၊ `[["name", "Aung"], ["role", "mentor"]]` ဖြစ်ရမည် — insertion order ထိန်းသိမ်းသည်။
4. Computed key — `field = "score"` ဖြင့် `{field: 95, f"{field}Max": 100}` ဖန်တီးပါ။ `{"score": 95, "scoreMax": 100}` ဖြစ်ရမည်။
5. Reference — `alias = user; alias["role"] = "admin"` လုပ်လျှင် `user["role"]` သည် `"admin"` ဖြစ်ရမည် (နာမည် နှစ်ခု၊ object တစ်ခု)။

အောင်မြင်မှုကို စစ်သည့် နည်းလမ်း — `[OK] exercise_2 — objects and properties passed` ပေါ်လာရမည်။ Keys `["name", "role"]`၊ values `["Aung", "mentor"]`၊ computed record `{"score": 95, "scoreMax": 100}`၊ alias mutation သည် မူရင်းတွင် မြင်ရရမည်။

## Exercise 3 — destructuring, spread, rest, shallow vs deep

**ရည်ရွယ်ချက်** — ဖြုတ်ထုတ်/ဖြန့်/စု syntax နှင့် shallow copy အန္တရာယ်ကို နားလည်ရန်။

1. Array destructuring (hole ပါ) — `first, _, third = ["a", "b", "c"]` → `first == "a"`၊ `third == "c"`။
2. Object destructuring (default ပါ) — `source = {"name": "Aung"}` မှ `name = source["name"]`၊ `role = source.get("role", "guest")` → `"Aung"`၊ `"guest"`။
3. Rest — `head, *tail = [1, 2, 3, 4]` → `head == 1`၊ `tail == [2, 3, 4]`။ Object rest — `obj = {"id": 7, "name": "Aung", "role": "mentor"}` မှ `{k: v for k, v in obj.items() if k != "id"}` → `{"name": "Aung", "role": "mentor"}`။
4. Spread merge — `base = {"theme": "dark", "fontSize": 14}`၊ `merged = {**base, "fontSize": 16, "lang": "my"}` → `{"theme": "dark", "fontSize": 16, "lang": "my"}`။ Base ၏ `fontSize` သည် `14` အတိုင်း ကျန်ရမည် (နောက်မှ လာသော key အနိုင်ရ)။
5. **Shallow vs deep** — `state = {"count": 1, "items": ["x"]}`၊ `shallow = {**state}`၊ `shallow["items"].append("y")` လုပ်လျှင် `state["items"]` သည် `["x", "y"]` ဖြစ်ရမည် (nested list မျှသုံး!)။ `deep = copy.deepcopy({"count": 1, "items": ["x"]})`၊ `deep["items"].append("z")` လုပ်လျှင် `deep["items"]` သည် `["x", "z"]` ဖြစ်ပြီး မူရင်းနှင့် သီးခြား ဖြစ်ရမည်။

အောင်မြင်မှုကို စစ်သည့် နည်းလမ်း — `[OK] exercise_3 — destructuring, spread, rest passed` ပေါ်လာရမည်။ Shallow copy ၏ nested list မျှဝေမှုကြောင့် `state["items"] == ["x", "y"]` ဖြစ်ရမည်။ Deep clone သည် မူရင်းနှင့် သီးခြား ဖြစ်ရမည်။ JS ဘက်တွင် spread သည် shallow၊ `structuredClone` သည် deep ဖြစ်ကြောင်း `code/src/destructure-spread.js` ၌ ပြထားသည်။

## Exercise 4 — prototype chain, instanceof, ESM import rules

**ရည်ရွယ်ချက်** — Prototype lookup၊ instanceof နှင့် ES module ၏ import/cache စည်းမျဉ်းကို နားလည်ရန်။

1. **Prototype chain** — dict များကို `"__proto__"` key ဖြင့် ချိတ်ဆက်ပါ — `object_proto = {"toString": "object toString"}`၊ `shape_proto = {"describe": "shape describe", "__proto__": object_proto}`၊ `rect_proto = {"area": "rect area", "__proto__": shape_proto}`၊ `rect = {"width": 3, "height": 4, "__proto__": rect_proto}`။ `proto_lookup(obj, key)` ကို ရေးပါ — chain ကို လျှောက်ရှာပြီး `"__proto__"` key ကို ကျော်ရမည်၊ မတွေ့လျှင် `None` ပြန်ရမည်။ `width` (own)၊ `area` (တစ်ဆင့်)၊ `describe` (နှစ်ဆင့်)၊ `toString` (root) တို့ ရရမည်၊ `missing` သည် `None`။
2. **instanceof** — `instance_of(obj, proto)` ကို ရေးပါ — chain ပေါ်တွင် proto ရှိမရှိ identity (`is`) ဖြင့် လျှောက်စစ်ရမည်။ `rect` သည် `rect_proto`၊ `shape_proto`၊ `object_proto` တို့နှင့် True၊ unrelated proto နှင့် False ဖြစ်ရမည်။
3. **ESM import** — `import_ok(specifier)` ကို ရေးပါ — `.` ဖြင့် စသော relative specifier သည် `.js` ဖြင့် ဆုံးမှ True၊ bare specifier သည် True။ `"./lib/math-utils.js"` → True၊ `"./lib/math-utils"` → False၊ `"@modelcontextprotocol/sdk/server/mcp.js"` → True။
4. **Module cache** — `load_module(path)` ကို dict cache ဖြင့် ရေးပါ။ Path တူညီသော ခေါ်ဆိုမှု နှစ်ကြိမ်သည် namespace object အတိုင်း (`is`) ပြန်ရမည်။

အောင်မြင်မှုကို စစ်သည့် နည်းလမ်း — `[OK] exercise_4 — prototype chain and module rules passed` ပေါ်လာရမည်။ Lookup သည် own/one-level/two-level/root အဆင့်များ မှန်ရမည်၊ `missing` သည် `None`၊ ESM relative extension မပါလျှင် False၊ module cache သည် object အတိုင်း ပြန်ရမည်။

## စစ်ဆေးနည်း

```bash
python3 modules/03_data_and_objects/lab.py
```

အောင်မြင်လျှင် `[PASS] All 4/4 exercises passed successfully.` ထွက်မည် ဖြစ်သည်။ အဖြေအပြည့်အစုံနှင့် တကယ် run ရလဒ်များကို `solution.md` တွင် ကြည့်ပါ။
