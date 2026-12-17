# Module 08 — Exercises

Exercise ၄ ခုသည် Bookfinder MCP server ၏ core logic နှင့် deploy config ကို network မလိုဘဲ စစ်ဆေးသည်။ Python standard library ဖြင့် `lab.py` တွင် implement လုပ်ထားပြီး TypeScript project ၏ logic နှင့် တစ်ထပ်တည်း ကိုက်ညီသည်။

## Exercise 1 — Query normalization နှင့် search URL တည်ဆောက်ခြင်း

**လိုအပ်ချက်** — Open Library API ကို ခေါ်မည့် URL ကို မှန်ကန်စွာ တည်ဆောက်ရမည်။ Query ၏ အပို whitespace များသည် ရလဒ်ကို မထိခိုက်စေရ၊ limit သည် 1–20 အတွင်း ရှိရမည်။

**အဆင့်များ**

1. `normalize_query(raw)` ကို ရေးပါ — ဘေးနှစ်ဖက် trim လုပ်ပြီး အတွင်း whitespace ဆက်တိုက်များကို space တစ်လုံးတည်း ဖြစ်အောင် ချုံ့ပါ။
2. `clamp_limit(limit)` ကို ရေးပါ — 1 အောက်မငယ်စေရ၊ 20 ထက်မကြီးစေရ၊ integer ဖြစ်ရမည်။
3. `build_search_url(query, limit)` ကို ရေးပါ — query ကို URL-encode လုပ်ပြီး `https://openlibrary.org/search.json?q=…&limit=…&fields=title,author_name,first_publish_year,key` ပုံစံ ထုတ်ပါ။

**အောင်မြင်မှုကို စစ်သည့် နည်းလမ်း** — `normalize_query("  the   lord of  the rings ")` သည် `"the lord of the rings"` ဖြစ်ရမည်။ `clamp_limit(0)=1`၊ `clamp_limit(100)=20`၊ `clamp_limit(3.7)=3`။ URL တွင် `q=the%20lord%20of%20the%20rings&limit=3` ပါရမည်။ `lab.py` ၏ `exercise_1()` assert များ အားလုံး pass ရမည်။

## Exercise 2 — Open Library response parsing (fixture JSON)

**လိုအပ်ချက်** — Open Library ၏ search response ကို parse လုပ်ရမည်။ Network မသုံးဘဲ fixture JSON string (တကယ့် live response မှ ကူးထားသည်) ကို သုံးရမည်။ ပုံစံမမှန်သော doc များကို ကျော်ရမည်။

**အဆင့်များ**

1. `FIXTURE_JSON` string ကို `json.loads` ဖြင့် parse လုပ်ပါ။
2. `numFound` (integer) နှင့် `docs` (list) ကို ထုတ်ယူပါ။
3. Doc တစ်ခုစီမှ `title` (string မဖြစ်လျှင် ကျော်)၊ `author_name` (string များသာ ယူ)၊ `first_publish_year` (integer မဟုတ်လျှင် None)၊ `key` ကို ထုတ်ပါ။
4. `limit` အရေအတွက်ထက် ပိုမယူရ။ Payload သည် object မဟုတ်လျှင် `ValueError` raise လုပ်ပါ။

**အောင်မြင်မှုကို စစ်သည့် နည်းလမ်း** — Fixture ၏ `numFound` သည် 1131၊ ပထမ book သည် The Lord of the Rings (`/works/OL27448W`, 1954) ဖြစ်ရမည်။ Limit 2 ပေးလျှင် book 2 ခုသာ ရရမည်။ Title မပါသော doc နှင့် string doc ကျော်သွားရမည်။ `exercise_2()` pass ရမည်။

## Exercise 3 — Result formatting

**လိုအပ်ချက်** — Book list ကို လူဖတ်နိုင်သော စာကြောင်းများ ဖြစ်အောင် format လုပ်ရမည်။ ပျောက်နေသော field များအတွက် fallback ရှိရမည်။

**အဆင့်များ**

1. `format_books(books)` ကို ရေးပါ — book တစ်ခုလျှင် `N. Title — Author (Year) [key]` ပုံစံ တစ်ကြောင်း ထုတ်ပါ။
2. `author_name` မရှိလျှင် `Unknown author`၊ `first_publish_year` မရှိလျှင် `n.d.`၊ `key` မရှိလျှင် `no-key` သုံးပါ။
3. List ဗလာဖြစ်လျှင် `No books found.` ပြန်ပါ။

**အောင်မြင်မှုကို စစ်သည့် နည်းလမ်း** — Fixture book 3 ခု၏ format သည် `1. The Lord of the Rings — J.R.R. Tolkien (1954) [/works/OL27448W]` စသဖြင့် ထွက်ရမည်။ Field မပြည့်သော book အတွက် `Unknown author (n.d.) [no-key]` ထွက်ရမည်။ `exercise_3()` pass ရမည်။

## Exercise 4 — Deploy config validation (mcp.json schema check)

**လိုအပ်ချက်** — Cursor-style `mcp.json` config ကို deploy မလုပ်မီ schema check ဖြင့် စစ်ရမည်။ မှားယွင်းသော config သည် host တွင် ချိတ်ဆက်မှု ပျက်စေသည်။

**အဆင့်များ**

1. `validate_mcp_config(config)` ကို ရေးပါ — error string list ပြန်ပါ (ဗလာ list = valid)။
2. စည်းမျဉ်းများ — top level တွင် `mcpServers` object ရှိရမည်၊ entry တိုင်းသည် `url` သို့မဟုတ် `command` တစ်ခုတည်းသာ ရှိရမည်၊ remote url သည် `https://` ဖြစ်ရမည် (`http://127.0.0.1` နှင့် `localhost` demo ကိုသာ ခွင့်ပြု)၊ `args` သည် string list၊ `env`/`headers` သည် string-to-string object ဖြစ်ရမည်။
3. Valid config 3 မျိုး (remote https, local command, localhost http) နှင့် invalid config 6 မျိုးကို စစ်ပါ။

**အောင်မြင်မှုကို စစ်သည့် နည်းလမ်း** — Valid config များအတွက် error list ဗလာ ဖြစ်ရမည်။ Invalid config တိုင်းအတွက် မျှော်မှန်း error message တိကျစွာ ထွက်ရမည်။ `exercise_4()` pass ရမည်။

## Run နည်း

```bash
cd /home/aungaung/Documents/MCP-Engineering-course
python3 modules/08_deploy_with_manus/lab.py
```

ရလဒ်တွင် `[OK] exercise_1` မှ `[OK] exercise_4` အထိ ၄ လိုင်းနှင့် နောက်ဆုံးတွင် `[PASS] All 4/4 exercises passed successfully.` ပါရမည်။
