# Module 02 — TLDR (အနှစ်ချုပ်)

> ၃၀ စက္ကန့်အတွင်း ဖတ်ရန် — အသေးစိတ်ကို `explanation.md` တွင် ဆက်ဖတ်ပါ။

## ၅ ချက် အနှစ်ချုပ်
- Derivative $f'(x)$ သည် "အနည်းငယ် ရွှေ့လျှင် output မည်မျှ ပြောင်းသည်" ကို တိုင်းတာပြီး gradient $\nabla L$ သည် parameter ဦးတည်ချက်တိုင်း၏ ပြောင်းလဲမှုကို စုစည်းထားခြင်း ဖြစ်သည်။
- Gradient သည် function အမြန်ဆုံးတိုးရာ ဦးတည်ချက်ကို ညွှန်သဖြင့် အနိမ့်ဆုံးရှာရန် ဆန့်ကျင်ဘက်သို့ ရွှေ့သည် — $\theta \leftarrow \theta - \eta \nabla L(\theta)$။
- Chain rule သည် local derivative များကို မြှောက်ခြင်းဖြစ်ပြီး reverse-mode autodiff (backpropagation) သည် computational graph ကို output မှ input သို့ ဖြတ်၍ gradient ကို စုစည်းသည်။
- Learning rate ကြီးလွန်းလျှင် တွန်းလှုပ်ပြီး ငယ်လွန်းလျှင် နှေးသည်; momentum နှင့် Adam သည် ဤလှမ်းအရွယ်ကို အလိုအလျောက် ချိန်ညှိသည်။
- Training loop တစ်ပတ်တွင် forward pass, loss, backward pass, optimizer step ဟူသော အဆင့် လေးဆင့် ရှိသည်။

## အဓိက formula များ
| formula | ဘာကို ဆိုလိုသည် | ဘယ်အခါ သုံးမည် |
|---|---|---|
| $f'(x) = \lim_{h \to 0} (f(x+h) - f(x))/h$ | x တွင် function ၏ slope (ပြောင်းလဲမှုနှုန်း) | derivative ၏ အဓိပ္ပာယ်ကို နားလည်ရန် |
| $\nabla L = [\partial L/\partial w_1, \dots, \partial L/\partial w_n]$ | parameter အားလုံး၏ partial derivative စုစည်းမှု | အမြန်ဆုံး တက်ရာ ဦးတည်ချက်ကို ရှာရန် |
| $\theta \leftarrow \theta - \eta \nabla L(\theta)$ | gradient descent update | Weight များကို အဆင့်ဆင့် ပြင်ရန် |
| $dL/dx = dL/du \cdot du/dx$ | chain rule — local derivative များ မြှောက်ခြင်း | backpropagation ၏ အခြေခံ |
| $v \leftarrow \beta v + g$ | Momentum — ယခင်အရှိန်ကို သိမ်းထားခြင်း | တွန်းလှုပ်မှု လျော့ပြီး မြန်စေရန် |
| $\theta_t = \theta_{t-1} - \eta \hat{m}_t / (\sqrt{\hat{v}_t} + \epsilon)$ | Adam ၏ adaptive update | parameter တစ်ခုချင်း လှမ်းအရွယ် ချိန်ညှိရန် |

## သော့ချက် ၃ ချက် (နားလည်ရန် အရေးကြီးသည်)
1. **Derivative သည် slope၊ gradient သည် ဦးတည်ချက်။** Parameter တစ်ခုတည်းအတွက် $f'(x)$ သည် slope ဖြစ်ပြီး parameter များစွာအတွက် $\nabla L$ သည် ထို slope များကို vector အဖြစ် စုထားခြင်း ဖြစ်သည်။ ထို vector သည် "အမြန်ဆုံး တက်ရာ" ကို ညွှန်သဖြင့် ဆန့်ကျင်ဘက်သို့ ရွှေ့လျှင် အနိမ့်ဆုံးသို့ ရောက်သည်။
2. **Backpropagation သည် chain rule ကို ပြန်လျှောက်ခြင်း။** $L = (2x+1)^{2}$ ၏ $x = 3$ ရှိ gradient ကို $dL/du = 2u = 14$၊ $du/dx = 2$ ဖြစ်သဖြင့် $dL/dx = 28$ ရသည်။ Node တိုင်းသည် မိမိ၏ local derivative ကိုသာ သိထားပြီး ထို derivative များကို မြှောက်စုခြင်းဖြင့် gradient တစ်ခုလုံး ရသည်။
3. **Learning rate နှင့် optimizer က သင်ယူမှုအရှိန်ကို ဆုံးဖြတ်သည်။** ကြီးလွန်းလျှင် minimum ကို ကျော်သွားပြီး ငယ်လွန်းလျှင် နှေးသည်။ Momentum သည် ဦးတည်ချက် မပြောင်းဘဲ အရှိန်စုပြီး Adam သည် gradient ၏ ပထမ/ဒုတိယ moment ဖြင့် parameter တစ်ခုချင်း လှမ်းအရွယ်ကို ချိန်ညှိသည်။

