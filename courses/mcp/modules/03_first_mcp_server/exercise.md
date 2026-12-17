# Module 03 — Exercises

Exercise ၄ ခုသည် `lab.py` ၏ `exercise_1()` … `exercise_4()` နှင့် တိုက်ရိုက် ကိုက်ညီသည်။ Python standard library သာ သုံးရမည်၊ network မလိုပါ။ TypeScript အပိုင်းအတွက် `code/` folder ကို သုံးပါ။

## Exercise 1 — Calculator handler များ

**လိုအပ်ချက်** — `add`၊ `subtract`၊ `multiply`၊ `divide` handler လေးခု ရေးပါ။ အောင်မြင်သော call တိုင်း history ထဲ မှတ်ရမည်။ Divide တွင် `b = 0` ကို `isError: true` ဖြင့် ငြင်းရမည်။

**အဆင့်များ**

1. Handler တစ်ခုချင်းစီသည် `{content: [{type: "text", text: "..."}]}` ပုံစံ ပြန်ပါ။
2. `record(op, a, b, result)` ဖြင့် history entry (id, op, a, b, result) ထည့်ပါ။
3. Divide handler တွင် `b == 0` စစ်ပြီး error content ပြန်ပါ — history ထဲ မမှတ်ရပါ။
4. `add(12, 30)`၊ `subtract(50, 8)`၊ `multiply(6, 7)` သုံးခုလုံး 42 ရကြောင်းနှင့် `divide(144, 12)` သည် 12 ရကြောင်း စစ်ပါ။

**အောင်မြင်မှုကို စစ်သည့် နည်းလမ်း** — `python3 modules/03_first_mcp_server/lab.py` run လျှင် `[OK] exercise_1` ပေါ်ရမည်။ Divide-by-zero သည် `isError: true` ဖြစ်ပြီး history ထဲ မဝင်ကြောင်း assert ဖြင့် စစ်ထားသည်။

## Exercise 2 — tools/call dispatch

**လိုအပ်ချက်** — JSON-RPC `tools/call` request ကို tool အမည်ဖြင့် handler ထံ လမ်းကြောင်းချသော dispatcher ရေးပါ။

**အဆင့်များ**

1. Request ၏ `jsonrpc`၊ `method`၊ `id`၊ `params.name`၊ `params.arguments` ကို ဖတ်ပါ။
2. Tool registry တွင် အမည်ရှိလျှင် validation ပြီး handler run ပါ။ Result ကို `{jsonrpc, id, result}` ဖြင့် ပြန်ပါ။
3. မရှိသော tool အတွက် JSON-RPC error code `-32602` ("Unknown tool") ပြန်ပါ။
4. `multiply` call တစ်ခု dispatch လုပ်ပြီး result ၏ `id` သည် request ၏ `id` နှင့် တူကြောင်း စစ်ပါ။

**အောင်မြင်မှုကို စစ်သည့် နည်းလမ်း** — lab run လျှင် `[OK] exercise_2` ပေါ်ရမည်။ `multiply(6, 7)` သည် `"42"` ပြန်ပြီး `power` tool သည် `-32602` error ရသည်။

## Exercise 3 — Zod-style schema validation

**လိုအပ်ချက်** — `{a: z.number(), b: z.number()}` schema ၏ validation logic ကို Python ဖြင့် simulate လုပ်ပါ။

**အဆင့်များ**

1. `z_number` နှင့် `z_string` checker ရေးပါ — `(ok, message)` tuple ပြန်ပါ။
2. Required field ပျောက်ခြင်း၊ type မှားခြင်း၊ unknown field ပါခြင်း သုံးမျိုးလုံး စစ်ပါ။
3. Python ၏ `bool` သည် `int` ၏ subclass ဖြစ်သော်လည်း zod ၏ number မဟုတ်သဖြင့် ငြင်းရမည် — ဤအချက်ကို သီးခြား စစ်ပါ။
4. Validation မအောင်သော `tools/call` သည် `isError: true` result ရကြောင်း dispatcher ဖြင့် စစ်ပါ။

**အောင်မြင်မှုကို စစ်သည့် နည်းလမ်း** — lab run လျှင် `[OK] exercise_3` ပေါ်ရမည်။ `"x"` (string)၊ missing `b`၊ extra `c`၊ `True` (bool) လေးမျိုးလုံး ငြင်းပယ်ခံရသည်။

## Exercise 4 — History resource နှင့် calc_prompt

**လိုအပ်ချက်** — History ကို resource အဖြစ် ဖတ်နိုင်အောင် တည်ဆောက်ပြီး `calc_prompt` ၏ message ကို render လုပ်ပါ။

**အဆင့်များ**

1. Exercise 1–3 မှ စုစည်းထားသော history array ကို JSON အဖြစ် serialize လုပ်ပါ — `{contents: [{uri: "calc://history", mimeType: "application/json", text: ...}]}` ပုံစံ။
2. ပထမ entry သည် `{id: 1, op: "add", a: 12, b: 30, result: 42}` ဖြစ်ကြောင်း စစ်ပါ။
3. Divide-by-zero call သည် history ထဲ မပါကြောင်း စစ်ပါ။
4. `calc_prompt` ၏ message တွင် expression `(12 + 30) / 6` ပါဝင်ပြီး role သည် `user` ဖြစ်ကြောင်း စစ်ပါ။

**အောင်မြင်မှုကို စစ်သည့် နည်းလမ်း** — lab run လျှင် `[OK] exercise_4` ပေါ်ရမည်။ Resource ၏ JSON သည် history array နှင့် တူညီပြီး prompt text တွင် expression ပါဝင်သည်။
