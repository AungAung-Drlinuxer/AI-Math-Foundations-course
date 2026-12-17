# Module 18 — စစ်ဆေးမေးခွန်းများ

**မေးခွန်း 1။** `async function exercise_1(name: string) { return "Hello"; }` ၏ return type မှာ အဘယ်နည်း။

- A. `string`
- B. `Promise<string>`
- C. `Promise<void>`
- D. `string | Promise<string>`

**အဖြေ — B။** Async function သည် plain value ပြန်သော်လည်း runtime တွင် Promise ဖြင့် ထုပ်ပိုးပြီး ပြန်သည်။ ထို့ကြောင့် return type သည် အမြဲ `Promise<T>` ဖြစ်ပြီး ခေါ်သူဘက်တွင် `await` လုပ်မှ `string` ရမည်။

**မေးခွန်း 2။** `await exercise_2(4)` ၏ ရလဒ်မှာ အဘယ်နည်း (loader သည် `id + 1` ပြန်ပြီး null ဆိုလျှင် 0 ပြန်သည်)။

- A. `8`
- B. `10`
- C. `5`
- D. `0`

**အဖြေ — B။** Loader က `4 + 1 = 5` ပြန်သည်။ `await` က `Promise<number | null>` ကို unwrap လုပ်ပြီး null check လုပ်ကာ `5 * 2 = 10` ပြန်သည်။ Null check သည် await ပြီးမှ လုပ်ရမည် — Promise အခွံပေါ်တွင် null စစ်၍ မရပါ။

**မေးခွန်း 3။** `Promise.all([namePromise, scorePromise])` ၏ ရလဒ် type မှာ အဘယ်နည်း။

- A. `(string | number)[]`
- B. `[string, number]` — tuple type ထိန်းသိမ်းသည်
- C. `Promise<string>[]`
- D. `string & number`

**အဖြေ — B။** Tuple literal ပေးလျှင် `Promise.all` သည် နေရာအလိုက် type ကို ထိန်းသိမ်းသဖြင့် ပထမ element သည် string၊ ဒုတိယသည် number ဖြစ်ကြောင်း compiler သိသည်။ Destructure လုပ်လျှင် တစ်ခုချင်း မှန်ကန်သော type ရသည်။

**မေးခွန်း 4။** `throw "plain rejection"` ဖြင့် reject သော Promise ကို catch လျှင် `error instanceof Error` စစ်ချက်၏ ရလဒ်မှာ အဘယ်နည်း။

- A. `true` — throw လုပ်သမျှ Error ဖြစ်သည်
- B. `false` — string သည် Error မဟုတ်ပါ
- C. Compile error တက်သည်
- D. `undefined`

**အဖြေ — B။** JavaScript တွင် မည်သည့် value ကိုမဆို throw လုပ်နိုင်သည်။ String rejection သည် `instanceof Error` မအောင်သဖြင့် non-error branch သို့ ရောက်သည်။ ထို့ကြောင့် catch variable ကို `unknown` အဖြစ်ထားပြီး branch ခွဲခြင်းသည် မဖြစ်မနေ လိုအပ်သည်။

**မေးခွန်း 5။** Result union `{ ok: true; data: T } | { ok: false; error: string }` တွင် `if (!result.ok)` စစ်ပြီးနောက် အတွင်းပိုင်း၌ မည်သည့် field ကို ဖတ်ခွင့်ရသနည်း။

- A. `data` သာ
- B. `error` သာ — discriminant က union ကို narrow လုပ်ပြီး ဖြစ်သည်
- C. နှစ်ခုလုံး
- D. မည်သည့် field ကိုမျှ ဖတ်၍ မရပါ

**အဖြေ — B။** `ok` သည် discriminant field ဖြစ်ပြီး `false` ဟု စစ်လိုက်လျှင် compiler က union ကို `{ ok: false; error: string }` branch အဖြစ် ကျဉ်းမြောင်းစေသည်။ ထို branch တွင် `data` မရှိသဖြင့် ဖတ်လျှင် compile error တက်မည်။

**မေးခွန်း 6။** `exercise_6([1, 0, 3])` တွင် id 0 သည် reject ဖြစ်သော်လည်း ရလဒ်မှာ `["1:item-1", "0:missing", "3:item-3"]` ဖြစ်ရခြင်း၏ အကြောင်းရင်းမှာ အဘယ်နည်း။

- A. `Promise.all` သုံးထားသောကြောင့်
- B. `Promise.allSettled` သုံးထားသဖြင့် failure တစ်ခုက batch ကို မဖျက်ဆီးပါ
- C. Error ကို အလိုအလျောက် retry လုပ်သောကြောင့်
- D. id 0 သည် reject မဖြစ်သောကြောင့်

**အဖြေ — B။** `allSettled` သည် promise တစ်ခုချင်း၏ status (`fulfilled`/`rejected`) ကို ပြန်သဖြင့် ကျန်ရလဒ်များ ဆက်ရသည်။ `Promise.all` ဆိုလျှင် တစ်ခု reject လျှင် တစ်ခုလုံး ပျက်မည်။ MCP tool fan-out တွင် ဤကွာခြားချက်သည် အရေးကြီးသည်။
