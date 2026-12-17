# Module 00 — Getting Started: course မိတ်ဆက်

ဤ module သည် **MCP Full Course: Build AI Apps with TypeScript** (မြန်မာ — MCP အပြည့်အစုံ သင်တန်း — TypeScript ဖြင့် AI App များ တည်ဆောက်ခြင်း) ၏ အဖွင့်အခန်း ဖြစ်သည်။ MCP (Model Context Protocol) ဆိုသည်မှာ အဘယ်အရာနည်း၊ ဤ course တွင် မည်သည့်အစဉ်ဖြင့် သင်ယူမည်နည်း၊ မည်သည့် project များ တည်ဆောက်မည်နည်း၊ မည်သည့် tool များ လိုအပ်မည်နည်း — ဤမေးခွန်းများကို ဖြေဆိုသည့် အခန်း ဖြစ်သည်။

## ရည်ရွယ်ချက်

- Course ၏ module ၉ ခုနှင့် ၎င်းတို့၏ dependency အစဉ်ကို နားလည်ရန်။
- Project ၃ ခု (Calculator, Secure Notes, Bookfinder) ၏ ရည်ရွယ်ချက်ကို သိရန်။
- Version pin များနှင့် environment setup ကို စစ်ဆေးတတ်ရန်။
- Module တိုင်း၏ ဖိုင်ဖွဲ့စည်းပုံ (README, explanation, exercise, solution, lab, vocabulary, quiz) ကို သိရန်။

## Prerequisite

အခြေခံ programming အတွေ့အကြုံ ရှိရမည်။ JavaScript/TypeScript မသိသေးလျှင် module 01 က ဖြည့်ပေးမည် ဖြစ်၍ ဤ module အတွက် ကြိုတင်ပြင်ဆင်မှု မလိုပါ။ Python 3.12 နှင့် Node.js v26.10.0 ကို ထည့်သွင်းထားရမည်။

## အကြောင်းအရာ စာရင်း (syllabus 00.1–00.5)

1. 00.1 Course Overview — course ၏ ရည်ရွယ်ချက်နှင့် ဖွဲ့စည်းပုံ
2. 00.2 What You Will Learn — သင်ယူရမည့် အရည်အချင်းများ
3. 00.3 Course Projects Overview — project ၃ ခု၏ မြေပုံ
4. 00.4 Tools and Technologies — Node, TypeScript, Express, zod, SDK
5. 00.5 Source Code Setup — repo ဖွဲ့စည်းပုံနှင့် shared workspace

## Exercise ၄ ခု၏ ရည်ရွယ်ချက်

1. **Exercise 1** — Node version နှင့် tool version pin များကို စစ်ဆေးသည့် logic ရေးခြင်း။
2. **Exercise 2** — Module dependency graph ကို topological order ဖြင့် စီခြင်း။
3. **Exercise 3** — Project ၃ ခုကို module များနှင့် ချိတ်ဆက်သည့် mapping စစ်ခြင်း။
4. **Exercise 4** — Module တိုင်း၏ ဖိုင်စာရင်း ပြည့်စုံမှုကို စစ်ခြင်း။

## ဖိုင်စာရင်း

| ဖိုင် | တာဝန် |
|---|---|
| `README.md` | ဤဖိုင် — module မိတ်ဆက် |
| `explanation.md` | 8-part သင်ခန်းစာ |
| `exercise.md` | Exercise ၄ ခု |
| `solution.md` | အဖြေ ၄ ခု — တကယ် run ရလဒ်များ |
| `lab.py` | Offline Python lab (stdlib သာ) |
| `vocabulary.md` | Technical term များ |
| `quiz.md` | MCQ မေးခွန်းများ |
| `check_environment.ts` | Environment စစ်သည့် TypeScript script (run နိုင်သည်) |

ဤ module တွင် `code/` folder မလိုပါ — TypeScript နမူနာသည် `check_environment.ts` ဖိုင်တစ်ခုတည်း ဖြစ်သည်။

## Lab ကို run ခြင်း

```bash
cd /home/aungaung/Documents/MCP-Engineering-course
python3 modules/00_getting_started/lab.py
```

ရလဒ်သည် `[OK] exercise_N` လိုင်း ၄ ခုနှင့် `[PASS] All 4/4 exercises passed successfully.` ဖြင့် ဆုံးရမည်။ Network မလိုပါ။

TypeScript environment check ကို run ရန် —

```bash
export PATH="$HOME/.asdf/shims:$PATH"
./shared/node_modules/.bin/tsx modules/00_getting_started/check_environment.ts
```

ဤ course ၏ သမိုင်းအချက်များနှင့် နည်းပညာဖော်ပြချက်များကို စစ်ဆေးထားသည်။ သို့သော် library version နှင့် API များသည် ပြောင်းလဲနိုင်သဖြင့် run မီ မိမိ version ၏ official documentation ကို စစ်ပါ။