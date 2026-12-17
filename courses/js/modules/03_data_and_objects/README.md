# Module 03 — Data နှင့် Objects

**JavaScript Foundations: From Zero to MCP-Ready** (မြန်မာ — JavaScript အခြေခံ — သုညမှ MCP အဆင့်သို့)

ဤ module သည် course ၏ တတိယ module ဖြစ်သည်။ Module 02 တွင် control flow နှင့် function များ တည်ဆောက်ခဲ့ပြီး ယခု **data ကို သိမ်း၊ ပြောင်း၊ မျှဝေ၊ ဖွဲ့စည်း** တတ်ရမည် ဖြစ်သည်။ Array နှင့် object သည် JavaScript data ၏ အခြေခံ ပုံသဏ္ဌာန် နှစ်ခု ဖြစ်သည်။ Destructuring/spread/rest သည် ဖြုတ်ထုတ်/ဖြန့်/စု syntax ဖြစ်သည်။ Prototype chain နှင့် class သည် object များ method မျှဝေပုံ ဖြစ်သည်။ ES module သည် code ကို ဖိုင်များအဖြစ် ခွဲကာ ရှင်းလင်းသော import/export နယ်နိမိတ် ပေးသည်။ ဤ module ၏ project နှစ်ခု (data pipeline နှင့် ES module library) သည် MCP tool result transformation နှင့် SDK ဖွဲ့စည်းပုံ၏ တိုက်ရိုက် အခြေခံ ဖြစ်သည်။

## သင်ယူပြီးလျှင် ရရှိမည့် အရည်အချင်းများ

- Array method များကို mutating နှင့် non-mutating အုပ်စု ခွဲခြားနိုင်မည်။ `map`၊ `filter`၊ `reduce` ဖြင့် data transformation လုပ်နိုင်မည်။
- Object ၏ dot/bracket access၊ computed key၊ `Object.keys/values/entries`၊ reference သဘောတရားကို နားလည်မည်။
- Destructuring၊ spread၊ rest ဖြင့် data ဖြုတ်ထုတ်၊ copy၊ merge လုပ်နိုင်မည်။ Shallow copy နှင့် deep clone ကွာခြားချက်ကို သိမည်။
- Prototype chain lookup ကို ရှင်းပြနိုင်မည်။ `class`၊ `extends`၊ `super` ဖြင့် object ဖွဲ့စည်းနိုင်မည်။
- Named export၊ default export၊ barrel file၊ dynamic import ကို သုံးနိုင်မည်။
- Data pipeline project နှင့် ES module library project ကို run နိုင်မည်။
- Python lab ဖြင့် JS data model ကို offline ပြန်စစ်နိုင်မည်။

## ကြိုတင်လိုအပ်ချက်

Module 02 (Control Flow နှင့် Functions) ပြီးစီးထားရမည် — function၊ arrow function၊ closure သဘောတရားများကို ဤ module တွင် ဆက်သုံးမည်။ Node v26.10.0 ရှိရမည်။

## ဖိုင်ဖွဲ့စည်းပုံ

| ဖိုင် | အကြောင်းအရာ |
|---|---|
| `README.md` | ဤဖိုင် — module အကျဉ်းနှင့် လမ်းညွှန် |
| `explanation.md` | အဓိက သင်ခန်းစာ — array၊ object၊ destructuring၊ prototype၊ module |
| `exercise.md` | လေ့ကျင့်ခန်း ၄ ခု၏ ညွှန်ကြားချက် |
| `solution.md` | အဖြေများနှင့် တကယ် run ရလဒ်များ |
| `vocabulary.md` | ဝေါဟာရ ဇယား |
| `quiz.md` | မေးခွန်း ၆ ခုနှင့် အဖြေရှင်းလင်းချက် |
| `lab.py` | Python stdlib ဖြင့် JS data model ကို offline simulate လုပ်သော lab |
| `code/src/arrays-objects.js` | Array method နှင့် object demo |
| `code/src/destructure-spread.js` | Destructuring/spread/rest demo |
| `code/src/prototypes.js` | Prototype chain နှင့် class demo |
| `code/src/pipeline.js` | Project — data pipeline (filter/map/reduce) |
| `code/src/modules-demo.js` | Project — ES module library consumer |
| `code/src/lib/math-utils.js` | Named export library |
| `code/src/lib/logger.js` | Default export class library |
| `code/src/lib/index.js` | Barrel re-export file |

## ဖတ်ရမည့် အစဉ်

1. `explanation.md` ကို အစမှ အဆုံး ဖတ်ပါ။
2. `code/src/arrays-objects.js`၊ `destructure-spread.js`၊ `prototypes.js` တို့ကို run ပါ။
3. `code/src/pipeline.js` နှင့် `code/src/modules-demo.js` project နှစ်ခုကို run ပါ။
4. `exercise.md` ဖတ်ပြီး lab ကို run ပါ။
5. `solution.md` ဖြင့် တိုက်ဆိုင်စစ်ပါ။
6. `quiz.md` ဖြေပါ။

## Run နည်း

```bash
cd modules/03_data_and_objects/code
node src/arrays-objects.js
node src/destructure-spread.js
node src/prototypes.js
node src/pipeline.js
node src/modules-demo.js
```

Lab —

```bash
python3 modules/03_data_and_objects/lab.py
```

JS demo ဖိုင်တိုင်းသည် `node:assert/strict` ဖြင့် မိမိကိုယ်တိုင် စစ်ဆေးပြီး အောင်မြင်လျှင် marker တစ်ခု ထုတ်ပေးသည် (`ARRAYS-OBJECTS-OK`, `DESTRUCTURE-OK`, `PROTOTYPES-OK`, `PIPELINE-OK`, `MODULES-OK`)။ Lab သည် Python stdlib သာ သုံးသည် — network မလိုပါ၊ deterministic ဖြစ်သည်။

ဤ course ၏ သမိုင်းအချက်များနှင့် နည်းပညာဖော်ပြချက်များကို စစ်ဆေးထားသည်။ သို့သော် library version နှင့် API များသည် ပြောင်းလဲနိုင်သဖြင့် run မီ မိမိ version ၏ official documentation ကို စစ်ပါ။

## Lab ကို run ခြင်း

```bash
cd /home/aungaung/Documents/JavaScript-Foundations-course
python3 modules/03_data_and_objects/lab.py
```

ရလဒ်သည် `[OK] exercise_N` လိုင်း ၄ ခုနှင့် `[PASS] All 4/4 exercises passed successfully.` ဖြင့် ဆုံးရမည်။ Network မလိုပါ။

JavaScript code ကို run ရန် —

```bash
export PATH="$HOME/.asdf/shims:$PATH"
cd modules/03_data_and_objects/code
node src/pipeline.js
node src/modules-demo.js
```

ဖိုင်တိုင်းသည် in-process ပြီးဆုံးသည် — server မပါ၊ port မဖွင့်ပါ။ Dynamic import သည် local file သာ load လုပ်သည်။

## နောက် module နှင့် ဆက်စပ်မှု

ဤ module ၏ data transformation (map/filter/reduce) သည် MCP tool result ကို ပြသရန်/ပြင်ရန် တိုက်ရိုက် သုံးမည် ဖြစ်သည်။ ES module နှင့် class သဘောတရားသည် MCP TypeScript SDK ၏ subpath import နှင့် class hierarchy ကို နားလည်ရန် အခြေခံ ဖြစ်သည်။
