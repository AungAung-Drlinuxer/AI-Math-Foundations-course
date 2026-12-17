# Module 04 — Quiz

မေးခွန်း ၆ ခု။ ရွေးချယ်စရာ ၄ ခုစီ။ အဖြေမှန်နှင့် ရှင်းလင်းချက်ကို အောက်တွင် ဖော်ပြထားသည်။
Web app တွင် ဤမေးခွန်းများကို interactive quiz အဖြစ် ဖြေနိုင်သည်။

**မေးခွန်း 1။** Token မပါဘဲ MCP endpoint ကို ခေါ်လျှင် မည်သည့် HTTP status code ပြန်သင့်သနည်း။

- A. 400
- B. 401
- C. 403
- D. 404

**အဖြေ — B။** မည်သူဟု မအတည်ပြုနိုင်သဖြင့် 401 Unauthorized ဖြစ်သည်။ 403 သည် token မှန်သော်လည်း scope မလုံလောက်သည့်အခါသာ ဖြစ်သည်။

**မေးခွန်း 2။** JWT ၏ အပိုင်းသုံးပိုင်းမှာ အဘယ်နည်း။

- A. username, password, session
- B. header, payload, signature
- C. key, value, checksum
- D. issuer, audience, subject

**အဖြေ — B။** JWT သည် `header.payload.signature` ဖြစ်ပြီး အပိုင်းတိုင်း base64url encode လုပ်ထားသည်။ Signature က header နှင့် payload ကို ကာကွယ်သည်။

**မေးခွန်း 3။** HS256 algorithm ၏ အဓိက ဂုဏ်သတ္တိမှာ အဘယ်နည်း။

- A. Public key ဖြင့် sign ပြီး private key ဖြင့် verify သည်
- B. Secret တစ်ခုတည်းဖြင့် sign နှင့် verify နှစ်ခုလုံး လုပ်သည်
- C. Signature မလိုဘဲ payload ကို တိုက်ရိုက်ယုံသည်
- D. Token ကို encrypt လုပ်ထား၍ မည်သူမျှ မဖတ်နိုင်

**အဖြေ — B။** HS256 သည် HMAC-SHA256 symmetric algorithm ဖြစ်သည်။ Payload သည် encode သာဖြစ်၍ ဖတ်နိုင်သည် — လုံခြုံမှုသည် signature မှ လာသည်။

**မေးခွန်း 4။** `notes:read` scope သာပါသော token ဖြင့် `add_note` tool (လိုအပ် scope — `notes:write`) ကို ခေါ်လျှင် ဘာဖြစ်မည်နည်း။

- A. 200 ဖြင့် note အသစ် ရေးမည်
- B. 401 ဖြင့် token မမှန်ဟု ပြန်မည်
- C. 403 ဖြင့် scope မလုံလောက်ဟု ပြန်မည်
- D. Tool က isError:true ဖြင့် note ရေးမည်

**အဖြေ — C။** Token သည် မှန်ကန်သဖြင့် authentication အောင်မြင်သည်။ သို့သော် scope မလုံလောက်သဖြင့် authorization middleware က 403 ပြန်သည်။

**မေးခွန်း 5။** Bearer token ကို HTTP request တွင် မည်သို့ ပို့သနည်း။

- A. URL query parameter အဖြစ်
- B. `Authorization: Bearer <token>` header အဖြစ်
- C. Cookie အဖြစ်သာ
- D. Request body ၏ `token` field အဖြစ်

**အဖြေ — B။** RFC 6750 သတ်မှတ်ချက်အရ `Authorization` header တွင် `Bearer` scheme ဖြင့် ပို့သည်။ URL တွင် ထည့်လျှင် log များထဲ ပေါက်ကြားနိုင်သည်။

**မေးခွန်း 6။** MCP server ၏ session တစ်ခုအတွက် server instance မည်မျှ လိုသနည်း။

- A. Session အားလုံးအတွက် instance တစ်ခုတည်း မျှသုံးရမည်
- B. Session တစ်ခုလျှင် instance တစ်ခု — factory ဖြင့် အသစ်ဖန်တီးရမည်
- C. Request တစ်ခုလျှင် instance တစ်ခု
- D. Instance မလိုဘဲ transport တိုက်ရိုက်သုံးရမည်

**အဖြေ — B။** Server instance တစ်ခုကို transport နှစ်ခုနှင့် connect လုပ်၍ မရပါ။ Session အသစ်တိုင်းအတွက် `buildServer()` factory ဖြင့် instance အသစ် ဖန်တီးရမည်။
