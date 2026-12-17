# Module 07 — စစ်ဆေးမေးခွန်းများ

**မေးခွန်း 1။** `src/lib/parse.ts` ဖိုင်ကို ကိုက်ညီစေသော glob pattern မှာ အဘယ်နည်း။

- A. `src/*.ts`
- B. `*.ts`
- C. `src/**/*.ts`
- D. `src/*.js`

**အဖြေ — C။** `*` သည် folder တစ်ခုအတွင်းသာ ကိုက်ညီပြီး `**` သည် folder အဆင့်ဆင့်ကို ဖြတ်ကျော်နိုင်သည်။ ထို့ကြောင့် `src/*.ts` သည် `src/lib/parse.ts` ကို မမိဘဲ `src/**/*.ts` ကသာ မိသည်။

**မေးခွန်း 2။** ဖိုင်တစ်ခုသည် `include` pattern နှင့် `exclude` pattern နှစ်ခုလုံးနှင့် ကိုက်ညီနေသည်။ `tsc` က မည်သို့ ဆုံးဖြတ်သနည်း။

- A. Include က အရင် ဖြစ်သဖြင့် စစ်ဆေးမည်
- B. Exclude က အရင် ဖြစ်သဖြင့် ချန်ထားမည်
- C. ဖိုင်အမည် အက္ခရာစဉ်အလိုက် ဆုံးဖြတ်မည်
- D. Include စာရင်းထဲမှ exclude က ဖယ်ရှားသဖြင့် မစစ်ဆေးပါ

**အဖြေ — D။** အစဉ်လိုက်မှာ include ဖြင့် ရွေးပြီး exclude ဖြင့် ဖယ်ခြင်း ဖြစ်သည်။ Lab ၏ `exercise_2` သည်လည်း ထိုအစဉ်အတိုင်း filter နှစ်ထပ် လုပ်ပြီး ရလဒ်ကို sort လုပ်သည်။ သို့သော် import ခံရသော ဖိုင်ကို exclude ဖြင့် မဖယ်နိုင်ပါ။

**မေးခွန်း 3။** `noEmit: true` ပါသော config ဖြင့် `exercise_3(config, "src/index.ts")` ခေါ်လျှင် မည်သည့်ရလဒ် ရသနည်း။

- A. `"(not emitted)"`
- B. `"dist/index.js"`
- C. `null`
- D. `"src/index.js"`

**အဖြေ — A။** `noEmit` သည် ဖိုင် မထုတ်ဘဲ type စစ်ဆေးမှုသာ လုပ်ရန် ညွှန်ကြားသည်။ Lab က ထိုအခြေအနေတွင် `NOT_EMITTED` constant ဖြစ်သော `"(not emitted)"` ပြန်သည်။ CI တွင် `tsc --noEmit` ကို merge gate အဖြစ် သုံးခြင်းမှာ ဤသဘောတရားပင် ဖြစ်သည်။

**မေးခွန်း 4။** `sourceMap: true` နှင့် `noEmit: true` နှစ်ခုလုံး ဖွင့်ထားလျှင် `.js.map` ဖိုင် ထွက်လာမည်လား။

- A. ထွက်သည် — sourceMap က သီးခြား အလုပ်လုပ်သည်
- B. မထွက်ပါ — emit မလုပ်သဖြင့် map လည်း မရှိပါ
- C. Map သာ ထွက်ပြီး `.js` မထွက်ပါ
- D. Config error တက်သည်

**အဖြေ — B။** Map ဖိုင်သည် emit လုပ်သော `.js` ဖိုင်ဘေးတွင်သာ ရေးသည်။ `noEmit` ဖြင့် ဖိုင် မထုတ်သဖြင့် `exercise_4` သည် `null` ပြန်သည်။ ထို့ကြောင့် ဤ combination သည် lab ၏ lint စစ်ဆေးမှုတွင် `sourceMap-with-noEmit` ပြဿနာ ဖြစ်သည်။

**မေးခွန်း 5။** Base config တွင် `strict: true`၊ `target: "ES2022"` ရှိပြီး child config က `noEmit: false`၊ `outDir: "dist"` သာ ထပ်ရေးသည်။ `extends` ပြီးနောက် ရလဒ်မှာ အဘယ်နည်း။

- A. Child က အားလုံး အစားထိုးသဖြင့် strict ပျောက်သည်
- B. Base က အနိုင်ရသဖြင့် child ၏ တန်ဖိုးများ ပျောက်သည်
- C. `compilerOptions` သည် key တစ်ခုချင်း ပေါင်းသဖြင့် strict/target ဆက်ခံပြီး child ၏ key များ ထပ်ပါသည်
- D. Merge မအောင်မြင်ဘဲ error တက်သည်

**အဖြေ — C။** `extends` တွင် `compilerOptions` ကို key အလိုက် ပေါင်းစည်းပြီး child ၏ တန်ဖိုးက ထို key အတွက် အနိုင်ရသည်။ Top-level field များ (include, exclude) မှာမူ အစားထိုးခံရသည်။ Lab ၏ `exercise_5` သည် ဤ merge စည်းမျဉ်းကို တိုက်ရိုက် စမ်းသပ်သည်။

**မေးခွန်း 6။** `sourceMap: true` ဖြင့် compile ထားသော်လည်း stack trace တွင် `.js` လိုင်းသာ ပြနေသည်။ `.ts` လိုင်း ပြလာရန် မည်သို့ လုပ်ရမည်နည်း။

- A. `strict` ဖွင့်ရမည်
- B. `target` ပြောင်းရမည်
- C. `outDir` ဖျက်ရမည်
- D. Node ကို `--enable-source-maps` ဖြင့် run ရမည်

**အဖြေ — D။** Map ဖိုင် ရှိရုံဖြင့် မလုံလောက်ဘဲ Node ကို `--enable-source-maps` flag ဖြင့် runမှ trace ကို မူရင်း `.ts` လိုင်းသို့ ပြန်ချိတ်ပေးသည်။ Map ဖိုင်သည် `.js` ဖိုင်ဘေးတွင် ရှိနေရမည် ဖြစ်သည်။