# Module 00 — စစ်ဆေးမေးခွန်းများ

**မေးခွန်း 1။** ဤ course တွင် module ဘယ်နှစ်ခုနှင့် သင်ခန်းစာ ဘယ်နှစ်ခု ရှိသနည်း။

- A. Module ၅ ခု၊ lesson ၂၅ ခု
- B. Module ၆ ခု၊ lesson ၃၀ ခု
- C. Module ၆ ခု၊ lesson ၂၅ ခု
- D. Module ၅ ခု၊ lesson ၃၀ ခု

**အဖြေ — B။** Module ၆ ခု (00–05) ရှိပြီး lesson ၃၀ ခု ဖြစ်သည် — source syllabus ၏ lesson ၂၅ ခုနှင့် module 00 ၏ အဖွင့် lesson ၅ ခု ပေါင်းလဒ် ဖြစ်သည်။ Exercise ၂၄ ခု၊ lab ၆ ခု ရှိသည်။

**မေးခွန်း 2။** `fetch` နှင့် `structuredClone` ကို Node တွင် built-in အဖြစ် စတင် ရရှိသည့် အနိမ့်ဆုံး major version မှာ အဘယ်နည်း။

- A. Node 14
- B. Node 16
- C. Node 18
- D. Node 22

**အဖြေ — C။** Node 18 မှစ၍ global `fetch` သည် built-in ဖြစ်လာပြီး `structuredClone` လည်း ပါဝင်သည်။ ထို့ကြောင့် ဤ course ၏ environment check သည် major ≥ 18 ကို လိုအပ်သည်။ Node 16 တွင် ၎င်းတို့ built-in မရှိပါ။

**မေးခွန်း 3။** Module 01–05 ၏ `code/package.json` တွင် `"type": "module"` ထည့်ရခြင်း၏ ရည်ရွယ်ချက်မှာ အဘယ်နည်း။

- A. TypeScript compile လုပ်ရန်
- B. `import`/`export` (ES module) syntax ကို သုံးနိုင်ရန်
- C. npm dependency များ auto-install လုပ်ရန်
- D. Browser တွင်သာ run နိုင်ရန်

**အဖြေ — B။** `"type": "module"` သည် `.js` ဖိုင်များကို ES module အဖြစ် သတ်မှတ်ပေးသဖြင့် `import`/`export` ကို သုံးနိုင်သည်။ မပါလျှင် Node သည် CommonJS အဖြစ် ယူဆပြီး `import` statement တွင် error တက်သည်။

**မေးခွန်း 4။** Module 05 ပြီးမြောက်ပြီးနောက် ဆက်လက် သင်ယူမည့် course မှာ အဘယ်နည်း။

- A. AI Math Foundations
- B. React Full Course
- C. MCP Full Course: Build AI Apps with TypeScript
- D. Python for Data Science

**အဖြေ — C။** ဤ course သည် MCP Full Course ၏ prerequisite ဖြစ်သည်။ Module 05 ပြီးလျှင် ထို course ၏ module 01_prerequisites (TypeScript) ဆီသို့ ဆက်သွားရမည်။ JavaScript ၏ သဘောတရားများသည် TypeScript တွင် တိုက်ရိုက် အလုပ်လုပ်သည်။

**မေးခွန်း 5။** `check_environment.js` က စစ်ဆေးသည့် အချက် မဟုတ်သည်မှာ အဘယ်နည်း။

- A. Node version 18 အထက် ဖြစ်ခြင်း
- B. Global `fetch` ရှိခြင်း
- C. npm package များ install ပြီးခြင်း
- D. JSON round-trip အလုပ်လုပ်ခြင်း

**အဖြေ — C။** ဤ course သည် dependency လုံးဝ မသုံးသဖြင့် npm install စစ်စရာ မလိုပါ။ Script သည် node-version, fetch, structuredClone, bigint, json round-trip — ငါးချက်ကို စစ်ပြီး အားလုံး pass လျှင် `ENV-OK` print သည်။

**မေးခွန်း 6။** Module များကို အစဉ်လိုက် သင်ယူရခြင်း၏ အကြောင်းရင်းမှာ အဘယ်နည်း။

- A. ဖိုင်အရွယ်အစား ညီမျှစေရန်
- B. Module တစ်ခုစီသည် နောက်တစ်ခု၏ prerequisite ဖြစ်သောကြောင့်
- C. Quiz အရေအတွက် တူညီစေရန်
- D. Lab များကို တစ်ပြိုင်နက် run နိုင်ရန်

**အဖြေ — B။** Module တစ်ခုစီသည် ၎င်းမတိုင်မီ module များ၏ သဘောတရားများကို မှီခိုသည်။ ဥပမာ module 01 ၏ type/reference သဘောတရား မပါဘဲ module 03 ၏ object ကို နားလည်၍ မရပါ။ ထို့ကြောင့် dependency အစဉ် (topological order) အတိုင်း သင်ယူရမည်။
