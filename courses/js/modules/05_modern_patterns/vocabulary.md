# Module 05 — Vocabulary

ဤ module တွင် သုံးထားသည့် technical term များကို English အတိုင်းထားပြီး မြန်မာလို အတိုချုပ် ရှင်းပြထားသည်။ ပထမအကြိမ် တွေ့ရသည့်နေရာကို ညာဘက်ကော်လံတွင် ဖော်ပြထားသည်။

| Term | မြန်မာ ရှင်းလင်းချက် | တွေ့ရသည့်နေရာ |
|---|---|---|
| **Optional chaining (`?.`)** | Property/method/index access တွင် null/undefined တွေ့လျှင် ရပ်တန့်ပြီး undefined ပြန်ခြင်း — error မတက်ပါ။ | Module 05 · Conceptual Foundation |
| **Nullish coalescing (`??`)** | ဘယ်ဘက်တန်ဖိုး null/undefined ဖြစ်မှသာ ညာဘက် default ကို သုံးခြင်း — 0 နှင့် "" ကို ထိန်းသိမ်းသည်။ | Module 05 · Conceptual Foundation |
| **Short-circuit** | Logical operator သည် ရလဒ် သေချာသွားလျှင် ကျန်အပိုင်းကို မဆက်တွက်ဘဲ ရပ်ခြင်း။ | Module 05 · Conceptual Foundation |
| **API mapper** | ပြင်ပ JSON payload ကို ကိုယ်ပိုင် UI object အဖြစ် ဘေးကင်းစွာ ပြောင်းသည့် function — default ပေးခြင်း ပါဝင်သည်။ | Module 05 · Step-by-Step Examples |
| **fetch** | Promise-based HTTP request API — network failure မှသာ reject လုပ်ပြီး HTTP error status တွင် fulfilled ဖြစ်နေဆဲ။ | Module 05 · Conceptual Foundation |
| **response.ok** | HTTP status 200–299 ဖြစ်ကြောင်း ပြသည့် boolean — `json()` parse မလုပ်မီ စစ်ရမည်။ | Module 05 · Conceptual Foundation |
| **AbortController** | `signal` ကို fetch ထဲပေးပြီး `abort()` ခေါ်လျှင် in-flight request cancel ဖြစ်စေသည့် controller။ | Module 05 · Conceptual Foundation |
| **AbortError** | Abort ဖြစ်သွားသည့် request မှ reject ဖြစ်လာသည့် error ၏ name — timeout fallback ခွဲခြားရာတွင် သုံးသည်။ | Module 05 · လက်တွေ့ဥပမာ |
| **Fixture / fallback** | Network မရလျှင် အသုံးပြုရန် ကြိုတင်ထားသည့် local stand-in data — demo သည် offline တွင်လည်း ပြီးဆုံးစေသည်။ | Module 05 · လက်တွေ့ဥပမာ |
| **Debounce** | Call တိုင်း timer ပြန်ရွှေ့ပြီး activity ရပ်မှ waitMs ကြာမှ တစ်ကြိမ် run သည့် rate-control pattern။ | Module 05 · Conceptual Foundation |
| **Throttle** | Interval တစ်ခုအတွင်း အများဆုံး တစ်ကြိမ်သာ run ခွင့်ပြုသည့် pattern — leading edge တွင် ချက်ချင်း run။ | Module 05 · Conceptual Foundation |
| **Cancel / flush** | Pending debounce call ကို ဖျက်ခြင်း (cancel) သို့မဟုတ် ချက်ချင်း run ခြင်း (flush) — unmount တွင် cancel လိုအပ်သည်။ | Module 05 · Conceptual Foundation |
| **Shallow copy** | တစ်လွှာသာ copy ခြင်း — nested object များသည် reference အတိုင်း မျှသုံးနေဆဲ ဖြစ်သည်။ | Module 05 · Conceptual Foundation |
| **structuredClone** | Built-in deep clone — Date/Map/Set/circular reference ပါ ကိုင်တွယ်နိုင်ပြီး function တွင် DataCloneError ပစ်သည်။ | Module 05 · Conceptual Foundation |
| **DataCloneError** | Clone မလုပ်နိုင်သည့် တန်ဖိုး (function, DOM node) ပါလျှင် structuredClone ပစ်သည့် error။ | Module 05 · လက်တွေ့ဥပမာ |
| **Immutable update** | ပြောင်းသည့် branch ကိုသာ spread ဖြင့် အသစ်ဆောက်ပြီး ကျန် branch ကို reference အတိုင်း ထားခြင်း။ | Module 05 · Conceptual Foundation |
| **Pure function** | Input တူလျှင် output တူပြီး side effect မရှိသည့် function — test ရလွယ်ပြီး predict လုပ်ရလွယ်သည်။ | Module 05 · Conceptual Foundation |
| **Trust boundary** | မယုံရသည့် data (user input, API response, model output) ဝင်လာသည့် နေရာ — parse ပြီး schema စစ်ရမည်။ | Module 05 · Conceptual Foundation |
| **Rate limiting** | Request ခေါ်ယူမှု အကြိမ်ရေကို ကန့်သတ်ခြင်း — throttle/debounce သည် client-side rate limit ၏ အခြေခံ ဖြစ်သည်။ | Module 05 · AI နှင့် ဆက်စပ်မှု |
| **Streamable HTTP** | MCP ၏ HTTP POST + JSON-RPC transport — fetch/JSON pattern များဖြင့် တိုက်ရိုက် တည်ဆောက်ထားသည်။ | Module 05 · AI နှင့် ဆက်စပ်မှု |

ဝေါဟာရများကို `WRITING_RULES.md` ၏ သတ်မှတ်ချက်နှင့်အညီ သုံးထားသည်။
