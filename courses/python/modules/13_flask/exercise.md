# Module 13 — လေ့ကျင့်ခန်း

ဤလေ့ကျင့်ခန်းများသည် Flask ၏ route logic ကို standard library ဖြင့်
ပြန်လည် တည်ဆောက်ပြီး စမ်းသပ်သည်။ Flask install မလုပ်ထားလည်း run နိုင်သည်။
`lab.py` ရှိ `exercise_1` … `exercise_6` နှင့် တစ်ခုချင်း ကိုက်ညီသည်။

စတင်ရန် `Router` class ကို အောက်ပါအတိုင်း တည်ဆောက်ပါ။ `(method, pattern)`
ကို handler သို့ ချိတ်ဆက်သည့် ဇယား ဖြစ်သည်။

```python
class Router:
    def __init__(self):
        self.routes = []

    def add(self, method, pattern, handler):
        self.routes.append((method.upper(), pattern, handler))
```

## Exercise 1 — Route ဇယား တည်ဆောက်ခြင်း

`match(path)` method ကို ထည့်ပါ။ ရည်ရွယ်ချက်မှာ path တစ်ခုအတွက်
ကိုက်ညီသည့် route အားလုံးကို `(method, params, handler)` tuple စာရင်းအဖြစ်
ပြန်ပေးခြင်း ဖြစ်သည်။ `params` သည် variable တန်ဖိုးများ ပါသည့် dict ဖြစ်သည်။

ပြီးလျှင် `ToDoApp` class တစ်ခု တည်ဆောက်ပြီး route ၆ ခု မှတ်ပုံတင်ပါ —
`GET /`၊ `GET /items`၊ `POST /items`၊ `GET /items/<int:item_id>`၊
`PUT /items/<int:item_id>`၊ `DELETE /items/<int:item_id>`။
`dispatch(method, path, request=None)` က `(status, payload)` tuple ပြန်ရမည်။

စစ်ဆေးရန် —

- `GET /` ၏ status သည် 200 ဖြစ်ရမည်။
- body သည် `Welcome To The Sample To DO List App` ဖြစ်ရမည်။
- မသိသော path သည် 404 နှင့် `{"error": "not found"}` ပြန်ရမည်။
- route အရေအတွက်သည် ၆ ခု ဖြစ်ရမည်။

## Exercise 2 — JSON response နှင့် list endpoint

`GET /items` သည် item ၂ ခု ပါသည့် JSON array ကို 200 ဖြင့် ပြန်ရမည်။
`jsonify` ၏ အလုပ်ကို အတုယူသည့် `as_json(payload)` function ကို ရေးပါ —
စာသား ဖြစ်လျှင် တိုက်ရိုက် ပြန်ပေးရမည်၊ dict သို့မဟုတ် list ဖြစ်လျှင်
`json.dumps(payload, sort_keys=True)` ဖြင့် ပြောင်းရမည်။

စစ်ဆေးရန် —

- payload သည် list ဖြစ်ပြီး အလျား ၂ ဖြစ်ရမည်။
- ပြောင်းပြီး စာသားသည် `[` ဖြင့် စပြီး `]` ဖြင့် ဆုံးရမည်။
- ပြန်ဖတ်လျှင် ပထမ item ၏ `id` သည် 1 ဖြစ်ရမည်။

## Exercise 3 — Variable rule နှင့် 404

`/items/<int:item_id>` route အတွက် converter ကို အကောင်အထည်ဖော်ပါ။
အပိုင်းသည် ကိန်းပြည့် မဟုတ်လျှင် route ကို မကိုက်ညီဟု သတ်မှတ်ရမည်။
ကိုက်ညီသော်လည်း item မရှိလျှင် 404 နှင့် `{"error": "item not found"}` ပြန်ရမည်။

စစ်ဆေးရန် —

- `GET /items/2` သည် `Item 2` ကို ပြန်ရမည်။ `params` dict သည် payload ထဲ
  မပါရ။
