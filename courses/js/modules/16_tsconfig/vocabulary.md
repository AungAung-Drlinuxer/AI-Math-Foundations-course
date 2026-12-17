# Module 16 — ဝေါဟာရ

| **Term** | မြန်မာ ရှင်းလင်းချက် | တွေ့ရသည့်နေရာ |
|---|---|---|
| **tsconfig.json** | TypeScript compiler ၏ သတ်မှတ်ချက် ဖိုင်။ ဖိုင် ရွေးချယ်ခြင်း နှင့် compiler option ဟူ၍ အလွှာ နှစ်ခု ပါဝင်သည်။ | 16.၂ — နှစ်အလွှာ |
| **compilerOptions** | `target`, `module`, `strict` ကဲ့သို့ compiler ၏ အပြုအမူကို ထိန်းချုပ်သည့် option များ စုစည်းရာ object။ | 16.၂ — option ဇယား |
| **extends** | အခြား config ဖိုင်မှ သတ်မှတ်ချက်များကို ဆက်ခံခြင်း။ `compilerOptions` ကို shallow merge လုပ်ပြီး child ၏ တန်ဖိုးက နောက်ဆုံး အနိုင်ရသည်။ | 16.၄ — extends chain |
| **include** | compile လုပ်မည့် ဖိုင်များကို glob pattern ဖြင့် ရွေးချယ်ခြင်း။ မသတ်မှတ်လျှင် `**/*` ဖြစ်သည်။ | 16.၃ — ဖိုင် ရွေးချယ်ခြင်း |
| **exclude** | `include` က ရွေးထားသည့် ဖိုင်များထဲမှ ဖယ်ထုတ်မည့် pattern များ။ မသတ်မှတ်လျှင် `node_modules` စသည့် default သုံးခု ပါဝင်သည်။ | 16.၃ — default exclude |
| **files** | ဖိုင် တစ်ခုချင်း အတိအကျ စာရင်း။ `exclude` နှင့် တိုက်ဆိုင်သော်လည်း `files` က အနိုင်ရသည်။ | 16.၃ — files wins |
| **target** | ထုတ်ပေးမည့် JavaScript ၏ syntax အဆင့်။ ဥပမာ — ES2022။ ES5 ကဲ့သို့ ဟောင်းသော target များကို ဖယ်ရှားပြီး ဖြစ်သည်။ | 16.၅ — target |
| **module** | ထုတ်ပေးမည့် module system — `CommonJS`, `NodeNext`, `preserve` စသည်။ | 16.၅ — module |
| **moduleResolution** | import specifier မှ ဖိုင်ကို ရှာဖွေသည့် နည်းဗျူဟာ။ `NodeNext` module သည် `NodeNext` resolution ကိုသာ လက်ခံသည်။ | 16.၅ — resolution pairing |
| **NodeNext** | Node.js ၏ ESM/CJS စည်းမျဉ်းအတိုင်း compile နှင့် resolve လုပ်သည့် mode။ MCP server project အတွက် သင့်တော်သည်။ | 16.၅ — NodeNext |
| **paths** | import alias ကို ဖိုင် path သို့ ချိတ်ဆက်သည့် mapping။ target သည် relative path ဖြစ်ရမည်။ | 16.၆ — paths alias |
| **baseUrl** | non-relative import များ၏ အခြေခံ folder။ ယခု TypeScript version တွင် ဖယ်ရှားခံရပြီး `paths` ကိုသာ သုံးရမည်။ | 16.၆ — baseUrl removed |
| **noEmit** | JavaScript output မထုတ်ဘဲ type စစ်ဆေးခြင်းသာ လုပ်ခြင်း။ `tsc --noEmit` CI gate ၏ အခြေခံ ဖြစ်သည်။ | 16.၇ — application config |
| **declaration** | `.d.ts` type declaration ဖိုင် ထုတ်ပေးခြင်း။ library project များအတွက် လိုအပ်သည်။ | 16.၇ — library config |
| **skipLibCheck** | dependency များ၏ `.d.ts` ဖိုင်များကို စစ်ဆေးမှု ကျော်ခြင်း။ compile အမြန်စေသော်လည်း library type error ကို ဖုံးကွယ်နိုင်သည်။ | 16.၂ — option ဇယား |
| **tsc --showConfig** | extends merge ပြီးနောက် အမှန်တကယ် အသုံးပြုမည့် config ကို ထုတ်ပြသည့် command။ CI နှင့် editor ကွာခြားမှုကို ရှာရာတွင် သုံးသည်။ | 16.၈ — သတိပြုရန် |