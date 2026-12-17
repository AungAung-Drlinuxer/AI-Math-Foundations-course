# Module 06 — Vocabulary

ဤ module တွင် သုံးထားသည့် technical term များကို English အတိုင်းထားပြီး မြန်မာလို အတိုချုပ် ရှင်းပြထားသည်။
ပထမအကြိမ် တွေ့သည့်နေရာကို ညာဘက်ကော်လံတွင် ဖော်ပြထားသည်။

| Term | မြန်မာ ရှင်းလင်းချက် | တွေ့ရသည့်နေရာ |
|---|---|---|
| **Tensor** | dimension များစွာရှိသော ကိန်းအစု။ Rank၊ shape၊ dtype ဖြင့် ဖော်ပြသည်။ | Module 06 · အခြေခံသဘောတရား |
| **Rank / Shape** | rank သည် dimension အရေအတွက်၊ shape သည် dimension တစ်ခုချင်းစီ၏ အကျယ်။ `(2, 3)` သည် rank 2။ | Module 06 · အခြေခံသဘောတရား |
| **Broadcasting** | shape မတူသော tensor များကို စည်းမျဉ်းအတိုင်း ချဲ့၍ element-wise တွက်နိုင်စေခြင်း။ | Module 06 · အခြေခံသဘောတရား |
| **IEEE 754** | floating point ကို သိမ်းသည့် စံသတ်မှတ်ချက်။ Sign၊ exponent၊ mantissa သုံးပိုင်း ပါသည်။ | Module 06 · Floating point |
| **Machine epsilon (ε)** | 1 နှင့် နောက်ထပ် ကိုယ်စားပြုနိုင်သော ကိန်းအကြား ကွာခြားချက်။ Double တွင် `≈ 2.22 × 10⁻¹⁶`။ | Module 06 · Floating point |
| **Overflow / Underflow** | ကိန်း ကြီးလွန်း၍ infinity ဖြစ်ခြင်း (overflow)၊ ငယ်လွန်း၍ သုညဖြစ်ခြင်း (underflow)။ | Module 06 · Floating point |
| **Stable softmax** | logits မှ အကြီးဆုံးကို နုတ်ပြီးမှ exp တင်ခြင်း။ Overflow ကို ကာကွယ်သည်။ | Module 06 · Softmax stability |
| **Log-sum-exp** | `log Σ exp` ကို တည်ငြိမ်စွာ တွက်သည့်နည်း။ `max + log Σ exp(x − max)`။ | Module 06 · Softmax stability |
| **Kahan summation** | rounding error ကို compensation term ဖြင့် ပြန်ဖြည့်၍ ပေါင်းသည့်နည်း။ | Module 06 · အခြေခံသဘောတရား |
| **Mixed precision** | တွက်ချက်မှုကို precision နိမ့်ဖြင့် လုပ်ပြီး အရေးကြီးသည့်နေရာတွင် precision မြင့် သုံးခြင်း။ GPU တွင် မြန်စေသည်။ | Module 06 · Mixed precision |
| **FLOPs** | floating point operation အရေအတွက်။ Matmul `(m×k)(k×n)` တွင် `2mkn` ခန့်။ | Module 06 · အခြေခံသဘောတရား |

ဝေါဟာရများကို `WRITING_RULES.md` ၏ သတ်မှတ်ချက်နှင့်အညီ သုံးထားသည်။
