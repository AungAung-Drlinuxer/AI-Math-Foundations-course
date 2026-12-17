# Module 02 — Vocabulary

ဤ module တွင် သုံးထားသည့် technical term များကို English အတိုင်းထားပြီး မြန်မာလို အတိုချုပ် ရှင်းပြထားသည်။
ပထမအကြိမ် တွေ့သည့်နေရာကို ညာဘက်ကော်လံတွင် ဖော်ပြထားသည်။

| Term | မြန်မာ ရှင်းလင်းချက် | တွေ့ရသည့်နေရာ |
|---|---|---|
| **Derivative** | ကိန်းတစ်ခု အနည်းငယ်ပြောင်းလျှင် function တန်ဖိုး မည်မျှပြောင်းသည်ကို ပြသည့်နှုန်း။ `f'(x)` ဟုရေးသည်။ | Module 02 · အခြေခံသဘောတရား |
| **Partial derivative** | ကိန်းများစွာထဲမှ တစ်ခုတည်းကိုသာ ပြောင်း၍ ကျန်ကို ထိန်းထားပြီး တွက်သည့် derivative။ `∂L/∂w`။ | Module 02 · အခြေခံသဘောတရား |
| **Gradient** | partial derivative များကို vector အဖြစ် စုထားခြင်း။ Function တန်ဖိုး အမြန်ဆုံးတိုးရာ ဦးတည်ချက်ကို ညွှန်သည်။ | Module 02 · အခြေခံသဘောတရား |
| **Chain rule** | အတွင်း function နှင့် အပြင် function ၏ derivative များကို မြှောက်၍ ဆက်တိုက်တွက်သည့် စည်းမျဉ်း။ | Module 02 · အခြေခံသဘောတရား |
| **Computational graph** | တွက်ချက်မှုအဆင့်များကို node နှင့် edge ဖြင့် ဆွဲထားသည့်ပုံ။ Autodiff ၏ အခြေခံ။ | Module 02 · အခြေခံသဘောတရား |
| **Reverse-mode autodiff** | output မှ input သို့ ပြန်ဆင်း၍ gradient တွက်သည့်နည်း။ Backpropagation ၏ သင်္ချာအခြေခံ။ | Module 02 · အခြေခံသဘောတရား |
| **Backpropagation** | neural network ၏ Loss gradient ကို layer တစ်ခုချင်း ပြန်တွက်သည့် လုပ်ငန်းစဉ်။ | Module 02 · အခြေခံသဘောတရား |
| **Gradient descent** | gradient ၏ ဆန့်ကျင်ဘက်သို့ အဆင့်ဆင့်ရွှေ့၍ အနိမ့်ဆုံးတန်ဖိုးကို ရှာသည့်နည်း။ | Module 02 · အခြေခံသဘောတရား |
| **Learning rate** | တစ်ဆင့်ချင်း မည်မျှရွှေ့မည်ကို သတ်မှတ်သည့်ကိန်း။ ကြီးလျှင် လွန်ကဲ၊ ငယ်လျှင် နှေးသည်။ | Module 02 · Optimizer များ |
| **SGD** | data အနည်းငယ် (mini-batch) ဖြင့် gradient ခန့်မှန်း၍ Weight ပြင်သည့် optimizer။ | Module 02 · Optimizer များ |
| **Momentum** | ယခင် gradient များ၏ အရှိန်ကို သိမ်းထားပြီး ယခုအဆင့်တွင် ဆက်သုံးခြင်း။ `β = 0.9` ဆိုလျှင် 90% ထိန်းသည်။ | Module 02 · Optimizer များ |
| **Adam** | momentum နှင့် gradient ၏ ပမာဏကိုပါ ချိန်ညှိသည့် optimizer။ 2014 တွင် တင်ပြခဲ့သည်။ | Module 02 · Optimizer များ |
| **Minimum** | function တန်ဖိုး အနိမ့်ဆုံးဖြစ်သည့်နေရာ။ Gradient သုညဖြစ်သော်လည်း minimum ဟု အာမမခံနိုင်ပါ။ | Module 02 · အခြေခံသဘောတရား |

ဝေါဟာရများကို `WRITING_RULES.md` ၏ သတ်မှတ်ချက်နှင့်အညီ သုံးထားသည်။
