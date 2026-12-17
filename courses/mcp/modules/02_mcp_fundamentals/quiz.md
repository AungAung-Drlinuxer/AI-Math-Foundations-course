# Module 02 — Quiz

မေးခွန်း ၆ ခု။ ရွေးချယ်စရာ ၄ ခုစီ။ အဖြေမှန်နှင့် ရှင်းလင်းချက်ကို အောက်တွင် ဖော်ပြထားသည်။
Web app တွင် ဤမေးခွန်းများကို interactive quiz အဖြစ် ဖြေနိုင်သည်။

**မေးခွန်း 1။** MCP ၏ message layer သည် မည်သည့် specification ကို သုံးသနည်း။

- A. GraphQL
- B. JSON-RPC 2.0
- C. SOAP
- D. gRPC

**အဖြေ — B။** MCP သည် JSON-RPC 2.0 (2010) ကို message layer အဖြစ် သုံးသည်။ Transport ပေါ်တွင် မမှီခိုသဖြင့် STDIO နှင့် HTTP နှစ်မျိုးလုံးဖြင့် သယ်ဆောင်နိုင်သည်။

**မေးခွန်း 2။** MCP ကို open-source အဖြစ် ၂၀၂၄ ခုနှစ် နိုဝင်ဘာတွင် ထုတ်ဝေခဲ့သည့် အဖွဲ့အစည်းမှာ မည်သူနည်း။

- A. OpenAI
- B. Microsoft
- C. Anthropic
- D. Google DeepMind

**အဖြေ — C။** Anthropic က MCP ကို ၂၀၂၄ နိုဝင်ဘာတွင် ထုတ်ဝေခဲ့သည်။ ၂၀၂၅ တွင် OpenAI, Google DeepMind, Microsoft တို့ လက်ခံကျင့်သုံးလာခဲ့သည်။

**မေးခွန်း 3။** MCP connection တစ်ခုတွင် operation request များ မစတင်မီ ပြီးရမည့် အစဉ်မှာ မည်သို့နည်း။

- A. tools/list ပြီးလျှင် initialize
- B. initialize, result, notifications/initialized
- C. tools/call ပြီးလျှင် notification
- D. Notification တစ်ခုတည်း ပို့လျှင် လုံလောက်သည်

**အဖြေ — B။** Client က initialize ပို့၊ server က ပြန်ဖြေ၊ client က notifications/initialized ပို့ပြီးမှသာ operation များ စတင်ခွင့်ရှိသည်။

**မေးခွန်း 4။** STDIO server တစ်ခုတွင် log ရေးလိုလျှင် မည်သို့ရေးရမည်နည်း။

- A. console.log ဖြင့် stdout သို့
- B. console.error ဖြင့် stderr သို့
- C. Protocol channel ထဲ text အဖြစ် ထည့်၍
- D. မည်သည့်နေရာတွင်မရေးရ

**အဖြေ — B။** Stdout သည် JSON-RPC protocol channel ဖြစ်သဖြင့် log ကြောင့် ညစ်ညမ်းလျှင် connection ပျက်သည်။ Stderr (console.error) သည် လွတ်လပ်သော log channel ဖြစ်သည်။

**မေးခွန်း 5။** Function calling နှင့် MCP ၏ ဆက်ဆံရေးကို မည်သို့ဖော်ပြနိုင်သနည်း။

- A. နှစ်ခုသည် ပြိုင်ဘက်များ ဖြစ်သည်
- B. MCP က function calling ကို အစားထိုးဖျက်သိမ်းသည်
- C. Function calling က ဆုံးဖြတ်ချက်ထုတ်ပေးပြီး MCP က ရှာဖွေ/ချိတ်ဆက်/run စေသည်
- D. နှစ်ခုလုံးသည် LLM provider ၏ feature များ ဖြစ်သည်

**အဖြေ — C။** Function calling သည် LLM ၏ ဆုံးဖြတ်ချက် အလွှာ ဖြစ်ပြီး MCP သည် discovery, execution, transport အလွှာ ဖြစ်သည်။ အလွှာချင်း ဖြည့်စွက်သည်။

**မေးခွန်း 6။** Tool တစ်ခု၏ argument type မှားနေလျှင် (ဥပမာ number နေရာတွင် string) server က မည်သို့တုံ့ပြန်သနည်း။

- A. Handler ကို run ပြီးမှ error ပြန်သည်
- B. Connection တစ်ခုလုံး ပိတ်သွားသည်
- C. isError: true ပါသော result ဖြင့် ငြင်းပယ်သည်
- D. Argument ကို အလိုအလျောက် number အဖြစ် ပြောင်းပေးသည်

**အဖြေ — C။** Input schema validation က handler မ run မီ တားဆီးပြီး isError: true ဖြင့် ပြန်ပေးသည်။ ဤသည်မှာ tool execution error ဖြစ်ပြီး protocol error နှင့် ခွဲခြားထားသည်။
