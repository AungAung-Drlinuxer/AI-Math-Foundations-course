# Module 01 — Quiz

မေးခွန်း ၆ ခု။ ရွေးချယ်စရာ ၄ ခုစီ။ အဖြေမှန်နှင့် ရှင်းလင်းချက်ကို အောက်တွင် ဖော်ပြထားသည်။
Web app တွင် ဤမေးခွန်းများကို interactive quiz အဖြစ် ဖြေနိုင်သည်။

**မေးခွန်း 1။** JavaScript တွင် `"3" + 4` ၏ ရလဒ်မှာ အဘယ်နည်း။

- A. 7
- B. "34"
- C. NaN
- D. TypeError

**အဖြေ — B။** `+` operator သည် တစ်ဖက်ဖက်က string ဖြစ်လျှင် concatenation လုပ်သည်။ `"3" - 4` ဆိုလျှင်မူ နှစ်ဖက်လုံးကို number ပြောင်း၍ `-1` ရမည် ဖြစ်သည်။

**မေးခွန်း 2။** `1 === "1"` ၏ ရလဒ်နှင့် အကြောင်းရင်းမှာ အဘယ်နည်း။

- A. true — တန်ဖိုးတူညီသောကြောင့်
- B. false — type မတူညီသောကြောင့်
- C. true — coercion ဖြစ်သောကြောင့်
- D. undefined — နှိုင်းယှဉ်၍ မရသောကြောင့်

**အဖြေ — B။** Strict equality (`===`) သည် type ပါ တူညီမှ true ဖြစ်သည်။ Number 1 နှင့် string "1" သည် type မတူပါ။ Loose equality (`==`) ဆိုလျှင်မူ coercion ဖြစ်ပြီး true ရမည် ဖြစ်သည်။

**မေးခွန်း 3။** TypeScript strict mode ရှိပြီးသား MCP server တွင် zod validation အဘယ်ကြောင့် ထပ်လိုသနည်း။

- A. TypeScript သည် နှေးသောကြောင့်
- B. TypeScript type သည် compile-time သာ ဖြစ်၍ runtime JSON input ကို မစစ်နိုင်သောကြောင့်
- C. zod သည် TypeScript ကို အစားထိုးသောကြောင့်
- D. Express က zod ကို တောင်းဆိုသောကြောင့်

**အဖြေ — B။** Compile ပြီးလျှင် type annotation များ ပျောက်သွားသည်။ Client ပို့လိုက်သည့် JSON argument သည် runtime တွင်သာ ရောက်လာသဖြင့် zod က ၎င်းကို စစ်ပေးရသည်။ SDK ၏ `registerTool` တွင် `inputSchema` အဖြစ် zod schema ပေးရခြင်းမှာ ထိုကြောင့် ဖြစ်သည်။

**မေးခွန်း 4။** `"type": "module"` ပါသည့် Node project တွင် `import { x } from "./util"` ဟု ရေးလျှင် မည်သို့ ဖြစ်သနည်း။

- A. ပုံမှန် အလုပ်လုပ်သည်
- B. NodeNext resolution တွင် module ရှာမတွေ့ဘဲ error တက်သည် — `.js` suffix လိုသည်
- C. TypeScript က `.ts` အဖြစ် အလိုအလျောက် ပြင်ပေးသည်
- D. CommonJS အဖြစ် ပြောင်းသွားသည်

**အဖြေ — B။** NodeNext သည် compile ပြီး ထွက်လာမည့် JavaScript ဖိုင်ကို ညွှန်းရမည် ဖြစ်၍ `./util.js` ဟု ရေးရသည်။ SDK import များတွင်လည်း `.js` suffix ပါရမည် — ဥပမာ `@modelcontextprotocol/sdk/server/mcp.js`။

**မေးခွန်း 5။** npm semver တွင် `^0.6.0` သည် မည်သည့် version များကို ခွင့်ပြုသနည်း။

- A. 0.6.0 မှ 1.0.0 မတိုင်မီ အားလုံး
- B. 0.6.x အတွင်း 0.6.0 နှင့်အထက်သာ
- C. 0.6.0 တစ်ခုတည်း
- D. မည်သည့် version မဆို

**အဖြေ — B။** Caret သည် ပုံမှန်အားဖြင့် major အတွင်း ခွင့်ပြုသော်လည်း base major 0 ဖြစ်လျှင် minor ပါ lock လုပ်သည်။ 0.x တွင် minor တိုးခြင်းသည် breaking change ဖြစ်နိုင်သောကြောင့် ဖြစ်သည်။ ထို့ကြောင့် `0.7.0` သည် `^0.6.0` ကို မကိုက်ပါ။

**မေးခွန်း 6။** Express တွင် `app.use(express.json())` မထည့်ဘဲ POST handler ရေးလျှင် `req.body` သည် မည်သို့ ဖြစ်သနည်း။

- A. JSON object အဖြစ် အလိုအလျောက် ရောက်လာသည်
- B. undefined ဖြစ်နေပြီး handler ပျက်နိုင်သည်
- C. String အဖြစ် ရောက်လာသည်
- D. Express က error ပစ်ပြီး server ရပ်သွားသည်

**အဖြေ — B။** Body parsing သည် middleware ၏ တာဝန် ဖြစ်သည်။ `express.json()` မရှိလျှင် raw body ကို parse မလုပ်သဖြင့် `req.body` သည် undefined ဖြစ်နေမည်။ POST route မရေးမီ middleware ထည့်ရမည်။