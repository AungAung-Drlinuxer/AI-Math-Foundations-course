# Module 13 — Quiz

**မေးခွန်း 1။** `type State = { status: "loading" } | { status: "success"; data: number } | { status: "error"; message: string }` တွင် `{ status: "loading", data: 5 }` object သည် compile error ဖြစ်သည်မှာ အဘယ်ကြောင့် နည်း။
- A. `data` သည် number ဖြစ်၍ မရသောကြောင့်
- B. `status` သည် string literal မဟုတ်သောကြောင့်
- C. Union တွင် field နှစ်ခု တစ်ပြိုင်နက် မပါရသောကြောင့်
- D. `status: "loading"` variant တွင် `data` field မပါသဖြင့် excess property စစ်ဆေးမှုက ပယ်သောကြောင့်

**အဖြေ — D။** Object literal ကို union type သို့ assign လုပ်ရာတွင် ကိုက်ညီသော variant ၏ field များသာ ခွင့်ပြုသည်။ Loading variant တွင် `data` မရှိသဖြင့် ထိုပေါင်းစပ်မှုကို compile-time တွင် တားဆီးသည် — optional field ပုံစံဟောင်းတွင် ဖြစ်နိုင်သော invalid state ကို ဖယ်ရှားခြင်း ဖြစ်သည်။

**မေးခွန်း 2။** `switch (state.status)` ဖြင့် variant သုံးခုလုံး ကိုင်တွယ်ပြီး default branch တွင် `assertNever(state)` ခေါ်သည်။ နောက်မှ union သို့ `{ status: "paused" }` variant အသစ် ထပ်ထည့်လျှင် မည်သို့ ဖြစ်သနည်း။
- A. မည်သည့်အပြောင်းအလဲမျှ မဖြစ်ပါ
- B. Runtime တွင်သာ paused ကျမှ error တက်သည်
- C. Default branch တွင် `state` သည် `"paused"` variant ဖြစ်နေ၍ `never` parameter နှင့် မကိုက်ဘဲ compile error တက်သည်
- D. Switch သည် variant အသစ်ကို အလိုအလျောက် ကိုင်တွယ်သည်

**အဖြေ — C။** Exhaustiveness check ၏ အဓိက အကျိုးကျေးဇူး ဖြစ်သည် — variant အသစ် ထပ်ထည့်သောအခါ မကိုင်တွယ်ရသေးလျှင် compile error ဖြင့် ချက်ချင်း သတိပေးသည်။ Runtime အထိ မစောင့်ရဘဲ handler ပြင်ရန် သိနိုင်သည်။

**မေးခွန်း 3။** `type Result<T> = { ok: true; data: T } | { ok: false; error: string }` တွင် `if (result.ok)` branch အတွင်း ဖတ်နိုင်သော field များသည် မည်သည့်အရာများ နည်း။
- A. `data` သာ — `error` သည် ထို variant တွင် မရှိပါ
- B. `data` နှင့် `error` နှစ်ခုလုံး
- C. `error` သာ
- D. မည်သည့် field ကိုမျှ မဖတ်နိုင်ပါ

**အဖြေ — A။** Boolean discriminant `ok` ကို စစ်လိုက်လျှင် true variant သို့ narrow ဖြစ်ပြီး `data` ကိုသာ ဖတ်နိုင်သည်။ `error` ဖတ်လိုလျှင် `else` branch (false variant) အတွင်း ဖတ်ရမည်။ ဤပုံစံက အောင်မြင်ခြင်းနှင့် မအောင်မြင်ခြင်းကို ရောထွေးမှု မရှိစေပါ။

**မေးခွန်း 4။** Discriminant field အဖြစ် မည်သည့် type သည် မသင့်တော်ဆုံး နည်း။
- A. String literal — `"circle"`, `"rect"`
- B. ကျယ်ပြန့်သော `string` type — တန်ဖိုး မည်သို့မဆို ဖြစ်နိုင်သည်
- C. Boolean literal — `true`, `false`
- D. Number literal — `1`, `2`

**အဖြေ — B။** Discriminant သည် variant တစ်ခုနှင့် တစ်ခုတည်း သက်ဆိုင်သော literal တန်ဖိုး ဖြစ်ရမည်။ ကျယ်ပြန့်သော `string` ဆိုလျှင် မည်သည့် variant ဖြစ်ကြောင်း ခွဲခြား၍ မရသဖြင့် narrowing မဖြစ်ပါ။ Literal union (`"a" | "b"`) ဆိုလျှင်မူ အလုပ်လုပ်သည်။

**မေးခွန်း 5။** `CounterAction` reducer တွင် `{ type: "reset" }` action ကို ကိုင်တွယ်ရာ၌ `action.by` ကို ဖတ်လျှင် မည်သို့ ဖြစ်သနည်း။
- A. `0` ရသည်
- B. `undefined` ရသည် — runtime တွင် ပုံမှန် ဖြစ်သည်
- C. Compile error — reset variant တွင် `by` field မရှိပါ
- D. `null` ရသည်

**အဖြေ — C။** Switch ၏ `case "reset"` branch အတွင်း `action` သည် `{ type: "reset" }` variant သာ ဖြစ်သည်။ `by` သည် increment/decrement variant များတွင်သာ ရှိသဖြင့် compile error တက်သည်။ ဤသည် discriminated union ၏ field-level safety ဖြစ်သည်။

**မေးခွန်း 6။** MCP tool result အတွင်း content block များသည် `type: "text" | "image" | "resource"` discriminant ပါသော union ဖြစ်သည်။ Block အမျိုးအစားအလိုက် ကွဲပြားစွာ ပြသလိုလျှင် မည်သည့်နည်းသည် အသင့်တော်ဆုံး နည်း။
- A. Block တိုင်းတွင် field အားလုံး optional ထားပြီး `if` များစွာဖြင့် စစ်သည်
- B. Block အားလုံးကို text ဟု ယူဆပြီး `block.text` ဖတ်သည်
- C. `JSON.stringify(block)` ဖြင့် စာသားအဖြစ်သာ ပြသည်
- D. `switch (block.type)` ဖြင့် variant အလိုက် ခွဲပြီး default တွင် `assertNever(block)` ထားသည်

**အဖြေ — D။** Discriminated union ၏ စံနည်းလမ်း ဖြစ်သည် — discriminant ကို switch ဖြင့် စစ်လျှင် branch တိုင်းတွင် သက်ဆိုင်သော field များသာ ဖတ်နိုင်ပြီး exhaustiveness check က block အသစ်များအတွက် သတိပေးသည်။ Optional field ပုံစံက invalid state များကို ခွင့်ပြုသဖြင့် မသင့်တော်ပါ။