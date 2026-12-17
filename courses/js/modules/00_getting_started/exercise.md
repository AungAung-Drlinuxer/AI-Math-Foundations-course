# Module 00 — လေ့ကျင့်ခန်းများ

ဤလေ့ကျင့်ခန်း ၄ ခုသည် course ၏ ဖွဲ့စည်းပုံ၊ သင်ယူမှု လမ်းကြောင်း၊ environment လိုအပ်ချက်၊ source code setup တို့ကို ကိုယ်တိုင် စစ်ဆေးခြင်း ဖြစ်သည်။ အဖြေများကို `solution.md` တွင် နှိုင်းယှဉ်နိုင်ပြီး အားလုံးကို `lab.py` တွင် Python ဖြင့် ပြန်လည် စစ်ဆေးထားသည်။

## Exercise 1 — Course ၏ inventory ကို တွက်ချက်ခြင်း

**လိုအပ်ချက်** —

- Module အရေအတွက်၊ lesson အရေအတွက်၊ exercise အရေအတွက်၊ lab အရေအတွက်ကို ကိုယ်တိုင် တွက်ချက်ရမည်။
- Lesson အရေအတွက်သည် source syllabus ၏ lesson ၂၅ ခုနှင့် ဤ module ၏ အဖွင့် lesson ၅ ခု ပေါင်းလဒ် ဖြစ်ရမည်။
- Exercise သည် module တိုင်း ၄ ခု၊ lab သည် module တိုင်း ၁ ခု ဖြစ်ရမည်။

**အဆင့်များ** —

1. Module ၆ ခု၏ lesson အရေအတွက်ကို object (သို့) dict တစ်ခုတွင် မှတ်ရမည် — module တိုင်း ၅ ခုစီ။
2. Module အရေအတွက်ကို `Object.keys(...).length` (သို့) `len(...)` ဖြင့် ရေတွက်ရမည်။
3. Lesson ပေါင်းလဒ်ကို reduce (သို့) `sum(...)` ဖြင့် တွက်ရမည်။
4. Exercise နှင့် lab အရေအတွက်ကို module အရေအတွက်မှ ဆင့်ပွား တွက်ရမည်။

**အောင်မြင်မှုကို စစ်သည့် နည်းလမ်း** — Module ၆၊ lesson ၃၀၊ exercise ၂၄၊ lab ၆ ဖြစ်ရမည်။ Lab ၏ `exercise_1()` သည် `[OK] exercise_1 — course inventory passed` print ရမည်။

## Exercise 2 — သင်ယူမှု လမ်းကြောင်းကို ဖြေရှင်းခြင်း

**လိုအပ်ချက်** —

- Module တစ်ခုစီသည် ၎င်းမတိုင်မီ module အားလုံး ပြီးမြောက်မှ သင်ယူနိုင်သည် (prerequisite dependency)။
- Dependency အစဉ်အတိုင်း module များကို topological order ဖြင့် စီရမည်။
- Module 05 ပြီးလျှင် ဆက်လက် သင်ယူမည့် course ကို ဖော်ပြရမည်။

**အဆင့်များ** —

1. Module ၆ ခု၏ စာရင်းကို အစဉ်လိုက် သတ်မှတ်ရမည်။
2. Module တစ်ခုစီ၏ prerequisite စာရင်းကို ၎င်းမတိုင်မီ module များအဖြစ် တည်ဆောက်ရမည်။
3. ပြီးမြောက်သည့် module စာရင်း (completed) ကို ထားပြီး prerequisite အားလုံး completed ထဲ ရှိသည့် module ကို ရွေးထုတ်ရမည်။
4. ရွေးထုတ်သည့် module ကို order ထဲ ထည့်ပြီး completed ထဲ ထည့်ကာ ကျန်စာရင်းမှ ဖယ်ရမည်။ ကျန်စာရင်း ကုန်သည်အထိ ထပ်လုပ်ရမည်။
5. Order သည် မူလ module အစဉ်နှင့် တူညီကြောင်း စစ်ရမည်။

