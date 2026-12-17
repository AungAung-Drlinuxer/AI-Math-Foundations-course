# Module 05 — Quiz

မေးခွန်း ၆ ခု။ ရွေးချယ်စရာ ၄ ခုစီ။ အဖြေမှန်နှင့် ရှင်းလင်းချက်ကို အောက်တွင် ဖော်ပြထားသည်။
Web app တွင် ဤမေးခွန်းများကို interactive quiz အဖြစ် ဖြေနိုင်သည်။

**မေးခွန်း 1။** MCP client တစ်ခုသည် operation method များ မခေါ်မီ မည်သည့်အဆင့်ကို အရင် ပြီးစီးရမည်နည်း။

- A. Token refresh
- B. Initialize handshake နှင့် notifications/initialized
- C. Resource download အားလုံး
- D. Server restart

**အဖြေ — B။** Lifecycle အရ initialize handshake ဖြင့် protocol version နှင့် capability ညှိပြီး initialized notification ပို့ပြီးမှ operation phase ဝင်ရမည်။

**မေးခွန်း 2။** Response များ အစဉ်လိုက် မရောက်သည့်အခါ client က မည်သည့် field ဖြင့် request နှင့် တွဲဖက်သနည်း။

- A. method
- B. timestamp
- C. id
- D. params

**အဖြေ — C။** JSON-RPC request တိုင်း၏ `id` ကို response က ထပ်မံသယ်ဆောင်လာသဖြင့် id ဖြင့် တွဲဖက်သည်။ Notification တွင် id မပါပါ။

**မေးခွန်း 3။** Tool တစ်ခုအတွင်း ဖြစ်ပွားသော အမှား (ဥပမာ division by zero) သည် မည်သို့ ပြန်လာသနည်း။

- A. JSON-RPC error object ဖြင့်
- B. Result ထဲတွင် isError:true ဖြင့်
- C. HTTP 500 ဖြင့်
- D. Connection ပြတ်တောက်ခြင်းဖြင့်

**အဖြေ — B။** Tool-level အမှားသည် result ၏ `isError:true` ဖြင့် ပြန်လာသည်။ Protocol အဆင့်တွင် အောင်မြင်သော response ဖြစ်သဖြင့် exception မတက်ပါ။

**မေးခွန်း 4။** STDIO transport တွင် server က log ကို ဘယ်နေရာသို့ ရေးရမည်နည်း။

- A. stdout — console.log ဖြင့်
- B. stderr — console.error ဖြင့်
- C. Protocol message အဖြစ် client ထံ
- D. မည်သည့်နေရာသို့မဆို ရေးနိုင်သည်

**အဖြေ — B။** Stdout သည် protocol channel ဖြစ်သည်။ Log ရောသွားလျှင် JSON parse ပျက်သဖြင့် stderr သာ သုံးရမည်။

**မေးခွန်း 5။** `listResources` response တွင် `nextCursor` ပါလာလျှင် client က ဘာလုပ်ရမည်နည်း။

- A. စာရင်း ပြည့်စုံပြီဟု ယူဆရမည်
- B. Cursor ဖြင့် နောက်စာမျက်နှာ ထပ်တောင်းရမည်
- C. Server ကို restart လုပ်ရမည်
- D. Cursor ကို ဖျက်ပြီး အစမှ ပြန်စရမည်

**အဖြေ — B။** `nextCursor` သည် ကျန်စာမျက်နှာ ရှိသေးကြောင်း ပြသည်။ Cursor မပါသော response ရောက်မှ စာရင်း ပြည့်စုံသည်။

**မေးခွန်း 6။** Authenticated HTTP client တွင် Bearer token ကို မည်သည့်နေရာတွင် ထည့်ရမည်နည်း။

- A. URL ၏ query string တွင်
- B. Transport ၏ requestInit.headers.Authorization တွင်
- C. Tool argument တစ်ခုအဖြစ်
- D. clientInfo ၏ name field တွင်

**အဖြေ — B။** `StreamableHTTPClientTransport` ၏ `requestInit.headers` တွင် `Authorization: Bearer <token>` ထည့်သည်။ URL တွင် ထည့်လျှင် log များထဲ ပေါက်ကြားနိုင်သည်။
