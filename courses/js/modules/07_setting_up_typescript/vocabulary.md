# Module 07 — ဝေါဟာရ

| **Term** | မြန်မာ ရှင်းလင်းချက် | တွေ့ရသည့်နေရာ |
|---|---|---|
| **devDependency** | Development အတွက်သာ လိုအပ်သော dependency။ `typescript` ကို `--save-dev` ဖြင့် ထည့်ပြီး production bundle တွင် မပါဝင်ပါ။ | 07.2 — npm install --save-dev |
| **`tsconfig.json`** | Project ၏ compiler configuration ဖိုင်။ မည်သည့်ဖိုင်ကို စစ်မည်၊ မည်သို့ ထုတ်မည်ကို သတ်မှတ်သည်။ | 07.3 — config အစိတ်အပိုင်းများ |
| **`compilerOptions`** | tsconfig ၏ အဓိက အပိုင်း။ `target`, `module`, `strict`, `outDir` ကဲ့သို့သော compiler အပြုအမူများကို ထိန်းချုပ်သည်။ | 07.3 — options ဇယား |
| **`include` / `exclude`** | `include` က စစ်ဆေးမည့် ဖိုင်များကို glob ဖြင့် ရွေးသည်။ `exclude` က ထိုစာရင်းထဲမှ ဖယ်ရှားသည်။ | 07.3 — glob ဥပမာ |
| **Glob** | ဖိုင်လမ်းကြောင်း pattern။ `*` သည် folder တစ်ခုအတွင်း၊ `**` သည် folder အဆင့်ဆင့်ကို ကိုက်ညီစေသည်။ | lab.ts — exercise_1 |
| **`outDir` / `rootDir`** | `rootDir` သည် source ၏ အမြစ်၊ `outDir` သည် output ၏ အမြစ်။ Source tree ကို outDir အောက်တွင် ထင်ဟပ်စေသည်။ | 07.4 — compile loop |
| **`noEmit`** | ဖိုင် မထုတ်ဘဲ type စစ်ဆေးမှုသာ လုပ်သည့် option။ CI ၏ merge gate အဖြစ် သုံးသည်။ | 07.4 — tsc --noEmit |
| **`strict`** | တင်းကျပ်သော စစ်ဆေးမှု အစုအဝေးကို ဖွင့်သည့် option။ `strictNullChecks`, `noImplicitAny` တို့ ပါဝင်သည်။ | 07.3 — strict flag |
| **`sourceMap`** | `.js` ဖိုင်ဘေးတွင် `.js.map` ထုတ်ပေးသည့် option။ Stack trace ကို မူရင်း `.ts` လိုင်းသို့ ပြန်ချိတ်နိုင်သည်။ | 07.5 — sourceMap demo |
| **`--enable-source-maps`** | Node.js ၏ flag။ Map ဖိုင်ကို ဖတ်ပြီး stack trace တွင် `.ts` လိုင်းနံပါတ် ပြစေသည်။ | 07.5 — node run command |
| **`extends`** | Child config က base config ကို ဆက်ခံခြင်း။ `compilerOptions` သည် key တစ်ခုချင်း ပေါင်းပြီး top-level field များ အစားထိုးခံရသည်။ | 07.6 — monorepo config |
| **`module: "NodeNext"`** | Node.js ၏ module စည်းမျဉ်းအတိုင်း compile ရန် option။ `moduleResolution: "NodeNext"` နှင့် တွဲသုံးသည်။ | 07.6 — showConfig output |
| **`target`** | ထုတ်ပေးမည့် JavaScript ၏ ဗားရှင်း (ဥပမာ `es2022`)။ Syntax အဆင့်ကို ဆုံးဖြတ်သည်။ | 07.3 — options ဇယား |
| **`tsc --showConfig`** | Config အားလုံး ပေါင်းစည်းပြီးသော ရလဒ်ကို မြင်သာအောင် ထုတ်ပြသည့် command။ `extends` resolution ကို စစ်ရာတွင် သုံးသည်။ | 07.6 — showConfig |
| **Compile loop** | `.ts` ရေး → `tsc` စစ် → `dist/*.js` ထုတ် → node ဖြင့် run ဟူသော အလုပ်လည်ပတ်ပုံ။ | 07.4 — Figure |