# Module 00 — Exercises

လေ့ကျင့်ခန်း ၄ ခုလုံးသည် Python standard library ဖြင့် ဖြေနိုင်သည်။ `lab.py` တွင် အဖြေများ ရှိပြီး solution.md တွင် တကယ် run ရလဒ်များ ဖော်ပြထားသည်။ မိမိကိုယ်တိုင် အရင်ရေးပြီးမှ solution ကို ကြည့်ရန် အကြံပြုသည်။

## Exercise 1 — environment version check

Node version string (ဥပမာ `26.10.0`) မှ major version ကို ထုတ်ယူပြီး required major (26) နှင့် နှိုင်းယှဉ်သည့် function ရေးရမည်။ ထို့ပြင် course ၏ tool pin စာရင်း (`@modelcontextprotocol/sdk` 1.32.2, `express` 5.3.0, `zod` 3.25.76, `tsx` 4.23.16, `typescript` 5.9.3) ၏ version string တိုင်းသည် `major.minor.patch` ပုံစံ ဖြစ်ကြောင်း validate လုပ်ရမည်။

လိုအပ်ချက် —

1. `node_ok(version: str) -> bool` function ရေးရမည်။ Major >= 26 ဖြစ်လျှင် `True`။
2. Sample ၄ ခု (`26.10.0`, `27.0.1`, `22.11.0`, `18.20.4`) ကို စစ်ရမည်။
3. Pin တစ်ခုချင်းစီ၏ version သည် ဂဏန်းသုံးပိုင်း ဖြစ်ကြောင်း assert ဖြင့် စစ်ရမည်။

အဆင့်များ —

1. Version string ကို `.` ဖြင့် split လုပ်ပြီး ပထမပိုင်းကို int ပြောင်းရမည်။
2. Required major နှင့် နှိုင်းယှဉ်ရမည်။
3. Pin dict ကို loop ပတ်ပြီး version format စစ်ရမည်။

အောင်မြင်မှုကို စစ်သည့် နည်းလမ်း — `[OK] exercise_1 — environment version check passed` ပေါ်လာရမည်။ Sample ၄ ခုလုံး၏ ရလဒ် မှန်ကန်ပြီး pin ၅ ခုလုံး format မှန်ရမည်။

## Exercise 2 — module dependency order

Module ၉ ခု၏ dependency graph ကို topological sort ဖြင့် စီရမည်။ Graph — 00 တွင် prerequisite မရှိ၊ 01 က 00 ကို လိုသည်၊ 02 က 01၊ 03 က 02၊ 04 က 03၊ 05 က 04၊ 06 က 03၊ 07 က 05၊ 08 က 06 နှင့် 07 နှစ်ခုလုံးကို လိုသည်။

လိုအပ်ချက် —

1. `topo_order(deps)` function ရေးရမည် — prerequisite အရင် ပြီးသည့် အစဉ် ပြန်ရမည်။
2. ရလဒ်သည် `00 -> 01 -> ... -> 08` ဖြစ်ရမည်။
3. Cycle ပါသည့် graph (A → B → C → A) တွင် error ပစ်ရမည်။

အဆင့်များ —

1. DFS ဖြင့် node တစ်ခုချင်း visit ရမည် — prerequisite များကို အရင် visit ပြီးမှ node ကို order ထဲ ထည့်ရမည်။
2. လက်ရှိ DFS stack ထဲရှိ node ကို ပြန်တွေ့လျှင် cycle ဖြစ်သဖြင့် `ValueError` ပစ်ရမည်။
3. Prerequisite တိုင်း၏ position သည် dependent ၏ position ထက် ငယ်ကြောင်း assert ဖြင့် စစ်ရမည်။

အောင်မြင်မှုကို စစ်သည့် နည်းလမ်း — `[OK] exercise_2 — module dependency order passed` ပေါ်လာရမည်။ Order မှန်ပြီး cycle detection အလုပ်လုပ်ရမည်။

## Exercise 3 — project mapping

Project ၃ ခု (Calculator → module 03, Secure Notes → 04,05, Bookfinder → 06,07,08) ၏ mapping ကို စစ်ရမည်။

လိုအပ်ချက် —

1. Project တိုင်း၏ module တိုင်းသည် course ၏ module စာရင်းထဲတွင် ရှိရမည်။
2. Module တစ်ခုသည် project နှစ်ခုတွင် မပါရ (ထပ်နေခြင်း မရှိရ)။
3. Project မပါသည့် module များသည် 00, 01, 02 သာ ဖြစ်ရမည်။

အဆင့်များ —

1. Project dict ကို loop ပတ်ပြီး module ID တိုင်းကို validate လုပ်ရမည်။
2. Covered module စာရင်း၏ အရေအတွက်နှင့် set အရေအတွက် တူညီကြောင်း စစ်ရမည်။
3. Module အားလုံးထဲမှ covered ကို နုတ်ပြီး foundation စာရင်း ရယူရမည်။

အောင်မြင်မှုကို စစ်သည့် နည်းလမ်း — `[OK] exercise_3 — project mapping passed` ပေါ်လာရမည်။ Foundation module စာရင်းသည် `00,01,02` ဖြစ်ရမည်။

## Exercise 4 — course structure completeness

Module တိုင်း၏ required file စာရင်းကို simulate လုပ်ရမည် — module 00 တွင် ဖိုင် ၇ ခု (code/ မပါ)၊ module 01–08 တွင် ဖိုင် ၉ ခု (ဖိုင် ၇ ခု + `code/package.json` + `code/tsconfig.json`)။

လိုအပ်ချက် —

1. `required_files(module)` function ရေးရမည်။
2. Module 00 ၏ ဖိုင်အရေအတွက် ၇၊ ကျန် module တစ်ခုချင်းစီ ၉ ဖြစ်ရမည်။
3. စုစုပေါင်း required file အရေအတွက် ၇၉ ဖြစ်ရမည် (၇ + ၈ × ၉)။

အဆင့်များ —

1. ဖိုင် ၇ ခု၏ စာရင်းကို သတ်မှတ်ရမည်။
2. Module ID သည် 00 မဟုတ်လျှင် code ဖိုင် ၂ ခု ထည့်ရမည်။
3. Module တိုင်းအတွက် စာရင်းထုတ်ပြီး အရေအတွက်များ assert ဖြင့် စစ်ရမည်။

အောင်မြင်မှုကို စစ်သည့် နည်းလမ်း — `[OK] exercise_4 — course structure completeness passed` ပေါ်လာရမည်။ Total 79 ဖြစ်ရမည်။