# Module 08 — Quiz

မေးခွန်း ၆ ခု။ ရွေးချယ်စရာ ၄ ခုစီ။ အဖြေမှန်နှင့် ရှင်းလင်းချက်ကို အောက်တွင် ဖော်ပြထားသည်။
Web app တွင် ဤမေးခွန်းများကို interactive quiz အဖြစ် ဖြေနိုင်သည်။

**မေးခွန်း 1။** Manus သည် မည်သည့်အမျိုးအစား ဝန်ဆောင်မှုနည်း။

- A. မိမိစက်တွင် install လုပ်ရသည့် desktop editor
- B. Cloud တွင် အလုပ်လုပ်သော autonomous agent service
- C. Database management system
- D. Browser extension သက်သက်

**အဖြေ — B။** Manus သည် Butterfly Effect ၏ cloud agent service ဖြစ်ပြီး task များကို sandboxed cloud environment တွင် ကိုယ်တိုင် လုပ်ဆောင်သည်။

**မေးခွန်း 2။** Open Library `search.json` API ကို ခေါ်ရန် မည်သည့် credential လိုအပ်သနည်း။

- A. API key
- B. OAuth token
- C. JWT Bearer token
- D. မည်သည့် credential မျှ မလိုပါ

**အဖြေ — D။** Open Library သည် public API ဖြစ်၍ API key မလိုပါ။ ထို့ကြောင့် account မဖွင့်ဘဲ လက်တွေ့ စမ်းနိုင်သည်။

**မေးခွန်း 3။** HTTP session အသစ်တိုင်းအတွက် `buildServer()` ဖြင့် server instance အသစ် ဖန်တီးရသည့် အကြောင်းရင်းမှာ အဘယ်နည်း။

- A. Memory သက်သာစေရန်
- B. Server instance တစ်ခုသည် transport တစ်ခုနှင့်သာ connect နိုင်သောကြောင့်
- C. Tool အမည် မတူညီစေရန်
- D. Express က instance အသစ် တောင်းသောကြောင့်

**အဖြေ — B။** Instance တစ်ခုကို transport နှစ်ခုနှင့် ချိတ်လျှင် `Already connected to a transport` error တက်သည်။ ထို့ကြောင့် session တစ်ခုလျှင် instance တစ်ခု ဖြစ်ရမည်။

**မေးခွန်း 4။** STDIO MCP server တွင် log ထုတ်လိုလျှင် မည်သို့ရေးရမည်နည်း။

- A. `console.log` သုံးရမည်
- B. `console.error` (stderr) သာ သုံးရမည်
- C. `process.stdout.write` သုံးရမည်
- D. Log လုံးဝ မထုတ်ရ

**အဖြေ — B။** Stdout သည် JSON-RPC protocol channel ဖြစ်သည်။ `console.log` သုံးလျှင် protocol message များ ညစ်ညမ်းပြီး parse ပျက်သည်။ Stderr သာ လုံခြုံသည်။

**မေးခွန်း 5။** Cursor ၏ `.cursor/mcp.json` တွင် remote Bookfinder server ကို ချိတ်ရန် မည်သည့် field သုံးရမည်နည်း။

- A. `command` နှင့် `args`
- B. `url` (HTTPS endpoint)
- C. `script`
- D. `endpoint_path`

**အဖြေ — B။** Remote server အတွက် `url` field သုံးသည်။ `command`+`args` သည် local STDIO server အတွက်သာ ဖြစ်သည်။ Entry တစ်ခုတွင် နှစ်မျိုးလုံး တစ်ပြိုင်နက် မထည့်ရပါ။

**မေးခွန်း 6။** Manus တွင် custom MCP server ထည့်သွင်းရာ၌ Server URL အဖြစ် မည်သည့်ပုံစံ လိုအပ်သနည်း။

- A. `http://` ဖြင့် စသော မည်သည့် URL မဆို
- B. Public HTTPS endpoint (ဥပမာ `https://bookfinder.example.com/mcp`)
- C. Local file path
- D. `stdio://` URI

**အဖြေ — B။** Manus သည် cloud မှ ချိတ်ဆက်သောကြောင့် public HTTPS URL လိုအပ်သည်။ Local HTTP သို့မဟုတ် STDIO ကို Manus မှ တိုက်ရိုက် မသုံးနိုင်ပါ။
