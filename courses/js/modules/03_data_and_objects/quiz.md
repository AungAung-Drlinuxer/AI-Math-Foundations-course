# Module 03 — Quiz

**မေးခွန်း 1။** `const scores = [72, 88, 95]; const doubled = scores.map((s) => s * 2);` run ပြီးလျှင် `scores` ၏ တန်ဖိုးသည် အဘယ်နည်း။
- A. `[144, 176, 190]` — map က မူရင်းကို ပြောင်းသောကြောင့်
- B. `[72, 88, 95]` — map သည် non-mutating ဖြစ်သောကြောင့်
- C. `[]` — map က မူရင်းကို ရှင်းလင်းသောကြောင့်
- D. `[72, 88, 95, 144, 176, 190]` — ရလဒ်ကို ဆက်ထည့်သောကြောင့်

**အဖြေ — B။** `map` သည် non-mutating method ဖြစ်သည် — element တိုင်းကို ပြောင်းပြီး array အသစ် ပြန်သည်။ မူရင်း `scores` သည် မပြောင်းလဲပါ။ Mutating method များ (`push`, `splice`, `sort`) သာ မူရင်းကို ပြင်သည်။

**မေးခွန်း 2။** `const state = { count: 1, items: ["x"] }; const copy = { ...state }; copy.items.push("y");` လုပ်လျှင် `state.items` သည် အဘယ်နည်း။
- A. `["x"]` — spread သည် deep copy ဖြစ်သောကြောင့်
- B. `["x", "y"]` — spread သည် shallow copy ဖြစ်၍ nested array မျှသုံးခံရသောကြောင့်
- C. `["y"]` — push က အဟောင်းကို အစားထိုးသောကြောင့်
- D. Error တက်သည် — const object ကို ပြင်၍ မရသောကြောင့်

**အဖြေ — B။** Spread သည် အပေါ်ယံ အလွှာသာ ကူးသည်။ `copy.items` နှင့် `state.items` သည် array တစ်ခုတည်းကို ညွှန်းသဖြင့် push ၏ ပြောင်းလဲမှု နှစ်ခုလုံးတွင် မြင်ရသည်။ Deep clone လိုလျှင် `structuredClone(state)` သုံးရမည်။ `const` သည် binding ကိုသာ သော့ခတ်ပြီး object အတွင်းကို မခတ်ပါ။

**မေးခွန်း 3။** `class Rectangle extends Shape` ဖြင့် ဖန်တီးထားသော `rect` တွင် `describe` method မရှိပါ။ `rect.describe()` ခေါ်လျှင် engine သည် မည်သို့ ရှာတွေ့သနည်း။
- A. `rect` ၏ own property ထဲတွင် တွေ့သည်
- B. `Rectangle.prototype` တွင် တွေ့သည်
- C. `Shape.prototype` အထိ prototype chain လျှောက်ရှာပြီး တွေ့သည်
- D. Error တက်သည် — method သည် instance တွင် မရှိသောကြောင့်

**အဖြေ — C။** Property lookup သည် own property မှ စပြီး prototype chain ကို တက်ရှာသည် — `rect` → `Rectangle.prototype` → `Shape.prototype`။ `describe` သည် `Shape.prototype` ပေါ်တွင် ရှိ၍ တွေ့သည်။ Method များသည် prototype ပေါ်တွင် တစ်ခုတည်း ရှိသဖြင့် instance အားလုံး မျှသုံးသည် (`rect.area === r2.area` သည် true)။

**မေးခွန်း 4။** Node ESM တွင် `import { sum } from "./lib/math-utils";` (extension မပါ) ရေးလျှင် မည်သို့ ဖြစ်သနည်း။
- A. အလိုအလျောက် `.js` ဖြည့်ပြီး run သည်
- B. Error တက်သည် — relative import တွင် `.js` extension မပါမဖြစ် လိုသည်
- C. `sum` သည် `undefined` ဖြစ်သည်
- D. CommonJS အဖြစ် fallback လုပ်သည်

**အဖြေ — B။** Node ၏ ES module resolver သည် relative specifier တွင် extension အတိအကျ လိုသည် — `"./lib/math-utils.js"` ဟု ရေးရမည်။ Bare package specifier (`@modelcontextprotocol/sdk/server/mcp.js`) သည် package ၏ `exports` field ဖြင့် resolve ဖြစ်သည်။

**မေးခွန်း 5။** `lib/index.js` (barrel) မှ `import { Logger } from "./lib/index.js";` နှင့် `import Logger from "./lib/logger.js";` တို့၏ ရလဒ်သည် အဘယ်နည်း။
- A. Class နှစ်ခု သီးခြား ဖန်တီးခံရသည်
- B. Binding အတိုင်း ဖြစ်၍ `Logger === BarrelLogger` သည် true ဖြစ်သည်
- C. Barrel import သည် error တက်သည်
- D. Default export ကို barrel မှ import ၍ မရပါ

**အဖြေ — B။** Re-export (`export { default as Logger } from "./logger.js";`) သည် binding အတိုင်း ဖြစ်သည် — class အသစ် မဖန်တီးပါ။ Module သည် path အလိုက် cache ဖြစ်သဖြင့် import နည်းလမ်း မည်သို့ပင် ကွဲစေ တူညီသော class ကို ရသည်။

**မေးခွန်း 6။** Data pipeline တစ်ခုတွင် `rawRecords.filter(isValid).map(toLineItem).reduce(aggregate, initial)` ရေးထားသည်။ ဤပုံစံ၏ အဓိက အားသာချက်သည် အဘယ်နည်း။
- A. မူရင်း array ကို မြန်ဆန်စွာ ပြင်နိုင်ခြင်း
- B. မူရင်း data ကို မပြင်ဘဲ (non-mutating) အဆင့်ဆင့် ပြောင်းလဲနိုင်ခြင်း
- C. Loop တစ်ခုတည်းဖြင့် အားလုံး ပြီးဆုံးခြင်း
- D. Memory လုံးဝ မသုံးခြင်း

**အဖြေ — B။** `filter`၊ `map`၊ `reduce` သုံးခုလုံး non-mutating ဖြစ်သဖြင့် မူရင်း payload သည် မပြောင်းလဲဘဲ ကျန်သည် — ပြန်စစ်ရန်/ပြန်တွက်ရန် လုံခြုံသည်။ MCP tool result transformation တွင် ဤပုံစံကို တိုက်ရိုက် သုံးသည်။ အဆင့်တိုင်းသည် array အသစ် ဖန်တီးသဖြင့် memory သုံးသည် (D မှား)၊ loop သုံးခု ဖြတ်သန်းသည် (C မှား)။