- `GET /items/99` သည် 404 ဖြစ်ရမည်။
- `GET /items/abc` သည် 404 ဖြစ်ရမည်။
- `/items/7` ကို နှိုင်းယှဉ်လျှင် route ၃ ခု ကိုက်ညီပြီး `params` အားလုံးသည်
  `{"item_id": 7}` ဖြစ်ရမည်။

## Exercise 4 — 405 Method Not Allowed

`dispatch` တွင် path ကိုက်ညီသော်လည်း method မကိုက်ညီသည့် အခြေအနေကို
ခွဲခြားပါ။ ထို အခြေအနေတွင် 405 နှင့် `{"error": "method not allowed"}`
ပြန်ရမည်။ path လုံးဝ မကိုက်ညီလျှင် 404 သာ ဖြစ်ရမည်။

စစ်ဆေးရန် —

- `POST /` သည် 405 ဖြစ်ရမည်။
- `DELETE /items` သည် 405 ဖြစ်ရမည်။
- `PUT /items/1` သည် 200 ဖြစ်ရမည်။
- `/items/1` တွင် ခွင့်ပြုထားသည့် method များသည် `DELETE`၊ `GET`၊ `PUT` ဖြစ်ရမည်။

## Exercise 5 — POST ဖြင့် item ဖန်တီးခြင်း

`POST /items` သည် `request["json"]` မှ `name` ကို ဖတ်ပြီး item အသစ်
ထည့်ရမည်။ `id` သည် နောက်ဆုံး item ၏ `id` အပေါ် ၁ ပေါင်းသည့် တန်ဖိုး ဖြစ်ရမည်။
စာရင်း အလွတ် ဖြစ်လျှင် `id` သည် 1 ဖြစ်ရမည်။ အောင်မြင်လျှင် 201 ပြန်ရမည်။
`name` မပါလျှင် 400 နှင့် အမှား စာသား ပြန်ရမည်။

စစ်ဆေးရန် —

- `{"name": "Item 3", "description": "added"}` ပို့လျှင် `id` သည် 3 ဖြစ်ရမည်။
- `{}` ပို့လျှင် 400 ဖြစ်ပြီး အမှား စာသားတွင် `name` ပါရမည်။
- စာရင်း အလွတ် ဖြစ်လျှင် ပထမ item ၏ `id` သည် 1 ဖြစ်ရမည်။
- ထည့်ပြီးနောက် `GET /items` သည် item ၃ ခု ပြန်ရမည်။

## Exercise 6 — PUT နှင့် DELETE

`PUT /items/<int:item_id>` သည် ပေးလိုက်သည့် field ကိုသာ ပြင်ရမည်။
မပါသည့် field သည် မူလ တန်ဖိုး အတိုင်း ကျန်ရမည်။ item မရှိလျှင် 404 ဖြစ်ရမည်။
`DELETE /items/<int:item_id>` သည် item ကို ဖျက်ပြီး
`{"result": "item deleted"}` ပြန်ရမည်။ မရှိသည့် item ကို ဖျက်လျှင် 404 ဖြစ်ရမည်။

စစ်ဆေးရန် —

- `PUT /items/1` တွင် `name` သာ ပို့လျှင် `description` သည် မူလ တန်ဖိုး ဖြစ်ရမည်။
- `DELETE /items/2` ပြီးနောက် `GET /items/2` သည် 404 ဖြစ်ရမည်။
- တူညီသည့် item ကို ထပ်ဖျက်လျှင် 404 ဖြစ်ရမည်။
- ကျန်ရှိသည့် item အရေအတွက်သည် ၁ ခု ဖြစ်ရမည်။

## Run လုပ်ခြင်း

```text
python3 modules/13_flask/lab.py
# → [PASS] All 6/6 exercises passed successfully.
```

`python3` ဖြင့် run သည့် အခါ output သည် run တစ်ကြိမ်နှင့် တစ်ကြိမ်
တူညီရမည်။ မတူလျှင် dictionary အစီအစဉ် သို့မဟုတ် အချိန် ပါဝင်နေသည်ဟု
သံသယ ရှိရမည်။
