# Module 03 — Quiz

မေးခွန်း ၆ ခု။ ရွေးချယ်စရာ ၄ ခုစီ။ အဖြေမှန်နှင့် ရှင်းလင်းချက်ကို အောက်တွင် ဖော်ပြထားသည်။
Web app တွင် ဤမေးခွန်းများကို interactive quiz အဖြစ် ဖြေနိုင်သည်။

**မေးခွန်း 1။** `registerTool` ၏ `inputSchema` တွင် မည်သည့် ပုံစံဖြင့် ပေးရသနည်း။

- A. JSON string တစ်ခုတည်း
- B. Zod raw shape — ဥပမာ `{a: z.number(), b: z.number()}`
- C. TypeScript interface declaration
- D. XML schema ဖိုင်

**အဖြေ — B။** SDK v1 ၏ registerTool သည် zod raw shape လက်ခံပြီး JSON Schema (draft-07) အဖြစ် အလိုအလျောက် ပြောင်းပေးသည်။ Validation ကိုလည်း SDK က လုပ်ပေးသည်။

**မေးခွန်း 2။** Divide tool တွင် `b = 0` ဝင်လာလျှင် မည်သည့်အလွှာက တာဝန်ယူ ငြင်းပယ်ရမည်နည်း။

- A. Zod schema — z.number() က သုညကို ငြင်းသည်
- B. Transport layer
- C. Handler — business rule စစ်ပြီး isError: true ပြန်သည်
- D. Client က ကြိုတင်စစ်ရသည်

**အဖြေ — C။** သုညသည် number ဖြစ်သဖြင့် schema က လက်ခံသည်။ Divide by zero သည် business rule ဖြစ်သဖြင့် handler ထဲတွင် စစ်ပြီး isError: true ဖြင့် ပြန်ရသည်။

**မေးခွန်း 3။** Streamable HTTP server တွင် session အသစ်တိုင်းအတွက် မည်သည့် pattern သုံးရမည်နည်း။

- A. Server instance တစ်ခုတည်းကို session အားလုံး မျှသုံးခြင်း
- B. buildServer() factory ဖြင့် instance အသစ် ဖန်တီးခြင်း
- C. Transport တစ်ခုတည်းကို session အားလုံး မျှသုံးခြင်း
- D. Session တိုင်း port အသစ် ဖွင့်ခြင်း

**အဖြေ — B။** McpServer instance တစ်ခုသည် transport တစ်ခုနှင့်သာ ချိတ်နိုင်သဖြင့် session တိုင်း instance အသစ် လိုအပ်သည်။ Factory pattern က ဤလိုအပ်ချက်ကို ဖြေရှင်းသည်။

**မေးခွန်း 4။** Express app တွင် `express.json()` middleware ကို မည်သည့်နေရာတွင် တပ်ရမည်နည်း။

- A. Route များ နောက်တွင်
- B. app.listen ပြီးမှ
- C. Route များ မတိုင်မီ
- D. တပ်စရာ မလိုပါ

**အဖြေ — C။** Route handler မရောက်မီ body parse ပြီးရမည်။ နောက်ရောက်လျှင် req.body undefined ဖြစ်ပြီး initialize detection ပျက်ကာ session မစတင်နိုင်ပါ။

**မေးခွန်း 5။** Calculator server ကို Cursor နှင့် ချိတ်ရန် မည်သည့်ဖိုင်တွင် ရေးရသနည်း။

- A. package.json ၏ mcp key
- B. .cursor/mcp.json ၏ mcpServers
- C. tsconfig.json ၏ servers
- D. .env ဖိုင်

**အဖြေ — B။** Project root ၏ .cursor/mcp.json တွင် mcpServers key အောက်၌ command/args ပါသော entry ထည့်ရသည်။ Cursor restart ပြီးလျှင် Settings → MCP တွင် ပေါ်လာသည်။

**မေးခွန်း 6။** History resource တွင် divide-by-zero call ၏ မှတ်တမ်း အဘယ်ကြောင့် မပါသနည်း။

- A. Resource က divide operation ကို မဖတ်နိုင်သောကြောင့်
- B. မှတ်တမ်းကို add နှင့် subtract အတွက်သာ ရေးသောကြောင့်
- C. အောင်မြင်သော တွက်ချက်မှုများကိုသာ record လုပ်သောကြောင့်
- D. JSON serialization က error များကို ဖျောက်သောကြောင့်

**အဖြေ — C။** Record လုပ်ခြင်းသည် handler ၏ အောင်မြင်သော လမ်းကြောင်းတွင်သာ ဖြစ်သည်။ Divide-by-zero သည် error result ပြန်ပြီး history ထဲ မဝင်ပါ။ HTTP demo ၏ history တွင် entry လေးခုသာ ပါသည်ကို run ဖြင့် စစ်ထားသည်။