**အောင်မြင်မှုကို စစ်သည့် နည်းလမ်း** — Order သည် `00 -> 01 -> 02 -> 03 -> 04 -> 05` ဖြစ်ရမည်။ Cycle မရှိကြောင်း (ready စာရင်း ဗလာ မဖြစ်ကြောင်း) assert ဖြင့် စစ်ရမည်။ Lab ၏ `exercise_2()` သည် `[OK] exercise_2 — learning path passed` print ရမည်။

## Exercise 3 — Environment လိုအပ်ချက်များကို စစ်ခြင်း

**လိုအပ်ချက်** —

- Node ၏ အနိမ့်ဆုံး version ကို သတ်မှတ်ရမည် — v18 (fetch နှင့် structuredClone built-in ဖြစ်သည့် version)။
- Version string မှ major number ကို ထုတ်ယူပြီး နှိုင်းယှဉ်ရမည်။
- လိုအပ်သည့် built-in API စာရင်းကို ဖော်ပြရမည်။

**အဆင့်များ** —

1. Version string နမူနာ ၄ ခု (`v16.20.2`, `v18.20.4`, `v20.11.1`, `v26.10.0`) ကို သတ်မှတ်ရမည်။
2. `v` prefix ဖယ်ပြီး ပထမ dot မတိုင်မီ အပိုင်းကို integer အဖြစ် ပြောင်းရမည်။
3. Major ≥ 18 ဖြစ်လျှင် OK၊ မဖြစ်လျှင် TOO OLD ဟု သတ်မှတ်ရမည်။
4. Built-in API စာရင်း (`fetch`, `structuredClone`, `setTimeout`) ကို စစ်ရမည်။
5. မိမိစက်တွင် `node modules/00_getting_started/check_environment.js` ကို run ၍ `ENV-OK` ရကြောင်း စစ်ရမည်။

**အောင်မြင်မှုကို စစ်သည့် နည်းလမ်း** — v16 သည် TOO OLD၊ ကျန် ၃ ခုသည် OK ဖြစ်ရမည်။ `check_environment.js` သည် check ၅ ခုလုံး PASS ပြီး `ENV-OK` print ရမည်။ Lab ၏ `exercise_3()` သည် `[OK] exercise_3 — environment requirements passed` print ရမည်။

## Exercise 4 — Source code setup ကို စစ်ခြင်း

**လိုအပ်ချက်** —

- Module 01 ၏ `code/package.json` တွင် `"type": "module"` ပါရမည်။
- Dependency လုံးဝ မရှိရမည် (Node built-in သာ သုံးသည်)။
- `code/src/` တွင် JavaScript ဖိုင် အနည်းဆုံး ၂ ဖိုင် ရှိရမည်။

**အဆင့်များ** —

1. Package.json ၏ ပုံစံကို JSON string အဖြစ် ရေးပြီး parse လုပ်ရမည်။
2. `type` field သည် `module` ဖြစ်ကြောင်း၊ `dependencies` ဗလာ ဖြစ်ကြောင်း၊ `private` သည် true ဖြစ်ကြောင်း assert ဖြင့် စစ်ရမည်။
3. Module 01 ၏ code folder လမ်းကြောင်းကို တည်ဆောက်ပြီး package.json ဖိုင် ရှိကြောင်း စစ်ရမည်။
4. တကယ့် package.json ကို ဖတ်ပြီး `type: module` ဖြစ်ကြောင်း ထပ်စစ်ရမည်။
5. `src/*.js` ဖိုင်များကို ရေတွက်ပြီး အနည်းဆုံး ၂ ဖိုင် ရှိကြောင်း စစ်ရမည်။

**အောင်မြင်မှုကို စစ်သည့် နည်းလမ်း** — Package.json သည် `name=js-foundations-01`, `type=module`, dependency 0 ဖြစ်ရမည်။ Src ဖိုင် ၆ ဖိုင် ရှိရမည်။ Lab ၏ `exercise_4()` သည် `[OK] exercise_4 — source code setup passed` print ရမည်။
