# Module 16 — Vocabulary

ဤ module တွင် သုံးထားသည့် technical term များကို English အတိုင်းထားပြီး မြန်မာလို အတိုချုပ် ရှင်းပြထားသည်။

| Term | မြန်မာ ရှင်းလင်းချက် | တွေ့ရသည့်နေရာ |
|---|---|---|
| **thread** | process တစ်ခုအတွင်း memory ကို မျှဝေပြီး GIL ကိုလည်း မျှဝေသည့် အလုပ်လုပ်သည့် လမ်းကြောင်း၊ concurrency ကို ပေးသည် | 2. Beginner |
| **process** | memory နှင့် GIL သီးခြား ရှိသည့် အလုပ်လုပ်သည့် အရာ၊ parallelism ကို ပေးသည် | 2. Beginner |
| **concurrency** | အလုပ်များကို အချိန်တစ်ခုတည်းတွင် စီမံခန့်ခွဲခြင်း၊ တစ်ကြိမ်လျှင် တစ်ခုသာ အမှန် run သည် | 1. ပြဿနာ |
| **parallelism** | အလုပ်များကို CPU core တစ်ခုစီတွင် တကယ် တစ်ပြိုင်နက် run ခြင်း | 1. ပြဿနာ |
| **GIL** | Global Interpreter Lock၊ CPython တွင် bytecode ကို တစ်ကြိမ်လျှင် thread တစ်ခုသာ run ခွင့်ပြုသည့် lock | 4. Advanced |
| **I/O-bound** | ဖိုင်၊ ကွန်ရက်၊ database စောင့်ဆိုင်းမှု များသည့် အလုပ်၊ thread သင့်တော်သည် | 1. ပြဿနာ |
| **CPU-bound** | ဂဏန်း တွက်ချက်မှု၊ ဒေတာ စီမံမှု များသည့် အလုပ်၊ process သင့်တော်သည် | 1. ပြဿနာ |
| **race condition** | thread များ shared state ကို တစ်ပြိုင်နက် ပြင်သဖြင့် ရလဒ် မှားခြင်း | 3. Core |
| **Lock** | with block အတွင်း ကုဒ်ကို တစ်ကြိမ်လျှင် thread တစ်ခုသာ ဝင်ခွင့်ပြုသည့် ကာကွယ်မှု | 3. Core |
| **RLock** | thread တစ်ခုတည်း ထပ်ခါ ရယူနိုင်သည့် lock၊ သာမန် Lock ကို ထပ်ရယူလျှင် deadlock ဖြစ်သည် | 2. Beginner |
| **deadlock** | thread နှစ်ခုက lock နှစ်ခုကို ဆန့်ကျင်ဘက် အစီအစဉ်ဖြင့် ရယူသဖြင့် နှစ်ခုလုံး ရပ်နေခြင်း | 4. Advanced |
| **threading.Thread** | target နှင့် args ဖြင့် thread object ဖန်တီးသည့် class | 3. Core |
| **join()** | ခေါ်သူ thread ကို ခေါ်ခံရသည့် thread ပြီးသည်အထိ ရပ်စောင့်စေသည်၊ တန်ဖိုး မပြန်ပါ | 3. Core |
| **daemon thread** | main thread ပြီးသည်နှင့် အလုပ်လယ်တွင် ရပ်သွားသည့် thread | 2. Beginner |
| **shared state** | thread များ တစ်ပြိုင်နက် ပြင်နိုင်သည့် မျှဝေ variable၊ Lock လိုအပ်သည် | 3. Core |
| **nondeterminism** | thread များ၏ ရောနှောမှု အစီအစဉ်ကို ကြိုတင် မသိနိုင်ခြင်း | 2. Beginner |
| **threading.Barrier** | thread N ခု မရောက်မချင်း ရောက်ပြီးသည့် thread ကို ရပ်စောင့်စေသည့် ကိရိယာ | 3. Core |
| **ThreadPoolExecutor** | thread အစုကို ဖန်တီးပြီး အလုပ်များကို တန်းစီ ခွဲပေးသည့် class | 3. Core |
| **Future** | နောက်မှ ရမည့် ရလဒ်ကို ကိုယ်စားပြုသည့် object၊ result() နှင့် done() ပါသည် | 3. Core |
| **multiprocessing.Pool** | process အစုကို ဖန်တီးပြီး map ဖြင့် အလုပ်ခွဲပေးသည်၊ ရလဒ် အစီအစဉ် မပြောင်းပါ | 3. Core |
| **ProcessPoolExecutor** | concurrent.futures ၏ process အစုဗားရှင်း၊ Future API ပေးသည် | 3. Core |
| **pickle** | process များအကြား ပို့သည့် object ကို byte အဖြစ် ပြောင်းသည့် လုပ်ငန်းစဉ်၊ ကုန်ကျစရိတ် ရှိသည် | 4. Advanced |
| **switch interval** | thread တစ်ခုက GIL ကို မည်မျှ ကြာကြာ ကိုင်ထားနိုင်သည်ကို သတ်မှတ်သည့် တန်ဖိုး | 5. Expert |
