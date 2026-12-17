# Module 07 — Quiz

မေးခွန်း ၆ ခု။ ရွေးချယ်စရာ ၄ ခုစီ။ အဖြေမှန်နှင့် ရှင်းလင်းချက်ကို အောက်တွင် ဖော်ပြထားသည်။

**မေးခွန်း 1။** langchain-mcp-adapters ၏ getTools() ပြန်ပေးသည့် tool တစ်ခု၏ schema သည် မည်သည့် ပုံစံနည်း။

- A. Zod schema object
- B. JSON Schema (draft-07) — MCP inputSchema အတိုင်း
- C. TypeScript type definition
- D. Python dataclass

**အဖြေ — B။** Adapter သည် MCP inputSchema ကို ပြုပြင်မှုမရှိဘဲ tool.schema ထဲ တိုက်ရိုက် လွှဲသည်။ Demo output တွင် draft-07 ၏ `$schema` URI ပါသည်။

**မေးခွန်း 2။** Agent loop မည်သည့်အခါ ရပ်သနည်း။

- A. Tool call သုံးကြိမ် ပြည့်လျှင်
- B. ToolMessage ရလျှင်
- C. AI message တွင် tool_calls မပါလျှင်
- D. HumanMessage အသစ် ရောက်လျှင်

**အဖြေ — C။** Tool_calls မပါသော AI message သည် final answer ဖြစ်သည်။ ထိုအခါ loop ရပ်ပြီး result.messages ကို ပြန်ပေးသည်။

**မေးခွန်း 3။** FakeToolCallingModel ကို သုံးရခြင်း၏ အဓိက အကျိုးကျေးဇူးမှာ အဘယ်နည်း။

- A. Real LLM ထက် ပိုတော်သောကြောင့်
- B. API key မလိုဘဲ agent loop အစစ်အမှန်ကို run စစ်နိုင်သောကြောင့်
- C. Token ကုန်ကျမှု လျော့သောကြောင့်
- D. Tool များကို အလိုအလျောက် ရေးပေးသောကြောင့်

**အဖြေ — B။** ဆုံးဖြတ်ချက်သည် scripted ဖြစ်သော်လည်း tool dispatch, MCP call, message threading အားလုံး တကယ် run သဖြင့် integration bug များကို key မကုန်ဘဲ ဖမ်းနိုင်သည်။

**မေးခွန်း 4။** ToolMessage ၏ tool_call_id field သည် မည်သည့်တန်ဖိုးနှင့် တူရမည်နည်း။

- A. Session id
- B. မူလ tool call ၏ id
- C. Tool ၏ name
- D. Message ၏ index

**အဖြေ — B။** Call တစ်ခုချင်း၏ အဖြေကို မူလ call နှင့် တွဲဖက်ပေးသည်။ မတူလျှင် model က အဖြေကို မေးခွန်းနှင့် မချိတ်နိုင်ပါ။

**မေးခွန်း 5။** MultiServerMCPClient config တွင် authentication header ကို မည်သည့်နေရာ၌ ထည့်သနည်း။

- A. tool.invoke() တိုင်းတွင် သီးခြား ထည့်ရသည်
- B. mcpServers.<name>.headers တွင် ထည့်သည်
- C. createAgent ၏ option တွင် ထည့်ရသည်
- D. HumanMessage ၏ content ထဲ ထည့်ရသည်

**အဖြေ — B။** Server config ၏ headers တွင် `Authorization: Bearer <token>` ထည့်လျှင် request တိုင်းတွင် အလိုအလျောက် ပါသွားသည်။

**မေးခွန်း 6။** Real ChatOpenAI agent ကို run ရန် မည်သည့်အရာ လိုအပ်သနည်း။

- A. FakeToolCallingModel ၏ script
- B. OPENAI_API_KEY env var
- C. MCP server ၏ STDIO transport
- D. Python runtime

**အဖြေ — B။** ChatOpenAI သည် OpenAI API ကို ခေါ်သဖြင့် key လိုသည်။ Key ကို env var (`process.env.OPENAI_API_KEY`) ဖြင့်သာ ထည့်ရမည် — code ထဲ hard-code မလုပ်ရ။
