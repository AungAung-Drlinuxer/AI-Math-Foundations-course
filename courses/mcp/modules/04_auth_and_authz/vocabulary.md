# Module 04 — Vocabulary

ဤ module တွင် သုံးထားသည့် technical term များကို English အတိုင်းထားပြီး မြန်မာလို အတိုချုပ် ရှင်းပြထားသည်။

| Term | မြန်မာ ရှင်းလင်းချက် | တွေ့ရသည့်နေရာ |
|---|---|---|
| **Authentication** | ခေါ်ဆိုနေသူ မည်သူဟု စစ်ဆေးခြင်း။ Token ၏ signature နှင့် သက်တမ်းကို စစ်သည်။ မအောင်မြင်လျှင် 401။ | Module 04 · အခြေခံသဘောတရား |
| **Authorization** | အတည်ပြုပြီးသူ၏ လုပ်ပိုင်ခွင့်ကို စစ်ဆေးခြင်း။ Token ၏ scope ကို tool ၏ လိုအပ်ချက်နှင့် တိုက်စစ်သည်။ မအောင်မြင်လျှင် 403။ | Module 04 · အခြေခံသဘောတရား |
| **JWT** | JSON Web Token — claim များကို JSON ဖြင့်ရေးပြီး signature ဖြင့်ကာကွယ်သော token format။ RFC 7519 (2015)။ | Module 04 · Conceptual Foundation |
| **HS256** | HMAC-SHA256 ဖြင့် sign သည့် JWT algorithm။ Sign သူနှင့် verify သူ secret တစ်ခုတည်း မျှသုံးသည်။ | Module 04 · Conceptual Foundation |
| **Claim** | JWT payload ထဲရှိ အချက်အလက်တစ်ခု — `sub`, `scope`, `iat`, `exp` စသည်။ | Module 04 · Conceptual Foundation |
| **Bearer token** | ကိုင်ဆောင်လာသူတိုင်းကို ခွင့်ပြုသော token။ `Authorization: Bearer <token>` header ဖြင့် ပို့သည်။ RFC 6750။ | Module 04 · Conceptual Foundation |
| **Scope** | Token တစ်ခု၏ လုပ်ပိုင်ခွင့် အကျယ်အဝန်း။ Space ဖြင့်ခွဲထားသော စာသား — `notes:read notes:write`။ | Module 04 · scope middleware |
| **Signature** | Header နှင့် payload ကို secret ဖြင့် HMAC တွက်ထားခြင်း။ Payload ပြင်လျှင် မကိုက်တော့ပါ။ | Module 04 · Conceptual Foundation |
| **exp** | Expiration claim — token သက်တမ်းကုန်ချိန် (Unix seconds)။ ကျော်လွန်လျှင် verify ငြင်းသည်။ | Module 04 · lab.py |
| **401 Unauthorized** | မည်သူဟု မအတည်ပြုနိုင်သော response code။ Token မပါ၊ ပျက်၊ သက်တမ်းကုန် အခြေအနေများ။ | Module 04 · response codes |
| **403 Forbidden** | အတည်ပြုပြီးသော်လည်း ခွင့်မပြုသော response code။ Scope မလုံလောက်သည့်အခါ။ | Module 04 · response codes |
| **Least privilege** | အနည်းဆုံး လိုအပ်သော ခွင့်ပြုချက်သာ ပေးသည့် မူ။ Read-only agent အတွက် read scope သာ ပေးခြင်း။ | Module 04 · AI Connection |

ဝေါဟာရများကို `WRITING_RULES.md` ၏ သတ်မှတ်ချက်နှင့်အညီ သုံးထားသည်။
