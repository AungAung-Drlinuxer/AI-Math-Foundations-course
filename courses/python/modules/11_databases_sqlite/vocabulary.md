# Module 11 — Vocabulary

ဤ module တွင် သုံးထားသည့် technical term များကို English အတိုင်းထားပြီး မြန်မာလို အတိုချုပ် ရှင်းပြထားသည်။

| Term | မြန်မာ ရှင်းလင်းချက် | တွေ့ရသည့်နေရာ |
|---|---|---|
| **relational table** | row နှင့် column ဖြင့် ဖွဲ့စည်းထားသည့် data သိမ်းဆည်းရာ ယူနစ်၊ column တစ်ခုစီတွင် အမျိုးအစား ရှိသည် | ၂။ Beginner |
| **column (field)** | အရာဝတ္ထု တစ်ခု၏ ဂုဏ်သတ္တိ တစ်ခုကို ကိုယ်စားပြုသည့် ဒေါင်လိုက် အပိုင်း (`INTEGER`, `TEXT`, `REAL`) | ၂။ Beginner |
| **PRIMARY KEY** | row တစ်ခုစီကို ထူးခြားစေသည့် column၊ `INTEGER PRIMARY KEY` ကို အလွတ်ထားလျှင် SQLite က အလိုအလျောက် တိုးပေးသည် | ၂။ Beginner |
| **connection** | database ချိတ်ဆက်မှုကို ကိုယ်စားပြုသည့် object၊ `commit()` နှင့် `rollback()` ကို ပိုင်ဆိုင်သည် | ၃။ Core |
| **cursor** | SQL statement ကို ပို့ပြီး ရလဒ်ကို ပြန်ယူသည့် object (`execute()`, `fetchall()`) | ၃။ Core |
| **commit()** | transaction ထဲရှိ ရေးမှုများကို disk ပေါ်တွင် တည်မြဲစေသည့် connection method | ၃။ Core |
| **rollback()** | လက်ရှိ transaction ၏ ရေးမှု အားလုံးကို ပယ်ဖျက်ပြီး မူလ အခြေအနေသို့ ပြန်ပို့သည် | ၃။ Core |
| **transaction** | ရေးမှု တစ်စုကို တစ်ခုတည်းသော ယူနစ်အဖြစ် သတ်မှတ်ခြင်း၊ အားလုံး အောင်မြင်သည် သို့မဟုတ် လုံးဝ ပျက်ပြယ်သည် | ၃။ Core |
| **executemany()** | statement တစ်ခုကို တစ်ကြိမ် prepare လုပ်ပြီး row တစ်ခုစီအတွက် ထပ် run သည့် cursor method | ၃။ Core |
| **lastrowid** | `INSERT` ပြီးနောက် နောက်ဆုံး ထည့်လိုက်သည့် row ၏ id ကို ပေးသည့် attribute | ၃။ Core |
| **rowcount** | `UPDATE`/`DELETE` တွင် ပြောင်းလဲခံရသည့် row အရေအတွက်ကို ပေးသည်၊ `SELECT` အတွက် -1 ဖြစ်သည် | ၃။ Core |
| **fetchone()** | ရလဒ် စာရင်းမှ row တစ်ခုတည်းကို ယူသည်၊ မရှိလျှင် `None` ပြန်သည် | ၃။ Core |
| **fetchall()** | ရလဒ် အားလုံးကို tuple များ၏ list အဖြစ် ယူသည်၊ ဒုတိယ အကြိမ် ခေါ်လျှင် list အလွတ် ရသည် | ၃။ Core |
| **parameterized query** | `?` placeholder နှင့် parameter tuple ဖြင့် တန်ဖိုးကို SQL စာသားနှင့် သီးခြား ပို့သည့် နည်းလမ်း | ၃။ Core |
| **SQL injection** | အသုံးပြုသူ စာသားကို SQL ထဲ တိုက်ရိုက် ပေါင်းထည့်သဖြင့် statement ၏ ဖွဲ့စည်းပုံ ပြောင်းလဲသွားသည့် အားနည်းချက် | ၃။ Core |
| **GROUP BY** | တူညီသည့် column တန်ဖိုး ရှိသည့် row များကို အုပ်စု တစ်ခုစီအဖြစ် စုစည်းသည့် SQL အပိုင်း | ၃။ Core |
| **aggregate function** | အုပ်စု တစ်ခုစီအတွက် တန်ဖိုး တစ်ခုတည်း တွက်သည့် function (`COUNT`, `SUM`, `AVG`, `MIN`, `MAX`) | ၃။ Core |
| **NULL** | "မသိသော တန်ဖိုး" ကို ကိုယ်စားပြုသည်၊ သုည သို့မဟုတ် ဗလာ စာသား မဟုတ်ပါ၊ `IS NULL` ဖြင့်သာ စစ်နိုင်သည် | ၄။ Advanced |
| **index** | column တစ်ခု၏ တန်ဖိုးများကို စီထားသည့် ဖွဲ့စည်းပုံ၊ `SCAN` ကို `SEARCH` အဖြစ် ပြောင်းပေးသည် | ၄။ Advanced |
| **constraint** | data ၏ မှန်ကန်မှုကို database အဆင့်တွင် ကာကွယ်သည့် သတ်မှတ်ချက် (`NOT NULL`, `UNIQUE`, `CHECK`, `FOREIGN KEY`) | ၄။ Advanced |
| **savepoint** | transaction အလယ်တွင် ရေးမှု တစ်စုကို သီးခြား ပြန်ဖျက်ရန် သတ်မှတ်သည့် အမှတ်အသား (`SAVEPOINT`, `ROLLBACK TO`) | ၄။ Advanced |
| **WAL** | write-ahead logging mode၊ ရေးသူနှင့် ဖတ်သူကို တစ်ပြိုင်နက် အလုပ်လုပ်ခွင့်ပြုသည့် journal mode (`-wal`, `-shm` ဖိုင်) | ၅။ Expert |
