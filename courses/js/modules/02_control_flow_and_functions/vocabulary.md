# Module 02 — Vocabulary

| **Term** | မြန်မာ ရှင်းလင်းချက် | တွေ့ရသည့်နေရာ |
|---|---|---|
| **strict equality (`===`)** | Type coercion မလုပ်ဘဲ type နှင့် တန်ဖိုး နှစ်ခုလုံး တူညီမှ true ပြန်သည့် နှိုင်းယှဉ်မှု။ Production code ၏ ပုံမှန် ရွေးချယ်မှု ဖြစ်သည်။ | comparison.js၊ calculator guard |
| **loose equality (`==`)** | Type ပြောင်းပြီး နှိုင်းယှဉ်သည့် legacy operator။ `1 == "1"` true၊ `null == undefined` true ဖြစ်သည်။ ဖတ်ရုံသာ သုံးသင့်သည်။ | comparison.js |
| **Object.is** | SameValue equality — NaN နှစ်ခုကို တူညီသည်ဟု သတ်မှတ်ပြီး `0` နှင့် `-0` ကို ခွဲခြားသည်။ | comparison.js |
| **reference equality** | Object နှင့် array များတွင် `===` သည် memory ထဲရှိ နေရာ (identity) ကိုသာ စစ်ခြင်း။ Contents တူသော်လည်း object သီးခြား ဖြစ်လျှင် false ဖြစ်သည်။ | comparison.js၊ lab exercise_1 |
| **coercion** | JavaScript က တန်ဖိုး၏ type ကို အလိုအလျောက် ပြောင်းလဲခြင်း။ `==` နှင့် relational operator များတွင် ဖြစ်ပေါ်သည်။ | comparison.js၊ conditionals.js |
| **truthy / falsy** | Boolean context တွင် true ကဲ့သို့ (သို့) false ကဲ့သို့ ဆက်ဆံခံရသည့် တန်ဖိုးများ။ Falsy စာရင်း — false, 0, -0, 0n, "", null, undefined, NaN။ | conditionals.js |
| **guard clause** | Function အစတွင် မမှန်သော input ကို စစ်ပြီး early return လုပ်သည့် pattern။ Nested else များကို ရှောင်စေသည်။ | calculator.js၊ conditionals.js |
| **ternary operator** | `cond ? a : b` — statement မဟုတ်ဘဲ expression ဖြစ်သဖြင့် template string ထဲတွင် တိုက်ရိုက် သုံးနိုင်သည်။ | calculator.js |
| **for...of / for...in** | `for...of` သည် iterable ၏ တန်ဖိုးများကို လှည့်ပတ်သည်။ `for...in` သည် object ၏ key များကို ထုတ်သည် — prototype key များပါ ပါနိုင်၍ သတိထားရမည်။ | loops.js |
| **arrow function** | `=>` syntax ဖြင့် ရေးသော function။ ကိုယ်ပိုင် `this` နှင့် `arguments` object မရှိပါ။ Callback အဖြစ် အသင့်တော်ဆုံး ဖြစ်သည်။ | functions.js၊ closure-counter.js |
| **rest parameter** | `...args` — ပိုနေသည့် argument များကို array စစ်စစ် အဖြစ် စုပေးသည့် parameter။ | functions.js၊ closure-counter.js |
| **lexical scope** | Variable ၏ မြင်နိုင်မှုသည် code ရေးထားသည့် နေရာ (စာသား တည်ဆောက်ပုံ) ပေါ်တွင် မူတည်ခြင်း။ ခေါ်သည့် နေရာ ပေါ်တွင် မမူတည်ပါ။ | scope-hoisting.js၊ closure-counter.js |
| **closure** | မိမိ မွေးဖွားရာ lexical environment ကို မှတ်မိနေသော function။ Outer function ပြီးဆုံးသွားသော်လည်း variable များ ဆက်ရှိနေသည်။ | closure-counter.js၊ lab exercise_3 |
| **hoisting** | Declaration များသည် scope အစတွင် မှတ်ပုံတင်ပြီး ဖြစ်ခြင်း။ Assignment က မူလနေရာတွင်သာ ဖြစ်ပေါ်သည်။ | scope-hoisting.js၊ calculator.js |
| **Temporal Dead Zone (TDZ)** | `let`/`const` variable သည် scope အစမှ ကြေညာချက် စာကြောင်းအထိ ဖတ်၍ မရသော ကာလ။ ဖတ်လျှင် ReferenceError တက်သည်။ | scope-hoisting.js |
| **scope chain** | Variable ရှာဖွေရာတွင် လက်ရှိ scope မှ အပြင် scope သို့ တစ်ဆင့်ချင်း တက်ရှာသည့် ကွင်းဆက်။ အနီးဆုံး binding က အနိုင်ရသည်။ | scope-hoisting.js၊ lab exercise_4 |
| **debounce** | ခေါ်ဆိုမှုများ ဆက်တိုက် ဝင်လာလျှင် နောက်ဆုံးတစ်ခုကိုသာ နှောင့်နှေးကာ run စေသည့် closure + timer pattern။ MCP client rate limit တွင် သုံးသည်။ | closure-counter.js (fake clock preview) |
| **once** | Function တစ်ခုကို မည်မျှပင် ခေါ်စေ ကိုယ်ထည် တစ်ကြိမ်သာ run စေသည့် closure pattern။ | closure-counter.js၊ lab exercise_3 |
