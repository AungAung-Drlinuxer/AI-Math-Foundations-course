# Module 05 — Quiz

မေးခွန်း ၆ ခု။ ရွေးချယ်စရာ ၄ ခုစီ။ အဖြေမှန်နှင့် ရှင်းလင်းချက်ကို အောက်တွင် ဖော်ပြထားသည်။
Web app တွင် ဤမေးခွန်းများကို interactive quiz အဖြစ် ဖြေနိုင်သည်။

**မေးခွန်း 1။** `const count = 0;` ဖြစ်လျှင် `count ?? 10` နှင့် `count || 10` ၏ ရလဒ်မှာ အဘယ်နည်း။

- A. နှစ်ခုလုံး 0
- B. နှစ်ခုလုံး 10
- C. `??` က 0၊ `||` က 10
- D. `??` က 10၊ `||` က 0

**အဖြေ — C။** `??` သည် null/undefined မှသာ default သုံးသဖြင့် 0 ကို ထိန်းသိမ်းသည်။ `||` သည် falsy အားလုံးကို အစားထိုးသဖြင့် 0 သည် 10 ဖြစ်သွားသည်။ တရားဝင် သုညတန်ဖိုး (quantity, volume) အတွက် `??` သုံးရမည်။

**မေးခွန်း 2။** `user.profile?.name` တွင် `profile` သည် undefined ဖြစ်လျှင် မည်သို့ ဖြစ်သနည်း။

- A. TypeError throw ဖြစ်သည်
- B. undefined ပြန်သည် — error မတက်ပါ
- C. null ပြန်သည်
- D. "" (empty string) ပြန်သည်

**အဖြေ — B။** Optional chaining သည် null/undefined branch တွင် short-circuit ဖြစ်ပြီး undefined ပြန်သည်။ `user.profile.name` ဆိုလျှင် "Cannot read properties of undefined" error တက်မည် ဖြစ်သည်။

**မေးခွန်း 3။** Search box တွင် keystroke တိုင်း fetch ထွက်နေသည်။ User ရိုက်မှု ရပ်မှ တစ်ကြိမ်သာ request ပို့လိုလျှင် မည်သည့် utility သုံးရမည်နည်း။

- A. Throttle
- B. Debounce
- C. structuredClone
- D. Promise.all

**အဖြေ — B။** Debounce သည် call တိုင်း timer ပြန်ရွှေ့ပြီး activity ရပ်မှ waitMs ကြာမှ တစ်ကြိမ် run သည်။ Throttle ဆိုလျှင် ရိုက်နေစဉ်လည်း interval အလိုက် request များ ဆက်ထွက်နေမည်။

**မေးခွန်း 4။** `const copy = { ...state }; copy.user.prefs.theme = "light";` လုပ်လျှင် မူရင်း `state.user.prefs.theme` သည် မည်သို့ ဖြစ်သနည်း။

- A. "dark" အတိုင်း ကျန်သည် — copy ဖြစ်၍ သီးခြားဖြစ်သည်
- B. "light" ဖြစ်သွားသည် — nested object သည် reference မျှသုံးနေဆဲ ဖြစ်သည်
- C. undefined ဖြစ်သွားသည်
- D. Error throw ဖြစ်သည်

**အဖြေ — B။** Spread သည် shallow copy ဖြစ်၍ တစ်လွှာသာ copy သည်။ Nested object များသည် မူရင်းနှင့် reference မျှသုံးနေဆဲ ဖြစ်သဖြင့် nested edit က မူရင်းကိုပါ ပြောင်းစေသည်။ Deep copy လိုလျှင် `structuredClone` (သို့) immutable update သုံးရမည်။

**မေးခွန်း 5။** `structuredClone({ fn: () => 1 })` ၏ ရလဒ်မှာ အဘယ်နည်း။

- A. Function ပါသည့် object အသစ် ပြန်သည်
- B. `{ fn: undefined }` ပြန်သည်
- C. DataCloneError throw ဖြစ်သည်
- D. JSON string ပြန်သည်

**အဖြေ — C။** structuredClone သည် function နှင့် DOM node ကို clone မလုပ်နိုင်ဘဲ `DataCloneError` ပစ်သည်။ Date, Map, Set, circular reference များကိုမူ ကိုင်တွယ်နိုင်သည်။ Function ပါသည့် data အတွက် immutable update ဖြင့် အစားထိုးရမည်။

**မေးခွန်း 6။** `fetch` ၏ timeout ကို AbortController ဖြင့် ထားပြီး request အောင်မြင်သွားလျှင် timeout timer ကို မည်သည့်နေရာတွင် ရှင်းရမည်နည်း။

- A. ရှင်းစရာ မလိုပါ — browser က အလိုအလျောက် ရှင်းသည်
- B. `finally` block ထဲတွင် `clearTimeout(timer)` ခေါ်ရမည်
- C. `catch` block ထဲတွင်သာ ခေါ်ရမည်
- D. `controller.abort()` ထပ်ခေါ်ရမည်

**အဖြေ — B။** Request အောင်မြင်သွားလျှင် timer ကျန်နေပါက Node process သည် မပြီးဆုံးနိုင်ပါ။ အောင်မြင်/ပျက် နှစ်မျိုးလုံးတွင် ရှင်းရန် `finally` ထဲ၌ `clearTimeout(timer)` ခေါ်ရမည်။ Abort ထပ်ခေါ်ခြင်းသည် ပြီးသွားသည့် request အတွက် အကျိုးမရှိပါ။
