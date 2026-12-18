# Module 11 — Quiz

မေးခွန်း ၆ ခု။ ရွေးချယ်စရာ ၄ ခုစီ။ အဖြေမှန်နှင့် ရှင်းလင်းချက်ကို အောက်တွင် ဖော်ပြထားသည်။

**မေးခွန်း 1။** `connection` နှင့် `cursor` ၏ တာဝန် ခွဲဝေမှုတွင် မှန်ကန်သည့် အချက်ကို ရွေးပါ။

- A. `commit()` နှင့် `rollback()` သည် cursor ၏ method ဖြစ်သည်။
- B. SQL statement ကို `execute()` ဖြင့် ပို့ပြီး ရလဒ် ယူသည့် object မှာ connection ဖြစ်သည်။
- C. connection သည် ချိတ်ဆက်မှုနှင့် transaction ကို ပိုင်ဆိုင်ပြီး cursor သည် SQL ပို့ကာ ရလဒ် ယူသည်။
- D. connection နှင့် cursor သည် တာဝန် တူညီပြီး အစားထိုး သုံးနိုင်သည်။

**အဖြေ — C။** connection သည် database ချိတ်ဆက်မှုကို ကိုယ်စားပြုပြီး `commit()` နှင့် `rollback()` ကို ပိုင်ဆိုင်သည်။ cursor သည် `execute()` ဖြင့် SQL ပို့ပြီး `fetchone()` သို့မဟုတ် `fetchall()` ဖြင့် ရလဒ် ယူသည်။

**မေးခွန်း 2။** ဖိုင် database တစ်ခုတွင် `INSERT` လုပ်ပြီးနောက် `commit()` မခေါ်ဘဲ connection ကို ပိတ်လိုက်လျှင် ဘာဖြစ်သနည်း။

- A. Row သည် ဖိုင် ပေါ်တွင် တည်မြဲပြီး အခြား connection က ချက်ချင်း မြင်သည်။
- B. Row သည် မတည်မြဲဘဲ ပျက်ပြယ်ပြီး အခြား connection က row အရေအတွက်ကို 0 အဖြစ် မြင်သည်။
- C. `commit()` မပါလျှင် SQLite က အလိုအလျောက် commit လုပ်သည်။
- D. Row သည် ဖိုင် ထဲ ကျန်သော်လည်း `SELECT` ဖြင့် ရှာ၍ မရပါ။

**အဖြေ — B။** `commit()` မခေါ်လျှင် ပြောင်းလဲမှုသည် မတည်မြဲပါ။ ဒုတိယ connection က `SELECT COUNT(*)` အတွက် 0 ကို ရရှိသည် — run ၍ စစ်ထားသည်။

**မေးခွန်း 3။** `sales` table တွင် (`North`,100)၊ (`South`,200)၊ (`North`,150)၊ (`East`,250)၊ (`South`,50) ရှိသည်။ `SELECT region, SUM(amount) FROM sales GROUP BY region ORDER BY region` ၏ ရလဒ်သည် ဘယ်ဟာ ဖြစ်သနည်း။

- A. [('East', 250), ('North', 250), ('South', 250)]
- B. [('East', 250), ('North', 150), ('South', 200)]
- C. [('North', 250), ('South', 250), ('East', 250), ('North', 150), ('South', 50)]
- D. [('East', 250), ('North', 250), ('South', 250), ('Total', 750)]

**အဖြေ — A။** `GROUP BY region` သည် တူညီသည့် ဒေသကို အုပ်စု တစ်ခုအဖြစ် စုပြီး `SUM(amount)` က အုပ်စု တစ်ခုစီ၏ ပေါင်းလဒ်ကို ပေးသည်။ ဒေသ တစ်ခုစီသည် 250 စီ ဖြစ်ပြီး စုစုပေါင်း 750 နှင့် ညီသည်။

**မေးခွန်း 4။** employees table တွင် row သုံးခု ရှိပြီး အသုံးပြုသူက `Bob' OR '1'='1` ကို အမည်အဖြစ် ထည့်သည်။ f-string ဖြင့် ပေါင်းသည့် နည်းလမ်းနှင့် `?` placeholder နည်းလမ်း၏ `COUNT(*)` ရလဒ် နှစ်ခုကို မှန်ကန်စွာ ဖော်ပြသည့် စုံတွဲကို ရွေးပါ။

- A. f-string = 0၊ `?` = 0
- B. f-string = 3၊ `?` = 3
- C. f-string = 3၊ `?` = 0
- D. f-string = 0၊ `?` = 3

**အဖြေ — C။** f-string ဖြင့် ပေါင်းလျှင် `'` သည် string အဆုံးသတ်အဖြစ် အလုပ်လုပ်သဖြင့် `OR '1'='1` သည် condition အသစ် ဖြစ်လာပြီး row အားလုံးကို ရသည် (3)။ `?` ဖြင့် ပို့လျှင် တန်ဖိုး တစ်ခုလုံးကို အမည်အဖြစ်သာ ယူသဖြင့် 0 ကို ရသည်။

**မေးခွန်း 5။** Table တစ်ခုတွင် age တန်ဖိုးများ 30၊ NULL၊ 40 ရှိသည်။ `SELECT COUNT(*) FROM t WHERE age <> 30` ၏ ရလဒ်သည် ဘယ်ဟာ ဖြစ်သနည်း။

- A. 0
- B. 1
- C. 2
- D. 3

**အဖြေ — B။** `age <> 30` သည် NULL row အတွက် UNKNOWN ဖြစ်သဖြင့် ထို row ကို ဖယ်ထုတ်သည်။ ကျန်ရှိသည့် 40 တစ်ခုတည်းသာ ကိုက်ညီသဖြင့် 1 ဖြစ်သည်။ NULL ပါ အလိုလျှင် `OR age IS NULL` ကို ထပ်ထည့်ရပြီး ရလဒ်သည် 2 ဖြစ်လာသည်။

**မေးခွန်း 6။** employees table တွင် `department` အတွက် index ဖန်တီးပြီးနောက် `SELECT * FROM employees WHERE age > ?` ကို `EXPLAIN QUERY PLAN` ဖြင့် စစ်လျှင် ဘာကို ရသနည်း။

- A. SEARCH employees USING INDEX idx_emp_dept (age=?)
- B. SCAN employees
- C. USE TEMP B-TREE FOR ORDER BY
- D. error — age အတွက် index မရှိသဖြင့် query မရပါ

**အဖြေ — B။** Index သည် `department` column အတွက်သာ ဖြစ်သဖြင့် `age` ဖြင့် ရှာသည့်အခါ အသုံးမပြုနိုင်ပါ။ ထို့ကြောင့် SQLite သည် table တစ်ခုလုံးကို အစဉ်လိုက် ဖတ်သည် (SCAN)။ index ကို အသုံးပြုသည်မှာ `department` ဖြင့် ရှာသည့်အခါသာ ဖြစ်သည်။
