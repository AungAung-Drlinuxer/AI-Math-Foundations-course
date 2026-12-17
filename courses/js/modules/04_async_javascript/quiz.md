# Module 04 — Quiz

မေးခွန်း ၆ ခု။ ရွေးချယ်စရာ ၄ ခုစီ။ အဖြေမှန်နှင့် ရှင်းလင်းချက်ကို အောက်တွင် ဖော်ပြထားသည်။
Web app တွင် ဤမေးခွန်းများကို interactive quiz အဖြစ် ဖြေနိုင်သည်။

**မေးခွန်း 1။** `console.log("A"); setTimeout(() => console.log("B"), 0); Promise.resolve().then(() => console.log("C")); console.log("D");` ၏ output အစဉ်မှာ အဘယ်နည်း။

- A. A B C D
- B. A D C B
- C. A D B C
- D. A C D B

**အဖြေ — B။** Sync code (A, D) အရင် run သည်။ Stack အလွတ်ဖြစ်လျှင် microtask (C) ကို အရင် run ပြီးမှ task queue မှ setTimeout callback (B) ကို ယူသည်။ Microtask သည် task ထက် အမြဲ ဦးစားပေး ခံရသည်။

**မေးခွန်း 2။** Promise တစ်ခုသည် fulfilled ဖြစ်ပြီးနောက် `reject()` ထပ်ခေါ်လျှင် မည်သို့ ဖြစ်သနည်း။

- A. State သည် rejected အဖြစ် ပြောင်းသွားသည်
- B. Error throw ဖြစ်သည်
- C. ဘာမှ မဖြစ်ပါ — settled promise ၏ state မပြောင်းတော့ပါ
- D. Promise အသစ် တစ်ခု ဖန်တီးပေးသည်

**အဖြေ — C။** Promise သည် တစ်ခါ settle ဖြစ်လျှင် state မပြောင်းတော့ပါ။ Resolve/reject နှစ်ခါခေါ်လျှင် ဒုတိယအကြိမ်ကို လျစ်လျူရှုသည်။ ဤသည်မှာ Promise ၏ state machine စည်းမျဉ်း ဖြစ်သည်။

**မေးခွန်း 3။** async function တစ်ခုက `return 42` ဟု ရေးလျှင် caller သည် ဘာရသနည်း။

- A. Number 42 တိုက်ရိုက်
- B. Fulfilled value 42 ရှိသည့် Promise
- C. undefined
- D. Callback function

**အဖြေ — B။** async function သည် အမြဲ Promise ပြန်သည် — return value ကို Promise ဖြင့် အလိုအလျောက် ထုပ်ပေးသည်။ Caller က `await` သို့မဟုတ် `.then` ဖြင့် ဖြည်ယူရမည်။

**မေးခွန်း 4။** API သုံးခုအနက် တစ်ခု ပျက်သော်လည်း ကျန်နှစ်ခု၏ ရလဒ်ကို ဆက်လိုချင်လျှင် မည်သည့် combinator သုံးရမည်နည်း။

- A. Promise.all
- B. Promise.race
- C. Promise.any
- D. Promise.allSettled

**အဖြေ — D။** `allSettled` သည် wait-for-all policy ဖြစ်ပြီး `{status, value/reason}` array ပြန်ပေးသည် — မည်သည့်အခါမျှ reject မလုပ်ပါ။ `all` ဆိုလျှင် တစ်ခုပျက်ရုံဖြင့် batch တစ်ခုလုံး reject ဖြစ်ပြီး ကျန်ရလဒ်များ ဆုံးရှုံးမည်။

**မေးခွန်း 5။** `fetch` သည် HTTP 404 response ရလျှင် မည်သို့ ဖြစ်သနည်း။

- A. Promise reject ဖြစ်ပြီး catch ထဲ ရောက်သည်
- B. Promise fulfilled ဖြစ်ပြီး response.ok သည် false ဖြစ်သည်
- C. Error throw ဖြစ်ပြီး process ရပ်သွားသည်
- D. Response ကို အလိုအလျောက် retry လုပ်သည်

**အဖြေ — B။** fetch သည် network failure မှသာ reject လုပ်သည် — HTTP error status (404, 500) တွင် fulfilled ဖြစ်နေဆဲ ဖြစ်သည်။ ထို့ကြောင့် `response.ok` ကို ကိုယ်တိုင် စစ်ပြီးမှ `json()` parse လုပ်ရမည်။

**မေးခွန်း 6။** Retry with backoff တွင် baseMs=10၊ ပထမ ၂ ကြိမ် ပျက်ပြီး တတိယကြိမ် အောင်မြင်လျှင် စောင့်ချိန် schedule မှာ အဘယ်နည်း။

- A. 10ms, 10ms
- B. 10ms, 20ms
- C. 20ms, 40ms
- D. 10ms, 30ms

**အဖြေ — B။** Exponential backoff သည် `baseMs * 2^(attempt-1)` ဖြစ်သည် — ပထမစောင့်ချိန် 10×2⁰=10ms၊ ဒုတိယ 10×2¹=20ms။ စောင့်ချိန် တိုးပေးခြင်းသည် ပျက်နေသည့် service ကို ဝန်မပိစေရန် ဖြစ်သည်။
