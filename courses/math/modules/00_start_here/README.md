# Module 00 — Start Here: သင်္ချာ၏ ဘာသာစကား

> Source lesson မပါ — ဤ module သည် နောက်ပိုင်း module များအတွက် လိုအပ်သည့် သင်္ကေတနှင့် Python အခြေခံကို ဖြည့်ပေးသည်။
> အခြေခံ။ Lab — ၄ exercise။

![notation map](../../images/ch00_notation_map.svg)

*Figure — နောက်ပိုင်း module များတွင် ထပ်ခါထပ်ခါ တွေ့ရမည့် သင်္ကေတ ၆ ခု။*

## ရည်ရွယ်ချက်

Machine learning စာရွက်စာတမ်းများတွင် မြင်ရသည့် $\sum$, `log`, $\partial$, $\in$, $\mathbb{R}^{n}$, `f(x)` စသည့် သင်္ကေတများကို
တစ်ခုချင်း ဖတ်တတ်စေရန် ဖြစ်သည်။ ထို့အပြင် lab များတွင် သုံးမည့် Python အခြေခံ (function၊ list၊
list comprehension၊ `assert`) ကို လေ့ကျင့်စေသည်။ နောက်ဆုံးတွင် ထို သင်္ကေတများသည် Neural Network ၏
loss နှင့် gradient တွင် မည်သို့ ပေါ်လာသည်ကို ချိတ်ဆက်နားလည်စေရန် ဖြစ်သည်။ ဤ module သည် သင်္ချာ
မထိတွေ့ထားသည်ဟု ခံစားရသူအတွက် အစပြုရာ ဖြစ်သည်။

## လိုအပ်ချက် (Prerequisites)

- ကိန်း ပေါင်း၊ နုတ်၊ မြှောက်၊ စား နှင့် ပါဝါ (power) ကို သိရုံ
- Python 3.10+ တွင် `python3 modules/00_start_here/lab.py` ကို run နိုင်ရုံ
- Programming အတွေ့အကြုံ မလိုပါ — code ကို လိုင်းတိုင်း ရှင်းပြထားသည်

## သင်ခန်းစာ ဖတ်ပုံ (8 parts)

`explanation.md` ကို အောက်ပါအစဉ်အတိုင်း ဖတ်ရမည် —

1. **Introduction** — ဇာတ်လမ်းနှင့် ရည်ရွယ်ချက် (`## ဇာတ်လမ်းအစ`, `## သမိုင်းနောက်ခံ`)
2. **Intuitive Explanation** — နေ့စဉ်ဘဝ ဥပမာဖြင့် သင်္ကေတများကို နားလည်ခြင်း (`### Intuitive Explanation`)
3. **Visual Explanation** — plate ပုံနှင့် Mermaid figure များ (`### Visual Explanation`)
4. **Mathematical Foundation** — variable၊ function၊ $\sum$၊ `log`၊ set၊ vector၊ matrix (`### Mathematical Foundation`)
5. **Step-by-Step Examples** — ဥပမာ ၄ ခုကို အဆင့်ဆင့် တွက်ချက်ခြင်း (`### Step-by-Step Examples`)
6. **AI Connection** — loss၊ gradient နှင့် training loop (`## AI နှင့် ဆက်စပ်မှု (AI Connection)`)
7. **Python Implementation** — run နိုင်သော code နှင့် ရလဒ် (`## လက်တွေ့ဥပမာ — Python Implementation`)
8. **Knowledge Check** — မေးခွန်း ၄ ခု (`## မိမိကိုယ်ကို စစ်ဆေးခြင်း — Knowledge Check`)

## အကြောင်းအရာ စာရင်း