## သင်္ကေတများ ဖတ်ပုံ
| သင်္ကေတ | English ဖတ်ပုံ | မြန်မာ အသံထွက် |
|---|---|---|
| $f'(x)$ | "f prime of x" | အက်ဖ် ပရိုင်းမ် အော့ဖ် အက်စ် |
| $\partial L/\partial w$ | "partial L partial w" | ပါရှယ် အယ်လ် ပါရှယ် ဒဗလျူ |
| $\nabla L$ | "gradient of L" / "nabla L" | နဘလာ အယ်လ် |
| $\eta$ | "eta" | အေတာ |
| $\leftarrow$ | "is updated to" / "left arrow" | အက်ပ် ဒိတ် သို့ |
| $\beta$ | "beta" | ဘီးတာ |
| $\epsilon$ | "epsilon" | အက်ပ်ဆီလွန် |

> သင်္ကေတ အားလုံး၏ ဖတ်ပုံ အပြည့်အစုံကို `../../SYMBOLS.md` တွင် ကြည့်ပါ။

## လက်တွေ့ အသုံးဝင်သည့်နေရာ (AI engineering)
- **Autograd** — PyTorch ၏ `loss.backward()` သည် reverse-mode autodiff ဖြစ်ပြီး ဤ module ၏ `Value` class သည် ထို အကြံ၏ အသေးဆုံး ပုံစံ ဖြစ်သည်။
- **Gradient check** — analytic gradient ကို central difference ($h = 10^{-6}$) ဖြင့် နှိုင်းယှဉ်၍ ခြားနားချက် $10^{-6}$ အောက် ငယ်လျှင် implementation မှန်ကန်သည်ဟု ယူဆနိုင်သည်။
- **Optimizer ရွေးချယ်မှု** — LLM များစွာကို AdamW နှင့် learning rate schedule ဖြင့် သင်ယူသဖြင့် momentum နှင့် adaptive scaling ကို နားလည်ခြင်းသည် hyperparameter ရွေးရာတွင် အသုံးဝင်သည်။
- **Vanishing/exploding gradient** — layer များစွာ ဆက်လျှင် gradient များ မြှောက်ပေါင်းရာ 0 သို့မဟုတ် အလွန်ကြီးသွားနိုင်သဖြင့် gradient clipping နှင့် normalization ကို သုံးသည်။

## မေးခွန်း ၃ ခု — အဖြေနှင့်
**မေးခွန်း 1။** $g(x) = 4x^{2} + 3x$ ၏ $x = 1$ ရှိ derivative ကို ရှာပါ။
**အဖြေ —** $g'(x) = 8x + 3$ ဖြစ်သဖြင့် $g'(1) = 11$ ဖြစ်သည်။ ဆိုသည်မှာ $x$ ကို 1 မှ အနည်းငယ် တိုးလျှင် $g$ သည် ထို တန်ဖိုး၏ 11 ဆ ခန့် တိုးသည်ဟု ဆိုသည်။

**မေးခွန်း 2။** $L(w) = (w - 3)^{2}$ ကို $w_0 = 0$၊ $\eta = 0.1$ ဖြင့် gradient descent နှစ်ဆင့် လုပ်ပါ။
**အဖြေ —** $dL/dw = 2(w - 3)$ ဖြစ်သည်။ အဆင့် 1 တွင် gradient $= 2(0-3) = -6$ ဖြစ်သဖြင့် $w_1 = 0 - 0.1 \times (-6) = 0.6$ ဖြစ်သည်။ အဆင့် 2 တွင် gradient $= 2(0.6-3) = -4.8$ ဖြစ်သဖြင့် $w_2 = 0.6 + 0.48 = 1.08$ ဖြစ်သည်။ Minimum $w = 3$ ဆီသို့ တစ်ဆင့်လျှင် 0.8 ဆ ဖြင့် နီးကပ်လာသည်။

**မေးခွန်း 3။** Adam ၏ bias correction သည် အဘယ်ကြောင့် လိုသနည်း။
**အဖြေ —** စတင်သည့်အဆင့်များတွင် moment များသည် 0 မှ စသဖြင့် ငယ်နေသဖြင့် correction မပါလျှင် ပထမဆင့်၏ လှမ်းအရွယ်သည် လွဲမှားနိုင်သည်။ $\hat{m}_t = m_t/(1 - \beta_1^t)$ နှင့် $\hat{v}_t = v_t/(1 - \beta_2^t)$ ဖြင့် ပြန်ချိန်ညှိလျှင် ပထမဆင့်သည် $\eta$ နှင့် နီးပါးတူသော လှမ်းအရွယ် ဖြစ်လာသည်။
