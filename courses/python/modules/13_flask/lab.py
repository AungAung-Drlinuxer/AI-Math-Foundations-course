#!/usr/bin/env python3
"""Module 13 lab — Flask route logic ကို standard library ဖြင့် စမ်းသပ်ခြင်း။

Flask install မလုပ်ထားလည်း run နိုင်ရန် ဤ lab သည် framework ၏ အလုပ်လုပ်ပုံ
(method + path → handler → status + body) ကို Router class အဖြစ် ပြန်လည်
တည်ဆောက်ထားသည်။ exercise တစ်ခုစီသည် explanation.md ထဲရှိ Flask code နှင့်
တူညီသည့် logic ကို စမ်းသပ်သည်။
"""

import json

DEFAULT_ITEMS = [
    {"id": 1, "name": "Item 1", "description": "This is item 1"},
    {"id": 2, "name": "Item 2", "description": "This is item 2"},
]


class Router:
    """(method, pattern) ကို handler သို့ ချိတ်ဆက်သည့် ဇယား။"""

    def __init__(self):
        self.routes = []

    def add(self, method, pattern, handler):
        self.routes.append((method.upper(), pattern, handler))

    def match(self, path):
        """path နှင့် ကိုက်ညီသည့် route အားလုံးကို (method, params, handler) အဖြစ် ပြန်ပေးသည်။"""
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


class ToDoApp:
    """api.py ၏ CRUD logic ကို pure Python အဖြစ် ဖော်ပြသည့် class။"""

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

    def list_items(self, params, request):
        return 200, [dict(row) for row in self.items]

    def read_item(self, params, request):
        item = next((row for row in self.items if row["id"] == params["item_id"]), None)
        if item is None:
            return 404, {"error": "item not found"}
        return 200, dict(item)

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

    def dispatch(self, method, path, request=None):
        candidates = self.router.match(path)
        if not candidates:
            return 404, {"error": "not found"}
        for candidate_method, params, handler in candidates:
            if candidate_method == method.upper():
                return handler(params, request)
        return 405, {"error": "method not allowed"}


def as_json(payload):
    """jsonify ၏ အလုပ်ကို အတုယူသည် — dict/list ကို JSON စာသားအဖြစ် ပြောင်းသည်။"""
    if isinstance(payload, str):
        return payload
    return json.dumps(payload, sort_keys=True)


def exercise_1():
    """EX_1 — route ဇယား တည်ဆောက်ခြင်းနှင့် exact path matching။"""
    app = ToDoApp()
    status, body = app.dispatch("GET", "/")
    assert status == 200, status
    assert body == "Welcome To The Sample To DO List App", body

    unknown_status, unknown_body = app.dispatch("GET", "/missing")
    assert unknown_status == 404, unknown_status
    assert unknown_body == {"error": "not found"}, unknown_body

    assert len(app.router.routes) == 6, len(app.router.routes)
    print("[OK] EX_1 route 6 ခု မှတ်ပုံတင်ပြီး GET / သည် 200 ပြန်ပေးသည်၊ မသိသော path သည် 404 ဖြစ်သည်။")


def exercise_2():
    """EX_2 — JSON response (jsonify) နှင့် list endpoint။"""
    app = ToDoApp()
    status, payload = app.dispatch("GET", "/items")
    assert status == 200, status
    assert isinstance(payload, list) and len(payload) == 2, payload

    text = as_json(payload)
    assert text.startswith("[") and text.endswith("]"), text
    parsed = json.loads(text)
    assert parsed[0]["id"] == 1 and parsed[1]["name"] == "Item 2", parsed

    first = parsed[0]
    assert "description" in first, first
    print("[OK] EX_2 GET /items သည် item ၂ ခုပါ JSON array ကို 200 ဖြင့် ပြန်ပေးသည်။")


