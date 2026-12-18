# Module 01 — Space & Matrices: Vector Space နှင့် Matrix များ

![matrix grid](../../images/ch01_space_grid.svg)

*Figure — matrix `A = [[1.5, 0.5], [0.2, 1.1]]` သည် grid တစ်ခုလုံးကို ရွှေ့ပြောင်းပုံ။ Columns နှစ်ခုသည် `î` နှင့် `ĵ` ရောက်သည့်နေရာများ ဖြစ်သည်။*

## ဇာတ်လမ်းအစ

ဟန်မင်းဆက် လက်ထက် (ဘီစီ ၂ ရာစု – အေဒီ ၂ ရာစု) နန်းတွင်းသို့ ကောက်နှံ အမျိုးအစား သုံးမျိုးကို မတူညီသော အိုးများဖြင့်
တင်းတောင်းတင်လာသည်။ ကောက်ခံအရာရှိတစ်ဦးသည် အိုးတစ်လုံးစီ၏ အလေးချိန်ကို မသိရ။ သိတာက အောက်ပါအချက်များသာ။

- အိုး A ၃ လုံးနှင့် အိုး B ၂ လုံးကို ပေါင်းလျှင် ၁၉ ယူနစ်။
- အိုး A ၁ လုံးနှင့် အိုး B ၄ လုံးကို ပေါင်းလျှင် ၂၂ ယူနစ်။

မသိသော ကိန်းနှစ်ခု (A ၏ အလေးချိန်၊ B ၏ အလေးချိန်) ရှိပြီး ညီမျှခြင်း နှစ်ခု ရှိသည်။ ဤသို့ ညီမျှခြင်းများကို တစ်ပြိုင်နက်
ဖြေရှင်းခြင်းသည် သင်္ချာသမိုင်း၏ အရှည်ကြာဆုံး လက်တွေ့ပြဿနာများထဲမှ တစ်ခု ဖြစ်သည်။ ထို ပြဿနာကို ယနေ့ neural network
တိုင်းတွင် ထပ်ခါထပ်ခါ တွေ့ရသည် — $y = Wx + b$ သည် linear equation အစုအဝေးတစ်ခုပင် ဖြစ်သည်။

ဤ module သည် အစမှ စသည်။ Vector ဆိုသည်မှာ ဘာနည်း၊ matrix တစ်ခုသည် ကိန်းများကို ဘယ်လိုရွှေ့သည်နည်း၊
ထို matrix များကို ဘယ်လိုမြှောက်သည်နည်း၊ $Ax = b$ ကို လက်ဖြင့် ဘယ်လိုဖြေသည်နည်း။ နောက်ဆုံး၌ matrix တစ်ခုသည်
neural network layer တစ်ခု အဘယ်ကြောင့် ဖြစ်သည်ကို နားလည်လာမည်။

သင်ခန်းစာကို အောက်ပါအစဉ်အတိုင်း ဖတ်ရမည် —

1. **Introduction** — သင်ဘာကို လေ့လာမည်ကို သိရမည် (ဤအပိုင်း)။
2. **Intuitive Explanation** — နေ့စဉ်ဘဝ ဥပမာဖြင့် အရင် နားလည်ရမည်။
3. **Visual Explanation** — ပုံနှင့် diagram ဖြင့် မြင်ရမည်။
4. **Mathematical Foundation** — formula နှင့် သင်္ချာအခြေခံကို တိကျစွာ လေ့လာရမည်။
5. **Step-by-Step Examples** — တွက်ချက်ပုံကို အဆင့်ဆင့် လိုက်ရမည်။
6. **AI Connection** — Neural Network နှင့် Transformer တွင် မည်သို့သုံးသည်ကို ချိတ်ဆက်ရမည်။
7. **Python Implementation** — code ဖြင့် လက်တွေ့ စမ်းရမည်။
8. **Knowledge Check** — မိမိကိုယ်တိုင် ပြန်ဖြေရမည်။

## သမိုင်းနောက်ခံ

**Nine Chapters on the Mathematical Art (Jiuzhang Suanshu, c. 200 BCE – 2nd c. CE)** — ရှေးတရုတ် သင်္ချာကျမ်းကြီး
ကိုးပိုင်းတွင် "Fang Cheng" (System of Linear Equations) ဟူသော အခန်းပါသည်။ ထိုအခန်းတွင် မသိသော ကိန်းများ များစွာပါသော
linear system များကို ကိန်းဂဏန်းတုတ်များဖြင့် ဇယားပုံစံ စီ၍ ကော်လံအလိုက် နုတ်ခြင်း၊ မြှောက်ခြင်းဖြင့် ဖြေရှင်းသည့် နည်းပါသည်။
ယနေ့ Gaussian elimination ဟု ခေါ်သည့် နည်းနှင့် တူသည် — Gauss မတိုင်မီ အနှစ် ၂၀၀၀ ခန့် က ဖြစ်သည်။

