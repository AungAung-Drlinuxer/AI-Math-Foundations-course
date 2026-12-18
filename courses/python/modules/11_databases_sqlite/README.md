# Module 11 — Databases နှင့် SQLite

## ဤ module တွင် ဘာများ ပါဝင်သည်

Python program တစ်ခုတွင် data ကို list သို့မဟုတ် dict ဖြင့် သိမ်းထားလျှင်
program ပိတ်သည်နှင့် data အားလုံး ပျောက်ကွယ်သွားသည်။ ဤ module သည် data ကို
disk ပေါ်တွင် တည်မြဲစွာ သိမ်းဆည်းရန် relational database နှင့် SQL ကို
မိတ်ဆက်ပေးသည်။ သင်ခန်းစာ တစ်လျှောက်လုံးတွင် Python ၏ built-in
`sqlite3` module ကိုသာ အသုံးပြုမည် ဖြစ်သောကြောင့် database server
တစ်ခု ထည့်သွင်း တပ်ဆင်ရန် မလိုအပ်ပါ။

## ဤ module ပြီးဆုံးလျှင် လုပ်နိုင်လာမည့် အရာများ

- relational table တစ်ခုကို column အမျိုးအစား သတ်မှတ်ပြီး ဖန်တီးနိုင်မည်။
- `INSERT`, `SELECT`, `UPDATE`, `DELETE` ဖြင့် data ကို စီမံနိုင်မည်။
- connection နှင့် cursor ၏ တာဝန်ခွဲဝေမှုကို နားလည်မည်။
- `?` placeholder ဖြင့် parameterized query ရေးပြီး SQL injection ကို
  ကာကွယ်နိုင်မည်။
- transaction, `commit`, `rollback` ဖြင့် data သမာဓိကို ထိန်းနိုင်မည်။
- `GROUP BY` နှင့် aggregate function များဖြင့် အနှစ်ချုပ် ရလဒ် ထုတ်နိုင်မည်။

## သင်ခန်းစာ စာရင်း

1. ပြဿနာ — memory ထဲမှာ သိမ်းထားသည့် data ပျောက်ခြင်း
2. relational table ဆိုသည်မှာ
3. connection နှင့် cursor
4. CRUD — `CREATE`, `INSERT`, `SELECT`, `UPDATE`, `DELETE`
5. parameterized query နှင့် SQL injection
6. transaction နှင့် `rollback`
7. aggregate query
8. အမှားများ နှင့် သတိပြုရန်

## ဖိုင်တစ်ခုစီ၏ အခန်းကဏ္ဍ

| ဖိုင် | အခန်းကဏ္ဍ |
|---|---|
| `README.md` | module ၏ ရည်မှန်းချက် နှင့် ဖိုင်များ၏ လမ်းညွှန် |
| `explanation.md` | သဘောတရား၊ ပုံများ၊ run နိုင်သည့် code နမူနာများ |
| `exercise.md` | ကိုယ်တိုင် ရေးရမည့် လေ့ကျင့်ခန်း ၆ ခု |
| `solution.md` | လေ့ကျင့်ခန်း ၆ ခု၏ အဖြေ နှင့် မျှော်လင့်ရလဒ် |
| `lab.py` | အဖြေများကို အလိုအလျောက် စမ်းသပ်သည့် script |

## Run command

```bash
python3 modules/11_databases_sqlite/lab.py
```

`lab.py` သည် `sqlite3` ၏ `:memory:` database ကိုသာ အသုံးပြုသည်။
ထို့ကြောင့် disk ပေါ်တွင် ဖိုင် မကျန်ရှိစေရ။ နောက်ဆုံး လိုင်းတွင်
`[PASS] All 6/6 exercises passed successfully.` ကို ထုတ်လျှင်
လေ့ကျင့်ခန်း အားလုံး အောင်မြင်သည်။
