# Course Writing Rules — Python Bootcamp (မြန်မာဘာသာ ပြန်လည်ရေးသားချက်)

ဤ repo သည် `~/Documents/Python-Bootcamp` (notebook ၄၂ ခု၊ section ၁၆ ခု) ကို
မြန်မာဘာသာ course အဖြစ် ပြန်လည်ရေးသားထားသည်။ စာရေးသူ (agent သို့မဟုတ်
လူ) တိုင်း ဤစည်းမျဉ်းများကို တိတိကျကျ လိုက်နာရမည်။

## Audience
Python အခြေခံ စတင်လေ့လာသူ မှ expert အထိ။ ဖတ်ရှုသူသည် terminal
အသုံးပြုတတ်ပြီး၊ variable၊ loop၊ function စသည်တို့ကို တစ်ခါမျှ မလေ့လာ
ရသေးသူလည်း ဖြစ်နိုင်သည်။ ရှင်းလင်းချက်သည် တိကျပြီး လက်တွေ့ run ကြည့်
နိုင်သည့် ပုံစံ ဖြစ်ရမည်။

Course တစ်ခုလုံးကို **အဆင့် လေးဆင့်** ဖြင့် တည်ဆောက်သည် —
Beginner → Core → Advanced → Expert။ အဆင့်တစ်ခုစီသည် ရှေ့အဆင့်ကို
ပြန်မချဲ့ရ။ အဆင့်တစ်ခုစီတွင် အသစ်ထပ်တိုးသည့် အကြောင်းအရာ ရှိရမည်။

## Language and tone
- သဘာဝကျပြီး ရှင်းလင်းသည့် **formal Burmese** ဖြင့် ရေးရမည်။
- နည်းပညာဝေါဟာရများကို English ဖြင့် ထားရမည် — variable, function,
  list, tuple, dict, set, class, object, method, inheritance, decorator,
  generator, iterator, exception, module, package, pip, virtual environment,
  logging, thread, process, GIL, reference counting, garbage collection,
  DataFrame, Series, NumPy, pandas, matplotlib, SQLite, cursor, commit,
  Flask, route, Streamlit, widget။ မြန်မာလို တိုက်ရိုက် မပြန်ဆိုရ။
- စကားပြော သံ မသုံးရ။ **Verifier က raw substring စစ်သည်** — အောက်ပါ
  စကားလုံးများ ပါဝင်လျှင် FAIL ဖြစ်သည် (စကားလုံးအလယ်တွင်ပါ ဖမ်းသည်):
  `ပါတယ်` `ပါဘူး` `ရမယ်` `ဖြစ်တယ်` `တဲ့` `နဲ့` `ဖို့` `ရဲ့` `နော်` `ပေါ့`
  `လို့` `ဆိုတာ` `ဒီ`
- အသုံးပြုရမည့် ပုံစံ — `နှင့်` (not နဲ့)၊ `ရန်` (not ဖို့)၊ `၏` (not ရဲ့)၊
  `ဟု` (not လို့)၊ `ဖြစ်သည်` (not ဖြစ်တယ်)၊ `ရရှိသည်`/`လုပ်ဆောင်ရသည်`
  (not ရမယ်)၊ `ဤ`/`ထို` (not ဒီ)၊ `ဆိုသည်မှာ` (not ဆိုတာ)၊
  `မဟုတ်ပါ` (not ပါဘူး)။ `နော်`/`ပေါ့`/quotative `တဲ့` လုံးဝ မသုံးရ။
- Foreign script (CJK၊ Hangul၊ Thai၊ Devanagari၊ Cyrillic) နှင့် emoji
  မပါရ။ Burmese `။` `၊` နှင့် arrow `→`၊ `—`၊ `✓`၊ `✗` သာ ခွင့်ပြုသည်။
- Concept တစ်ခုတည်းအတွက် ဝေါဟာရ တစ်မျိုးတည်း တစ်လျှောက်လုံး သုံးရမည်။

## File set per module (exactly five files)
`modules/NN_slug/` → `README.md`, `explanation.md`, `exercise.md`,
`solution.md`, `lab.py`။ အခြားဖိုင် မထည့်ရ။

