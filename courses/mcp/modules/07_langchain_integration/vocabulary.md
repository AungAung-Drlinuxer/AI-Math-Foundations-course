# Module 07 — Vocabulary

ဤ module တွင် သုံးထားသည့် technical term များကို English အတိုင်းထားပြီး မြန်မာလို အတိုချုပ် ရှင်းပြထားသည်။

| Term | မြန်မာ ရှင်းလင်းချက် | တွေ့ရသည့်နေရာ |
|---|---|---|
| **LangChain** | LLM application များ တည်ဆောက်ရန် framework။ ၂၀၂၂ တွင် Harrison Chase စတင်ခဲ့သည်။ | Module 07 · သမိုင်းနောက်ခံ |
| **langchain-mcp-adapters** | MCP tool များကို LangChain tool အဖြစ် ပြောင်းပေးသည့် adapter library။ | Module 07 · Conceptual Foundation |
| **MultiServerMCPClient** | Server များစွာကို config တစ်ခုတည်းဖြင့် ချိတ်ဆက်နိုင်သည့် adapter ၏ client class။ | Module 07 · Conceptual Foundation |
| **getTools()** | ချိတ်ထားသော server များ၏ tool များကို discover လုပ်ပြီး LangChain tool list ပြန်ပေးသည့် method။ | Module 07 · Step-by-Step Examples |
| **JSON Schema** | JSON ဒေတာ၏ ဖွဲ့စည်းပုံကို ဖော်ပြသည့် စံ။ MCP inputSchema သည် draft-07 ကို သုံးသည်။ | Module 07 · Conceptual Foundation |
| **createAgent** | Model နှင့် tools များမှ tool-calling agent loop တည်ဆောက်ပေးသည့် LangChain function။ | Module 07 · လက်တွေ့ဥပမာ |
| **ReAct** | Reasoning နှင့် acting (tool ခေါ်ခြင်း) ကို အလှည့်ကျ ပေါင်းစပ်သည့် agent pattern။ ၂၀၂၂ စာတမ်းမှ ဆင်းသက်သည်။ | Module 07 · သမိုင်းနောက်ခံ |
| **FakeToolCallingModel** | Scripted tool call များဖြင့် agent loop ကို API key မလိုဘဲ run နိုင်သည့် စမ်းသပ် model။ | Module 07 · Conceptual Foundation |
| **ToolMessage** | Tool call တစ်ခု၏ အဖြေ message — tool_call_id ဖြင့် မူလ call နှင့် တွဲသည်။ | Module 07 · Step-by-Step Examples |
| **tool_calls** | AI message ထဲရှိ ခေါ်ယူမှု စာရင်း — call တစ်ခုစီတွင် name, args, id, type ပါသည်။ | Module 07 · Conceptual Foundation |
| **Bearer token** | Authorization header တွင် `Bearer <token>` ပုံစံဖြင့် ပို့သည့် access token။ Server က verify လုပ်သည်။ | Module 07 · Exercise 2 |
| **ChatOpenAI** | OpenAI model များကို LangChain interface ဖြင့် ခေါ်သည့် class။ OPENAI_API_KEY env var လိုသည်။ | Module 07 · AI Connection |

ဝေါဟာရများကို `WRITING_RULES.md` ၏ သတ်မှတ်ချက်နှင့်အညီ သုံးထားသည်။
