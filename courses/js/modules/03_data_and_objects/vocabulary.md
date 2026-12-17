# Module 03 — Vocabulary

| **Term** | မြန်မာ ရှင်းလင်းချက် | တွေ့ရသည့်နေရာ |
|---|---|---|
| **array** | အစဉ်လိုက် တန်ဖိုးများကို index ဖြင့် သိမ်းသည့် collection။ Dynamic ဖြစ်၍ runtime တွင် ကြီးထွား/ကျုံ့နိုင်သည်။ | arrays-objects.js၊ pipeline.js |
| **mutating method** | မူရင်း array ကို တိုက်ရိုက် ပြင်သည့် method — `push`, `pop`, `splice`, `sort`, `reverse`။ | arrays-objects.js၊ lab exercise_1 |
| **non-mutating method** | မူရင်းကို မထိဘဲ ရလဒ် အသစ် ပြန်သည့် method — `slice`, `map`, `filter`, `reduce`, `concat`။ | arrays-objects.js၊ pipeline.js |
| **map** | Element တိုင်းကို function ဖြင့် ပြောင်းပြီး array အသစ် ပြန်သည့် transformation method။ | arrays-objects.js၊ pipeline.js |
| **filter** | Predicate true ဖြစ်သော element များကိုသာ ရွေးပြီး array အသစ် ပြန်သည့် method။ | arrays-objects.js၊ pipeline.js |
| **reduce** | Accumulator ဖြင့် element အားလုံးကို တစ်ခုတည်းသော တန်ဖိုးအဖြစ် စုပေါင်းသည့် method။ Initial value ပေးသင့်သည်။ | arrays-objects.js၊ pipeline.js၊ lib/math-utils.js |
| **object** | Key-value အဖြစ် အမည်ရှိ data ကို သိမ်းသည့် collection။ Reference ဖြင့် သိမ်းသည်။ | arrays-objects.js၊ lab exercise_2 |
| **computed property name** | Key ကို expression/variable မှ ယူသည့် syntax — `{ [field]: 95 }`။ | arrays-objects.js |
| **Object.keys / values / entries** | Object ၏ key array၊ value array၊ `[key, value]` pair array ပြန်သည့် static method များ။ String key များအတွက် insertion order ထိန်းသိမ်းသည်။ | arrays-objects.js၊ lab exercise_2 |
| **destructuring** | Array/object မှ တန်ဖိုးများကို variable များထဲ ဖြုတ်ထုတ်သည့် syntax။ Array တွင် နေရာ၊ object တွင် key အမည် အရေးကြီးသည်။ Default value ပေးနိုင်သည်။ | destructure-spread.js၊ lab exercise_3 |
| **spread** | `...` ဖြင့် array/object ကို ဖြန့်ချသည့် syntax — copy နှင့် merge အတွက် သုံးသည်။ Object merge တွင် နောက်မှ လာသော key အနိုင်ရသည်။ Shallow ဖြစ်သည်။ | destructure-spread.js |
| **rest** | `...` ဖြင့် ကျန်သည့် အစိတ်အပိုင်းများကို array/object အသစ်အဖြစ် စုသည့် syntax။ Destructuring နှင့် function parameter တွင် သုံးသည်။ | destructure-spread.js၊ lab exercise_3 |
| **shallow copy** | အပေါ်ယံ အလွှာသာ ကူးသည့် copy။ Nested object/array သည် reference အတိုင်း မျှသုံးခံရသည်။ Spread ၏ သဘာဝ ဖြစ်သည်။ | destructure-spread.js၊ lab exercise_3 |
| **structuredClone** | Node built-in deep clone function။ အလွှာအားလုံး ကူးသဖြင့် မူရင်းနှင့် သီးခြား ဖြစ်သည်။ | destructure-spread.js |
| **prototype chain** | Object ၏ internal prototype link များ ဆက်သွယ်ထားသည့် ကွင်းဆက်။ Property ရှာရာတွင် own → prototype → ... → null အထိ တက်ရှာသည်။ | prototypes.js၊ lab exercise_4 |
| **Object.hasOwn** | Property သည် object ၏ own property ဟုတ်မဟုတ် စစ်သည့် static method (ES2022)။ Prototype မှ ရသော property အတွက် false ပြန်သည်။ | prototypes.js |
| **class / extends / super** | Prototype mechanism ၏ syntactic sugar။ `extends` ဖြင့် inherit လုပ်သည်၊ `super` ဖြင့် parent constructor ခေါ်သည် — `this` မသုံးမီ ခေါ်ရမည်။ | prototypes.js၊ lib/logger.js |
| **instanceof** | Prototype chain ပေါ်တွင် constructor ၏ prototype ရှိမရှိ လျှောက်စစ်သည့် operator။ | prototypes.js၊ lab exercise_4 |
| **named export** | ဖိုင် တစ်ခုတွင် များစွာ ရှိနိုင်သည့် export။ Import တွင် အမည် တိုက်ရိုက် ကိုက်ညီရမည် — `import { sum } from ...`။ | lib/math-utils.js၊ modules-demo.js |
| **default export** | ဖိုင် တစ်ခုတွင် တစ်ခုသာ ရှိသည့် export။ Import တွင် မိမိ ကြိုက်ရာ အမည် ပေးနိုင်သည် — `import Logger from ...`။ | lib/logger.js၊ modules-demo.js |
| **barrel file** | Re-export များဖြင့် library ကို entry point တစ်ခုတည်း ဖြစ်စေသည့် `index.js`။ Re-export သည် binding အတိုင်း ဖြစ်သည်။ | lib/index.js၊ modules-demo.js |
| **dynamic import** | `await import(path)` ဖြင့် runtime တွင် လိုအပ်မှ load လုပ်ခြင်း။ Promise ပြန်ပြီး module namespace object ရသည်။ Module သည် path အလိုက် cache ဖြစ်သည်။ | modules-demo.js၊ lab exercise_4 |
