# Module 00 — Course မိတ်ဆက်နှင့် ပြင်ဆင်မှု

ဤ module သည် **JavaScript Foundations: From Zero to MCP-Ready** (မြန်မာ — JavaScript အခြေခံ — သုညမှ MCP အဆင့်သို့) ၏ အဖွင့်အခန်း ဖြစ်သည်။ MCP Full Course: Build AI Apps with TypeScript ကို မတက်မီ လိုအပ်သည့် JavaScript အခြေခံကို ဤ course တွင် တည်ဆောက်မည်။ ဤ module တွင် course ၏ ပုံစံ၊ သင်ယူမည့် အကြောင်းအရာများ၊ MCP နှင့် ချိတ်ဆက်ပုံ၊ လိုအပ်သည့် tool များနှင့် source code ပြင်ဆင်နည်းကို လေ့လာရမည်။

## ရည်ရွယ်ချက်

- Course ၏ module ၆ ခု၊ သင်ခန်းစာ ၃၀ ခု၏ ဖွဲ့စည်းပုံကို သိရန်။
- JavaScript အခြေခံမှ TypeScript/MCP အထိ သင်ယူမှု လမ်းကြောင်းကို နားလည်ရန်။
- MCP (Model Context Protocol) ၏ အခန်းကဏ္ဍနှင့် ဤ course ၏ ဆက်စပ်မှုကို သိရန်။
- Node v26.10.0 နှင့် Python 3.12 environment ကို စစ်ဆေးတတ်ရန်။
- Repo ၏ ဖိုင်ဖွဲ့စည်းပုံနှင့် code run နည်းကို သိရန်။

## Prerequisite

Programming အခြေခံ (variable, function, loop) သိထားရမည်။ JavaScript ကို မသိသေးသူအတွက် ဤ course သည် သုညမှ စတင်ရန် ရည်ရွယ်သည်။ Node.js (v18 အထက် — ဤ course တွင် v26.10.0) နှင့် Python 3.12 ထည့်သွင်းထားရမည်။

## အကြောင်းအရာ စာရင်း (00.1–00.5)

1. 00.1 Course Overview — module ၆ ခု၊ lesson ၃၀ ခု၊ exercise ၂၄ ခု၊ lab ၆ ခု
2. 00.2 What You Will Learn — module တစ်ခုစီ၏ သင်ယူမှု ရလဒ်များ
3. 00.3 MCP နှင့် ချိတ်ဆက်ပုံ — JavaScript မှ TypeScript/MCP အထိ တံတား
4. 00.4 Tools and Technologies — Node, Python, terminal, editor
5. 00.5 Source Code Setup — repo ဖွဲ့စည်းပုံ၊ package.json၊ run နည်း

## Exercise ၄ ခု၏ ရည်ရွယ်ချက်

1. **Exercise 1** — course ၏ inventory (module/lesson/exercise/lab အရေအတွက်) ကို တွက်ချက်စစ်ခြင်း။
2. **Exercise 2** — prerequisite dependency အလိုက် သင်ယူမှု အစဉ်ကို ဖြေရှင်းခြင်း။
3. **Exercise 3** — Node version နှင့် built-in API လိုအပ်ချက်များကို စစ်ခြင်း။
4. **Exercise 4** — package.json (`type: module`, dependency မလို) နှင့် code ဖွဲ့စည်းပုံကို စစ်ခြင်း။

## ဖိုင်စာရင်း

| ဖိုင် | တာဝန် |
|---|---|
| `README.md` | ဤဖိုင် — module မိတ်ဆက် |
| `explanation.md` | 8-part သင်ခန်းစာ |
| `exercise.md` | Exercise ၄ ခု |
| `solution.md` | အဖြေ ၄ ခု — တကယ် run ရလဒ်များ |
| `lab.py` | Offline Python lab (stdlib သာ) |
| `vocabulary.md` | Technical term များ |
| `quiz.md` | MCQ မေးခွန်း ၆ ခု |
| `check_environment.js` | Node environment စစ်သည့် script (module root တွင်) |

Module 00 တွင် `code/` folder မလိုပါ — `check_environment.js` သည် module root တွင် ရှိပြီး repo root မှ `node modules/00_getting_started/check_environment.js` ဖြင့် run နိုင်သည်။

## Lab ကို run ခြင်း

```bash
cd /home/aungaung/Documents/JavaScript-Foundations-course
python3 modules/00_getting_started/lab.py
```

ရလဒ်သည် `[OK] exercise_N` လိုင်း ၄ ခုနှင့် `[PASS] All 4/4 exercises passed successfully.` ဖြင့် ဆုံးရမည်။ Network မလိုပါ။

Environment စစ်ရန် —

```bash
export PATH="$HOME/.asdf/shims:$PATH"
node modules/00_getting_started/check_environment.js
```

`ENV-OK` ပေါ်လာလျှင် environment အဆင်သင့် ဖြစ်သည်။

ဤ course ၏ သမိုင်းအချက်များနှင့် နည်းပညာဖော်ပြချက်များကို စစ်ဆေးထားသည်။ သို့သော် library version နှင့် API များသည် ပြောင်းလဲနိုင်သဖြင့် run မီ မိမိ version ၏ official documentation ကို စစ်ပါ။
