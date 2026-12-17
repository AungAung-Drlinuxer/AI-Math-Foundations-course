# Module 02 — Exercises

Exercise ၄ ခုသည် `lab.py` ၏ `exercise_1()` … `exercise_4()` နှင့် တိုက်ရိုက် ကိုက်ညီသည်။ Python standard library သာ သုံးရမည်၊ network မလိုပါ။ TypeScript အပိုင်းအတွက် `code/` folder ကို သုံးပါ။

## Exercise 1 — JSON-RPC 2.0 message များ တည်ဆောက်ခြင်း

**လိုအပ်ချက်** — `json` module ဖြင့် JSON-RPC 2.0 message လေးမျိုးကို တည်ဆောက်ပြီး ပြန် parse လုပ်ပါ။

**အဆင့်များ**

1. `build_request(id, method, params)` — `jsonrpc: "2.0"`, `id`, `method`, `params` ပါသော request string ထုတ်ပါ။
2. `build_notification(method, params)` — `id` မပါသော notification ထုတ်ပါ။
3. `build_result(id, result)` နှင့် `build_error(id, code, message)` — response နှစ်မျိုး ထုတ်ပါ။
4. `parse_message(raw)` — message ၏ အမျိုးအစား (`request` / `notification` / `result` / `error`) ခွဲခြားပြီး `jsonrpc` field စစ်ပါ။

**အောင်မြင်မှုကို စစ်သည့် နည်းလမ်း** — `python3 modules/02_mcp_fundamentals/lab.py` run လျှင် `[OK] exercise_1` ပေါ်ရမည်။ Notification တွင် `id` မပါကြောင်းနှင့် error code `-32601` မှန်ကြောင်း assert ဖြင့် စစ်ထားသည်။

## Exercise 2 — Lifecycle state machine

**လိုအပ်ချက်** — MCP connection ၏ state machine ကို implement လုပ်ပါ — `disconnected → initializing → ready → closed`။

**အဆင့်များ**

1. State လေးခုနှင့် transition စာရင်း သတ်မှတ်ပါ (`initialize`, `initialized`, `tools/list`, `tools/call`, `close`)။
2. `Lifecycle.send(event)` — ခွင့်ပြုထားသော transition ဖြစ်မှ state ပြောင်းပါ။ မဟုတ်လျှင် `ValueError` raise လုပ်ပါ။
3. Initialize မလုပ်ဘဲ `tools/call` ပို့ခြင်းကို ငြင်းပယ်ကြောင်း စစ်ပါ။
4. Closed session တွင် `initialize` ပြန်ပို့၍ မရကြောင်း စစ်ပါ။

**အောင်မြင်မှုကို စစ်သည့် နည်းလမ်း** — lab run လျှင် `[OK] exercise_2` ပေါ်ရမည်။ Handshake အစဉ် မှားသော call နှစ်ခုလုံး `ValueError` ဖြင့် ငြင်းပယ်ခံရသည်။

## Exercise 3 — Tool discovery

**လိုအပ်ချက်** — Tool registry တစ်ခုမှ `tools/list` result ကို တည်ဆောက်ပြီး inputSchema ကို ဖတ်ပါ။

**အဆင့်များ**

1. `add_numbers` tool ၏ schema သတ်မှတ်ပါ — `a: number`, `b: number`, နှစ်ခုလုံး required။
2. `tools/list` ၏ result အဖြစ် `{tools: [...]}` ပါသော JSON-RPC result တည်ဆောက်ပါ။
3. Result ကို parse ပြီး tool name၊ description၊ inputSchema ထုတ်ယူပါ။
4. Schema ၏ `required` စာရင်းနှင့် property type များ မှန်ကြောင်း assert ဖြင့် စစ်ပါ။

**အောင်မြင်မှုကို စစ်သည့် နည်းလမ်း** — lab run လျှင် `[OK] exercise_3` ပေါ်ရမည်။ Discovery result တွင် `add_numbers` တစ်ခုတည်း ပါပြီး schema field များ မှန်ကန်သည်။

## Exercise 4 — Input schema validation

**လိုအပ်ချက်** — `call_tool(name, args)` dispatcher ရေးပါ — schema validation ပြီးမှ handler run ရမည်။

**အဆင့်များ**

1. Required field ပျောက်ခြင်း၊ type မှားခြင်း၊ unknown field ပါခြင်းကို စစ်သော validator ရေးပါ။
2. Validation အောင်လျှင် `add_numbers` handler run ပြီး `{content: [{type: "text", text: "..."}]}` ပြန်ပါ။
3. Validation မအောင်လျှင် `isError: true` ဖြင့် အမှား message ပြန်ပါ။
4. မရှိသော tool ခေါ်လျှင် JSON-RPC error code `-32602` ပြန်ပါ။

**အောင်မြင်မှုကို စစ်သည့် နည်းလမ်း** — lab run လျှင် `[OK] exercise_4` ပေါ်ရမည်။ `{a: 3, b: 4}` သည် `"7"` ရပြီး `{a: 3, b: "four"}` သည် `isError: true` ဖြင့် ငြင်းပယ်ခံရသည်။
