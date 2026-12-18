# Module 12 — Quiz

မေးခွန်း ၆ ခု။ ရွေးချယ်စရာ ၄ ခုစီ။ အဖြေမှန်နှင့် ရှင်းလင်းချက်ကို အောက်တွင် ဖော်ပြထားသည်။

**မေးခွန်း 1။** Logger တစ်ခု၏ level ကို `WARNING` သတ်မှတ်ပြီး level ငါးခုစလုံးဖြင့် တစ်ကြောင်းစီ ရေးလျှင် handler သို့ ရောက်သည့် လိုင်း အရေအတွက်သည် မည်မျှနည်း။

- A. 2
- B. 3
- C. 4
- D. 5

**အဖြေ — B။** level သည် "ဤအဆင့်နှင့် အထက်" ကို လက်ခံသည်ဖြစ်သောကြောင့် `WARNING`၊ `ERROR`၊ `CRITICAL` သုံးခုသာ ရောက်သည်။ `DEBUG` နှင့် `INFO` သည် မမီသဖြင့် record ပင် မဖန်တီးပါ။

**မေးခွန်း 2။** `logging.basicConfig(level=logging.WARNING, force=True)` ခေါ်ပြီးနောက် `logging.info("x")` ကို ခေါ်လျှင် ဘာဖြစ်သနည်း။

- A. `INFO|x` လိုင်း ထွက်လာသည်။
- B. ဘာမှ မထွက်ပါ — record ပင် မဖန်တီးခံရပါ။
- C. သတိပေးချက် တစ်ခု ထွက်ပြီး level ကို INFO အလိုအလျောက် လျှော့သည်။
- D. Program သည် exception ဖြင့် ရပ်သည်။

**အဖြေ — B။** root logger ၏ level သည် WARNING ဖြစ်သဖြင့် INFO သည် မမီပါ။ `logging.warning("y")` ကမူ ထွက်သည်။ run ၍ စစ်ခဲ့သည် — `root.isEnabledFor(INFO)` သည် False ဖြစ်သည်။

**မေးခွန်း 3။** `RotatingFileHandler(maxBytes=250, backupCount=2)` တွင် စာသား ရှည်သည့် record ရှစ်ခု ရေးပြီးနောက် `rotate.log` ဖြင့် စသည့် ဖိုင် အရေအတွက်သည် မည်မျှနည်း။

- A. 1
- B. 2
- C. 3
- D. 8

**အဖြေ — B။** record လေးခုခန့် ရေးပြီးတိုင်း ဖိုင် လှည့်သဖြင့် ဖိုင် နှစ်ခု ဖြစ်သည် — လက်ရှိ `rotate.log` နှင့် အနောက်ဆုတ် `rotate.log.1`။ `backupCount=2` ဖြစ်သဖြင့် အများဆုံး ဖိုင် သုံးခုအထိ ရှိနိုင်သည်။ run ၍ စစ်ခဲ့သည် — 2 ဖိုင် ဖြစ်သည်။

**မေးခွန်း 4။** logger level = DEBUG၊ FileHandler level = WARNING သတ်မှတ်ပြီး `info`၊ `warning`၊ `error` သုံးကြောင်း ရေးလျှင် ဖိုင် ထဲတွင် လိုင်း မည်မျှ ရှိမည်နည်း။

- A. 0
- B. 1
- C. 2
- D. 3

**အဖြေ — C။** logger level သည် DEBUG ဖြစ်သဖြင့် record သုံးခုစလုံး ဖန်တီးခံရသည်။ Handler level သည် WARNING ဖြစ်သဖြင့် `warning` နှင့် `error` နှစ်ခုကိုသာ ဖိုင် ထဲ ရေးသည်။

**မေးခွန်း 5။** Parent logger `svc` ၏ level သည် `ERROR` ဖြစ်ပြီး child `svc.worker` ၏ level သည် `DEBUG` ဖြစ်သည်။ Child မှ `child.info("...")` ကို ရေးလျှင် parent ၏ handler သို့ ရောက်သလား။

- A. မရောက်ပါ — parent ၏ level သည် ERROR ဖြစ်သဖြင့် INFO ကို ရပ်တန့်သည်။
- B. ရောက်သည် — level စစ်ဆေးမှုသည် ဖန်တီးသည့် logger တွင်သာ တစ်ကြိမ် ဖြစ်ပြီး parent ၏ level ကို ပြန်မစစ်ပါ။
- C. error တစ်ခု ထွက်သည်။
- D. record သည် parent ၏ level အထိ မြှင့်ခံရသည်။

**အဖြေ — B။** record သည် parent သို့ ရောက်သည့်အခါ parent ၏ level ကို ပြန်မစစ်ဘဲ handler ၏ level ကိုသာ စစ်သည်။ ထို့ကြောင့် INFO record သည် parent ၏ handler သို့ ရောက်သည် — run ၍ စစ်ခဲ့သည်။

**မေးခွန်း 6။** Logger level = WARNING ဖြစ်ပြီး loop တွင် `logger.debug("noise")` ကို 1000 ကြိမ် ခေါ်လျှင် formatter က မည်မျှ ကြိမ် ခေါ်ခံရသနည်း။

- A. 0
- B. 1
- C. 500
- D. 1000

**အဖြေ — A။** DEBUG သည် WARNING မမီသဖြင့် record ပင် မဖန်တီးပါ။ ထို့ကြောင့် formatter ကို တစ်ကြိမ်မျှ မခေါ်ပါ။ Level ကို DEBUG သို့ ပြောင်းလျှင် 1000 ကြိမ် ဖြစ်သည် — run ၍ စစ်ခဲ့သည်။
