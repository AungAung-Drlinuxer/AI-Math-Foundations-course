# Module 02 — Quiz

**မေးခွန်း 1။** `NaN === NaN` နှင့် `Object.is(NaN, NaN)` ၏ ရလဒ်များသည် အဘယ်နည်း။
- A. နှစ်ခုလုံး true
- B. နှစ်ခုလုံး false
- C. `===` သည် false၊ `Object.is` သည် true
- D. `===` သည် true၊ `Object.is` သည် false

**အဖြေ — C။** IEEE 754 စည်းမျဉ်းအရ NaN သည် မည်သည့်တန်ဖိုးနှင့်မျှ (မိမိကိုယ်တိုင်နှင့်ပင်) မတူပါ — ထို့ကြောင့် `NaN === NaN` သည် false ဖြစ်သည်။ `Object.is` သည် SameValue equality ဖြစ်၍ NaN အချင်းချင်းကို တူညီသည်ဟု သတ်မှတ်သည်။ NaN စစ်ရန် `Number.isNaN` ကိုလည်း သုံးနိုင်သည်။

**မေးခွန်း 2။** `for (var i = 0; i < 3; i += 1)` loop ထဲတွင် `() => i` callback သုံးခု သိမ်းပြီး loop ပြီးမှ ခေါ်လျှင် မည်သည့်ရလဒ် ရသနည်း။
- A. `[0, 1, 2]`
- B. `[3, 3, 3]`
- C. `[2, 2, 2]`
- D. `ReferenceError`

**အဖြေ — B။** `var` သည် function scope ဖြစ်၍ binding တစ်ခုတည်းသာ ရှိသည်။ Callback သုံးခုလုံးက ထို binding ကို ညွှန်းပြီး loop ပြီးချိန်တွင် `i` သည် 3 ဖြစ်နေပြီ ဖြစ်သည်။ `let` သုံးလျှင် အကြိမ်တိုင်း binding အသစ် ဖြစ်ပေါ်သဖြင့် `[0, 1, 2]` ရမည် ဖြစ်သည်။

**မေးခွန်း 3။** `let count = 0;` ရှိပြီး `if (count) { run(); }` နှင့် `if (count !== undefined) { run(); }` တို့၏ အပြုအမူ မည်သို့ ကွဲပြားသနည်း။
- A. နှစ်ခုလုံး run သည်
- B. နှစ်ခုလုံး မ run ပါ
- C. ပထမတစ်ခု မ run ပါ၊ နောက်တစ်ခု run သည်
- D. ပထမတစ်ခု run သည်၊ နောက်တစ်ခု မ run ပါ

**အဖြေ — C။** `0` သည် falsy ဖြစ်သဖြင့် truthy check သည် block ကို ကျော်သွားသည်။ Explicit comparison (`!== undefined`) သည် `0` ကို တန်ဖိုးရှိသော ကိန်းအဖြစ် မှန်ကန်စွာ ဖမ်းမိသည်။ တန်ဖိုး `0` ဖြစ်နိုင်ခြေ ရှိလျှင် explicit comparison သုံးရမည်။

**မေးခွန်း 4။** `const a = { id: 1 }; const b = { id: 1 };` ဖြစ်လျှင် `a === b` ၏ ရလဒ်သည် အဘယ်နည်း။
- A. true — contents တူညီသောကြောင့်
- B. false — object နှစ်ခုသည် memory ထဲတွင် နေရာ သီးခြားစီ ဖြစ်သောကြောင့်
- C. true — `id` field တူညီသောကြောင့်
- D. TypeError — object ကို နှိုင်းယှဉ်၍ မရသောကြောင့်

**အဖြေ — B။** Object များတွင် `===` သည် reference identity ကိုသာ စစ်သည်။ Contents တူညီသော်လည်း object နှစ်ခု သီးခြား ဖန်တီးထားလျှင် false ဖြစ်သည်။ `const c = a;` ဆိုလျှင် `a === c` သည် true ဖြစ်မည် — နေရာ တစ်ခုတည်း ညွှန်းသောကြောင့် ဖြစ်သည်။

**မေးခွန်း 5။** `let y = 2;` ကြေညာချက် မတိုင်မီ `console.log(y)` run လျှင် မည်သို့ ဖြစ်သနည်း။
- A. `undefined` ပြသည် — hoisting ကြောင့်
- B. `2` ပြသည် — declaration သည် ရွှေ့သွားသောကြောင့်
- C. `ReferenceError` တက်သည် — TDZ ထဲတွင် ရှိနေသောကြောင့်
- D. `null` ပြသည်

**အဖြေ — C။** `let` ၏ declaration သည် scope အစတွင် မှတ်ပုံတင်ပြီး ဖြစ်သော်လည်း ကြေညာချက် စာကြောင်း မရောက်မီ Temporal Dead Zone ထဲတွင် ရှိနေသည်။ Hoisting သည် declaration ကိုသာ ရွှေ့ပြီး initialization ကို မရွှေ့ပါ — ဖတ်ခွင့်သည် ကြေညာချက် run ပြီးမှသာ ရသည်။ `var` ဆိုလျှင် `undefined` ပြမည် ဖြစ်သည်။

**မေးခွန်း 6။** Closure ၏ အဓိပ္ပာယ်နှင့် လက်တွေ့ အသုံးချမှု မည်သည့်အတွဲသည် မှန်ကန်သနည်း။
- A. Function တစ်ခုသည် မိမိ မွေးဖွားရာ environment ကို မှတ်မိနေခြင်း — counter၊ once၊ debounce
- B. Function တစ်ခုသည် global variable များကိုသာ သုံးနိုင်ခြင်း — cache
- C. Function တစ်ခုသည် parameter များကိုသာ မှတ်မိခြင်း — recursion
- D. Function တစ်ခုသည် အခြား function ကို ခေါ်ခြင်း — callback

**အဖြေ — A။** Closure သည် inner function က outer function ၏ variable များကို ဆက်ညွှန်းနေခြင်း ဖြစ်သည်။ Outer function ပြီးဆုံးသွားသော်လည်း ထို environment သည် memory တွင် ကျန်ရစ်သည်။ Counter (private state)၊ once (တစ်ကြိမ်သာ run)၊ debounce (ခေါ်ဆိုမှုများ နှောင့်နှေး စုပေါင်း) တို့သည် ဤပုံစံ၏ လက်တွေ့ အသုံးချမှုများ ဖြစ်ပြီး MCP client ၏ rate limit တွင် တိုက်ရိုက် သုံးသည်။
