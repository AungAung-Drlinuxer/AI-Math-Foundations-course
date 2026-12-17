# Module 06 — Exercises

Exercise ၄ ခုသည် `lab.py` ၏ `exercise_1()` … `exercise_4()` နှင့် တစ်ခုချင်း ကိုက်ညီသည်။
Lab သည် standard library သာ သုံးပြီး network မလိုပါ။ TypeScript ဖက်တွင် `code/src/` ၏
module များက တကယ့် protocol ဖြင့် အလုပ်လုပ်သည်။

## Exercise 1 — Workflow မှ MCP tool သို့ mapping

**လိုအပ်ချက်** — n8n workflow definition (node list ပါသည့် dict) ကို MCP tool descriptor
(`name`, `description`, `inputSchema`) အဖြစ် ပြောင်းသည့် function ရေးရမည်။

**အဆင့်များ** —

1. Workflow ၏ node list ထဲမှ webhook trigger node (`n8n-nodes-base.webhook`) ကို ရှာပါ။ မတွေ့လျှင် error ပေးပါ။
2. Workflow အမည် `books-insert` ကို noun (`books`) နှင့် verb (`insert`) ခွဲပါ။
3. Verb `insert` ဆိုလျှင် singular tool name `insert_book`၊ verb `retrieve` ဆိုလျှင် plural `retrieve_books` ပေးပါ။
4. Insert အတွက် `title`, `author`, `year` သုံးခုလုံး required ဖြစ်သော schema၊ retrieve အတွက် `author` optional schema တပ်ပါ။
5. Description တွင် webhook ၏ method နှင့် path ကို ထည့်ရေးပါ။

**အောင်မြင်မှုကို စစ်သည့် နည်းလမ်း** — Tool နှစ်ခု၏ အမည်သည် `insert_book`, `retrieve_books` ဖြစ်ရမည်။ Required field စာရင်းများ မှန်ရမည်။ Webhook trigger မပါသော workflow ကို ငြင်းပယ်ရမည်။ `python3 modules/06_n8n_integration/lab.py` ၏ `[OK] exercise_1` လိုင်း။

## Exercise 2 — Webhook payload validation

**လိုအပ်ချက်** — `POST /webhook/books-insert` ၏ JSON body ကို စစ်သည့် validator ရေးရမည်။
မှန်လျှင် `(True, "")`၊ မှားလျှင် `(False, error_message)` ပြန်ရမည်။

**အဆင့်များ** —

1. Body သည် dict ဟုတ်မဟုတ် စစ်ပါ (string၊ list၊ None ဆိုလျှင် ငြင်းပါ)။
2. `title` သည် non-empty string ဖြစ်ရမည် (whitespace သက်သက် မဖြစ်ရ)။
3. `author` သည် non-empty string ဖြစ်ရမည်။
4. `year` သည် integer ဖြစ်ရမည် (bool မဟုတ်ရ)၊ 1 မှ 2100 အတွင်း ဖြစ်ရမည်။
5. Error message များကို webhook stand-in ၏ message အတိုင်း တိတိကျကျ ပြန်ပါ။

**အောင်မြင်မှုကို စစ်သည့် နည်းလမ်း** — Dune payload သည် accept ဖြစ်ရမည်။ Title အလွတ်၊ year အနုတ်၊ year string၊ author ပျောက်၊ body non-object ငါးမျိုးလုံး reject ဖြစ်ရမည်။ Lab ၏ `[OK] exercise_2` လိုင်း။ TypeScript demo တွင် `WEBHOOK BAD status: 400` လိုင်းဖြင့်လည်း စစ်နိုင်သည်။

## Exercise 3 — Data table CRUD

**လိုအပ်ချက်** — In-memory data table class ရေးရမည် — `insert`, `list`, `count` method သုံးခု။

**အဆင့်များ** —

1. `insert(title, author, year)` သည် auto-increment id ပါသော row dict ပြန်ပေးရမည် (ပထမ row ၏ id သည် 1)။
2. `list()` သည် row အားလုံးကို insertion order အတိုင်း ပြန်ပေးရမည်။
3. `list(author)` သည် case-insensitive exact match ဖြင့် filter လုပ်ရမည်။
4. Match မရှိလျှင် list အလွတ် ပြန်ရမည် (error မဟုတ်)။
5. `count()` သည် row အရေအတွက် ပြန်ရမည်။

**အောင်မြင်မှုကို စစ်သည့် နည်းလမ်း** — Row သုံးခု ထည့်လျှင် id 1, 2, 3 ရရမည်။ `frank herbert` (အသေးစာလုံး) ဖြင့် filter လျှင် Dune နှင့် Dune Messiah ရရမည်။ မသိသော author ဖြင့် list အလွတ် ရရမည်။ Lab ၏ `[OK] exercise_3` လိုင်း။

## Exercise 4 — MCP tools/call မှ data table အထိ end-to-end

**လိုအပ်ချက်** — MCP `tools/call` request ကို လက်ခံပြီး webhook stand-in မှတစ်ဆင့်
data table ကို ကိုင်တွယ်သည့် pipeline ရေးရမည်။

**အဆင့်များ** —

1. `tools/list` response တည်ဆောက်ပါ — Exercise 1 ၏ tool descriptor များ ထည့်ပါ။
2. `tools/call` request ၏ `params.name` နှင့် `params.arguments` ကို ဖတ်ပါ။
3. `insert_book` ဆိုလျှင် POST webhook သို့၊ `retrieve_books` ဆိုလျှင် GET webhook သို့ ပို့ပါ။
4. Webhook အဖြေ JSON ကို `content: [{type: "text", text: ...}]` ပုံစံဖြင့် ထုပ်ပါ။ Status 400+ ဆိုလျှင် `isError: True` ထည့်ပါ။
5. မှားသော payload ဆိုလျှင် row မထည့်ရကြောင်း count ဖြင့် စစ်ပါ။

**အောင်မြင်မှုကို စစ်သည့် နည်းလမ်း** — Insert ပြီးလျှင် row id 1 ရရမည်။ Author filter ဖြင့် retrieve လျှင် count 1 ရရမည်။ Invalid payload သည် `isError: True` ဖြစ်ပြီး table count မတိုးရ။ Lab ၏ `[OK] exercise_4` လိုင်းနှင့် နောက်ဆုံး `[PASS] All 4/4` လိုင်း။ TypeScript demo ၏ `N8N-MCP-DEMO-OK` သည် တကယ့် protocol ဖြင့် အတည်ပြုသည်။
