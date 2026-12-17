# Module 04 — Vocabulary

ဤ module တွင် သုံးထားသည့် technical term များကို English အတိုင်းထားပြီး မြန်မာလို အတိုချုပ် ရှင်းပြထားသည်။
ပထမအကြိမ် တွေ့သည့်နေရာကို ညာဘက်ကော်လံတွင် ဖော်ပြထားသည်။

| Term | မြန်မာ ရှင်းလင်းချက် | တွေ့ရသည့်နေရာ |
|---|---|---|
| **Surprisal (−log p)** | ဖြစ်ခဲသော အဖြစ်အပျက်တစ်ခု၏ မထင်မှတ်မှုပမာဏ။ Probability ငယ်လျှင် surprisal ကြီးသည်။ | Module 04 · အခြေခံသဘောတရား |
| **Bit** | log base 2 ဖြင့် တိုင်းသည့် သတင်းအချက်အလက်ယူနစ်။ | Module 04 · အခြေခံသဘောတရား |
| **Entropy (H)** | distribution တစ်ခု၏ ပျမ်းမျ surprisal။ မသေချာမှု မည်မျှရှိသည်ကို တိုင်းသည်။ | Module 04 · အခြေခံသဘောတရား |
| **Cross-entropy** | အမှန် distribution p အတွက် q ၏ code ဖြင့် ရေးသည့် ပျမ်းမျ surprisal။ Loss အဖြစ် သုံးသည်။ | Module 04 · အခြေခံသဘောတရား |
| **KL divergence** | distribution နှစ်ခု ကွာခြားမှုကို တိုင်းခြင်း။ `CE(p, q) − H(p)`။ သုညအောက် မရောက်ပါ။ | Module 04 · အခြေခံသဘောတရား |
| **Perplexity** | cross-entropy ကို ပြန်ဖော်ထားသည့် ကိန်း။ Language model ၏ ခန့်မှန်းနိုင်စွမ်းကို တိုင်းသည်။ | Module 04 · အခြေခံသဘောတရား |
| **Logits** | softmax မတိုင်မီ model ၏ အကြမ်း score များ။ အပေါင်းအနုတ် ကန့်သတ်မရှိပါ။ | Module 04 · Softmax နှင့် logits |
| **Softmax** | logits ကို exp တင်ပြီး ပေါင်းလဒ်ဖြင့် စား၍ probability အဖြစ် ပြောင်းခြင်း။ | Module 04 · Softmax နှင့် logits |
| **Cross-entropy loss** | မှန်ကန်သော class ၏ probability ကို −log ယူခြင်း။ မှန်ကန်လေ နည်းလေ ဖြစ်သည်။ | Module 04 · အသုံးချခြင်း |
| **Label smoothing** | one-hot label ကို အနည်းငယ် ဖြန့်ပေး၍ overconfidence ကို လျော့စေသည့်နည်း။ | Module 04 · သတိထားရမည့်အချက်များ |

ဝေါဟာရများကို `WRITING_RULES.md` ၏ သတ်မှတ်ချက်နှင့်အညီ သုံးထားသည်။
