# Module 14 — Quiz

**မေးခွန်း 1။** `interface AuditedProduct extends Product, Timestamps { auditNote: string; }` တွင် `AuditedProduct` object တစ်ခု၌ မည်သည့် field များ ရှိရမည် နည်း။
- A. `auditNote` တစ်ခုတည်း
- B. `Product` ၏ field များသာ
- C. `Product`၊ `Timestamps` နှင့် `auditNote` — ဆက်ခံထားသော field အားလုံးနှင့် မိမိ field
- D. `Timestamps` ၏ field များသာ

**အဖြေ — C။** Interface extends သည် ဆက်ခံထားသော interface အားလုံး၏ field များကို ထည့်သွင်း တောင်းဆိုသည်။ `AuditedProduct` တွင် `id`, `name`, `price`, `createdAt`, `updatedAt` နှင့် `auditNote` အားလုံး ရှိရမည် ဖြစ်သည်။

**မေးခွန်း 2။** Interface နှင့် type alias ၏ အဓိက ကွာခြားချက် တစ်ခုမှာ အဘယ်နည်း။
- A. Interface သည် object shape ကိုသာ ဖော်ပြနိုင်ပြီး type alias သည် မည်သည့် type ကိုမဆို ဖော်ပြနိုင်သည်
- B. Type alias သည် object shape ကို ဖော်ပြ၍ မရပါ
- C. Interface တွင် field type သတ်မှတ်၍ မရပါ
- D. နှစ်ခုလုံး လုံးဝ တူညီပြီး ကွာခြားချက် မရှိပါ

**အဖြေ — A။** Type alias သည် union, intersection, function type, tuple, primitive alias များပါ ဖော်ပြနိုင်သည်။ Interface သည် object shape အတွက်သာ ဖြစ်ပြီး union ကို တိုက်ရိုက် ဖော်ပြ၍ မရပါ။ ထို့အပြင် interface တွင်သာ declaration merging ရှိသည်။

**မေးခွန်း 3။** `type ProductWithTimestamps = Product & Timestamps;` intersection တွင် interface နှစ်ခု၌ အမည်တူ field ရှိပြီး type မတူလျှင် (ဥပမာ — `id: string` နှင့် `id: number`) မည်သို့ ဖြစ်သနည်း။
- A. ပထမ interface ၏ type က အနိုင်ရသည်
- B. ထို field ၏ type သည် `never` ဖြစ်သွားပြီး လက်တွေ့ တန်ဖိုး သတ်မှတ်၍ မရတော့ပါ
- C. Union type ဖြစ်သွားသည်
- D. Compile error ချက်ချင်း တက်သည်

**အဖြေ — B။** Intersection သည် type နှစ်ခုလုံးနှင့် တစ်ပြိုင်နက် ကိုက်ညီရမည် ဖြစ်သဖြင့် `string & number` သည် `never` ဖြစ်သည်။ ကြေညာချက် အဆင့်တွင် error မတက်ဘဲ တန်ဖိုး သတ်မှတ်သည့်အခါမှ ပြဿနာ ပေါ်လာခြင်းက သတိထားရမည့် အချက် ဖြစ်သည်။

**မေးခွန်း 4။** `Record<OrderStatus, string>` ဇယားတွင် `OrderStatus = "pending" | "paid" | "shipped" | "cancelled"` ဖြစ်သည်။ Key တစ်ခု (ဥပမာ — `shipped`) ကျန်ခဲ့လျှင် မည်သို့ ဖြစ်သနည်း။
- A. Runtime တွင်သာ error တက်သည်
- B. ကျန် key သည် `undefined` ဖြစ်ပြီး compile error မရှိပါ
- C. Compile error — key အားလုံး ဖုံးလွှမ်းရမည်ဟု တောင်းဆိုသောကြောင့်
- D. ကျန် key ကို အလိုအလျောက် ဖြည့်ပေးသည်

**အဖြေ — C။** Literal union ကို `Record` ၏ key အဖြစ် သုံးလျှင် key တစ်ခုချင်းစီအတွက် တန်ဖိုး ရှိရမည်ဟု compile-time တွင် စစ်သည်။ ဤအာမခံချက်ကြောင့် lookup ရလဒ်ကို `undefined` စစ်စရာ မလိုဘဲ တိုက်ရိုက် သုံးနိုင်သည်။

**မေးခွန်း 5။** `rates: Record<string, number>` တွင် မရှိသော key ကို `rates["EUR"]` ဖတ်လျှင် မည်သို့ ဖြစ်သနည်း။
- A. Compile error — key မရှိကြောင်း type checker သိသောကြောင့်
- B. Runtime တွင် `undefined` ရသော်လည်း type သည် `number` ဟုသာ ကြေညာထားသဖြင့် မရှိသော key ကို `in` operator ဖြင့် စစ်သင့်သည်
- C. `0` ရသည်
- D. Throw လုပ်သည်

**အဖြေ — B။** Index signature ၏ type သည် `number` ဖြစ်ပြီး မရှိသော key အတွက် `undefined` ဖြစ်နိုင်ခြေကို ထည့်မတွက်ပါ။ ထို့ကြောင့် `"EUR" in rates` ကဲ့သို့ runtime စစ်ဆေးမှု လိုအပ်သည်။ Literal union key ဆိုလျှင်မူ ဤပြဿနာ မရှိပါ။

**မေးခွန်း 6။** `class ProductStore implements Store` တွင် `Store` interface ၏ `count()` method ကို မရေးခဲ့လျှင် မည်သို့ ဖြစ်သနည်း။
- A. Compile error — interface ၏ shape ကို ဖြည့်စွမ်းရမည် ဖြစ်သောကြောင့်
- B. Runtime တွင် ခေါ်မှ error တက်သည်
- C. Method ဗလာကို အလိုအလျောက် ဖန်တီးပေးသည်
- D. မည်သည့်ပြဿနာမျှ မရှိပါ

**အဖြေ — A။** `implements` သည် class က interface ၏ field နှင့် method အားလုံး ရှိကြောင်း compile-time တွင် အာမခံစေသည်။ ကျန်ခဲ့လျှင် error ချက်ချင်း တက်သဖြင့် runtime အထိ မစောင့်ရပါ။ Interface သည် runtime code ထုတ်ပေးခြင်း မရှိဘဲ စစ်ဆေးမှုသာ ဖြစ်သည်။