| အစဉ် | အကြောင်းအရာ | အကျဉ်းချုပ် |
|---|---|---|
| 1 | Variable နှင့် function | $f(x) = 2x + 1$ — input၊ output၊ function table |
| 2 | Graph နှင့် slope | slope = x တစ်ယူနစ် တိုးလျှင် y မည်မျှ တိုးသည် |
| 3 | $\sum$ notation | index၊ limit၊ $\sum_{i=1}^{n} x_i$ ကို လက်တွေ့တွက်ချက်ခြင်း |
| 4 | `log` နှင့် `exp` | base 2 နှင့် base e၊ ထုတ်ကုန်ကို ပေါင်းခြင်းသို့ ပြောင်းခြင်း |
| 5 | Set၊ vector၊ matrix | $\in$, $\cup$, $\cap$, list နှင့် list of lists |
| 6 | Formula ကို စာဖြင့်ဖတ်ခြင်း | $L = -\sum y \log \hat{y}$ ကို စကားလုံးဖြင့် ဖတ်ခြင်း |
| 7 | Python အခြေခံ | `def`, `for`, list comprehension, `assert` |
| 8 | AI Connection | $z = Wx + b$၊ $\hat{y} = \operatorname{softmax}(z)$၊ `L`၊ gradient နှင့် training loop |

## Exercise ၄ ခု

| # | Exercise | တစ်လိုင်း ရည်ရွယ်ချက် |
|---|---|---|
| 1 | `sigma_sum` | $\sum_{i=1}^{n} i$ ကို loop ဖြင့်တွက်၍ $n(n+1)/2$ နှင့် တိုက်စစ်ခြင်း |
| 2 | `function_and_graph` | function table မှ slope နှင့် y-intercept ကို ရှာခြင်း |
| 3 | `log_and_exp` | $\log_{2} 8 = 3$၊ $\log(ab) = \log a + \log b$၊ $\exp(\log x) = x$ စစ်ခြင်း |
| 4 | `python_lists` | list comprehension ကို `for` loop နှင့် နှိုင်းယှဉ်ခြင်း |

Exercise ဖော်ပြချက် အပြည့်အစုံသည် `explanation.md`၊ `exercise.md`၊ `solution.md` တို့တွင် ရှိသည်။

## ဖိုင်စာရင်း

| ဖိုင် | အလုပ်တာဝန် |
|---|---|
| `README.md` | ဤဖိုင် — ရည်ရွယ်ချက်၊ လိုအပ်ချက်၊ အကြောင်းအရာ၊ exercise စာရင်း |
| `explanation.md` | အဓိက သင်ခန်းစာ — 8-part အစဉ်အလိုက် ဇာတ်လမ်း၊ သမိုင်း၊ သင်္ကေတများ၊ ဥပမာ၊ AI connection၊ self-check |
| `exercise.md` | Exercise ၄ ခု — လိုအပ်ချက်၊ အဆင့်များ၊ အရိပ်အမြွက်၊ အောင်မြင်မှု စစ်နည်း |
| `solution.md` | Exercise ၄ ခု၏ အဖြေ (တကယ် run ရလဒ်နှင့်တကွ) |
| `lab.py` | Offline lab — `exercise_1()` မှ `exercise_4()` အထိ |

## Lab ကို run ခြင်း

```bash
python3 modules/00_start_here/lab.py
python3 run_all_labs.py --module 00 --verbose
```

## လေ့ကျင့်ခန်း lab များ (deck)

လေ့ကျင့်ခန်း → အဖြေ → quiz ကို ပေါင်းထားသည့် lab များကို `/labs/` စာမျက်နှာတွင် module အလိုက် စုစည်းထားသည် —
lab တစ်ခုချင်း **Run** နှိပ်၍ browser ထဲတွင် ချက်ချင်း run နိုင်သည် (Python မလိုပါ)။

## အရေးကြီး

ဤ course ၏ သမိုင်းအချက်များနှင့် သင်္ချာဖော်ပြချက်များကို စစ်ဆေးထားသည်။ သို့သော် library version နှင့် API များသည်
ပြောင်းလဲနိုင်သဖြင့် run မီ မိမိ version ၏ official documentation ကို စစ်ပါ။
