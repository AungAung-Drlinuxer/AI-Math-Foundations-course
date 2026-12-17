# Module 04 — Vocabulary

ဤ module တွင် သုံးထားသည့် technical term များကို English အတိုင်းထားပြီး မြန်မာလို အတိုချုပ် ရှင်းပြထားသည်။ ပထမအကြိမ် တွေ့ရသည့်နေရာကို ညာဘက်ကော်လံတွင် ဖော်ပြထားသည်။

| Term | မြန်မာ ရှင်းလင်းချက် | တွေ့ရသည့်နေရာ |
|---|---|---|
| **Synchronous** | Call stack ပေါ်တွင် အစဉ်လိုက် run ခြင်း — တစ်ကြောင်းပြီးမှ နောက်တစ်ကြောင်း။ | Module 04 · Conceptual Foundation |
| **Asynchronous** | ကြာမြင့်သည့်အလုပ်ကို host ထံ လွှဲပြီး ရလဒ်ရောက်မှ callback ပြန်ခေါ်ခြင်း။ Thread ကို မပိတ်ပါ။ | Module 04 · Intuitive Explanation |
| **Callback** | နောက်မှ ပြန်ခေါ်မည့် function အဖြစ် လက်ဆင့်ကမ်း ပေးထားသော function။ Error-first ပုံစံ `(err, data)` သည် Node ၏ စံ ဖြစ်သည်။ | Module 04 · Conceptual Foundation |
| **Callback hell** | Callback အတွင်း callback ထပ်ခေါ်သဖြင့် nesting နက်လာပြီး ဖတ်ရခက်သည့် code ပုံစံ။ Promise ဖြင့် ဖြေရှင်းသည်။ | Module 04 · သမိုင်းနောက်ခံ |
| **Call stack** | လက်ရှိ run နေသည့် function များ၏ စာရင်း။ Stack အလွတ်ဖြစ်မှသာ callback များ run နိုင်သည်။ | Module 04 · Visual Explanation |
| **Event loop** | Stack အလွတ်ဖြစ်လျှင် microtask အားလုံး run ပြီး task queue မှ တစ်ခုယူသည့် စက်ဝိုင်း။ | Module 04 · Visual Explanation |
| **Microtask queue** | Promise `.then`/`await` ဆက်လက်အလုပ်များ၏ queue — task queue ထက် ဦးစားပေး ခံရသည်။ | Module 04 · Visual Explanation |
| **Task queue** | `setTimeout`၊ I/O callback များ၏ queue — တစ်ကြိမ်လျှင် တစ်ခုသာ ယူ run သည်။ | Module 04 · Visual Explanation |
| **Promise** | Async အလုပ်၏ နောက်ဆုံးရလဒ်ကို ကိုယ်စားပြုသည့် object — pending/fulfilled/rejected state သုံးခု။ | Module 04 · Conceptual Foundation |
| **Settled** | Promise တစ်ခု fulfilled သို့မဟုတ် rejected ဖြစ်သွားခြင်း — နောက်ထပ် state မပြောင်းတော့ပါ။ | Module 04 · Conceptual Foundation |
| **async/await** | Promise အပေါ် syntax layer — async function သည် အမြဲ Promise ပြန်ပြီး await က ထို function ကိုသာ ခဏရပ်သည်။ | Module 04 · Conceptual Foundation |
| **Promise.all** | Fail-fast combinator — အားလုံးအောင်မှ value array၊ တစ်ခုပျက်လျှင် ချက်ချင်း reject။ | Module 04 · Conceptual Foundation |
| **Promise.allSettled** | Wait-for-all combinator — status object array ပြန်ပြီး မည်သည့်အခါမျှ reject မလုပ်။ | Module 04 · Conceptual Foundation |
| **Promise.race / Promise.any** | Race — ပထမဆုံး settle ကိုယူ၊ Any — ပထမဆုံး success ကိုယူ၊ အားလုံးပျက်မှ AggregateError။ | Module 04 · Conceptual Foundation |
| **Unhandled rejection** | Catch မတပ်ထားသည့် rejected promise — တိတ်ဆိတ်စွာ ပျောက်နိုင်ပြီး Node တွင် process crash ဖြစ်နိုင်သည်။ | Module 04 · သတိထားရမည့်အချက်များ |
| **Error cause** | `new Error(msg, { cause: err })` ဖြင့် မူရင်း error ကို ထိန်းသိမ်းခြင်း — context မပျောက်စေရန်။ | Module 04 · Conceptual Foundation |
| **Retry with backoff** | Transient failure အတွက် `baseMs * 2^(attempt-1)` စောင့်ချိန်တိုးကာ ပြန်ကြိုးစားခြင်း။ | Module 04 · လက်တွေ့ဥပမာ |
| **Fan-out** | အလုပ်များစွာကို တစ်ပြိုင်နက် ခွဲဝေခေါ်ယူခြင်း — combinator ဖြင့် policy ထိန်းချုပ်သည်။ | Module 04 · AI နှင့် ဆက်စပ်မှု |

ဝေါဟာရများကို `WRITING_RULES.md` ၏ သတ်မှတ်ချက်နှင့်အညီ သုံးထားသည်။
