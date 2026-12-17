# Module 00 — Quiz

မေးခွန်း ၆ ခု။ ရွေးချယ်စရာ ၄ ခုစီ။ အဖြေမှန်နှင့် ရှင်းလင်းချက်ကို အောက်တွင် ဖော်ပြထားသည်။
Web app တွင် ဤမေးခွန်းများကို interactive quiz အဖြစ် ဖြေနိုင်သည်။

**မေးခွန်း 1။** MCP ကို open-source အဖြစ် ထုတ်ဝေခဲ့သည့် အဖွဲ့အစည်းနှင့် အချိန်မှာ မည်သို့နည်း။

- A. OpenAI — ၂၀၂၃ ခုနှစ် မတ်
- B. Anthropic — ၂၀၂၄ ခုနှစ် နိုဝင်ဘာ
- C. Google DeepMind — ၂၀၂၅ ခုနှစ် ဇန်နဝါရီ
- D. Microsoft — ၂၀၂၄ ခုနှစ် ဇွန်

**အဖြေ — B။** Anthropic က ၂၀၂၄ ခုနှစ် နိုဝင်ဘာတွင် ထုတ်ဝေခဲ့ပြီး ၂၀၂၅ တွင် OpenAI၊ Google DeepMind၊ Microsoft တို့ လက်ခံကျင့်သုံးလာသည်။

**မေးခွန်း 2။** MCP ၏ message format သည် မည်သည့် စံပေါ်တွင် တည်ဆောက်ထားသနည်း။

- A. gRPC
- B. SOAP
- C. JSON-RPC 2.0
- D. GraphQL

**အဖြေ — C။** JSON-RPC 2.0 သည် ၂၀၁၀ တွင် ပေါ်ထွက်ခဲ့သည့် ရင့်ကျက်သော remote-call format ဖြစ်ပြီး MCP က ၎င်းပေါ်တွင် tools/resources/prompts သဘောတရားများ တင်ထားသည်။

**မေးခွန်း 3။** Secure Notes project ကို မည်သည့် module များတွင် တည်ဆောက်သနည်း။

- A. Module 03
- B. Module 04–05
- C. Module 06–07
- D. Module 08

**အဖြေ — B။** Module 04 တွင် JWT auth နှင့် scope-based authorization ကို သင်ယူပြီး module 05 တွင် ကိုယ်ပိုင် client ရေးကာ Secure Notes server + client ကို ပြီးစီးအောင် တည်ဆောက်သည်။

**မေးခွန်း 4။** Module တိုင်း၏ `code/node_modules` သည် `shared/node_modules` သို့ symlink ဖြစ်ရခြင်း၏ အဓိက အကျိုးကျေးဇူးမှာ အဘယ်နည်း။

- A. Internet မလိုဘဲ code ရေးနိုင်ခြင်း
- B. Dependency တစ်ကြိမ်တည်း install ပြီး module အားလုံး version တူညီစွာ မျှသုံးနိုင်ခြင်း
- C. TypeScript compile မြန်ခြင်း
- D. Python lab run နိုင်ခြင်း

**အဖြေ — B။** Shared workspace တွင် install ပြီးသား dependency ကို module ၉ ခုလုံးက မျှသုံးသဖြင့် disk ချွေတာပြီး version drift မဖြစ်ပါ။

**မေးခွန်း 5။** lab.py ၏ လိုအပ်ချက် မဟုတ်သည်မှာ အဘယ်နည်း။

- A. Python standard library သာ သုံးရမည်
- B. Network မလိုရ
- C. Deterministic ဖြစ်ရမည်
- D. Third-party package install လုပ်ရမည်

**အဖြေ — D။** Lab သည် stdlib သာ သုံးရမည် ဖြစ်၍ third-party install လုပ်ရန် မလိုပါ။ ကျန်သုံးချက်လုံးသည် lab ၏ လိုအပ်ချက်များ ဖြစ်သည်။

**မေးခွန်း 6။** Topological sort တွင် cycle တွေ့လျှင် မည်သို့ ဖြစ်သနည်း။

- A. Cycle ကို အလိုအလျောက် ဖြတ်ပြီး ဆက်စီသည်
- B. စီ၍ မရနိုင်သဖြင့် error ပစ်ရမည်
- C. Cycle ထဲမှ node တစ်ခုကို ကျပန်း ရွေးထုတ်သည်
- D. Order ကို ပြောင်းပြန် လှည့်သည်

**အဖြေ — B။** A က B ကို လိုပြီး B က A ကို ပြန်လိုလျှင် မည်သည့်အရာကမျှ အရင် မပြီးနိုင်ပါ။ ထို့ကြောင့် cycle သည် dependency graph ၏ အမှား ဖြစ်ပြီး error ပစ်ရမည်။