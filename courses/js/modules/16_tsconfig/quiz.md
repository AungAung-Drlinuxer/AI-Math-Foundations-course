# Module 16 — စစ်ဆေးမေးခွန်းများ

**မေးခွန်း 1။** Base config တွင် `strict: false` ရှိပြီး child config တွင် `strict: true` ရေးထားလျှင် `extends` merge ပြီးနောက် ရလဒ်မှာ အဘယ်နည်း။

- A. `strict: false` — base က အမြဲ အနိုင်ရသည်
- B. `strict: true` — child ၏ တန်ဖိုးက နောက်ဆုံး အနိုင်ရသည်
- C. error တက်သည် — တူညီသော option နှစ်ကြိမ် ရေး၍ မရပါ
- D. `strict` option ပျောက်သွားသည်

**အဖြေ — B။** `extends` chain တွင် `compilerOptions` ကို shallow merge လုပ်ပြီး နောက်မှ လာသော child ၏ တန်ဖိုးက အနိုင်ရသည်။ သို့သော် child တွင် `strict: undefined` ရေးလျှင်မူ base ၏ `false` ကျန်နေမည် — undefined သည် override မလုပ်ပါ။

**မေးခွန်း 2။** Config တွင် `files: ["main.ts"]` နှင့် `exclude: ["main.ts"]` နှစ်ခုလုံး ရှိလျှင် `main.ts` compile ဖြစ်မည်လော။

- A. ဖြစ်မည် — `files` သည် `exclude` ထက် ဦးစားပေးသည်
- B. မဖြစ်ပါ — `exclude` က အမြဲ အနိုင်ရသည်
- C. `include` ပေါ် မူတည်သည်
- D. error တက်သည်

**အဖြေ — A။** `files` တွင် အတိအကျ စာရင်းဝင်သော ဖိုင်သည် `exclude` နှင့် တိုက်ဆိုင်သော်လည်း compile ဖြစ်သည်။ `exclude` သည် `include` မှ ရွေးထားသော ဖိုင်များကိုသာ ဖယ်ထုတ်နိုင်သည်။

**မေးခွန်း 3။** `exclude` ကို လုံးဝ မရေးထားသော config တွင် `outDir: "dist"` ရှိလျှင် default exclude စာရင်း၌ မည်သည့် entry ပိုပါလာသနည်း။

- A. `dist` — output folder ကို အလိုအလျောက် ဖယ်ထုတ်သည်
- B. `build` — ပုံသေ ထည့်ထားသည်
- C. မည်သည့် entry မျှ ပိုမပါပါ
- D. `src`

**အဖြေ — A။** `exclude` မရေးလျှင် default သုံးခု (`node_modules`, `bower_components`, `jspm_packages`) အပြင် `outDir` တန်ဖိုးကိုပါ ထည့်သည် — output ဖိုင်များ ပြန် compile ဖြစ်ခြင်းမှ ကာကွယ်ရန် ဖြစ်သည်။ `exclude` ကို explicit ရေးလိုက်လျှင်မူ default များ အားလုံး ပျောက်ပြီး ရေးထားသည်သာ အကျုံးဝင်သည်။

**မေးခွန်း 4။** Glob pattern `src/*.ts` သည် မည်သည့် ဖိုင်ကို match လုပ်သနည်း။

- A. `src/a.ts` နှင့် `src/sub/a.ts` နှစ်ခုလုံး
- B. `src/a.ts`သာ — `*` သည် folder boundary ကို မကျော်ပါ
- C. `src/sub/a.ts`သာ
- D. မည်သည့်ဖိုင်ကိုမျှ match မလုပ်ပါ

**အဖြေ — B။** `*` သည် path segment တစ်ခုအတွင်းသာ match လုပ်ပြီး `/` ကို မကျော်ပါ။ Subfolder အားလုံး လိုချင်လျှင် `src/**/*.ts` သုံးရမည် — `**/` သည် folder အဆင့် သုည သို့မဟုတ် ထို့ထက်ပိုသော အနက်ရှိသည်။

**မေးခွန်း 5။** `module: "NodeNext"` နှင့် `moduleResolution: "Bundler"` တွဲရေးလျှင် မည်သို့ ဖြစ်သနည်း။

- A. အလုပ်လုပ်သည် — resolution က module ထက် ဦးစားပေးသည်
- B. NodeNext module သည် NodeNext resolution ကိုသာ လက်ခံသဖြင့် conflict error တက်သည်
- C. Bundler က NodeNext အဖြစ် အလိုအလျောက် ပြောင်းသည်
- D. type စစ်ဆေးမှုသာ ရပ်ပြီး emit ဆက်လုပ်သည်

**အဖြေ — B။** `NodeNext` module နှင့် resolution သည် အတွဲလိုက် ကိုက်ညီရမည်။ တစ်ဖက်က `CommonJS` ဖြစ်ပြီး resolution က `NodeNext` ဆိုလျှင်လည်း conflict ဖြစ်သည်။ `Bundler` resolution သည် `preserve`, `CommonJS`, ES module အမျိုးအစားများနှင့်သာ တွဲဖက် အလုပ်လုပ်သည်။

**မေးခွန်း 6။** `paths: { "@/*": ["./src/*"] }` ရှိပြီး `@/components/Button` ကို import လုပ်လျှင် မည်သည့် ဖိုင် path သို့ ဖြေရှင်းသနည်း။

- A. `src/components/Button`
- B. `components/Button`
- C. `./src/components/Button.ts` — extension အလိုအလျောက် ပေါင်းသည်
- D. ဖြေရှင်း၍ မရပါ — `baseUrl` လိုအပ်သည်

**အဖြေ — A။** Pattern ၏ `*` က `components/Button` ကို ဖမ်းပြီး target ၏ `*` နေရာတွင် အစားထိုးသည်။ ယခု TypeScript version တွင် `baseUrl` ကို ဖယ်ရှားပြီးဖြစ်သဖြင့် target သည် `./src/*` ကဲ့သို့ relative path ဖြစ်ရမည် — relative မဟုတ်လျှင် config error တက်သည်။
