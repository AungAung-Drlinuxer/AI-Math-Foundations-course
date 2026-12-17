# Module 18 — ဝေါဟာရ

| **Term** | မြန်မာ ရှင်းလင်းချက် | တွေ့ရသည့်နေရာ |
|---|---|---|
| **async function** | အလုပ်ကို အဆင့်လိုက် ဆောင်ရွက်နိုင်သော function။ plain value ပြန်သော်လည်း return type သည် အမြဲ `Promise<T>` ဖြစ်သည်။ | 18.1–18.2 |
| **Promise<T>** | အနာဂတ်တွင် ရလာမည့် `T` တန်ဖိုးကို ကိုယ်စားပြုသော object။ type parameter သည် resolve ဖြစ်မည့် တန်ဖိုး၏ type ဖြစ်သည်။ | 18.2 — type parameter |
| **await** | Promise ပြီးဆုံးသည်အထိ စောင့်ပြီး တန်ဖိုးကို ထုတ်ယူခြင်း။ `Promise<T>` ကို `T` အဖြစ် unwrap လုပ်သည်။ | 18.3 — unwrap |
| **Unwrap** | `await` လုပ်ပြီးနောက် Promise အခွံ ဖယ်ရှားခံရခြင်း။ `Promise<number \| null>` သည် `number \| null` ဖြစ်လာသည်။ | 18.3 — null check after await |
| **Pending / fulfilled / rejected** | Promise ၏ အခြေအနေ သုံးမျိုး — မပြီးသေး၊ အောင်မြင်စွာ ပြီးဆုံး၊ မအောင်မြင်ဘဲ ပြီးဆုံး။ | 18.1 — promise states |
| **Promise.all** | Promise များစွာကို တစ်ပြိုင်နက် run ပြီး အားလုံး အောင်မှ ရလဒ် array ပြန်ခြင်း။ တစ်ခု reject လျှင် အားလုံး ပျက်သည်။ | 18.4 — fan-out |
| **Tuple type** | `[string, number]` ကဲ့သို့ အလုံးရေနှင့် နေရာအလိုက် type သတ်မှတ်ထားသော array type။ `Promise.all` က ထို type ကို ထိန်းသိမ်းသည်။ | 18.4 — tuple preservation |
| **Promise.allSettled** | တစ်ခုချင်း၏ အောင်/ပျက် အခြေအနေကို မခွဲဘဲ အားလုံး ပြီးဆုံးသည်အထိ စောင့်ခြင်း။ batch တစ်ခုလုံး မပျက်စေရန် သုံးသည်။ | 18.4 — allSettled |
| **Rejection** | Promise မအောင်မြင်ခြင်း။ `throw` လုပ်သော value မည်သည့် type မဆို ဖြစ်နိုင်သည် — Error မဟုတ်လည်း ရသည်။ | 18.5 — non-Error rejection |
| **catch (error: unknown)** | strict mode တွင် catch variable သည် `unknown` ဖြစ်သည်။ `instanceof Error` စစ်ပြီးမှ `.message` ဖတ်ရမည်။ | 18.5 — narrowing |
| **instanceof Error** | value သည် Error (သို့မဟုတ် subclass) ဖြစ်ကြောင်း စစ်သည့် narrowing နည်း။ TypeError လည်း ပါဝင်သည်။ | 18.5 — guard |
| **Result union** | `{ ok: true; data: T } \| { ok: false; error: string }` ပုံစံ — မျှော်လင့်နိုင်သော failure ကို throw မလုပ်ဘဲ တန်ဖိုးအဖြစ် ပြန်ခြင်း။ | 18.6 — typed error path |
| **Discriminant** | union ၏ ဘယ်အမျိုးအစားဖြစ်ကြောင်း ခွဲခြားပေးသော field — ဤ module တွင် `ok` ဖြစ်သည်။ စစ်ပြီးလျှင် ကျန် field များ narrow ဖြစ်သည်။ | 18.6 — ok flag |
| **Fan-out** | အလုပ်များစွာကို တစ်ပြိုင်နက် ခွဲဝေ ပေးပို့ခြင်း။ MCP tool များစွာ ခေါ်ရာတွင် သုံးသော ပုံစံ ဖြစ်သည်။ | 18.4 — parallel calls |
| **Floating promise** | `await` မလုပ်ဘဲထားသော Promise။ အလုပ် မပြီးမီ နောက်လိုင်း run သဖြင့် bug ဖြစ်စေသည် — ESLint က ဖမ်းသည်။ | 18.1 — ပြဿနာ |