**Gabriel Cramer (1750)** — "Introduction à l'analyse des lignes courbes algébriques" တွင် determinant များကို သုံး၍
System of Linear Equations ၏ အဖြေကို ဖော်မြူလာဖြင့် ရေးနည်း (Cramer's rule) ကို ပေးခဲ့သည်။ သင်္ချာအဖြေအတွက် လှပသော်လည်း
ကိန်းဂဏန်းဆိုင်ရာ တွက်ချက်မှုတွင် မသုံးသင့်ပါ။ အကြောင်းမှာ မသိသော ကိန်း `n` ခုအတွက် determinant $n + 1$ ခု တွက်ရသဖြင့်
ကုန်ကျစရိတ် များလွန်းခြင်း ဖြစ်သည်။ ထို ကုန်ကျစရိတ်သည် determinant ကို မည်သည့် algorithm ဖြင့် တွက်သည်ပေါ် မူတည်သည် —
cofactor expansion ဖြင့် တွက်လျှင် အသုံးအချက်အရေအတွက်သည် $O(n!)$ ကဲ့သို့ အလွန်လျင်မြန်စွာ ကြီးထွားသည်။ Gaussian elimination
ဖြင့် တွက်လျှင် determinant တစ်ခုလျှင် $O(n^{3})$ ဖြစ်ပြီး determinant $n + 1$ ခု လိုသော Cramer's rule သည် $O(n^{4})$ ဖြစ်မည်။
ထို့ကြောင့် Cramer's rule ကို ယေဘုယျအားဖြင့် $O(n!)$ ဟု တစ်ထပ်တည်း မခေါ်သင့်ပါ။ ထို့ပြင် ကိုလင်းမက်လောရင်
(Colin Maclaurin, 1748) သည်လည်း အလားတူ ရလဒ်ကို သူ၏ "A Treatise of Algebra" တွင် ထုတ်ဝေခဲ့သည်။

**Carl Friedrich Gauss (1809)** — "Theoria Motus Corporum Coelestium" တွင် least squares ပြဿနာများနှင့် နက္ခတ္တဗေဒ
တွက်ချက်မှုများကို ဖြေရှင်းရန် မသိသော ကိန်းများကို တစ်ခုချင်း ဖယ်ထုတ်သည့် နည်းကို စနစ်တကျ ဖော်ပြခဲ့သည်။ နည်းသည်
ရှေးကျသော်လည်း "Gaussian elimination" ဟူသော အမည်သည် ၂၀ ရာစုတွင်မှ သုံးလာခြင်း ဖြစ်သည်။

**Arthur Cayley (1858)** — "A Memoir on the Theory of Matrices" တွင် matrix ကို ကိန်းတစ်ခုကဲ့သို့ ပေါင်း၊ မြှောက်၊
inverse ရှာနိုင်သည့် အရာဝတ္ထုအဖြစ် သတ်မှတ်ခဲ့သည်။ "matrix" ဟူသော စကားလုံးကို သူ့မတိုင်မီ **J. J. Sylvester (1850)**
က သုံးခဲ့သည် — determinant ၏ "ဝမ်းဗိုက်" (womb) ဟု အဓိပ္ပာယ်ဖွင့်ဆိုခဲ့သည်။

**1925 — Werner Heisenberg** ၏ matrix mechanics သည် quantum mechanics ကို matrix ဖြင့် ဖော်ပြခဲ့သည်။
**1943 — Warren McCulloch နှင့် Walter Pitts** ၏ neuron model သည် input များကို weight နှင့် မြှောက်ပေါင်းသည့်
weighted sum ကို သုံးခဲ့သည်။ **1958 — Frank Rosenblatt** ၏ perceptron သည် ထို weighted sum ကို weight များ
ပြင်ဆင်သည့် နည်းဖြင့် သင်ယူခဲ့သည်။ ယနေ့ transformer ၏ `attention` တွက်ချက်မှုသည် `Q`, `K`, `V` matrix များကို
မြှောက်ခြင်းဖြင့် လုပ်သည်။ Linear algebra သည် ဉာဏ်ရည်တု (Artificial Intelligence) ၏ အခြေခံ ဘာသာစကား ဖြစ်လာသည်။

![Carl Friedrich Gauss](../../images/gauss.jpg)

*ပုံ — Carl Friedrich Gauss, public domain, Wikimedia Commons*

![Arthur Cayley](../../images/cayley.jpg)

*ပုံ — Arthur Cayley, public domain, Wikimedia Commons*

**Figure 1 — Linear algebra သမိုင်း၏ ကွင်းဆက်**

```mermaid
flowchart LR
  A["Nine Chapters<br/>c. 200 BCE"] --> B["Gauss<br/>1809"]
  B --> C["Cayley 1858<br/>matrix algebra"]
  C --> D["Heisenberg 1925<br/>matrix mechanics"]
  D --> E["Perceptron 1958<br/>weighted sum"]
  E --> F["Transformer 2017<br/>Q, K, V matrices"]
```

**ပုံရှင်းလင်းချက် (Figure 1):** "ကိန်းများကို ဇယားဖြင့်စီ၍ တစ်ပြိုင်နက် ဖြေခြင်း" ဟူသော အကြံသည် ရှေးတရုတ်နိုင်ငံမှ စခဲ့သည်။
Gauss သည် ထိုနည်းကို နက္ခတ္တဗေဒ တွက်ချက်မှုတွင် စနစ်တကျ သုံးခဲ့သည်။ Cayley သည် matrix ကို ကိုယ်ပိုင်
အက္ခရာသင်္ချာ ရှိသည့် အရာဝတ္ထုအဖြစ် သတ်မှတ်ခဲ့သည်။ ၂၀ ရာစုတွင် quantum mechanics နှင့် neural network နှစ်ခုလုံးက
ထို အက္ခရာသင်္ချာကို အခြေခံအဖြစ် သုံးခဲ့သည်။ ထို့ကြောင့် matrix မြှောက်ခြင်းကို နားလည်ခြင်းသည်
နောက်ဆုံးအဆင့် transformer ၏ attention တွက်ချက်မှုကိုပါ နားလည်ခြင်း ဖြစ်သည်။

## အခြေခံသဘောတရား

### Intuitive Explanation — နေ့စဉ်ဘဝ ဥပမာများဖြင့်

**Vector** ကို မြင်သာသည့် ဥပမာဖြင့် စတင်ကြည့်ပါ။ မြေပုံပေါ်တွင် သင်သည် အရှေ့သို့ ၃ လှမ်း၊ မြောက်သို့ ၄ လှမ်း
လျှောက်သည်ဟု ဆိုပါစို့။ ထို ရွှေ့ခြင်းကို $v = [3, 4]$ ဟု ရေးနိုင်သည်။ ပထမ ကိန်းသည် x ဦးတည်ချက် (အရှေ့) ပမာဏ၊
ဒုတိယ ကိန်းသည် y ဦးတည်ချက် (မြောက်) ပမာဏ ဖြစ်သည်။ ဤသို့ ကိန်းများကို အစဉ်လိုက် စီ၍ ဦးတည်ချက်တစ်ခုစီ၏
ပမာဏကို ဖော်ပြသည့် အရာကို **Vector** ဟု ခေါ်သည်။ Vector ၏ အတိုဆုံး အဓိပ္ပာယ်မှာ "ဦးတည်ချက်တိုင်းအတွက်
ဘယ်လောက်" ကို ဖော်ပြသည့် ကိန်းစာရင်း ဖြစ်သည်။

- $v = [3, 4]$ တွင် ကိန်း ၂ ခု ပါသဖြင့် 2-dimensional vector (နှစ်ဖက်မြင် vector) ဟု ခေါ်သည်။
- Coordinate Plane ၏ မူလမှတ် (Origin) $(0, 0)$ မှ $(3, 4)$ သို့ ဦးတည်သည့် မြှားတစ်စင်းအဖြစ် မြင်ယောင်နိုင်သည်။
- ထို မြှား၏ အလျားသည် $\sqrt{3^{2} + 4^{2}} = 5$ ဖြစ်သည်။ ထို အလျားကို **norm** ဟု ခေါ်သည်။
- Vector နှစ်ခု ပေါင်းခြင်းသည် ရွှေ့ခြင်းနှစ်ခုကို ဆက်တိုက် လုပ်ခြင်းနှင့် တူသည်။ $[1, 2] + [3, 4] = [4, 6]$ ဖြစ်သည်။
- Vector ကို ကိန်းတစ်ခု (scalar) ဖြင့် မြှောက်ခြင်းသည် ဦးတည်ချက်ကို မပြောင်းဘဲ အလျားကို ချဲ့/ကျုံ့ခြင်း ဖြစ်သည်။

နေ့စဉ်ဘဝတွင် vector များကို နေရာတိုင်း တွေ့ရသည် — လေတိုက်နှုန်း (အရှေ့-အနောက်၊ တောင်-မြောက်)၊ RGB အရောင်
(red, green, blue ပမာဏ ၃ ခု)၊ စာသားတစ်ပိုဒ်၏ စာလုံးအရေအတွက် စသည်တို့ ဖြစ်သည်။ AI တွင် စာလုံးတစ်လုံးကို
ကိန်း ၇၆၈ ခုပါသော vector တစ်ခုအဖြစ် ဖော်ပြသည့် **embedding** သည် ထိုအကြံ၏ တိုက်ရိုက် အသုံးချမှု ဖြစ်သည်။

**Matrix** ကို "ဂဏန်းဇယား" ဟု မမြင်ဘဲ "အဝင်ကို အထွက်သို့ ပြောင်းပေးသည့် စက်" ဟု မြင်ပါ။ ဥပမာ —
$A = [[2, 0], [0, 3]]$ သည် vector $[x, y]$ ကို $[2x, 3y]$ သို့ ပြောင်းသည်။ x ကို ၂ ဆ၊ y ကို ၃ ဆ ဆွဲဆန့်သည်။
$R = [[0, -1], [1, 0]]$ သည် vector ကို ၉၀° လှည့်သည်။ Matrix တစ်ခုလုံးသည် အမှတ်တစ်ခုစီကို တစ်ပြိုင်နက်
ရွှေ့ပြောင်းပေးသည့် function တစ်ခု ဖြစ်သည်။

Matrix transformation အမျိုးအစားများကို အောက်ပါအတိုင်း မြင်နိုင်သည် —

| Transformation | 2×2 Matrix | လုပ်ဆောင်ချက် |
|---|---|---|
| Scaling | $[[2, 0], [0, 2]]$ | x နှင့် y နှစ်ခုလုံးကို ၂ ဆ ဆွဲဆန့်ခြင်း |
| Rotation | $[[\cos \theta, -\sin \theta], [\sin \theta, \cos \theta]]$ | angle $\theta$ ဖြင့် လှည့်ခြင်း |
| Shearing | $[[1, k], [0, 1]]$ | $(x, y) \to (x + k y, y)$ — y မြင့်လာလျှင် x ကို ဘေးသို့ စောင်းစေခြင်း |
| Reflection | $[[1, 0], [0, -1]]$ | x-axis ကို မှန်ပြောင်းသကဲ့သို့ ပြောင်းပြန်လှန်ခြင်း |

**Determinant** ကို "ဧရိယာ ဘယ်လောက် ပြောင်းသွားသလဲ" ဟု အရင် မှတ်ထားပါ။ Matrix တစ်ခုက unit square
(အနား ၁ ရှိသော စတုရန်း) ကို ပြောင်းလိုက်သည့်အခါ ရလာသည့် ပုံ၏ ဧရိယာသည် $|\det A|$ ဖြစ်သည်။ $\det = 2$ ဖြစ်လျှင်
ဧရိယာ ၂ ဆ ကြီးလာသည်။ $\det = 0$ ဖြစ်လျှင် ဧရိယာ ပျောက်သွားသည် — စတုရန်းတစ်ခုလုံး မျဉ်းတစ်ကြောင်းပေါ် ကျုံ့သွားသည်။
ထို အခြေအနေကို **singular** ဟု ခေါ်ပြီး အချက်အလက်များ ပြန်လည်ရယူ၍မရအောင် ဆုံးရှုံးသွားသည်။

**System of Linear Equations** ကို "မသိသော ကိန်းများကို ချုပ်ထားသည့် အခြေအနေများ" ဟု မြင်ပါ။
$2x + y = 5$ နှင့် $x + 3y = 10$ ဟူသော ညီမျှခြင်းနှစ်ခုကို တစ်ပြိုင်နက် မှန်ကန်စေသည့် $(x, y)$ ကို ရှာခြင်း ဖြစ်သည်။
ဂရပ်ပေါ်တွင် မျဉ်းနှစ်ကြောင်း ဖြတ်သည့် အမှတ်ကို ရှာခြင်းနှင့် တူသည်။ မျဉ်းနှစ်ကြောင်း မဖြတ်လျှင် အဖြေ မရှိ။
တစ်ထပ်တည်း ထပ်နေလျှင် အဖြေ အဆုံးမရှိ။ ထို အခြေအနေများသည် determinant `0` ဖြစ်ခြင်းနှင့် ဆက်စပ်သည်။

### Visual Explanation — ပုံများဖြင့် ကြည့်ခြင်း

အထက်ပါ plate ပုံတွင် matrix $A = [[1.5, 0.5], [0.2, 1.1]]$ သည် လက်ဝဲဘက်ရှိ စတုရန်း grid ကို
ညာဘက်ရှိ စောင်းနေသည့် grid အဖြစ် ပြောင်းလဲပုံကို ပြထားသည်။ အပြာမြှားသည် `x` ဝင်ရိုးပေါ်ရှိ ယူနစ် vector
$\hat{i} = [1, 0]$ ရောက်သွားသည့်နေရာ $[1.5, 0.2]$ ဖြစ်ပြီး၊ အနီမြှားသည် $\hat{j} = [0, 1]$ ရောက်သွားသည့်နေရာ
$[0.5, 1.1]$ ဖြစ်သည်။ ထို့ကြောင့် matrix ၏ ပထမ column သည် $\hat{i}$ ၏ နေရာသစ်၊ ဒုတိယ column သည် $\hat{j}$ ၏
နေရာသစ် ဖြစ်သည်ဟု ဖတ်ရသည်။ ထို အကြံသည် matrix ကို နားလည်ရန် အလွယ်ကူဆုံး နည်းလမ်း ဖြစ်သည်။

![determinant area](../../images/ch01_det_area.svg)

*Figure — Determinant သည် ဧရိယာ ပြောင်းလဲမှုကို ပြသည်။ လက်ဝဲ — identity matrix သည် unit square ကို မပြောင်းဘဲ ထားသည် (area 1)။ အလယ် — `A = [[1.5, 0.5], [0.2, 1.1]]` သည် unit square ကို area `1.55` ရှိသော parallelogram ဖြစ် ဆွဲဆန့်သည်။ ညာဘက် — `B = [[2, 1], [4, 2]]` ၏ columns နှစ်ခုသည် တစ်ကြောင်းတည်းပေါ် ကျသဖြင့် unit square သည် line segment ဖြစ် ကျုံ့သွားသည် (area 0, singular)။*

ထို ပုံတွင် အချက် သုံးချက် ပါသည် —

1. **Identity matrix** $I = [[1, 0], [0, 1]]$ သည် မည်သည့်အရာကိုမျှ မပြောင်းလဲပါ။ Unit square ၏ ဧရိယာသည် `1` ဖြစ်နေသည်။
2. **$\det A = 1.55$** ဖြစ်သော matrix သည် unit square ကို ဧရိယာ `1.55` ရှိသော parallelogram အဖြစ် ပြောင်းသည်။
   ထို parallelogram ၏ အနားနှစ်ခုသည် `A` ၏ column နှစ်ခု $[1.5, 0.2]$ နှင့် $[0.5, 1.1]$ ဖြစ်သည်။
3. **$\det B = 0$** ဖြစ်သော matrix ၏ column နှစ်ခုသည် $[2, 4]$ နှင့် $[1, 2]$ ဖြစ်ပြီး $[2, 4] = 2 \cdot [1, 2]$ ဖြစ်သဖြင့်
   တစ်ကြောင်းတည်းပေါ် ကျသည်။ Unit square တစ်ခုလုံးသည် ထို မျဉ်းပေါ်ရှိ line segment တစ်ခုအဖြစ် ကျုံ့သွားသည်။
   ဧရိယာ သုည ဖြစ်သွားသဖြင့် မူလ စတုရန်းကို ပြန်လည်ရယူ၍ မရနိုင်ပါ။

**Figure 2 — Matrix transformation ကို ဖတ်သည့်အစဉ်**

```mermaid
flowchart LR
  A["input vector x"] --> M["matrix A — columns tell where î and ĵ land"]
  M --> P["A x — new point"]
  P --> D["det A — area scale"]
  D --> N["neural layer y = Wx + b"]
```

**ပုံရှင်းလင်းချက် (Figure 2):** Matrix ကို ဖတ်သည့်အခါ ဂဏန်းဇယားကို မကြည့်ဘဲ column များကို ကြည့်ရသည်။ ပထမ column သည် x-axis ပေါ်ရှိ
ယူနစ် vector ရောက်မည့်နေရာ ဖြစ်ပြီး ဒုတိယ column သည် y-axis ယူနစ် vector ရောက်မည့်နေရာ ဖြစ်သည်။ ထိုနေရာနှစ်ခုကို သိလျှင်
vector တိုင်း ရောက်မည့်နေရာကို $A x$ ဖြင့် တွက်နိုင်သည်။ $\det A$ သည် area မည်မျှ ပြောင်းသည်ကို ဆိုပြီး
neural layer ၏ weight matrix သည် ထိုအလုပ်ကိုပင် လုပ်သည်။

### Mathematical Foundation — သင်္ချာအခြေခံ

**Vector ၏ တိကျသော အဓိပ္ပာယ်** — `n` ခုသော ကိန်းများကို အစဉ်လိုက် စီထားသည့် အစုကို vector ဟု ခေါ်သည်။
$v = [v_{1}, v_{2}, \dots, v_{n}]$ ကို $v \in \mathbb{R}^{n}$ ဟု ရေးသည်။ $v_{i}$ သည် i-th coordinate ဖြစ်သည်။ Vector နှစ်ခုကို ပေါင်းခြင်းနှင့်
scalar ဖြင့် မြှောက်ခြင်းကို coordinate တစ်ခုချင်းစီအလိုက် လုပ်သည်။

| လုပ်ဆောင်ချက် | Formula | ဥပမာ |
|---|---|---|
| Addition | $(a + b)_i = a_i + b_i$ | $[1, 2] + [3, 4] = [4, 6]$ |
| Scalar multiplication | $(c a)_i = c \cdot a_i$ | $3 \times [1, 2] = [3, 6]$ |
| Norm (length) | $\Vert v\Vert = \sqrt{\sum v_i^{2}}$ | $\Vert[3, 4]\Vert = \sqrt{9 + 16} = 5$ |
| Dot product | $a \cdot b = \sum a_i b_i$ | $[1, 2] \cdot [3, 4] = 3 + 8 = 11$ |

**Dot product နှင့် ဦးတည်ချက်** — Dot product ၏ အဓိပ္ပာယ်ကို သင်္ချာဖော်မြူလာဖြင့် ရှင်းလင်းနိုင်သည် —

$$a \cdot b = \Vert a\Vert \Vert b\Vert \cos \theta$$

ဤတွင် $\theta$ သည် vector နှစ်ခုအကြား ထောင့် ဖြစ်သည်။ ထို ဖော်မြူလာမှ အောက်ပါအချက်များ ရသည် —

- $\theta = 0^\circ$ ဖြစ်လျှင် $\cos \theta = 1$ ဖြစ်ပြီး $a \cdot b = \Vert a\Vert \Vert b\Vert$ ဖြစ်သည်။ Vector နှစ်ခုသည် ဦးတည်ချက် တူညီသည်။
- $\theta = 90^\circ$ ဖြစ်လျှင် $\cos \theta = 0$ ဖြစ်ပြီး $a \cdot b = 0$ ဖြစ်သည်။ Vector နှစ်ခုသည် ထောင့်မှန်ကျသည် (orthogonal)။
- $\theta = 180^\circ$ ဖြစ်လျှင် $\cos \theta = -1$ ဖြစ်ပြီး $a \cdot b = -\Vert a\Vert \Vert b\Vert$ ဖြစ်သည်။ Vector နှစ်ခုသည် ဦးတည်ချက် ဆန့်ကျင်သည်။
- $a \cdot b > 0$ ဖြစ်လျှင် ဦးတည်ချက် အတိုင်းအတာအထိ တူညီသည် (ထောင့် ၉၀° အောက်)။ $a \cdot b < 0$ ဖြစ်လျှင်
  ဦးတည်ချက် ဆန့်ကျင်ဘက် ဘက်သို့ ရောက်နေသည် (ထောင့် ၉၀° အထက်)။

ထို့ကြောင့် dot product သည် "vector နှစ်ခု မည်မျှ တူညီသော ဦးတည်ချက်ရှိသနည်း" ကို တိုင်းတာသည့် ကိန်းတစ်ခု
ဖြစ်သည်။ ထို အကြောင်းကြောင့် dot product ကို matrix မြှောက်ခြင်း၏ အုတ်မြစ်အဖြစ် လည်းကောင်း၊
AI တွင် vector နှစ်ခု ဘယ်လောက် ဆင်တူသည်ကို တိုင်းတာသည့် **similarity** အဖြစ် လည်းကောင်း သုံးသည်။
Dot product ကို $\Vert a\Vert \Vert b\Vert$ ဖြင့် စားလျှင် $\cos \theta$ ရသဖြင့် အလျားမတူသော vector နှစ်ခုကို နှိုင်းယှဉ်နိုင်သည်။

**Projection နှင့် Residual** — vector `a` ကို vector `b` ပေါ်သို့ ထောင့်မှန်အရိပ်ချခြင်း (Projection) ကို
အောက်ပါအတိုင်း တွက်သည် —

$$\operatorname{proj}_b(a) = (a \cdot b / b \cdot b) b$$

ဤတွင် $a \cdot b / b \cdot b$ သည် scalar ဖြစ်ပြီး `b` ကို မည်မျှ ဆွဲဆန့်ရမည်ကို ဆိုသည်။ $b \cdot b = \Vert b\Vert^{2}$ ဖြစ်သဖြင့်
ထို scalar သည် `a` ၏ `b` ဦးတည်ချက်ပေါ် ရှိသော အလျား (signed length) ဖြစ်သည်။

$$\text{residual} = a - \operatorname{proj}_b(a)$$

Residual သည် `a` ထဲမှ `b` ဖြင့် ရှင်းပြ၍ မရသည့် အစိတ်အပိုင်း ဖြစ်သည်။ ၎င်းသည် `b` နှင့် ထောင့်မှန်ကျကြောင်းကို
အောက်ပါအတိုင်း သက်သေပြနိုင်သည် —

$$\text{residual} \cdot b = a \cdot b - (a \cdot b / b \cdot b)(b \cdot b) = a \cdot b - a \cdot b = 0$$

ထို့ကြောင့် projection နှင့် residual သည် ထောင့်မှန်တြိဂံတစ်ခုကို ဖွဲ့သည် — `a` သည် ထောင့်ဖြတ်အနား၊
$\operatorname{proj}_b(a)$ နှင့် `residual` သည် ထောင့်မှန်ကျသည့် အနားနှစ်ခု ဖြစ်သည်။ ဤအချက်ကို lab ၏ exercise 1 တွင် စစ်သည်။
AI တွင် residual သည် "error" သို့မဟုတ် "unexplained part" ဖြစ်ပြီး least squares နှင့် linear regression တွင်
အမှားကို အနည်းဆုံးဖြစ်စေရန် residual ကို သုံးသည်။ Attention တွင် query ကို key ပေါ် projection ချသကဲ့သို့
score တွက်ခြင်းသည် ထို အကြံ၏ အသုံးချမှု ဖြစ်သည်။

**Matrix နှင့် matrix operations** — `m` rows နှင့် `n` columns ရှိသော ကိန်းဇယားကို $m \times n$ matrix ဟုခေါ်သည်။
$A \in \mathbb{R}^{m \times n}$ ဟု ရေးသည်။ $A = [[1, 2], [3, 4]]$ သည် 2×2 matrix ဖြစ်သည် (row 2 ခု၊ column 2 ခု)။
Matrix ၏ $(i, j)$ နေရာရှိ ကိန်းကို $A_{ij}$ ဟု ရေးသည် — `i` သည် row, `j` သည် column ဖြစ်သည်။

- **Element-wise operation** — နေရာတူ ကိန်းများကို တစ်ခုချင်း ပေါင်း/မြှောက်ခြင်း။
- **Transpose** $A^{T}$ — row နှင့် column ကို လဲခြင်း။ $(A^{T})_{ij} = A_{ji}$။
- **Identity matrix** `I` — ထောင့်ဖြတ်တွင် 1၊ ကျန်နေရာများတွင် 0။ $AI = IA = A$။
- **Matrix multiplication** — $C = AB$ ဖြစ်လျှင် $C_{ij} = \sum_k A_{ik} B_{kj}$။ `A` ၏ row `i` နှင့် `B` ၏ column `j`
  ၏ dot product ဖြစ်သည်။

Shape စည်းမျဉ်း — $(m \times k)$ matrix ကို $(k \times n)$ matrix နှင့်သာ မြှောက်နိုင်သည်။ အလယ်အကျယ် `k` နှစ်ခု တူရမည်။
ရလဒ်၏ shape သည် $(m \times n)$ ဖြစ်သည်။ $(2\times 3) \times (3\times 2) \to (2\times 2)$ ဖြစ်သည်။ Matrix multiplication သည်
**commutative မဟုတ်ပါ** — $AB \ne BA$ ဖြစ်တတ်သည်။ ဥပမာ $A = [[1, 2], [3, 4]]$, $B = [[0, 1], [1, 0]]$ အတွက်
$AB = [[2, 1], [4, 3]]$ ဖြစ်ပြီး $BA = [[3, 4], [1, 2]]$ ဖြစ်သည် — နှစ်ခု မတူပါ။ ထို့ကြောင့် "A ကို B နှင့် မြှောက်သည်" ဟု
အစဉ်ကို တိကျစွာ ပြောရမည်။

**Matrix သည် Vector Space ကို ရွှေ့သည့် စက်** — Matrix $A = [[a, b], [c, d]]$ ကို vector $x = [x_{1}, x_{2}]$ နှင့်
မြှောက်လျှင် ရလဒ်သည် point အသစ်တစ်ခု ဖြစ်သည်။

$$A x = [a\cdot x_{1} + b\cdot x_{2}, c\cdot x_{1} + d\cdot x_{2}]$$

ထို အဓိပ္ပာယ်ကို နားလည်ရန် အလွယ်ဆုံးနည်းမှာ **column များကို ကြည့်ခြင်း** ဖြစ်သည်။ `A` ၏ ပထမ column $[a, c]$ သည်
$[1, 0]$ (x-axis ပေါ်ရှိ ယူနစ် vector $\hat{i}$) ရောက်သွားသည့်နေရာ ဖြစ်ပြီး ဒုတိယ column $[b, d]$ သည် $[0, 1]$ ($\hat{j}$) ရောက်သွားသည့်နေရာ
ဖြစ်သည်။ သင်္ချာဆိုင်ရာ Space (Vector Space) တွင် vector များသည် ထို matrix ကြောင့် အခြား vector များအဖြစ်
ပြောင်းလဲသွားသည်။ $A = [[1.5, 0.5], [0.2, 1.1]]$ သည် grid ကို ဘယ်လိုဆွဲဆန့်သွားသည်ကို အပေါ်ရှိ plate ပုံတွင် မြင်နိုင်သည်။

**Determinant နှင့် ဧရိယာ** — 2×2 matrix $A = [[a, b], [c, d]]$ ၏ determinant မှာ —

$$\det(A) = ad - bc$$

$\det(A)$ ၏ ပကတိတန်ဖိုး $|\det A|$ သည် transformation ကြောင့် ဧရိယာ မည်မျှ ပြောင်းသွားသည်ကို ဆိုသည်။
$\det = 1.55$ ဖြစ်လျှင် ဧရိယာ 1.55 ဆ ကြီးလာသည်။ `det` ၏ အပေါင်းအနုတ်လက္ခဏာသည် ဦးတည်ချက် (orientation) ကို ဆိုသည် —
$\det > 0$ ဖြစ်လျှင် လှည့်ပတ်မှုဦးတည်ချက် မပြောင်း၊ $\det < 0$ ဖြစ်လျှင် ပြောင်းပြန်ဖြစ်သွားသည် (မှန်ပြောင်းခြင်းကဲ့သို့)။
$\det = 0$ ဖြစ်လျှင် Vector Space တစ်ခုလုံး မျဉ်းတစ်ကြောင်း (သို့မဟုတ် ပိုမြင့်သော dimension တွင် plane) ပေါ် ကျုံ့သွားသည် —
ထို matrix သည် အချက်အလက်ကို ပြန်လည်ရယူ၍မရအောင် ဆုံးရှုံးစေသည်။ ထို matrix ကို **singular** ဟု ခေါ်သည်။

Determinant ၏ အခြားအသုံးဝင်သော ဂုဏ်သတ္တိများ — $\det(AB) = \det(A) \det(B)$, $\det(A^{T}) = \det(A)$,
$\det(I) = 1$, ပြီးတော့ `A` သည် invertible ဖြစ်လျှင် $\det(A^{-1}) = 1 / \det(A)$ ဖြစ်သည်။
3×3 နှင့် အထက်တွင် determinant သည် ထုထည် (volume) ပြောင်းလဲမှုကို ဆိုသည်။
$\det = 0$ ဖြစ်လျှင် matrix ကို inverse ရှာ၍ မရပါ။

**Rotation** — 2D ကို angle $\theta$ ဖြင့် လှည့်သည့် matrix မှာ —

$$R(\theta) = [[\cos \theta, -\sin \theta], [\sin \theta, \cos \theta]]$$

$\theta = 90^\circ$ ဖြစ်လျှင် $R = [[0, -1], [1, 0]]$ ဖြစ်ပြီး $[1, 0]$ ကို $[0, 1]$ သို့ ရွှေ့သည်။ $\det = \cos^{2}\theta + \sin^{2}\theta = 1$ ဖြစ်သဖြင့်
length နှင့် area မပြောင်းပါ။

**Composition** — `B` ကို အရင်သက်ရောက်ပြီး `A` ကို နောက်မှ သက်ရောက်လျှင် $A(Bx) = (AB)x$ ဖြစ်သည်။
Matrix နှစ်ခု ဆက်ခြင်းသည် matrix တစ်ခုတည်းနှင့် တူသည်။ Neural network ၏ layer နှစ်ခုသည် ထိုသို့ ဆက်သည်။

**Linear system $Ax = b$ နှင့် Gaussian Elimination** — $Ax = b$ ဆိုသည်မှာ ညီမျှခြင်းများ၏ System of Linear Equations
ဖြစ်သည်။ $2\times 2$ ဥပမာ —

$$\begin{aligned} 2x + y = 5 \\ x + 3y = 10 \end{aligned}$$

Matrix ပုံစံဖြင့် $A = [[2, 1], [1, 3]]$, $x = [x, y]$, $b = [5, 10]$ ဖြစ်သည်။ ဖြေလျှင် $x = 1$, $y = 3$ ဖြစ်သည် —
စစ်ကြည့်ပါ — $2(1) + 3 = 5$ နှင့် $1 + 3(3) = 10$ နှစ်ခုလုံး မှန်ကန်သည်။

**Gaussian elimination with partial pivoting** သည် ဤစနစ်ကို ဖြေသည့် နည်းလမ်းဖြစ်သည်။ အဆင့်များမှာ —

1. `A` နှင့် `b` ကို augment matrix $[A \mid b]$ အဖြစ် ရေးသည်။
2. **Forward elimination** — column $k = 0 \dots n-1$ တစ်ခုချင်းစီအတွက် ထို column ထဲတွင် (row `k` နှင့် အောက်ရှိ rows များတွင်)
   absolute value အကြီးဆုံးပါသော row ကို **pivot row** အဖြစ် ရွေးပြီး `k`-th row နှင့် လဲသည် (partial pivoting)။
   ပြီးလျှင် `k` row အောက်ရှိ row တစ်ခုချင်းစီအတွက် `factor = M[r][k] / M[k][k]` ကို တွက်ပြီး
   $\text{row}[r] \leftarrow \text{row}[r] - \text{factor} \times \text{row}[k]$ ဖြင့် column `k` ကို 0 ဖြစ်စေသည်။
   ဤအဆင့်ပြီးသည့်အခါ matrix သည် အပေါ်ဘက် တြိဂံ (upper triangular) ဖြစ်လာသည်။
3. **Back substitution** — အောက်ခြေမှ အပေါ်သို့ ပြန်တက်ပြီး
   $x[r] = (M[r][n] - \sum_{c>r} M[r][c] x[c]) / M[r][r]$ ဖြင့် ဖြေသည်။
4. **Residual check** — $A x - b \approx 0$ ဖြစ်ကြောင်း စစ်သည်။

Pivoting သည် အဘယ်ကြောင့် လိုသနည်း။ Pivot ငယ်လျှင် ထို ကိန်းဖြင့် စားသည့်အခါ floating-point error ကြီးထွားနိုင်သည်။
အကြီးဆုံး pivot ကို ရွေးခြင်းဖြင့် error ကို လျော့နည်းစေသည်။ Pivot တစ်ခုခု 0 ဖြစ်နေလျှင် matrix သည် singular ဖြစ်ပြီး
ဖြေရှင်းချက် မရှိ သို့မဟုတ် အဆုံးမရှိ ဖြစ်သည်။ Gaussian elimination ၏ ကုန်ကျစရိတ်သည် $O(n^{3})$ ဖြစ်သည်။
Cramer's rule နှင့် နှိုင်းယှဉ်လျှင် အကြီးမားသော `n` အတွက် များစွာ လျင်မြန်သည်။

**Figure 3 — `Ax = b` ဖြေရှင်းသည့် လုပ်ငန်းစဉ်**

```mermaid
flowchart TD
  S["Ax = b"] --> M["augment [A | b]"]
  M --> P["column k — pivot = largest |M[r][k]|"]
  P --> SW["swap pivot row with row k"]
  SW --> EL["eliminate rows below — factor = M[r][k] / M[k][k]"]
  EL --> EQ{"k < n − 1 ?"}
  EQ -- "yes" --> P
  EQ -- "no" --> BK["back substitution from row n−1 up"]
  BK --> CH["check residual — A x − b ≈ 0"]
```

**ပုံရှင်းလင်းချက် (Figure 3):** Elimination သည် matrix ကို အပေါ်ဘက် တြိဂံ (upper triangular) ပုံစံသို့ ပြောင်းသည့် လုပ်ငန်းစဉ် ဖြစ်သည်။
Column တစ်ခုချင်းစီတွင် pivot ကို ရွေး၊ row ကို လဲ၊ အောက်ရှိ row များ၏ ထို column ကို 0 ဖြစ်စေသည်။ Column အားလုံး
ပြီးသည့်အခါ အပေါ်ဘက် တြိဂံ matrix ရပြီး အောက်ခြေမှ စ၍ တစ်ဆင့်ချင်း ကိန်းတန်ဖိုးများကို ပြန်တွက်သည်။
နောက်ဆုံးတွင် $A x - b$ ၏ residual ကို စစ်၍ အဖြေမှန်ကြောင်း အတည်ပြုသည်။

### Step-by-Step Examples — အဆင့်ဆင့် တွက်ချက်ခြင်း

**ဥပမာ ၁ — Matrix multiplication ကို row × column အလိုက် တွက်ခြင်း**

`A` သည် 2×3 matrix၊ `B` သည် 3×2 matrix ဖြစ်သည် —

```
A = [[1, 2, 3],          B = [[7, 8],
     [4, 5, 6]]               [9, 10],
                              [11, 12]]
```

$C = A B$ ၏ element တစ်ခုချင်းစီကို $C_{ij} = (A$ ၏ row $i) \cdot (B$ ၏ column $j)$ ဖြင့် တွက်သည် —

| နေရာ | Row × Column | တွက်ချက်မှု | ရလဒ် |
|---|---|---|---|
| $C_{11}$ | $[1, 2, 3] \cdot [7, 9, 11]$ | $1\cdot 7 + 2\cdot 9 + 3\cdot 11 = 7 + 18 + 33$ | `58` |
| $C_{12}$ | $[1, 2, 3] \cdot [8, 10, 12]$ | $1\cdot 8 + 2\cdot 10 + 3\cdot 12 = 8 + 20 + 36$ | `64` |
| $C_{21}$ | $[4, 5, 6] \cdot [7, 9, 11]$ | $4\cdot 7 + 5\cdot 9 + 6\cdot 11 = 28 + 45 + 66$ | `139` |
| $C_{22}$ | $[4, 5, 6] \cdot [8, 10, 12]$ | $4\cdot 8 + 5\cdot 10 + 6\cdot 12 = 32 + 50 + 72$ | `154` |

ထို့ကြောင့် $C = [[58, 64], [139, 154]]$ ဖြစ်သည်။ Shape ကို ကြည့်ပါ — $(2\times 3) \times (3\times 2)$ ဖြစ်သဖြင့် အလယ်အကျယ် `3` နှစ်ခု
တူပြီး ရလဒ်သည် $(2\times 2)$ ဖြစ်သည်။

**ဥပမာ ၂ — Projection နှင့် residual ကို ကိန်းများဖြင့် တွက်ခြင်း**

$a = [3, 4]$ ကို $b = [1, 0]$ (x-axis) ပေါ်သို့ projection ချကြည့်ပါ။

1. $a \cdot b = 3\cdot 1 + 4\cdot 0 = 3$
2. $b \cdot b = 1\cdot 1 + 0\cdot 0 = 1$
3. coefficient $= 3 / 1 = 3$
4. $\operatorname{proj}_b(a) = 3 \cdot [1, 0] = [3, 0]$
5. $\text{residual} = a - \operatorname{proj}_b(a) = [3, 4] - [3, 0] = [0, 4]$
6. စစ်ကြည့်ပါ — $\text{residual} \cdot b = 0\cdot 1 + 4\cdot 0 = 0$ (ထောင့်မှန်ကျသည်)

$\operatorname{proj} + \text{residual} = [3, 0] + [0, 4] = [3, 4] = a$ ဖြစ်သဖြင့် `a` ကို အစိတ်အပိုင်း နှစ်ခုအဖြစ် ခွဲထားသည်ကို တွေ့ရသည်။
`residual` ၏ အလျား `4` သည် `a` မှ x-axis သို့ ရှိသော အကွာအဝေး (ထောင့်မှန်အကွာအဝေး) ဖြစ်သည်။

အကယ်၍ $b = [1, 1]$ ဖြစ်လျှင် —

1. $a \cdot b = 3\cdot 1 + 4\cdot 1 = 7$
2. $b \cdot b = 1\cdot 1 + 1\cdot 1 = 2$
3. coefficient $= 7 / 2 = 3.5$
4. $\operatorname{proj}_b(a) = 3.5 \cdot [1, 1] = [3.5, 3.5]$
5. $\text{residual} = [3, 4] - [3.5, 3.5] = [-0.5, 0.5]$
6. $\text{residual} \cdot b = (-0.5)(1) + (0.5)(1) = 0$ (ထောင့်မှန်ကျသည်)

**ဥပမာ ၃ — Determinant နှင့် ဧရိယာ၊ Singular matrix**

$A = [[1.5, 0.5], [0.2, 1.1]]$ အတွက် —

$$\det(A) = 1.5 \times 1.1 - 0.5 \times 0.2 = 1.65 - 0.10 = 1.55$$

ထို့ကြောင့် unit square ၏ ဧရိယာသည် `1.55` ဆ ကြီးလာသည်။ အပေါ်ရှိ ဒုတိယ plate ပုံတွင် ထို parallelogram ကို
မြင်နိုင်သည်။ $\det > 0$ ဖြစ်သဖြင့် လှည့်ပတ်မှုဦးတည်ချက် မပြောင်းပါ။

$B = [[2, 1], [4, 2]]$ အတွက် —

$$\det(B) = 2 \times 2 - 1 \times 4 = 4 - 4 = 0$$

`B` သည် singular ဖြစ်သည်။ Column နှစ်ခုသည် $[2, 4]$ နှင့် $[1, 2]$ ဖြစ်ပြီး $[2, 4] = 2 \cdot [1, 2]$ ဖြစ်သဖြင့်
တစ်ကြောင်းတည်းပေါ် ကျသည်။ Unit square သည် ထို မျဉ်းပေါ်ရှိ line segment တစ်ခုအဖြစ် ကျုံ့သွားသည်။
`B` ၏ kernel ကို ကြည့်လျှင် $B \cdot [1, -2] = [2\cdot 1 + 1\cdot(-2), 4\cdot 1 + 2\cdot(-2)] = [0, 0]$ ဖြစ်သည်။
ဆိုလိုသည်မှာ $[1, -2]$ နှင့် $[0, 0]$ သည် နှစ်ခုလုံး $[0, 0]$ သို့ ရောက်သွားသဖြင့် မူလ input ကို ပြန်ယူ၍ မရတော့ပါ။

$\det < 0$ ဥပမာ — $B = [[1, 0], [0, -1]]$ သည် x-axis ကို မှန်ပြောင်းခြင်း ဖြစ်သည်။ $\det = -1$ ဖြစ်သဖြင့်
ဧရိယာသည် ၁ ဆ အတိုင်း ရှိသော်လည်း orientation ပြောင်းပြန်ဖြစ်သွားသည်။

**ဥပမာ ၄ — Gaussian elimination ဖြင့် ဇာတ်လမ်းအစ၏ ညီမျှခြင်းများကို ဖြေခြင်း**

$3A + 2B = 19$ နှင့် $A + 4B = 22$ ကို augment matrix ဖြင့် ရေးသည် —

```
[ 3   2 | 19 ]
[ 1   4 | 22 ]
```

**Forward elimination** — Column 0 အတွက် $|3| > |1|$ ဖြစ်သဖြင့် row မလဲဘဲ `3` ကို pivot အဖြစ် ယူသည်။
Row 1 (ဒုတိယ row) အတွက် $\text{factor} = 1 / 3$ ဖြစ်သည်။ $\text{row}[1] \leftarrow \text{row}[1] - (1/3) \text{row}[0]$ —

- `A` column: $1 - (1/3)(3) = 0$
- `B` column: $4 - (1/3)(2) = 12/3 - 2/3 = 10/3$
- ညာဘက်: $22 - (1/3)(19) = 66/3 - 19/3 = 47/3$

ရလဒ် —

```
[ 3   2   | 19  ]
[ 0  10/3 | 47/3 ]
```

**Back substitution** — အောက်ဆုံး row မှ —

$(10/3) B = 47/3$ → $B = (47/3) / (10/3) = 47/10 = 4.7$

ပထမ row မှ —

$3A + 2(4.7) = 19$ → $3A = 19 - 9.4 = 9.6$ → $A = 3.2$

စစ်ကြည့်ပြီး residual ကို တွက်သည် — $3(3.2) + 2(4.7) = 9.6 + 9.4 = 19$၊ $3.2 + 4(4.7) = 3.2 + 18.8 = 22$။
Residual $[0, 0]$ ဖြစ်သဖြင့် အဖြေ $A = 3.2$, $B = 4.7$ မှန်ကန်သည်။

**Pivoting လိုအပ်သည့် ဥပမာ** — $0\cdot x + 2y = 4$ နှင့် $x + y = 3$ ကို ကြည့်ပါ။ Augment matrix ၏ ပထမ
row တွင် column 0 ၏ element သည် `0` ဖြစ်သဖြင့် ထို row ကို pivot အဖြစ် သုံး၍ `factor = M[1][0] / 0`
ကို တွက်၍ မရပါ။ Column 0 တွင် $|1| > |0|$ ဖြစ်သော ဒုတိယ row ကို pivot row အဖြစ် ရွေးပြီး row နှစ်ခု လဲလိုက်လျှင်
$[1 1 \mid 3]$ နှင့် $[0 2 \mid 4]$ ရပြီး $y = 2$, $x = 1$ ကို ရှာနိုင်သည်။

**ဥပမာ ၅ — 90° Rotation ဖြင့် length ထိန်းသိမ်းခြင်း**

$R = [[0, -1], [1, 0]]$ ဖြင့် $[1, 0]$ ကို မြှောက်လျှင် $[0, 1]$ ရသည်။ $[0, 1]$ ကို မြှောက်လျှင် $[-1, 0]$ ရသည်။
$[3, 4]$ ကို မြှောက်လျှင် $[0\cdot 3 + (-1)\cdot 4, 1\cdot 3 + 0\cdot 4] = [-4, 3]$ ရသည်။ Norm သည် $\sqrt{9 + 16} = 5$ မှ $\sqrt{16 + 9} = 5$
ဖြစ်နေသဖြင့် မပြောင်းပါ။ $\det = 0\cdot 0 - (-1)\cdot 1 = 1$ ဖြစ်သဖြင့် area လည်း မပြောင်းပါ။

## နည်းလမ်း နှိုင်းယှဉ်ချက်

| နည်းလမ်း | လုပ်ဆောင်ချက် | အားသာချက် | အားနည်းချက် / ကုန်ကျစရိတ် |
|---|---|---|---|
| Cramer's rule — cofactor expansion | determinant များကို cofactor ဖြင့် တွက်၍ ဖြေခြင်း | ဖော်မြူလာ ရိုးရှင်း၊ သင်္ချာတွင် လှပ | အသုံးအချက် $O(n!)$ ကဲ့သို့ ကြီးထွား၊ `n > 3–4` တွင် လက်တွေ့ မသုံးနိုင် |
| Cramer's rule — elimination determinant | determinant တစ်ခုလျှင် $O(n^{3})$၊ determinant $n + 1$ ခု | ဖော်မြူလာ တိကျ၊ ကုန်ကျစရိတ် ရှင်းလင်း | စုစုပေါင်း $O(n^{4})$ — elimination တိုက်ရိုက်ဖြေခြင်းထက် နှေး |
| Gaussian elimination (no pivot) | row operations ဖြင့် triangular ပြောင်းခြင်း | $O(n^{3})$၊ ကုန်ကျစရိတ် နည်း | pivot 0 သို့မဟုတ် ငယ်လျှင် မတည်ငြိမ် |
| Gaussian elimination with partial pivoting | pivot ကို အကြီးဆုံး row မှ ရွေးခြင်း | $O(n^{3})$၊ တည်ငြိမ်မှု များစွာ ကောင်း | row လဲခြင်း အနည်းငယ် ပိုလုပ်ရ |
| Matrix inverse $x = A^{-1} b$ | $A^{-1}$ ကို တွက်၍ မြှောက်ခြင်း | သဘောတရား ရှင်းလင်း | $O(n^{3})$ သို့သော် constant ကြီး၊ error များ၊ လက်တွေ့တွင် မသုံးသင့် |

မှတ်ချက် — အထက်ပါ ကုန်ကျစရိတ်များသည် asymptotic ခန့်မှန်းချက်များ ဖြစ်သည်။ တွက်ချက်မှု အရေအတွက်၊
implementation နှင့် sparsity ပေါ်မူတည်၍ ကွာခြားနိုင်သည်။ `det` ကို cofactor ဖြင့် တွက်သည့် ကုန်ကျစရိတ်နှင့်
elimination ဖြင့် တွက်သည့် ကုန်ကျစရိတ်ကို ခွဲခြားသတ်မှတ်ရမည်။

## AI နှင့် ဆက်စပ်မှု (AI Connection)

**Linear layer — $y = Wx + b$** — Neural network ၏ layer တစ်ခုကို $y = Wx + b$ ဟု ရေးသည်။
`W` သည် weight matrix၊ `x` သည် input vector၊ `b` သည် bias vector ဖြစ်သည်။ Shape များမှာ —

- $x \in \mathbb{R}^{n}$ — input feature `n` ခု
- $W \in \mathbb{R}^{m \times n}$ — output `m` ခုအတွက် weight $m \times n$ matrix
- $b \in \mathbb{R}^{m}$ — output တစ်ခုစီအတွက် bias
- $y \in \mathbb{R}^{m}$ — output `m` ခု

Neuron တစ်ခုချင်းစီသည် $y_i = \sum_j W_{ij} x_j + b_i = (W$ ၏ row $i) \cdot x + b_i$ ဖြစ်သည်။ ဆိုလိုသည်မှာ
neuron တစ်ခုစီသည် input vector နှင့် weight vector ၏ dot product ကို တွက်ပြီး bias ကို ပေါင်းခြင်း ဖြစ်သည်။
`Wx` သည် input ကို Vector Space ထဲတွင် ရွှေ့ခြင်း၊ `+ b` သည် ရွှေ့ပြီးနေရာမှ ထပ်ရွှေ့ခြင်း (shift) ဖြစ်သည်။
Nonlinear activation function မပါလျှင် layer များစွာ ဆက်သည်မှာ $W_{2}(W_{1}x) = (W_{2}W_{1})x$ ဖြစ်သဖြင့် layer တစ်ခုတည်းနှင့်
တူသွားမည် — ထို့ကြောင့် activation function ကို ထည့်ရသည်။

ဥပမာ — $W = [[2, 1], [0, 3]]$, $x = [1, 2]$, $b = [0.5, -1]$ ဖြစ်လျှင်

- $y_{1} = 2\cdot 1 + 1\cdot 2 + 0.5 = 4.5$
- $y_{2} = 0\cdot 1 + 3\cdot 2 - 1 = 5.0$

neuron ၁ ၏ weight များသည် $(2, 1)$ ဖြစ်သဖြင့် input ၁ က neuron ၁ အပေါ် ၂ ဆ အလေးချိန်၊ input ၂ က ၁ ဆ
အလေးချိန် သက်ရောက်သည်။ neuron ၂ ၏ weight များသည် $(0, 3)$ ဖြစ်သဖြင့် input ၂ တစ်ခုတည်းကိုသာ ကြည့်သည်။
Training သည် ထို `W` နှင့် `b` ၏ ကိန်းများကို data နှင့် ကိုက်ညီသည့်အထိ ပြောင်းသည့် လုပ်ငန်းစဉ် ဖြစ်သည်။
Weight matrix တစ်ခုလုံးကို မြင်လျှင် layer သည် Vector Space တစ်ခုကို အခြား Vector Space တစ်ခုသို့
ပြောင်းပေးသည့် transformation တစ်ခု ဖြစ်သည်။

**Embedding နှင့် similarity** — စာလုံးတစ်လုံးကို vector $e \in \mathbb{R}^{d}$ အဖြစ် ဖော်ပြသည်။ စာလုံးနှစ်လုံး၏
အဓိပ္ပာယ် ဘယ်လောက် နီးစပ်သည်ကို $e_{1} \cdot e_{2}$ သို့မဟုတ် $\cos \theta = (e_{1} \cdot e_{2}) / (\Vert e_{1}\Vert \Vert e_{2}\Vert)$ ဖြင့် တိုင်းတာသည်။
Dot product နှင့် projection ကို နားလည်ခြင်းသည် embedding space ထဲတွင် "ဘယ်လမ်းကို ဦးတည်သည်"၊
"ဘယ်လောက် ဆင်တူသည်" ကို ဖတ်နိုင်ခြင်း ဖြစ်သည်။ Retrieval-augmented generation တွင် query vector နှင့်
document vector များ၏ similarity ကို တွက်၍ အနီးဆုံး document များကို ရွေးသည်။

**Transformer attention** — Transformer ၏ attention တွက်ချက်မှုသည် matrix မြှောက်ခြင်းဖြင့် လုပ်သည်။
Input `X` မှ $Q = X W_Q$, $K = X W_K$, $V = X W_V$ ကို ရသည်။ ထို့နောက် —

$$\begin{aligned} \text{Scores} = Q K^{T} / \sqrt{d_k} \\ \text{Attention} = \operatorname{softmax}(\text{Scores}) V \end{aligned}$$

$Q K^{T}$ ၏ element တစ်ခုချင်းစီသည် query တစ်ခုနှင့် key တစ်ခု၏ dot product ဖြစ်သဖြင့် "ဘယ်လောက် လိုက်ဖက်သလဲ"
ကို တိုင်းတာသည်။ `softmax` သည် ထို score များကို weight များအဖြစ် (ပေါင်းလျှင် 1) ပြောင်းသည်။
`Attention` သည် `V` များကို ထို weight များဖြင့် ပေါင်းစပ်ခြင်း ဖြစ်သည်။ Multi-head attention တွင် head တစ်ခုချင်းစီသည်
`W_Q`, `W_K`, `W_V` ဖြင့် Vector Space ၏ မတူညီသော subspace များသို့ projection ချပြီး မတူညီသော ဆက်စပ်မှုများကို
ဖမ်းယူသည်။ $d_k$ ဖြင့် စားခြင်းသည် dot product ၏ ပမာဏ ကြီးလာ၍ softmax မတည်ငြိမ်ခြင်းကို ကာကွယ်ရန် ဖြစ်သည်။

**Training၊ rank နှင့် inverse** — Backpropagation တွင် gradient များကို matrix မြှောက်ခြင်းဖြင့် တွက်သည် —
$\partial L/\partial x = W^{T} \partial L/\partial y$ ဖြစ်သည်။ Linear regression ၏ normal equation $(X^{T}X) w = X^{T} y$ သည် $Ax = b$ ပုံစံပင်
ဖြစ်သည်။ Feature များ collinear ဖြစ်လျှင် $X^{T}X$ သည် singular ဖြစ်ပြီး inverse မရှိတော့ပါ — ထို အခြေအနေကို
multicollinearity ဟုခေါ်ပြီး regularization ဖြင့် ဖြေရှင်းသည်။ $\det \approx 0$ ဖြစ်သော weight matrix သည်
information ကို ဆုံးရှုံးစေသဖြင့် network ၏ သင်ယူနိုင်စွမ်းကို ကန့်သတ်သည်။ ထို့ကြောင့် determinant၊ rank၊
condition number တို့သည် neural network ၏ တည်ငြိမ်မှုကို နားလည်ရန် အရေးကြီးသည်။

**Figure 4 — Linear layer နှင့် attention ၏ matrix တွက်ချက်မှု**

```mermaid
flowchart LR
  X["input x (n)"] --> W["W x + b — matrix multiply"]
  W --> A["activation — nonlinear"]
  A --> Y["output y (m)"]
  X --> Q["Q = X W_Q"]
  X --> K["K = X W_K"]
  X --> V["V = X W_V"]
  Q --> S["scores = Q Kᵀ / √d_k"]
  K --> S
  S --> SM["softmax — weights"]
  SM --> O["attention = weights · V"]
  V --> O
```

**ပုံရှင်းလင်းချက် (Figure 4):** ပုံ၏ အပေါ်ဘက်လမ်းကြောင်းသည် သာမန် linear layer တစ်ခု ဖြစ်သည် — input vector ကို
weight matrix နှင့် မြှောက်၍ bias ပေါင်းပြီး nonlinear activation ဖြတ်သည်။ အောက်ဘက်လမ်းကြောင်းသည်
Transformer ၏ attention ဖြစ်သည် — input တစ်ခုတည်းမှ `Q`, `K`, `V` matrix သုံးခုကို ထုတ်ပြီး query-key dot product ဖြင့်
score တွက်၊ softmax ဖြင့် weight ပြောင်း၊ `V` ကို ပေါင်းစပ်သည်။ နှစ်ခုလုံးသည် matrix မြှောက်ခြင်းဖြင့်
အဓိပ္ပာယ်ဖွင့်ဆိုနိုင်သဖြင့် matrix operation များကို နားလည်ခြင်းသည် AI ၏ အခြေခံ ဖြစ်သည်။

## လက်တွေ့ဥပမာ — Python Implementation

အောက်ပါ snippet သည် vector norm၊ linear layer $y = Wx + b$ နှင့် Gaussian elimination ကို
Python standard library ဖြင့် တွက်ပြသည်။

```python
import math

v = [3.0, 4.0]
print("norm =", math.hypot(*v))

W = [[2.0, 1.0], [0.0, 3.0]]
x = [1.0, 2.0]
b = [0.5, -1.0]
y = [sum(W[i][j] * x[j] for j in range(2)) + b[i] for i in range(2)]
print("y =", y)

def solve(A, b):
    n = len(A)
    M = [row[:] + [b[i]] for i, row in enumerate(A)]
    for k in range(n):
        p = max(range(k, n), key=lambda r: abs(M[r][k]))
        M[k], M[p] = M[p], M[k]
        for r in range(k + 1, n):
            f = M[r][k] / M[k][k]
            for c in range(k, n + 1):
                M[r][c] -= f * M[k][c]
    x = [0.0] * n
    for r in range(n - 1, -1, -1):
        x[r] = (M[r][n] - sum(M[r][c] * x[c] for c in range(r + 1, n))) / M[r][r]
    return x

A = [[3.0, 2.0], [1.0, 4.0]]
rhs = [19.0, 22.0]
sol = solve(A, rhs)
print("A =", round(sol[0], 10), " B =", sol[1])
print("residual =", [round(sum(A[i][j] * sol[j] for j in range(2)) - rhs[i], 12) for i in range(2)])
```

Run ရလဒ် —

```
norm = 5.0
y = [4.5, 5.0]
A = 3.2  B = 4.7
residual = [0.0, 0.0]
```

လိုင်းတိုင်း၏ တာဝန် — `math.hypot(3, 4)` သည် $\sqrt{3^{2} + 4^{2}} = 5$ ကို တွက်သည်။ `W` သည် 2×2 weight matrix၊
`x` သည် input vector၊ `b` သည် bias ဖြစ်သည်။ List comprehension သည် row တစ်ခုချင်းစီအတွက် $\sum_j W[i][j] x[j]$
ကို တွက်ပြီး `b[i]` ကို ပေါင်းသည်။ ရလဒ်သည် $y = Wx + b$ — neural layer တစ်ခု၏ အတိအကျ တွက်ချက်မှု ဖြစ်သည်။
$y[0] = 2\times 1 + 1\times 2 + 0.5 = 4.5$ ဖြစ်ပြီး $y[1] = 0\times 1 + 3\times 2 - 1 = 5.0$ ဖြစ်သည်။

`solve(A, rhs)` သည် Gaussian elimination with partial pivoting ကို implement လုပ်ထားသည်။
`for k in range(n)` သည် column တစ်ခုချင်းစီအတွက် pivot row ကို `max(..., key=abs)` ဖြင့် ရွေးပြီး row ကို လဲသည်။
`f = M[r][k] / M[k][k]` ဖြင့် factor တွက်၍ `M[r][c] -= f * M[k][c]` ဖြင့် အောက်ရှိ row များကို ဖယ်ထုတ်သည်။
`for r in range(n - 1, -1, -1)` သည် back substitution ဖြစ်သည်။ ဇာတ်လမ်းအစ၏ $3A + 2B = 19$, $A + 4B = 22$ အတွက်
ရလဒ် $A = 3.2$, $B = 4.7$ ဖြစ်ပြီး residual သည် $[0.0, 0.0]$ ဖြစ်သည်။

## သတိထားရမည့်အချက်များ

- **Shape ကို အရင်စစ်ပါ** — `A` ၏ column အရေအတွက်နှင့် `B` ၏ row အရေအတွက် တူရမည်။ မတူလျှင် matrix multiplication
  မလုပ်နိုင်ပါ။
- **Matrix multiplication သည် commutative မဟုတ်ပါ** — `AB` နှင့် `BA` သည် များသောအားဖြင့် မတူပါ။
- **Row vector နှင့် column vector** — သင်္ချာတွင် vector ကို column အဖြစ် သတ်မှတ်လေ့ရှိသည်။ `Wx` တွင် `x` သည် column
  vector ဖြစ်ပြီး `W` ၏ column အရေအတွက်နှင့် `x` ၏ အရေအတွက် တူရမည်။
- **$\det \approx 0$ ကို သတိထားပါ** — determinant သည် တိကျစွာ 0 မဟုတ်ဘဲ 10⁻¹² ကဲ့သို့ ငယ်နေလျှင်လည်း matrix သည်
  singular နီးပါး ဖြစ်ပြီး ဖြေရှင်းချက် မတည်ငြိမ်ပါ။
- **Inverse ကို လက်တွေ့တွင် မတွက်ပါ** — $x = A^{-1} b$ ဟု သင်္ချာတွင် ရေးသော်လည်း code တွင် `solve(A, b)`
  (elimination) ကို သုံးသည်။ $A^{-1}$ တွက်ခြင်းသည် ပိုနှေးပြီး error ပိုများသည်။
- **Cramer's rule ၏ ကုန်ကျစရိတ်ကို Algorithm နှင့် တွဲပြီး ပြောပါ** — determinant ကို cofactor expansion ဖြင့်
  တွက်လျှင် $O(n!)$ ဖြစ်ပြီး elimination ဖြင့် တွက်လျှင် $O(n^{3})$ ဖြစ်သည်။ ထို့ကြောင့် Cramer's rule ကို
  "အမြဲ $O(n!)$" ဟု မပြောသင့်ပါ။
- **Floating-point ကိန်းများကို `==` ဖြင့် မနှိုင်းယှဉ်ပါ** — `abs(a - b) < 1e-9` ကဲ့သို့ tolerance ဖြင့် စစ်ပါ။
- **Matrix ကို list of lists အဖြစ် ရေးပြီး `A[i][j]` ကို i = row, j = column အဖြစ် မှတ်ပါ။**
- **Projection နှင့် prediction ကို မရောထွေးပါ** — ဤ module ၏ projection သည် vector ကို အခြား vector ပေါ်သို့
  ထောင့်မှန်အရိပ်ချခြင်း ဖြစ်သည်။ Machine learning ၏ "prediction" နှင့် မတူပါ။

## မိမိကိုယ်ကို စစ်ဆေးခြင်း — Knowledge Check

**မေးခွန်း ၁။** $a = [1, 2]$ နှင့် $b = [3, 4]$ အတွက် dot product နှင့် $\cos \theta$ ကို ရှာပါ။ Vector နှစ်ခု ဦးတည်ချက်
မည်မျှ နီးစပ်သနည်း။
**အဖြေ။** $a \cdot b = 1\cdot 3 + 2\cdot 4 = 11$ ဖြစ်သည်။ Norm များမှာ $\Vert a\Vert = \sqrt{5} \approx 2.2361$, $\Vert b\Vert = 5$ ဖြစ်သဖြင့်
$\cos \theta = 11 / (5\sqrt{5}) = 0.9838699101$ ဖြစ်သည်။ $\theta \approx 10.3048^\circ$ ဖြစ်သဖြင့် ဦးတည်ချက် နီးစပ်သည် —
dot product သည် အပေါင်းဖြစ်ပြီး norm များ၏ ရလဒ်နှင့် နီးသည်။

**မေးခွန်း ၂။** $a = [3, 4]$ ကို $b = [1, 0]$ ပေါ်သို့ projection ချပြီး residual ကို ရှာပါ။ Residual သည် `b` နှင့်
ထောင့်မှန်ကျကြောင်း စစ်ပါ။
**အဖြေ။** $a \cdot b = 3$, $b \cdot b = 1$ ဖြစ်သဖြင့် $\operatorname{proj}_b(a) = 3 [1, 0] = [3, 0]$ ဖြစ်သည်။
$\text{residual} = [3, 4] - [3, 0] = [0, 4]$ ဖြစ်သည်။ $\text{residual} \cdot b = 0\cdot 1 + 4\cdot 0 = 0$ ဖြစ်သဖြင့် ထောင့်မှန်ကျသည်။
Residual ၏ အလျား `4` သည် `a` မှ x-axis သို့ ရှိသော အကွာအဝေး ဖြစ်သည်။

**မေးခွန်း ၃။** $A = [[1.5, 0.5], [0.2, 1.1]]$ ၏ determinant သည် မည်မျှနည်း။ $B = [[2, 1], [4, 2]]$ သည် singular
ဖြစ်ကြောင်းနှင့် ထို အခြေအနေတွင် information မည်သို့ ဆုံးရှုံးသွားသည်ကို ရှင်းပြပါ။
**အဖြေ။** $\det(A) = 1.5 \times 1.1 - 0.5 \times 0.2 = 1.65 - 0.10 = 1.55$ ဖြစ်သည်။ Unit square ၏ ဧရိယာသည် `1.55` ဆ
ကြီးလာသည်။ $\det(B) = 2 \times 2 - 1 \times 4 = 0$ ဖြစ်သဖြင့် `B` သည် singular ဖြစ်သည်။ Column နှစ်ခုသည် တစ်ကြောင်းတည်းပေါ်
ကျသဖြင့် unit square သည် line segment တစ်ခုအဖြစ် ကျုံ့သွားသည်။ $B [1, -2] = [0, 0] = B [0, 0]$ ဖြစ်သဖြင့်
input နှစ်ခုသည် output တစ်ခုတည်းသို့ ရောက်သွားပြီး မူလ input ကို ပြန်လည်ရယူ၍မရအောင် ဆုံးရှုံးစေသည်။

**မေးခွန်း ၄။** $Ax = b$ တွင် partial pivoting ကို အဘယ်ကြောင့် သုံးသနည်း။ Gaussian elimination နှင့် Cramer's rule
ကုန်ကျစရိတ်ကို နှိုင်းယှဉ်ပါ။
**အဖြေ။** Pivot ငယ်လျှင် ထို ကိန်းဖြင့် စားသည့်အခါ floating-point error ကြီးထွားနိုင်သဖြင့် ဖြစ်သည်။ Column ထဲတွင်
absolute value အကြီးဆုံး row ကို pivot အဖြစ် ရွေးခြင်းဖြင့် ထို error ကို လျော့နည်းစေသည်။ Gaussian elimination သည်
$O(n^{3})$ ဖြစ်သည်။ Cramer's rule သည် determinant $n + 1$ ခု လိုသဖြင့် cofactor expansion ဖြင့် တွက်လျှင်
$O(n!)$ ကဲ့သို့ ကြီးထွားပြီး elimination ဖြင့် determinant တွက်လျှင် $O(n^{4})$ ဖြစ်သည် — ထို့ကြောင့် အကြီးမားသော `n`
အတွက် Gaussian elimination ကို သုံးသည်။

## Technical review notes

- သမိုင်းအချက်များ — Nine Chapters ၏ "Fang Cheng" အခန်းကို c. 200 BCE – 2nd c. CE အဖြစ် ဖော်ပြထားသည်။ Cramer's rule
  1750၊ Maclaurin ၏ အလားတူ ရလဒ် 1748၊ Gauss "Theoria Motus" 1809၊ Sylvester ၏ "matrix" 1850၊ Cayley ၏ memoir 1858၊
  Heisenberg ၏ matrix mechanics 1925၊ McCulloch & Pitts 1943၊ Rosenblatt 1958 နှင့် Transformer 2017 တို့ကို
  စစ်ဆေးထားသည်။ "Gaussian elimination" အမည်သည် Gauss ၏ အမည်မှ လာသော်လည်း နည်းသည် ရှေးကျကြောင်း
  သင်္ချာသမိုင်းတွင် အသိအမှတ်ပြုထားသည်။
- Cramer's rule ၏ ကုန်ကျစရိတ်ကို ပြင်ထားသည် — cofactor expansion ဖြင့် $O(n!)$၊ elimination ဖြင့် determinant
  တစ်ခုလျှင် $O(n^{3})$ ဖြစ်သဖြင့် Cramer's rule တစ်ခုလုံးသည် $O(n^{4})$ ဖြစ်သည်။ "Cramer's rule = $O(n!)$" ဟု
  တစ်ထပ်တည်း မရေးတော့ပါ။
- ဝေါဟာရများကို သတ်မှတ်ချက်နှင့်အညီ ပြင်ထားသည် — "အာကာသ" → "Vector Space (သင်္ချာဆိုင်ရာ Space)"၊
  "ကိန်းဂဏန်းများ" → "ကိန်းများ"၊ "ဉာဏ်ရည်" → "ဉာဏ်ရည်တု (Artificial Intelligence)"၊ "အလေး" → "Weight"၊
  "ပြောင်းပြန်ယူခြင်း" → "Inverse ရှာဖွေခြင်း"၊ "ညီမျှခြင်း စနစ်" → "System of Linear Equations"၊
  "ထောင့်မှန်ကျ ချခြင်း" → "Projection (ထောင့်မှန်အရိပ်ချခြင်း)" စသည်တို့ ဖြစ်သည်။
- သင်ခန်းစာကို Introduction → Intuitive Explanation → Visual Explanation → Mathematical Foundation →
  Step-by-Step Examples → AI Connection → Python Implementation → Knowledge Check အစဉ်ဖြင့် ပြန်ဖွဲ့ထားသည်။
  Formula၊ variable နှင့် code မူရင်းများကို မပြောင်းထားပါ။
- $A = [[1.5, 0.5], [0.2, 1.1]]$ ၏ det = $1.5 \times 1.1 - 0.5 \times 0.2 = 1.65 - 0.10 = 1.55$ ကို တွက်စစ်ထားသည်။
  $B = [[2, 1], [4, 2]]$ ၏ det = `0` နှင့် kernel $[1, -2]$ ကို တွက်စစ်ထားသည်။
- Demo output နှင့် lab output များသည် `python3` ဖြင့် run ၍ ရသည့် တကယ် ရလဒ်များ ဖြစ်သည်။
- Source lessons 01, 02, 03, 17 ၏ ရည်ရွယ်ချက်များနှင့် ကိုက်ညီကြောင်း စစ်ဆေးထားသည်။ Source တွင် ထည့်ထားသည့် code
  (Julia, TypeScript မူကွဲများ) ကို ဤ course တွင် Python standard library ဖြင့်သာ ပြန်ရေးထားသည်။