def exercise_3():
    """EX_3 — variable rule (<int:item_id>) နှင့် 404 ကိုင်တွယ်မှု။"""
    app = ToDoApp()
    status, item = app.dispatch("GET", "/items/2")
    assert status == 200, status
    assert item["name"] == "Item 2", item
    assert "item_id" not in item, item

    missing_status, missing_body = app.dispatch("GET", "/items/99")
    assert missing_status == 404, missing_status
    assert missing_body == {"error": "item not found"}, missing_body

    bad_status, _ = app.dispatch("GET", "/items/abc")
    assert bad_status == 404, bad_status

    matched = app.router.match("/items/7")
    assert len(matched) == 3, len(matched)
    assert all(params == {"item_id": 7} for _, params, _ in matched), matched
    print("[OK] EX_3 /items/2 သည် တိကျသည့် item ကို ပြန်ပေးသည်၊ /items/99 နှင့် /items/abc သည် 404 ဖြစ်သည်။")


def exercise_4():
    """EX_4 — HTTP method မကိုက်ညီလျှင် 405 Method Not Allowed။"""
    app = ToDoApp()
    status, body = app.dispatch("POST", "/")
    assert status == 405, status
    assert body == {"error": "method not allowed"}, body

    delete_status, _ = app.dispatch("DELETE", "/items")
    assert delete_status == 405, delete_status

    put_status, _ = app.dispatch("PUT", "/items/1")
    assert put_status == 200, put_status

    allowed = sorted(method for method, params, _ in app.router.match("/items/1"))
    assert allowed == ["DELETE", "GET", "PUT"], allowed
    print("[OK] EX_4 path ရှိသော်လည်း method မကိုက်ညီပါက 405 ပြန်ပေးသည်၊ /items/1 တွင် method ၃ ခု ခွင့်ပြုထားသည်။")


def exercise_5():
    """EX_5 — POST /items ဖြင့် item အသစ် ဖန်တီးခြင်း။"""
    app = ToDoApp()
    status, created = app.dispatch("POST", "/items", {"json": {"name": "Item 3", "description": "added"}})
    assert status == 201, status
    assert created["id"] == 3, created
    assert created["name"] == "Item 3", created

    bad_status, bad_body = app.dispatch("POST", "/items", {"json": {}})
    assert bad_status == 400, bad_status
    assert "name" in bad_body["error"], bad_body

    empty = ToDoApp(items=[])
    empty_status, empty_item = empty.dispatch("POST", "/items", {"json": {"name": "First"}})
    assert empty_status == 201 and empty_item["id"] == 1, empty_item

    list_status, rows = app.dispatch("GET", "/items")
    assert list_status == 200 and len(rows) == 3, rows
    print("[OK] EX_5 POST /items သည် id တိုးပြီး 201 ပြန်ပေးသည်၊ name မပါလျှင် 400 ဖြစ်သည်။")


def exercise_6():
    """EX_6 — PUT ဖြင့် ပြင်ဆင်ခြင်း၊ DELETE ဖြင့် ဖျက်ခြင်း။"""
    app = ToDoApp()
    status, updated = app.dispatch("PUT", "/items/1", {"json": {"name": "Updated Item"}})
    assert status == 200, status
    assert updated["name"] == "Updated Item", updated
    assert updated["description"] == "This is item 1", updated

    kept_status, kept = app.dispatch("PUT", "/items/1", {"json": {"description": "changed"}})
    assert kept_status == 200 and kept["name"] == "Updated Item", kept

    delete_status, body = app.dispatch("DELETE", "/items/2")
    assert delete_status == 200, delete_status
    assert body == {"result": "item deleted"}, body

    gone_status, _ = app.dispatch("GET", "/items/2")
    assert gone_status == 404, gone_status

    again_status, _ = app.dispatch("DELETE", "/items/2")
    assert again_status == 404, again_status

    final_status, rows = app.dispatch("GET", "/items")
    assert final_status == 200 and len(rows) == 1, rows
    print("[OK] EX_6 PUT သည် ပေးလိုက်သည့် field သာ ပြင်သည်၊ DELETE ပြီးနောက် GET သည် 404 ဖြစ်သည်။")


def main():
    exercise_1()
    exercise_2()
    exercise_3()
    exercise_4()
    exercise_5()
    exercise_6()
    print(f"[PASS] All 6/6 exercises passed successfully.")


if __name__ == "__main__":
    main()