## explanation.md structure
1. H1 — `# Module NN — <title>` (em dash)။
2. အောက်ပါ အစီအစဉ်အတိုင်း ခေါင်းစဉ် ဆယ်ခု —
   `## ၀` ဖတ်နည်း + level ဇယား · `## ၁` ပြဿနာ · `## ၂` Beginner ·
   `## ၃` Core · `## ၄` Advanced · `## ၅` Expert · `## ၆` နှိုင်းယှဉ်ဇယား ·
   `## ၇` အဆင့် ရွေးချယ်မှု · `## ၈` အမှားများ · `## ၉` self-check ၈–၁၀ ခု
   (အဆင့် tag ပါ) · `## ၁၀` အနှစ်ချုပ်။
   နံပါတ် ပုံစံ — module 01–04 နှင့် 11–12 တွင် မြန်မာ ဂဏန်း၊ ကျန်တွင်
   အာရပ် ဂဏန်း (မူလ ဖိုင်၏ ပုံစံကို လိုက်နာရမည်)။
3. **အနည်းဆုံး စာလုံး ၄၈,၀၀၀** (character count၊ byte မဟုတ်)။
   စာလုံး ပြည့်ရန် ထပ်နေသည့် စာပိုဒ် မထည့်ရ — အဆင့်တစ်ခုစီတွင်
   အသစ်ထပ်တိုးသည့် ဥပမာ၊ edge case၊ တိုင်းတာမှု သို့မဟုတ်
   အတွင်းပိုင်း ရှင်းလင်းချက် ပါရမည်။
4. Code နမူနာ တစ်ခုစီအောက်တွင် ဘာလုပ်သည်ကို ရှင်းပြရမည်။
5. **Mermaid diagram အနည်းဆုံး ၂ ခု** (````mermaid` fence) နှင့်
   လိုအပ်လျှင် ````text` ASCII diagram (ASCII စာလုံးသာ၊ အကျယ် ၄၀ column
   အောက်)။ Figure တစ်ခုစီပြီးနောက် `**Figure N — <caption>**` နှင့် ပုံကို
   အဆင့်ဆင့် ရှင်းပြသည့် `ပုံရှင်းလင်းချက်။` စာပိုဒ် ထည့်ရမည်။
   `Figure N` အရေအတွက်နှင့် walkthrough အရေအတွက် တူရမည်။ နံပါတ်သည်
   ဖိုင်အတွင်း အစဉ်လိုက် 1..N ဖြစ်ရမည်။
6. Code သည် Python 3.12 တွင် run နိုင်ရမည်။ Output ကို code comment
   `# → ...` ဖြင့် ပြရမည်။ ခန့်မှန်းချက် မရေးရ — ကိုယ်တိုင် run ပြီး ရလဒ်ကို
   ရေးရမည်။ အချိန်/လမ်းကြောင်း/object address ကဲ့သို့ run တစ်ခုနှင့်
   တစ်ခု မတူသည့် တန်ဖိုးကို output အဖြစ် မ ရေးရ။

## lab.py rules
- stdlib သာ (numpy/pandas/flask/streamlit/requests မသုံးရ) — course ကို
  dependency မလိုဘဲ run နိုင်ရန်။ Module 10/13/14 တွင် library တစ်ခုခု
  လိုအပ်သည့် အပိုင်းကို `try: import ... except ImportError:` ဖြင့်
  ဖျောက်ပြီး print ဖြင့် ရှင်းပြရမည်။
- Function အမည် `exercise_1` … `exercise_6` ဖြစ်ရမည်။ တိတ်ဆိတ်စွာ
  စမ်းသပ်ပြီး `print("PASS ...")` ထုတ်ရမည်၊ မအောင်လျှင် `raise`။
- Deterministic ဖြစ်ရမည် — random သုံးလျှင် seed သတ်မှတ်ရမည်၊ အချိန်/
  network/filesystem အပြင်ပိုင်း မမှီခိုရ (tempfile သုံးနိုင်သည်)။
- `python3 modules/NN_slug/lab.py` → exit 0၊ နှစ်ကြိမ် run လျှင် output
  တူရမည်။
- ခေါင်းစဉ်တွင် `EX_1` … `EX_6` marker ပါရမည် — verifier က exercise
  parity စစ်သည်။

## exercise.md / solution.md
- `exercise.md` — မေးခွန်း ၆ ခု၊ `### Exercise N — <title>` ပုံစံ၊ ကိုယ်တိုင်
  ရေးရမည့် code လိုအပ်ချက် ပါရမည်။
- `solution.md` — တူညီသည့် ခေါင်းစဉ် ၆ ခု၊ code block + ရှင်းလင်းချက် +
  မျှော်လင့်ရလဒ်။

## README.md (module)
- H1 `# Module NN — <title>`
- ဤ module က ဘာကို ဖုံးလွှမ်းသည်၊ ဘာကို လုပ်နိုင်လာမည် (bullet ၄–၆)၊
  သင်ခန်းစာ စာရင်း၊ ဖိုင်တစ်ခုစီ၏ အခန်းကဏ္ဍ၊ run command။
