# Module 06 — Quiz

မေးခွန်း ၆ ခု။ ရွေးချယ်စရာ ၄ ခုစီ။ အဖြေမှန်နှင့် ရှင်းလင်းချက်ကို အောက်တွင် ဖော်ပြထားသည်။

**မေးခွန်း 1။** ဖိုင် တစ်ခု အလွတ် ဖြစ်သည့် အခြေအနေမှ စ၍ အောက်ပါ code ကို run လျှင် ဖိုင် ထဲ ရောက်သည့် အတိအကျ စာသားကား အဘယ်နည်း။

```python
with open(path, "w", encoding="utf-8") as handle:
    handle.write("first")
    handle.write("second")
```

- A. `'first\nsecond\n'`
- B. `'firstsecond'`
- C. `'first second'`
- D. `'first\nsecond'`

**အဖြေ — B။** `write()` သည် `print()` နှင့် မတူဘဲ လိုင်းအသစ် မထည့်ပါ။ ထို့ကြောင့် စာသား နှစ်ခု ကပ်သွားသည်။ လိုင်းအသစ် လိုလျှင် `"\n"` ကို ကိုယ်တိုင် ရေးရသည်။

**မေးခွန်း 2။** ဖိုင်၏ အကြောင်းအရာသည် `'hello\n'` ဖြစ်သည်။ အောက်ပါ code ၏ ရလဒ်ကား အဘယ်နည်း။

```python
with open(path, "r", encoding="utf-8") as handle:
    print(repr(handle.read()))
    print(repr(handle.read()))
```

- A. `'hello\n'` နှင့် `'hello\n'`
- B. `'hello\n'` နှင့် `''`
- C. `''` နှင့် `'hello\n'`
- D. `'hello\n'` နှင့် `'hello'`

**အဖြေ — B။** ပထမ `read()` ပြီးနောက် pointer သည် ဖိုင် အဆုံးတွင် ရှိသည်။ ဒုတိယ အကြိမ် `read()` ခေါ်သည့်အခါ ဖတ်ရန် ကျန် မရှိသဖြင့် string အလွတ် ရသည်။ ပြန်ဖတ်လိုလျှင် `seek(0)` ကို ခေါ်ရသည်။

**မေးခွန်း 3။** အောက်ပါ code ပြီးဆုံးသည့်အခါ ဖိုင်၏ နောက်ဆုံး အကြောင်းအရာကား အဘယ်နည်း။

```python
with open(path, "w", encoding="utf-8") as handle:
    handle.write("first version\n")
with open(path, "w", encoding="utf-8") as handle:
    handle.write("second version\n")
with open(path, "a", encoding="utf-8") as handle:
    handle.write("appended line\n")
```

- A. `'first version\nsecond version\nappended line\n'`
- B. `'second version\nappended line\n'`
- C. `'second version\n'`
- D. `'appended line\n'`

**အဖြေ — B။** `w` mode သည် ဖိုင် ရှိပြီးသား ဖြစ်လျှင် အဟောင်း အားလုံးကို ဖြတ်တောက်သည်။ ထို့ကြောင့် ဒုတိယ အကြိမ်တွင် `first version` ပျောက်သည်။ `a` mode သည် အဆုံးတွင် ထပ်ထည့်ပြီး အဟောင်းကို ထိန်းထားသည်။

**မေးခွန်း 4။** CSV ဖိုင် တစ်ခုကို `csv.DictReader` ဖြင့် ဖတ်သည့်အခါ ကော်လံ တစ်ခုစီ၏ တန်ဖိုး (ဥပမာ `age`) ၏ အမျိုးအစားကား အဘယ်နည်း။

- A. int
- B. float
- C. str
- D. ကော်လံ အလိုက် ကွာသည်

**အဖြေ — C။** CSV တွင် ဒေတာ အားလုံးသည် စာသား ဖြစ်သည်။ `32` သည် `'32'` အဖြစ် ရသည်။ ဂဏန်း တွက်ချက်ရန် `int(row["age"])` ဖြင့် ပြောင်းရသည်။

**မေးခွန်း 5။** အောက်ပါ code ၏ ရလဒ်ကား အဘယ်နည်း။

```python
text = "café မြန်မာ"
data = text.encode("utf-8")
print(len(text), len(data))
```

- A. 11 11
- B. 11 24
- C. 24 11
- D. 12 24

**အဖြေ — B။** စာလုံး 11 ခု ရှိသည်။ `é` သည် byte နှစ်ခု၊ မြန်မာ စာလုံး တစ်ခုစီသည် UTF-8 တွင် byte သုံးခု သုံးသဖြင့် byte စုစုပေါင်းသည် 24 ဖြစ်သည်။ စာလုံး အရေအတွက်နှင့် byte အရေအတွက် တူ မဟုတ်ပါ။

**မေးခွန်း 6။** ဖိုင် တစ်ခုကို ရေးပြီးနောက် `close()` သို့မဟုတ် `flush()` မခေါ်ရသေးသည့် အခြေအနေတွင် အောက်ပါ code ကို run လျှင် ရလဒ်ကား အဘယ်နည်း။

```python
writer = open(path, "w", encoding="utf-8")
writer.write("buffered line\n")
with open(path, "r", encoding="utf-8") as reader:
    print(repr(reader.read()))
```

- A. `'buffered line\n'`
- B. `''`
- C. `'buffered'`
- D. FileNotFoundError

**အဖြေ — B။** `write()` လုပ်သည့် ဒေတာသည် Python ၏ buffer ထဲတွင် ရှိနေဆဲ ဖြစ်ပြီး disk ပေါ် မရောက်သေးပါ။ ဒုတိယ handle က မည်သည့် ဒေတာကို မှ မမြင်ပါ။ `flush()` ကို ခေါ်မှ OS ထံ ရောက်သည်။
