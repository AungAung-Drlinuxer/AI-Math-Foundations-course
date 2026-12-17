# Module 06 — Quiz

မေးခွန်း ၆ ခု။ ရွေးချယ်စရာ ၄ ခုစီ။ အဖြေမှန်နှင့် ရှင်းလင်းချက်ကို အောက်တွင် ဖော်ပြထားသည်။

**မေးခွန်း 1။** n8n webhook workflow ကို AI assistant မှ ခေါ်နိုင်အောင် MCP bridge က ဘာလုပ်ပေးသနည်း။

- A. Workflow ၏ business logic ကို MCP server ထဲ ရွှေ့ရေးသည်
- B. Webhook URL ကို name/description/inputSchema ပါသော tool အဖြစ် register လုပ်ပေးသည်
- C. ChatGPT ကို webhook URL တိုက်ရိုက် ပေးပို့သည်
- D. Data table ကို LLM ၏ memory ထဲ ကူးထည့်သည်

**အဖြေ — B။** Bridge သည် discoverability နှင့် structured calling ကိုသာ ထပ်ပေါင်းပေးသည်။ Business logic သည် workflow ထဲတွင်သာ ဆက်ရှိနေသည်။

**မေးခွန်း 2။** `insert_book` tool ၏ inputSchema တွင် required field သုံးခုမှာ အဘယ်နည်း။

- A. id, title, author
- B. title, author, year
- C. title, year, count
- D. author, year, id

**အဖြေ — B။** Title, author, year သုံးခုလုံး required ဖြစ်သည်။ Id ကို data table က auto-increment ဖြင့် ကိုယ်တိုင် ပေးသဖြင့် caller ပို့စရာ မလိုပါ။

**မေးခွန်း 3။** Streamable HTTP server တွင် initialize request တိုင်း server instance အသစ် ဖန်တီးရခြင်း၏ အကြောင်းရင်းမှာ အဘယ်နည်း။

- A. Memory ချွေတာရန်
- B. Instance တစ်ခုသည် transport တစ်ခုနှင့်သာ connect နိုင်သဖြင့်
- C. Express က instance reuse ကို ပိတ်ထားသဖြင့်
- D. Zod schema တိုင်း အသစ်လိုသဖြင့်

**အဖြေ — B။** Instance တစ်ခုကို transport နှစ်ခုနှင့် connect လျှင် `Already connected to a transport` error တက်သည်။ ထို့ကြောင့် session တစ်ခုလျှင် instance တစ်ခု factory ဖြင့် ဖန်တီးရမည်။

**မေးခွန်း 4။** Webhook ကို MCP မဟုတ်သော caller က တိုက်ရိုက်ခေါ်၍ `year: -5` ပို့လျှင် မည်သည့်အလွှာက ငြင်းပယ်သနည်း။

- A. MCP zod schema
- B. ChatGPT connector
- C. Webhook workflow ၏ payload validation
- D. Express body parser

**အဖြေ — C။** MCP layer ကို ဖြတ်မလာသဖြင့် zod schema အလုပ်မလုပ်ပါ။ Webhook validation က 400 ဖြင့် ငြင်းပယ်သည် — validation နှစ်ထပ်၏ ဒုတိယထပ် ဖြစ်သည်။

**မေးခွန်း 5။** Retrieve tool တွင် `author` argument မထည့်ဘဲ ခေါ်လျှင် ဘာရသနည်း။

- A. Error ပြန်သည်
- B. Row အားလုံး ပြန်ရသည်
- C. ပထမ row တစ်ခုတည်း ပြန်ရသည်
- D. Author စာရင်းသာ ပြန်ရသည်

**အဖြေ — B။** `author` သည် optional filter ဖြစ်သည်။ မပါလျှင် filter မလုပ်ဘဲ row အားလုံး ပြန်ပေးသည်။

**မေးခွန်း 6။** Local HTTP server (port 3906) ကို ChatGPT connector နှင့် တိုက်ရိုက်ချိတ်၍ မရခြင်း၏ အကြောင်းရင်းမှာ အဘယ်နည်း။

- A. ChatGPT က public HTTPS URL ကိုသာ လက်ခံသဖြင့်
- B. Port 3906 ကို ChatGPT က ပိတ်ထားသဖြင့်
- C. Express server ကို ChatGPT က မသိသဖြင့်
- D. MCP server တွင် tool နှစ်ခုသာ ရှိသဖြင့်

**အဖြေ — A။** Connector သည် internet ပေါ်မှ HTTPS ဖြင့် ရောက်နိုင်သော server ကိုသာ လက်ခံသည်။ Local server ကို tunnel သို့မဟုတ် deploy ဖြင့် public ဖြစ်အောင် လုပ်ရမည်။
