# Module 05 — Exercise 1–4

ဤ exercise ၄ ခုသည် MCP client ၏ အတွင်းပိုင်း flow ကို နားလည်စေရန် ဖြစ်သည်။ Exercise ၄ ခုလုံးကို offline lab (`lab.py`) ဖြင့် simulate လုပ်နိုင်ပြီး TypeScript demo ဖြင့် တကယ့် server နှင့် တိုက်ဆိုင်စစ်နိုင်သည်။

## Exercise 1 — Capability negotiation simulate လုပ်ခြင်း

**လိုအပ်ချက်** — Initialize handshake ကို JSON-RPC message ဖြင့် simulate လုပ်ပြီး server ၏ capability ကြေညာချက်အပေါ် မူတည်၍ method ခေါ်ခွင့် ဆုံးဖြတ်သည့် logic ရေးရမည်။

**အဆင့်များ** —

1. `initialize` request message တည်ဆောက်ပါ — `protocolVersion: "2025-06-18"`, `capabilities`, `clientInfo` ပါရမည်။
2. Server ၏ response မှ `capabilities` နှင့် `serverInfo` ကို သိမ်းပါ။ Protocol version မကိုက်လျှင် ငြင်းပါ။
3. `notifications/initialized` notification ပို့ပါ (id မပါ)။
4. Capability guard ရေးပါ — server ကြေညာထားသော capability ရှိမှသာ သက်ဆိုင်ရာ method ခေါ်ပါ။ `sampling` မကြေညာထားလျှင် sampling method ကို ကျော်ပါ။
5. Initialize မပြုမီ operation method ခေါ်လျှင် server က ငြင်းကြောင်း စစ်ပါ။

**အောင်မြင်မှုကို စစ်သည့် နည်းလမ်း** — `python3 modules/05_custom_client/lab.py` ၏ exercise_1 တွင် `[OK] exercise_1` ပေါ်ရမည်။ TypeScript demo တွင် `getServerCapabilities()` ၏ ရလဒ်နှင့် တိုက်ဆိုင်ပါ။

## Exercise 2 — Request id matching ရေးခြင်း

**လိုအပ်ချက်** — Request id ထုတ်ပေးခြင်း၊ pending map ထိန်းခြင်း၊ response ကို id ဖြင့် တွဲဖက်ခြင်းကို simulate လုပ်ရမည်။ Id မကိုက်သော response ကို ငြင်းရမည်။

**အဆင့်များ** —

1. Client တွင် `next_id` counter နှင့် `pending` dict ထားပါ။
2. Request ပို့တိုင်း id တိုးပေးပြီး pending map တွင် method မှတ်ပါ။
3. Response ရောက်လျှင် id တိုက်စစ်ပါ — မကိုက်လျှင် error raise ပါ။ ကိုက်လျှင် pending မှ ဖယ်ပါ။
4. Out-of-order response နှစ်ခုကို dict ဖြင့် id အလိုက် ပြန်စီကြောင်း စစ်ပါ။
5. Request အားလုံး ပြီးလျှင် pending map ဗလာဖြစ်ကြောင်း assert ဖြင့် စစ်ပါ။

**အောင်မြင်မှုကို စစ်သည့် နည်းလမ်း** — Lab ၏ exercise_2 တွင် `[OK] exercise_2` ပေါ်ရမည်။ Id mismatch ငြင်းကြောင်းနှင့် out-of-order ပြန်စီကြောင်း output တွင် မြင်ရမည်။

## Exercise 3 — Response/error parsing ခွဲခြားခြင်း

**လိုအပ်ချက်** — Success result, tool-level `isError`, protocol-level error သုံးမျိုးကို ခွဲခြားဖတ်သည့် parser ရေးရမည်။

**အဆင့်များ** —

1. `parse_call_result(response)` ရေးပါ — `error` key ပါလျှင် protocol error အဖြစ် code နှင့် message ထုတ်ပါ။
2. `result` ထဲမှ text content များကို ပေါင်းစည်းပါ။ `isError` flag ကို သီးခြား ပြန်ပါ။
3. `add_numbers(12,30)` → success (text "42")၊ `divide(5,0)` → `isError:true` (text "division by zero")၊ unknown tool → protocol error -32602 ကို စစ်ပါ။
4. Unknown method → -32601 ကို စစ်ပါ။
5. TypeScript demo တွင် `divide(5,0)` သည် exception မတက်ဘဲ `isError:true` ပြန်ကြောင်း တိုက်ဆိုင်စစ်ပါ။

**အောင်မြင်မှုကို စစ်သည့် နည်းလမ်း** — Lab ၏ exercise_3 တွင် `[OK] exercise_3` ပေါ်ရမည်။ Tool failure သည် JSON-RPC error မဟုတ်ကြောင်း assert ဖြင့် စစ်ထားရမည်။

## Exercise 4 — Pagination cursor logic ရေးခြင်း

**လိုအပ်ချက်** — `nextCursor` ပါသော response များကို cursor ကုန်သည်အထိ လိုက်ယူပြီး resource စာရင်း ပြည့်စုံစွာ စုစည်းရမည်။ Duplicate မပါရ၊ infinite loop မဖြစ်ရ။

**အဆင့်များ** —

1. Server stand-in တွင် resource ၅ ခုထားပြီး တစ်ခါလျှင် ၂ ခုသာ ပြန်ပါ။ ကျန်လျှင် `nextCursor` ထည့်ပါ။
2. Client တွင် while loop ရေးပါ — cursor ပါလျှင် params တွင် ထည့်ပြီး ထပ်ခေါ်ပါ။
3. Response တိုင်း၏ resources ကို စုပါ။ `nextCursor` မပါလျှင် ရပ်ပါ။
4. Cursor ထပ်ပေါ်လာလျှင် loop detection ဖြင့် ရပ်ပါ။ စာမျက်နှာ အရေအတွက် ကန့်သတ်ချက် ထားပါ။
5. စုစည်းရလဒ် — resource ၅ ခု၊ စာမျက်နှာ ၃ ခု၊ duplicate မရှိကြောင်း assert ဖြင့် စစ်ပါ။

**အောင်မြင်မှုကို စစ်သည့် နည်းလမ်း** — Lab ၏ exercise_4 တွင် `[OK] exercise_4` ပေါ်ပြီး နောက်ဆုံးလိုင်း `[PASS] All 4/4 exercises passed successfully.` ဖြစ်ရမည်။
