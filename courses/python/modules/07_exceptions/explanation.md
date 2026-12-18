# Module 07 — Exception Handling

## 0. ဤ module ကို မည်သို့ ဖတ်ရမည်

ဤ module ကို အဆင့် လေးဆင့်ဖြင့် ဖွဲ့စည်းထားသည်။ အဆင့်တစ်ခုစီသည် ယခင်အဆင့်၏
အကြောင်းအရာကို ထပ်ခါ မရှင်းပြပါ။ အဆင့်တစ်ခုစီတွင် အသစ်သော အယူအဆ၊ အသစ်သော
code နမူနာ နှင့် အသစ်သော သတိထားရမည့် အချက် ပါဝင်သည်။ ထို့ကြောင့် အဆင့်တစ်ခုကို
ကျော်လိုက်လျှင် နောက်အဆင့်တွင် ရှင်းလင်းချက် လိုအပ်နေသည့် အချက် ကျန်ခဲ့မည်။
အဆင့်တစ်ခုစီ၏ နောက်ဆုံးတွင် ထို အဆင့်မှ ရရှိသင့်သည့် စွမ်းရည်ကို စာရင်းပြုထားသည်။

| အဆင့် | မည်သူအတွက် | ရရှိမည့် စွမ်းရည် | အခန်း |
|---|---|---|---|
| 1 — Beginner | exception နှင့် ပထမဆုံး ကြုံသူ | exception ဆိုသည်မှာ ဘာလဲ၊ traceback ကို မည်သို့ ဖတ်ရမည် | §2 |
| 2 — Core | နေ့စဉ် code ရေးသူ | `try/except/else/finally`၊ သီးခြား အမျိုးအစား ဖမ်းခြင်း၊ `raise`၊ custom class | §3 |
| 3 — Advanced | library နှင့် framework ရေးသူ | handler အစီအစဉ်၊ `finally` ၏ ထောင်ချောက်၊ chaining၊ re-raise | §4 |
| 4 — Expert | production code ပိုင်ရှင် | CPython bytecode၊ zero-cost model၊ တိုင်းတာမှု၊ design ရွေးချယ်မှု | §5 |

§6 တွင် နှိုင်းယှဉ်ဇယားများ၊ §7 တွင် မည်သည့် အဆင့်ကို ဘယ်အချိန် သုံးရမည် ဆိုသည့်
ဆုံးဖြတ်ချက် လမ်းညွှန်၊ §8 တွင် အဖြစ်များသည့် အမှားများ၊ §9 တွင် ကိုယ်တိုင် စစ်ဆေးရန်
မေးခွန်း ကိုးခု နှင့် §10 တွင် အနှစ်ချုပ် ရှိသည်။ စာမေးပွဲ အတွက် ပြင်ဆင်သူသည် §6 နှင့်
§10 ကို အရင် ဖတ်ပြီး နောက်မှ အဆင့်များသို့ ပြန်ဆင်းနိုင်သည်။

code နမူနာအားလုံးကို Python 3.12 တွင် run ပြီး ရရှိသည့် output ကို `# →` မှတ်ချက်
အဖြစ် code block အတွင်း တိုက်ရိုက် ထည့်ထားသည်။ traceback ပါသည့် နမူနာများကို
`demo.py` ဟူသည့် အမည်ဖြင့် run သဖြင့် ဖိုင်လမ်းကြောင်း နှင့် လိုင်းနံပါတ်များသည်
စာတွင် ပြထားသည့် အတိုင်း တိတိကျကျ ကိုက်ညီသည်။ မိမိ computer တွင် run လျှင်
လမ်းကြောင်း အစိတ်အပိုင်းသာ ကွာခြားမည်။ လိုင်းနံပါတ်များ မကိုက်ညီလျှင် code block ကို
ဖိုင်အဖြစ် သိမ်းသည့်အခါ ရှေ့ဆုံးလိုင်း အနေအထား ပြောင်းသွားခြင်းကြောင့် ဖြစ်သည်။

## 1. ပြဿနာ — error တစ်ခုက program တစ်ခုလုံးကို ရပ်စေခြင်း

program တစ်ခုသည် ပြင်ပမှ ရောက်လာသည့် အချက်အလက်အပေါ် မှီခိုသည်။
အသုံးပြုသူ ရိုက်ထည့်သည့် စာသား၊ ဖိုင်စနစ်တွင် ဖိုင် ရှိ/မရှိ၊ ကွန်ရက်၏ တုံ့ပြန်မှု၊
database မှ ပြန်လာသည့် အတန်း စသည့် အချက်များကို program က ကြိုတင် မသိနိုင်ပါ။
ထို အချက်များထဲမှ တစ်ခု မမျှော်လင့်သည့် ပုံစံဖြင့် ပြောင်းလဲသွားလျှင် Python သည်
exception ကို မြှင့်တင်ပြီး လက်ရှိ လုပ်ဆောင်ချက်ကို ချက်ချင်း ရပ်စေသည်။

```python
def average(values):
    return sum(values) / len(values)

print(average([10, 20, 30]))
print(average([1, 2]))
print(average([]))

# → 20.0
# → 1.5
# → Traceback (most recent call last):
# →   File "demo.py", line 6, in <module>
# →     print(average([]))
# →           ^^^^^^^^^^^
# →   File "demo.py", line 2, in average
# →     return sum(values) / len(values)
# →            ~~~~~~~~~~~~^~~~~~~~~~~~~
# → ZeroDivisionError: division by zero
```

ပထမ ခေါ်ဆိုမှု နှစ်ခုက `20.0` နှင့် `1.5` ကို ပြသည်။ တတိယ ခေါ်ဆိုမှုတွင် `len([])` က
`0` ဖြစ်သဖြင့် သုညဖြင့် စားခြင်း ဖြစ်ပေါ်ပြီး `ZeroDivisionError` မြှင့်တင်သည်။
ထို အခြေအနေတွင် program သည် ကျန်သည့် လုပ်ဆောင်ချက်များကို မလုပ်တော့ဘဲ ရပ်တန့်သည်။
shell တွင် run လျှင် exit code သည် `1` ဖြစ်သည်။ ထို အချက်ကို မှတ်ထားရန် အရေးကြီးသည်။
script တစ်ခု ကျရှုံးခြင်း နှင့် အောင်မြင်ခြင်းကို process တစ်ခုက exit code ဖြင့်
ခွဲခြားသည်။ exception ကို ဖမ်းပြီး မှားယွင်းသည့် အဖြေကို ပြန်ပေးလိုက်လျှင် exit code
သည် `0` ဖြစ်သွားပြီး ခေါ်သူသည် ကျရှုံးမှုကို လုံးဝ မသိတော့ပါ။

ဤ traceback ကို အောက်မှ အပေါ်သို့ ဖတ်သည်။ အောက်ဆုံးလိုင်း
`ZeroDivisionError: division by zero` က ဘာ မှားသည်ကို ပြသည်။ ထို အပေါ်ရှိ လိုင်း
`File "demo.py", line 2, in average` က အမှား အမှန်တကယ် ဖြစ်သည့် နေရာ ဖြစ်သည်။
၎င်း၏ အောက်ရှိ `~~~~~~~~~~~~^~~~~~~~~~~~~` သည် မည်သည့် အပိုင်းအခြားက မှားသည်ကို
ညွှန်ပြသည်။ `sum(values) / len(values)` တွင် ညာဘက် အပိုင်း `len(values)` က `0`
ဖြစ်နေသည်ကို မြှားခေါင်းက ပြသည်။ ထို အပေါ်ရှိ လိုင်းက ထို function ကို ဘယ်သူ
ခေါ်ခဲ့သည်ကို ပြသည်။ ဤနေရာတွင် လိုင်း ၆ ရှိ `print(average([]))` ဖြစ်သည်။

ထို ဖွဲ့စည်းပုံက ပြဿနာ ရှာရာတွင် အစီအစဉ် နှစ်ခုကို ပေးသည်။ ပထမ၊ အောက်ဆုံး frame
(လိုင်း ၂) သို့ သွားပြီး ထို လိုင်းရှိ တန်ဖိုးများ မည်သို့ ဖြစ်နေသည်ကို စစ်သည်။
ဒုတိယ၊ အထက်သို့ တက်၍ ခေါ်ဆိုမှု အစီအစဉ်ကို လိုက်ကြည့်ပြီး မည်သည့် ခေါ်ဆိုမှုက
မမျှော်လင့်သည့် တန်ဖိုး ရောက်လာသည်ကို ရှာသည်။ ဤ ဥပမာတွင် အမှား ရှာရန် အချိန်
တိုတိုဖြင့် ရနိုင်သည်။ သို့သော် လုပ်ဆောင်ချက် တစ်သောင်း လုပ်နေသည့် batch job တွင်
မှားသည့် အတန်း တစ်ခုက လုပ်ဆောင်ချက် ကိုးရာတွင် ရပ်သွားလျှင် အချိန် နှင့် အလုပ်များ
ဆုံးရှုံးသည်။ ထို အခြေအနေမျိုးတွင် error ကို ဖမ်းပြီး မှတ်တမ်းတင်ကာ ကျန်အတန်းများကို
ဆက်လုပ်ခြင်းက ပိုမို သင့်လျော်သည်။

error ကို ဖုံးကွယ်မထားခြင်းသည် မှားသည့် အလေ့အထ မဟုတ်ပါ။ သို့သော် အသုံးပြုသူ
ထည့်သွင်းမှု မှားယွင်းခြင်းကဲ့သို့ ကြိုတင် မျှော်လင့်နိုင်သည့် အခြေအနေတွင် program ကို
ဆက်လက် run စေပြီး ရှင်းလင်းသည့် သတင်းစကား ပြခြင်းက ပိုမို သင့်လျော်သည်။ ထို
လုပ်ဆောင်ချက်ကို exception handling ဟု ခေါ်သည်။ အဓိကအချက်မှာ exception ကို
"မဖြစ်စေရန် ဖုံးကွယ်ခြင်း" မဟုတ်ဘဲ "ဖြစ်သည့်အခါ ဘယ်သူ ဆုံးဖြတ်မည်" ကို ရွေးချယ်ခြင်း
ဖြစ်သည်။ ထို ဆုံးဖြတ်ချက်ကို အချက်အလက် အများဆုံး ရှိသည့် နေရာတွင် ချရသည်။

error ကို မည်သည့်နေရာတွင် ဖမ်းမည် ဆိုသည့် မေးခွန်းကို ရှေ့ဆက်အခန်းများတွင်
အဆင့်ဆင့် ဖြေသည်။ Beginner အဆင့်က exception ဘယ်သို့ သွားသည်ကို၊ Core အဆင့်က
ဖမ်းသည့် နည်းလမ်းများကို၊ Advanced အဆင့်က အစီအစဉ် နှင့် chaining ကို၊ Expert အဆင့်က
CPython ၏ တကယ့် အပြုအမူ နှင့် production ပုံစံကို ပြသည်။

## 2. အဆင့် ၁ — Beginner: exception ဆိုသည်မှာ ခရီးသွား object တစ်ခု

### 2.1 ရိုးရှင်းသည့် စိတ်ပုံရိပ်

exception ကို "error စာသား" အဖြစ် မမြင်ပါနှင့်။ exception သည် object တစ်ခု ဖြစ်သည်။
ထို object တွင် အမျိုးအစား (class)၊ သတင်းစကား၊ ဖြစ်ပေါ်ခဲ့သည့် နေရာ၏ မှတ်တမ်း
(traceback) ပါဝင်သည်။ program တစ်ခုတွင် လိုင်းတစ်လိုင်း မှားလျှင် Python က ထို
object ကို ဖန်တီးပြီး လက်ရှိ function ကို ချက်ချင်း ရပ်စေသည်။ ထို့နောက် ထို function ကို
ခေါ်ခဲ့သည့် function သို့ ပြန်တက်သည်။ ထို လုပ်ငန်းစဉ်ကို "unwind" ဟု ခေါ်သည်။
တစ်နေရာရာတွင် `except` က ထို object ကို ဖမ်းမိလျှင် unwind ရပ်ပြီး ထို နေရာမှ
program ဆက်လက် run သည်။ မည်သူမျှ မဖမ်းလျှင် unwind သည် program ၏ အပြင်ဘက်
အထိ ဆက်သွားပြီး Python က traceback ကို ပြသည်။

ထို စိတ်ပုံရိပ်တွင် အချက် သုံးချက် ပါဝင်သည်။ ပထမ၊ exception ကို ဖန်တီးသည့် နေရာ
တစ်ခု ရှိသည်။ ဒုတိယ၊ ဖန်တီးပြီးသည်နှင့် အောက်ပိုင်း code ကို လုံးဝ မလုပ်တော့ပါ။
တတိယ၊ ဖမ်းသည့် နေရာကို မတွေ့မချင်း အပေါ်သို့ တက်သည်။ ဤ သုံးချက်ကို နားလည်လျှင်
exception handling ၏ ကျန်အပိုင်း အားလုံးသည် ထို သုံးချက်၏ အသုံးချမှုများ ဖြစ်သည်။

```python
def inner(x):
    return 10 / x

print(inner(2))
print(inner(0))
print("never printed")

# → 5.0
# → Traceback (most recent call last):
# →   File "demo.py", line 5, in <module>
# →     print(inner(0))
# →           ^^^^^^^^
# →   File "demo.py", line 2, in inner
# →     return 10 / x
# →            ~~~^~~
# → ZeroDivisionError: division by zero
```

ဤ နမူနာတွင် `print(inner(2))` က `5.0` ကို ပြသည်။ ထို့နောက် `inner(0)` က
`ZeroDivisionError` ကို ဖန်တီးသည်။ `print("never printed")` လိုင်းသို့ မရောက်တော့ပါ။
ထို လိုင်း မပေါ်ခြင်းသည် အမှား မဟုတ်ပါ။ exception က ထို လိုင်းကို ကျော်သွားခြင်း
ဖြစ်သည်။ traceback တွင် frame နှစ်ခု ပါသည်။ အောက်ဆုံးက `inner` ထဲရှိ လိုင်း ၂၊
အပေါ်ဆုံးက `<module>` ထဲရှိ လိုင်း ၅ ဖြစ်သည်။ `<module>` ဆိုသည်မှာ ဖိုင်၏
ထိပ်တန်း အဆင့် ဖြစ်သည်။ function တစ်ခုထဲ မဟုတ်သည့် code အားလုံး ထို frame တွင်
run သည်။

### 2.2 ခေါ်ဆိုမှု တစ်ခုစီတွင် frame တစ်ခု

Python သည် function တစ်ခုကို ခေါ်တိုင်း ထို ခေါ်ဆိုမှုအတွက် မှတ်တမ်း တစ်ခု ဖန်တီးသည်။
ထို မှတ်တမ်းကို frame ဟု ခေါ်သည်။ frame တွင် ထို function ၏ local variable များ၊
လက်ရှိ run နေသည့် လိုင်းနံပါတ် နှင့် ဘယ်နေရာမှ ခေါ်ခဲ့သည်ဆိုသည့် အချက် ပါဝင်သည်။
frame များသည် stack တစ်ခု အဖြစ် စီထားသည်။ အပေါ်ဆုံး frame သည် လက်ရှိ run နေသည့်
function ဖြစ်သည်။ exception ဖြစ်ပေါ်လျှင် Python သည် ထို stack ကို အပေါ်မှ တစ်ခုချင်း
ဖျက်လိုက်သည်။ ထို အခြေအနေကို အောက်ပါ ပုံက ပြသည်။

```text
+------------------------------+
| frame 3  <module>    line 9  |
|   locals: -                  |
+------------------------------+
| frame 2  outer       line 6  |
|   locals: x = 0              |
+------------------------------+
| frame 1  inner       line 2  |
|   locals: x = 0              |
|   10 / x  <-- raises here    |
+------------------------------+
```

**Figure 1 — exception ဖြစ်ပေါ်ချိန် frame stack ၏ အနေအထား**

ပုံရှင်းလင်းချက်။ ပုံကို အောက်မှ အပေါ်သို့ ဖတ်သည်။ အောက်ဆုံး frame သည် လက်ရှိ
run နေသည့် `inner` ဖြစ်ပြီး `x = 0` ကို ကိုင်ထားသည်။ ထို frame ၏ လိုင်း ၂ တွင်
`10 / x` က သုညဖြင့် စားသဖြင့် exception ဖြစ်ပေါ်သည်။ Python က ထို frame ကို
ဖျက်လိုက်ပြီး အထက်ရှိ `outer` frame သို့ ပြန်တက်သည်။ `outer` တွင် `x = 0` ရှိပြီး
လိုင်း ၆ တွင် `inner(x)` ကို ခေါ်ခဲ့သည်ကို တွေ့နိုင်သည်။ ထို frame တွင် `except`
မရှိလျှင် ဆက်တက်ပြီး `<module>` frame သို့ ရောက်သည်။ ထို frame တွင်လည်း မဖမ်းလျှင်
stack ကုန်သွားပြီး Python က traceback ကို ပြသည်။ frame တစ်ခုစီတွင် ထို function ၏
local variable များ ကျန်နေသည်ကို သတိထားပါ။ ထို အချက်ကြောင့် traceback သည်
"ဘယ်နေရာတွင် ဘယ်တန်ဖိုးဖြင့် မှားသည်" ကို ပြနိုင်သည်။

### 2.3 program တစ်ခုကို အဆင့်လိုက် လိုက်ကြည့်ခြင်း

စာသားဖြင့် ရှင်းပြခြင်းထက် print ဖြင့် အဆင့်တိုင်း၏ အခြေအနေကို ကြည့်ခြင်းက
ပိုမို ရှင်းသည်။ အောက်ပါ နမူနာတွင် `inner`၊ `middle` နှင့် `outer` ဟူသည့်
function သုံးခု ရှိသည်။ `outer` တွင်သာ `except` ရှိသည်။

```python
def inner(x):
    print("inner start")
    return 10 / x

def middle(x):
    print("middle start")
    y = inner(x)
    print("middle end")
    return y

def outer(x):
    print("outer start")
    try:
        result = middle(x)
    except ZeroDivisionError:
        print("outer: caught")
        result = None
    return result

print("call outer(2)")
print("result:", outer(2))
print("call outer(0)")
print("result:", outer(0))
print("program continues")

# → call outer(2)
# → outer start
# → middle start
# → inner start
# → middle end
# → result: 5.0
# → call outer(0)
# → outer start
# → middle start
# → inner start
# → outer: caught
# → result: None
# → program continues
```

ပထမ ခေါ်ဆိုမှုတွင် လိုင်း အားလုံး အစဉ်လိုက် ပေါ်သည်။ `middle end` ပေါ်ခြင်းက
`inner` က ပုံမှန် ပြန်ပေးခဲ့သည်ကို ပြသည်။ ဒုတိယ ခေါ်ဆိုမှုတွင် `middle end` မ​ပေါ်တော့ပါ။
`inner` ထဲတွင် exception ဖြစ်သည်နှင့် `middle` ၏ ကျန်လိုင်းများ ကျော်သွားပြီး
`outer` ၏ `except` သို့ တိုက်ရိုက် ရောက်သည်။ ထို အစီအစဉ်ကို ဇယားဖြင့် ကြည့်လျှင်
ပို ရှင်းသည်။

| အဆင့် | လုပ်ဆောင်ချက် | ဖြစ်ပေါ်သည့် အခြေအနေ |
|---|---|---|
| 1 | `outer(0)` ခေါ် | frame အသစ်၊ `x = 0` |
| 2 | `middle(0)` ခေါ် | frame အသစ်၊ `x = 0` |
| 3 | `inner(0)` ခေါ် | frame အသစ်၊ `x = 0` |
| 4 | `10 / 0` | `ZeroDivisionError` ဖန်တီး |
| 5 | `inner` frame ဖျက် | `middle` သို့ ပြန်တက်၊ `middle end` မပေါ် |
| 6 | `middle` frame ဖျက် | `outer` ၏ `except` က ဖမ်း |
| 7 | `except` block run | `result = None` |
| 8 | `return result` | `None` ကို ပြန်ပေး |

ဇယား၏ အဆင့် ၅ နှင့် ၆ သည် အရေးကြီးဆုံး ဖြစ်သည်။ exception ဖြစ်သည့်အခါ လုပ်ဆောင်ချက်
တစ်ခုတည်း ရပ်ခြင်း မဟုတ်ပါ။ ထို function ကို ခေါ်ခဲ့သည့် function များ၏ ကျန်လိုင်းများလည်း
ရပ်သည်။ ထို အချက်ကို နားလည်ထားလျှင် "ကျွန်ုပ်၏ print သည် ဘာကြောင့် မပေါ်သနည်း"
ဆိုသည့် မေးခွန်း အများစုကို ကိုယ်တိုင် ဖြေနိုင်သည်။ `finally` ရှိလျှင် ထို function ၏
`finally` block ကို မဖျက်မီ run သည်။ ထို အချက်ကို §3 တွင် အသေးစိတ် ကြည့်မည်။

### 2.4 ပထမအပတ်တွင် ဖြစ်တတ်သည့် အမှား သုံးမျိုး

**ပထမ အမှား — `try` ထည့်လိုက်လျှင် error ပျောက်မည် ဟု ထင်ခြင်း။** `try` က error ကို
မဖျောက်ပါ။ ထို နေရာမှ ဆက်လက် လုပ်ဆောင်ခွင့် ပေးသည်။ မှားသည့် တန်ဖိုးကို
မပြင်ဆင်ထားလျှင် နောက်ပိုင်းတွင် ပိုမို ရှုပ်ထွေးသည့် error အဖြစ် ပြန်ပေါ်သည်။
ဥပမာ `int("abc")` ကို ဖမ်းပြီး `0` ကို သုံးလိုက်လျှင် ရလဒ်သည် မှားသော်လည်း
error မပေါ်တော့ပါ။ ထို အခြေအနေကို "silent wrong answer" ဟု ခေါ်သည်။ ထို
အခြေအနေသည် crash ထက် ပိုမို အန္တရာယ် ကြီးသည်။

**ဒုတိယ အမှား — program တစ်ခုလုံးကို `try` တစ်ခုဖြင့် ခြုံခြင်း။** ထို ပုံစံတွင်
traceback ကို ဖျက်လိုက်သလို ဖြစ်သည်။ error ဖြစ်သည့် လိုင်းကို မသိတော့ဘဲ
"တစ်နေရာရာ မှားသည်" ဟု သာ သိသည်။ `try` block ကို တတ်နိုင်သမျှ သေးငယ်စွာ
ထားခြင်းက မည်သည့် လိုင်း မှားသည်ကို ရှင်းစေသည်။ ထို အလေ့အကျင့်ကို §3 တွင်
ထပ်မံ ရှင်းပြမည်။

**တတိယ အမှား — `except` block ထဲတွင် ဘာမှ မလုပ်ခြင်း။** `except: pass` သည်
အမှားကို လုံးဝ ဖုံးကွယ်သည်။ နောက်ပိုင်းတွင် data မပြည့်စုံခြင်း၊ ရလဒ် မှားခြင်း
စသည့် ပိုမို ရှာရခက်သည့် ပြဿနာ ဖြစ်လာသည်။ အနည်းဆုံး မည်သည့် error ဖြစ်သည်ကို
print သို့မဟုတ် log ဖြင့် မှတ်တမ်းတင်ရသည်။

ဤ အဆင့်တွင် ရရှိသင့်သည့် စွမ်းရည်များ — exception သည် object တစ်ခု ဖြစ်သည်ကို
ရှင်းပြနိုင်ခြင်း၊ traceback ကို အောက်မှ အပေါ်သို့ ဖတ်ပြီး အမှား ဖြစ်သည့် လိုင်းကို
ရှာနိုင်ခြင်း၊ frame stack ကို စိတ်ထဲ ပုံဖော်နိုင်ခြင်း၊ `try/except` ဖြင့် program ကို
ဆက်လက် စေနိုင်ခြင်း နှင့် အထက်ပါ အမှား သုံးမျိုးကို ရှောင်နိုင်ခြင်း ဖြစ်သည်။

## 3. အဆင့် ၂ — Core: ငါးပိုင်း အဆောက်အအုံ နှင့် သီးခြား အမျိုးအစား

### 3.1 `try` ၏ အစိတ်အပိုင်း ငါးခု

exception ကို ကိုင်တွယ်သည့် အဆောက်အအုံတွင် အစိတ်အပိုင်း ငါးခု ရှိသည်။
`try`၊ `except`၊ `else`၊ `finally` နှင့် ထို block များအတွင်း ရေးသည့် code ဖြစ်သည်။
`try` block ကို အမြဲ ထည့်ရသည်။ ၎င်းနှင့်အတူ အနည်းဆုံး `except` တစ်ခု သို့မဟုတ်
`finally` တစ်ခု ရှိရမည်။ `except` မပါဘဲ `try/finally` သက်သက် ရေးနိုင်သည်။ ထို
ပုံစံက exception ကို မဖမ်းပါ။ resource ရှင်းလင်းခြင်းကို သာ အာမခံသည်။ `else`
သည် `except` မပါဘဲ မရပါ။ အစီအစဉ်ကို ပြောင်းလဲ၍ မရပါ။ `except` များသည်
`try` ပြီးချင်း လိုက်ရသည်။ `else` သည် `except` အားလုံး၏ နောက်တွင် ရသည်။
`finally` သည် အဆုံးတွင် ရသည်။

ထို block လေးခု၏ တာဝန်ကို တစ်ကြောင်းစီ ခွဲခြားရသည်။ `try` ထဲတွင် အန္တရာယ်
ရှိနိုင်သည့် လုပ်ဆောင်ချက်ကို ထည့်သည်။ `except` ထဲတွင် error ဖြစ်လျှင် လုပ်ရမည့်
အလုပ်ကို ထည့်သည်။ `else` ထဲတွင် error မဖြစ်မှသာ လုပ်ရမည့် အလုပ်ကို ထည့်သည်။
`finally` ထဲတွင် မည်သို့ပင် ဖြစ်စေ လုပ်ရမည့် အလုပ်ကို ထည့်သည်။ `else` နှင့်
`finally` သည် မဖြစ်မနေ မလိုအပ်ပါ။ သို့သော် ၎င်းတို့ ရှိခြင်းက code ၏ ရည်ရွယ်ချက်ကို
ဖတ်သူအတွက် ရှင်းစေသည်။

```mermaid
flowchart TD
    A["try block စတင်"] --> B{"exception ဖြစ်ပေါ်သလား"}
    B -- "မဖြစ်ပေါ်" --> C["else block"]
    B -- "ဖြစ်ပေါ်" --> D{"ကိုက်ညီသည့် except ရှိသလား"}
    D -- "ရှိ" --> E["except block"]
    D -- "မရှိ" --> F["exception အပြင်သို့ ပျံ့"]
    C --> G["finally block"]
    E --> G
    F --> G
    G --> H["နောက်ထပ် statement"]
```

**Figure 2 — try/except/else/finally ၏ လည်ပတ်မှု အစီအစဉ်**

ပုံရှင်းလင်းချက်။ ပုံသည် `try` block စတင်သည့် အချက်မှ စပြီး ဖြတ်လမ်း နှစ်ခုကို
ပြသည်။ ပထမ ဖြတ်လမ်းတွင် exception မဖြစ်ပေါ်သဖြင့် `else` block သို့ ရောက်သည်။
ဒုတိယ ဖြတ်လမ်းတွင် exception ဖြစ်ပေါ်ပြီး ကိုက်ညီသည့် `except` ရှိမရှိ စစ်သည်။
ကိုက်ညီသည့် `except` ရှိလျှင် ထို block ကို run ပြီး ဆက်လက် လုပ်ဆောင်သည်။
ကိုက်ညီသည့် `except` မရှိလျှင် exception သည် အပြင်သို့ ပျံ့သွားပြီး ခေါ်သူထံ ရောက်သည်။
မည်သည့် လမ်းကြောင်းဖြင့် သွားသည်ဖြစ်စေ `finally` block သို့ အမြဲ ရောက်သည်။
ထို့ကြောင့် resource ပြန်လည် ပိတ်ခြင်းကို `finally` တွင် ထားခြင်းက လုံခြုံသည်။
`finally` ပြီးဆုံးမှသာ နောက်ထပ် statement သို့ ဆက်သွားသည်။ ပုံတွင် မြှား သုံးခုက
`finally` သို့ ရောက်သည်ကို သတိထားပါ။ ထို သုံးခုသည် "exception မရှိ"၊ "ဖမ်းမိ" နှင့်
"မဖမ်းမိ" ဟူသည့် အခြေအနေ သုံးမျိုး ဖြစ်သည်။

### 3.2 block လေးခုကို တစ်ခုတည်းတွင် ကြည့်ခြင်း

```python
def parse_age(text):
    try:
        age = int(text)
    except ValueError as exc:
        print(f"ValueError: {exc}")
        return None
    else:
        print(f"parsed: {age}")
        return age
    finally:
        print("parse_age finished")

print(parse_age("34"))
print(parse_age("thirty-four"))

# → parsed: 34
# → parse_age finished
# → 34
# → ValueError: invalid literal for int() with base 10: 'thirty-four'
# → parse_age finished
# → None
```

ပထမ ခေါ်ဆိုမှုတွင် `int("34")` အောင်မြင်သဖြင့် `else` block က run ပြီး
`parsed: 34` ကို ပြသည်။ ထို့နောက် `finally` က `parse_age finished` ကို ပြသည်။
function က `34` ကို ပြန်ပေးသည်။ ဒုတိယ ခေါ်ဆိုမှုတွင် `ValueError` ဖြစ်ပေါ်သဖြင့်
`except` block က သတင်းစကားကို ပြပြီး `None` ကို ပြန်ပေးသည်။ `else` block ကို
မလုပ်ဆောင်ပါ။ `finally` က မည်သို့ပင် ဖြစ်စေ run သဖြင့် `parse_age finished` ကို
ဒုတိယအကြိမ် ပြသည်။

ထို output တွင် သတိထားရမည့် အချက် နှစ်ခု ရှိသည်။ ပထမ၊ `parsed: 34` သည်
`parse_age finished` မတိုင်မီ ပေါ်သည်။ ဆိုလိုသည်မှာ `else` block သည် `finally`
မတိုင်မီ run သည်။ ဒုတိယ၊ function က `34` ကို ပြန်ပေးသည့် တန်ဖိုးသည် `finally`
ပြီးမှ အပြင်သို့ ရောက်သည်။ `return` ကို ရေးပြီးသည်နှင့် function မပြီးသေးပါ။
`finally` ကို အရင် run သည်။ ထို အချက်ကို မသိလျှင် "return ပြီးသားဖြစ်နေတာ အဘယ်ကြောင့်
finally က ထပ်လုပ်သနည်း" ဟု ထင်တတ်သည်။

`else` block သည် အသုံးပြုရန် မလိုအပ်ပါ။ သို့သော် ၎င်းက exception မဖြစ်ပေါ်မှသာ run
သဖြင့် `try` block အတွင်း ထပ်မံ ထည့်ထားသည့် code ကို ဖမ်းမည့် အန္တရာယ် မရှိစေရန်
ကူညီသည်။ `else` မပါဘဲ ထို code ကို `try` ထဲ ထည့်လိုက်လျှင် ထို code က ဖန်တီးသည့်
error ကိုပါ ဖမ်းမိမည်။ ထို အခြေအနေတွင် error ၏ အမှန်တကယ် ဇစ်မြစ်ကို ဖုံးကွယ်မိသည်။
`try` block ကို တတ်နိုင်သမျှ သေးငယ်စွာ ထားခြင်း၏ အဓိပ္ပာယ်မှာ ထို အချက် ဖြစ်သည်။

### 3.3 သီးခြား exception ကို ဖမ်းခြင်း

`except` ကို အမျိုးအစား မပါဘဲ ရေးလျှင် exception အားလုံးကို ဖမ်းသည်။ ထို ပုံစံသည်
မလိုလားအပ်သည့် error များကိုပါ ဖုံးကွယ်သဖြင့် ရှောင်သင့်သည်။ ဖမ်းလိုသည့်
အမျိုးအစားကို တိတိကျကျ ရေးခြင်းက မမျှော်လင့်သည့် error ပေါ်လာလျှင် ချက်ချင်း
သိစေသည်။ အောက်ပါ နမူနာတွင် `except` နှစ်ခုကို ရေးထားသည်။

```python
def classify(raw):
    try:
        return 10 / int(raw)
    except ValueError:
        return "not a number"
    except ZeroDivisionError:
        return "zero denominator"

print(classify("5"))
print(classify("x"))
print(classify("0"))

# → 2.0
# → not a number
# → zero denominator
```

Python သည် `except` block များကို အပေါ်မှ အောက်သို့ အစဉ်လိုက် စစ်ပြီး ပထမ
ကိုက်ညီသည့် block ကိုသာ run သည်။ ထို့ကြောင့် ကျဉ်းမြောင်းသည့် အမျိုးအစားကို
အပေါ်တွင်၊ ကျယ်ပြန့်သည့် အမျိုးအစားကို အောက်တွင် ထားရသည်။ `Exception` ကို
အပေါ်တွင် ထားလျှင် အောက်ရှိ block များသို့ ဘယ်တော့မှ မရောက်တော့ပါ။ Python က
ထို အခြေအနေကို error အဖြစ် မသတိပေးပါ။ ထို အချက်ကို §4.1 တွင် ဥပမာဖြင့် ပြမည်။

"ကိုက်ညီသည်" ဆိုသည်မှာ `isinstance` ဖြင့် စစ်ခြင်း ဖြစ်သည်။ ဆိုလိုသည်မှာ
`except OSError` သည် `FileNotFoundError` ကိုပါ ဖမ်းသည်။ `FileNotFoundError` သည်
`OSError` ၏ ဆင်းသက်သည့် class ဖြစ်သည်။ ထို အချက်က အခြေခံ class တစ်ခုဖြင့်
မိသားစု တစ်ခုလုံးကို ကိုင်တွယ်နိုင်စေသည်။ သို့သော် ကျဉ်းမြောင်းသည့် class ကို
ရွေးချယ်နိုင်လျှင် ထို class ကို ရွေးချယ်ခြင်းက ပိုမို တိကျသည်။

### 3.4 `except ... as exc` ဖြင့် အသေးစိတ် ကြည့်ခြင်း

exception object ကို `as` ဖြင့် ယူပြီး သတင်းစကား နှင့် နောက်ထပ် အချက်အလက်များကို
ကြည့်နိုင်သည်။ `str(exc)` က သတင်းစကားကို ပြသည်။ `exc.args` က constructor သို့
ပေးခဲ့သည့် argument များကို tuple အဖြစ် ပြသည်။

```python
try:
    int("12.5")
except ValueError as exc:
    print(type(exc).__name__)
    print(exc)
    print(exc.args)

try:
    open("no_such_dir/report.txt", encoding="utf-8")
except OSError as exc:
    print(type(exc).__name__)
    print(exc.errno)
    print(exc.filename)
    print(exc.strerror)

# → ValueError
# → invalid literal for int() with base 10: '12.5'
# → ("invalid literal for int() with base 10: '12.5'",)
# → FileNotFoundError
# → 2
# → no_such_dir/report.txt
# → No such file or directory
```

ပထမ block တွင် `args` သည် အစိတ်အပိုင်း တစ်ခုတည်း ပါသည့် tuple ဖြစ်သည်။ `str(exc)` နှင့်
`exc.args[0]` သည် တူညီသည့် စာသားကို ပြသည်။ ဒုတိယ block တွင် `OSError` ၏
အပိုင် attribute များ ဖြစ်သည့် `errno`၊ `filename` နှင့် `strerror` ကို သုံးထားသည်။
ထို attribute များသည် `OSError` မိသားစုတွင်သာ ရှိသည်။ ထို အချက်က ဘာကြောင့်
အမျိုးအစား တိကျစွာ ဖမ်းခြင်း အရေးကြီးသည်ကို ပြသည်။ `except Exception as exc` ဖြင့်
ဖမ်းလျှင် ထို attribute များ ရှိမည်ဟု မသေချာပါ။

အမျိုးအစား နှစ်မျိုး သို့မဟုတ် ထို့ထက် ပိုသည့် အမျိုးအစားများကို အတူတကွ ဖမ်းလိုလျှင်
tuple ကို သုံးသည်။ ထို ပုံစံသည် `except` block တစ်ခုတည်းဖြင့် ကိုင်တွယ်လိုသည့်
အခြေအနေအတွက် သင့်လျော်သည်။

```python
def to_number(raw):
    try:
        return int(raw)
    except (ValueError, TypeError) as exc:
        print("bad input:", type(exc).__name__)
        return None

print(to_number("42"))
print(to_number("4.2"))
print(to_number(None))

# → 42
# → bad input: ValueError
# → None
# → bad input: TypeError
# → None
```

`int(None)` သည် `TypeError` ကို ဖန်တီးသည်။ `int("4.2")` သည် `ValueError` ကို
ဖန်တီးသည်။ ထို နှစ်မျိုးကို block တစ်ခုတည်းဖြင့် ဖမ်းထားသဖြင့် ကိုင်တွယ်မှု တူညီသည်။
သို့သော် မတူညီသည့် ကိုင်တွယ်မှု လိုလျှင် `except` ကို ခွဲရသည်။ ထို ဆုံးဖြတ်ချက်သည်
လိုအပ်ချက် အပေါ် မူတည်သည်။ ဤနေရာတွင် နှစ်မျိုးလုံးအတွက် "မရပါ" ဟူသည့် အဖြေ
တူညီသဖြင့် tuple သည် သင့်လျော်သည်။

### 3.5 dict နှင့် list တွင် မရှိခြင်း

dict တွင် key မရှိလျှင် `KeyError` ဖြစ်သည်။ list တွင် အညွှန်း ကျော်လွန်လျှင်
`IndexError` ဖြစ်သည်။ ထို နှစ်မျိုးသည် မတူညီသည့် အခြေအနေများ ဖြစ်သည်ကို
သတိထားရသည်။ `KeyError` သည် "ထို အမည် မရှိ" ဖြစ်ပြီး `IndexError` သည်
"ထို နေရာ မရှိ" ဖြစ်သည်။

```python
scores = {"a": 10, "b": 20}
rows = [10, 20]

print(scores.get("c", 0))
try:
    scores["c"]
except KeyError as exc:
    print("KeyError, key =", exc.args[0])

try:
    rows[5]
except IndexError as exc:
    print("IndexError:", exc)

try:
    scores[0]
except KeyError as exc:
    print("wrong key type still KeyError:", exc)

# → 0
# → KeyError, key = c
# → IndexError: list index out of range
# → wrong key type still KeyError: 0
```

ပထမ လိုင်းက `get` ဖြင့် default တန်ဖိုး ပေးသည့် နည်းလမ်းကို ပြသည်။ ထို နည်းလမ်းသည်
"မရှိလျှင် default" ဟု ရည်ရွယ်ချက် ရှင်းလျှင် ပိုမို သင့်လျော်သည်။ exception ကို
ဖမ်းခြင်းသည် "မရှိလျှင် ဘာလုပ်မည်" ကို ခွဲခြားစွာ ရေးလိုလျှင် သင့်လျော်သည်။
နောက်ဆုံး နမူနာက int key ဖြင့် ရှာလျှင်လည်း `KeyError` ဖြစ်သည်ကို ပြသည်။
dict သည် key အမျိုးအစား မတူလျှင် `TypeError` မဟုတ်ဘဲ `KeyError` ကို ပေးသည်။
ထို အချက်သည် လူအများ မှားတတ်သည့် နေရာ ဖြစ်သည်။

### 3.6 `raise` — ကိုယ်တိုင် exception မြှင့်တင်ခြင်း

`raise` သည် exception object တစ်ခုကို ဖန်တီးပြီး လက်ရှိ လုပ်ဆောင်ချက်ကို ရပ်စေသည်။
function တစ်ခုက လက်ခံသည့် တန်ဖိုး မသင့်လျော်လျှင် ထို function က မှားသည့် ရလဒ်ကို
မပြန်ပေးသင့်ပါ။ ထို အခြေအနေတွင် `raise` ဖြင့် ချက်ချင်း ရပ်စေခြင်းက ပိုမို ရှင်းသည်။
`None` သို့မဟုတ် `-1` ကဲ့သို့ အထူး တန်ဖိုးကို ပြန်ပေးခြင်းက ခေါ်သူက ထို တန်ဖိုးကို
စစ်ရန် မေ့နိုင်သည်။ exception ကို လျစ်လျူရှုရန် မလွယ်ပါ။

```python
def set_age(age):
    if not isinstance(age, int):
        raise TypeError(f"age must be int, got {type(age).__name__}")
    if age < 0 or age > 150:
        raise ValueError(f"age out of range: {age}")
    return age

for value in (30, -5, "30"):
    try:
        print("ok:", set_age(value))
    except (TypeError, ValueError) as exc:
        print(type(exc).__name__, "-", exc)

# → ok: 30
# → ValueError - age out of range: -5
# → TypeError - age must be int, got str
```

function သည် လက်ခံသည့် တန်ဖိုးကို စစ်ပြီး မမှန်လျှင် `raise` ဖြင့် ရပ်စေသည်။
ခေါ်သူက ထို error ကို ဖမ်းပြီး အသုံးပြုသူအတွက် ရှင်းလင်းသည့် သတင်းစကား ပြနိုင်သည်။
အမျိုးအစား ရွေးချယ်မှုကို သတိထားပါ။ အမျိုးအစား မကိုက်ညီလျှင် `TypeError`၊
အမျိုးအစား မှန်သော်လည်း တန်ဖိုး မသင့်လျော်လျှင် `ValueError` ဖြစ်သည်။ ထို
ခွဲခြားမှုကို မှန်ကန်စွာ လုပ်ခြင်းက ခေါ်သူအတွက် ကိုင်တွယ်ရ လွယ်စေသည်။

သတင်းစကားတွင် ဘာ မှားသည်ကို ပြရုံ မဟုတ်ဘဲ မည်သည့် တန်ဖိုး မှားသည်ကိုပါ
ထည့်သင့်သည်။ `raise ValueError("invalid age")` ထက်
`raise ValueError(f"age out of range: {age}")` က ပိုမို အသုံးဝင်သည်။ log ထဲတွင်
ထို တန်ဖိုး ပါလာသဖြင့် ပြဿနာကို ပြန်လည် ဖန်တီးနိုင်သည်။ သို့သော် လျှို့ဝှက်ချက်
(password၊ token) ကို သတင်းစကားထဲ မထည့်ရပါ။ traceback နှင့် log သည် နေရာ
အများသို့ ရောက်နိုင်သည်။

### 3.7 custom exception class

စံ exception အမျိုးအစားများက သင့်လျော်လျှင် ၎င်းတို့ကို သုံးနိုင်သည်။ သို့သော်
အပလီကေးရှင်း၏ အမှားများကို ခွဲခြားရန် ကိုယ်ပိုင် exception class က ပိုမို ရှင်းလင်းသည်။
custom exception သည် `Exception` (သို့မဟုတ် အခြား exception) မှ ဆင်းသက်ရသည်။
အမည်ကို `Error` ဖြင့် အဆုံးသတ်ခြင်းသည် Python ၏ သဘော တူညီသည့် အလေ့အထ ဖြစ်သည်။

```python
class CourseError(Exception):
    pass

class ValidationError(CourseError):
    def __init__(self, field, message):
        super().__init__(f"{field}: {message}")
        self.field = field

try:
    raise ValidationError("age", "must be positive")
except CourseError as exc:
    print(type(exc).__name__, exc)
    print(exc.field)

# → ValidationError age: must be positive
# → age
```

`super().__init__(...)` က မူလ class ၏ constructor ကို ခေါ်ပြီး သတင်းစကားကို
`args` ထဲ ထည့်သည်။ ထို့ကြောင့် `str(exc)` က ထို သတင်းစကားကို ပြသည်။
`self.field` ကဲ့သို့ နောက်ထပ် အချက်အလက် ထည့်ထားခြင်းက ဖမ်းသည့် နေရာတွင်
မည်သည့် field မှားသည်ကို တိုက်ရိုက် သိစေသည်။ ထို အချက်အလက်ကို သတင်းစကား
စာသားထဲ ထည့်မထားသဖြင့် စာသားကို ခွဲခြမ်းစစ်ရန် မလိုပါ။

`except CourseError` က ဆင်းသက်သည့် `ValidationError` ကိုပါ ဖမ်းသဖြင့်
အခြေခံ class တစ်ခုတည်းဖြင့် မိသားစု တစ်ခုလုံးကို ကိုင်တွယ်နိုင်သည်။ သို့သော်
တိကျသည့် ကိုင်တွယ်မှု လိုအပ်လျှင် ကျဉ်းမြောင်းသည့် class ကို အပေါ်တွင် ထားရသည်။
အောက်ပါ နမူနာက ထို အစီအစဉ်ကို ပြသည်။

```python
class CourseError(Exception):
    pass

class ValidationError(CourseError):
    pass

class NotFoundError(CourseError):
    pass

def load(kind):
    if kind == "bad":
        raise ValidationError("field 'age' must be positive")
    raise NotFoundError("lesson 12 does not exist")

for kind in ("bad", "missing"):
    try:
        load(kind)
    except NotFoundError:
        print("specific handler: NotFoundError")
    except CourseError as exc:
        print("family handler:", type(exc).__name__, "-", exc)

# → family handler: ValidationError - field 'age' must be positive
# → specific handler: NotFoundError
```

ပထမ ခေါ်ဆိုမှုတွင် `except NotFoundError` က မကိုက်ညီသဖြင့် `except CourseError` သို့
ရောက်သည်။ ဒုတိယ ခေါ်ဆိုမှုတွင် ပထမ handler က ကိုက်ညီသဖြင့် ထို နေရာတွင် ရပ်သည်။
ဤ နမူနာက "မိသားစု တစ်ခုလုံးအတွက် ယေဘုယျ ကိုင်တွယ်မှု၊ အထူး အခြေအနေအတွက်
သီးခြား ကိုင်တွယ်မှု" ဟူသည့် ပုံစံကို ပြသည်။ ဤ ပုံစံသည် library များတွင်
အသုံးများသည်။

```mermaid
classDiagram
    BaseException <|-- Exception
    Exception <|-- ValueError
    Exception <|-- TypeError
    Exception <|-- ZeroDivisionError
    Exception <|-- OSError
    OSError <|-- FileNotFoundError
    Exception <|-- CourseError
    CourseError <|-- ValidationError
    CourseError <|-- NotFoundError
```

**Figure 3 — exception class အဆင့်ဆင့် ဖွဲ့စည်းပုံ**

ပုံရှင်းလင်းချက်။ ပုံသည် exception class များ၏ ဆင်းသက်မှု သစ်ပင်ကို ပြသည်။
ထိပ်ဆုံးတွင် `BaseException` ရှိပြီး ၎င်းမှ `Exception` ဆင်းသက်သည်။ အသုံးပြုသူ
ရေးသည့် code တွင် ဖမ်းလိုသည့် exception အားလုံးနီးပါးသည် `Exception` ၏ အောက်တွင်
ရှိသည်။ ဘယ်ဘက်ခွဲတွင် Python ၏ စံ exception များ (`ValueError`၊ `TypeError`၊
`ZeroDivisionError`၊ `OSError`) ရှိပြီး `FileNotFoundError` သည် `OSError` ၏
အောက်တွင် ရှိသည်။ ညာဘက်ခွဲတွင် ကိုယ်ပိုင် `CourseError` ရှိပြီး ၎င်းမှ
`ValidationError` နှင့် `NotFoundError` ဆင်းသက်သည်။ ဆင်းသက်မှု မြှားကို
အပေါ်သို့ လိုက်ကြည့်လျှင် မည်သည့် `except` က မည်သည့် exception ကို ဖမ်းသည်ကို
သိနိုင်သည်။ ဥပမာ `except CourseError` သည် `ValidationError` နှင့် `NotFoundError`
နှစ်ခုလုံးကို ဖမ်းသည်။ `except Exception` သည် အားလုံးကို ဖမ်းသည်။
`except ValidationError` မူ `NotFoundError` ကို မဖမ်းပါ။ ထို ပုံကို ကြည့်ပြီး
"ကျွန်ုပ်၏ handler သည် ဘယ်အပိုင်းကို ဖုံးလွှမ်းသနည်း" ကို တစ်ချက်တည်း ဖြေနိုင်သည်။

### 3.8 EAFP နှင့် LBYL — စစ်ဆေးမှု နှစ်မျိုး

exception ကို မည်သို့ ရှောင်မည် ဆိုသည့် မေးခွန်းတွင် နည်းလမ်း နှစ်မျိုး ရှိသည်။
ပထမနည်းလမ်းကို LBYL (look before you leap) ဟု ခေါ်သည်။ မလုပ်မီ စစ်သည်။
ဒုတိယနည်းလမ်းကို EAFP (easier to ask forgiveness than permission) ဟု ခေါ်သည်။
လုပ်ကြည့်ပြီး မရလျှင် ဖမ်းသည်။

```python
data = {"name": "Ada", "score": 91}

# LBYL: မဝင်မီ စစ်သည်
if "email" in data:
    print("email:", data["email"])
else:
    print("LBYL: email မရှိ")

# EAFP: ဝင်ကြည့်ပြီး မရလျှင် ဖမ်းသည်
try:
    print("email:", data["email"])
except KeyError:
    print("EAFP: email မရှိ")

# → LBYL: email မရှိ
# → EAFP: email မရှိ
```

ရလဒ် တူညီသည်။ ကွာခြားချက်သည် အခြေအနေ ပြောင်းလဲနိုင်ခြေတွင် ရှိသည်။ LBYL တွင်
စစ်ဆေးမှု နှင့် အသုံးပြုမှု ကြားတွင် အခြား thread တစ်ခုက data ကို ပြောင်းနိုင်သည်။
ထို အခြေအနေတွင် စစ်ဆေးမှု အောင်သော်လည်း အသုံးပြုသည့်အခါ error ဖြစ်နိုင်သည်။
EAFP တွင် ထို ကွာဟမှု မရှိပါ။ လုပ်ဆောင်မှု တစ်ခုတည်းဖြင့် ရလဒ် သို့မဟုတ် error
ကို ရသည်။ ထို အချက်ကြောင့် Python သည် EAFP ကို ပိုမို အားပေးသည်။

ဖိုင် ဖွင့်ခြင်း ကဲ့သို့ လုပ်ဆောင်မှုတွင် ထို ကွာခြားချက်က ပိုမို ထင်ရှားသည်။
`os.path.exists(path)` ဖြင့် စစ်ပြီး `open(path)` ကို ခေါ်လျှင် ကြားထဲတွင် ဖိုင်
ပျက်သွားနိုင်သည်။ `try/except FileNotFoundError` ဖြင့် တိုက်ရိုက် ဖွင့်ကြည့်ခြင်းက
ထို အခွင့်အလမ်းကို ဖယ်ရှားသည်။ ထို အခြေအနေကို TOCTOU (time of check to time of use)
ဟု ခေါ်သည်။

### 3.9 resource နှင့် `finally`

exception ဖြစ်သည့်အခါ resource များ (ဖိုင်၊ socket၊ lock) ကို ပြန်လည် လွှတ်ရသည်။
ထို အလုပ်ကို `finally` တွင် ထားခြင်းက လမ်းကြောင်း အားလုံးအတွက် အာမခံသည်။
အောက်ပါ နမူနာတွင် ဖိုင် မရှိလျှင်လည်း ကောင်တာ တိုးသည်ကို ပြသည်။

```python
tracker = {"closed": 0}

def read_head(path):
    handle = None
    try:
        handle = open(path, "r", encoding="utf-8")
        return handle.readline().strip()
    except FileNotFoundError:
        return "<missing>"
    finally:
        if handle is not None:
            handle.close()
        tracker["closed"] += 1

print(read_head("no_such_file.txt"))
print(tracker["closed"])

# → <missing>
# → 1
```

ဖိုင် မရှိသဖြင့် `FileNotFoundError` ဖြစ်ပေါ်သည်။ `handle` သည် `None` ဖြစ်နေသဖြင့်
ပိတ်ရန် မလိုပါ။ သို့သော် `finally` က run သဖြင့် `tracker["closed"]` က `1` ဖြစ်လာသည်။
ဤ ပုံစံက resource ကို မည်သည့် လမ်းကြောင်းတွင်မဆို ပြန်လည် လွှတ်သည်ကို ပြသည်။
ထို `if handle is not None` စစ်ဆေးမှု မပါလျှင် `None.close()` က `AttributeError`
ဖြစ်စေပြီး မူလ error ကို ဖုံးကွယ်မည်။ ထို အချက်သည် "handler ထဲတွင် ဖြစ်သည့် error
က မူလ error ကို ဖုံးကွယ်နိုင်သည်" ဆိုသည့် သဘောတရား၏ ပထမ ဥပမာ ဖြစ်သည်။

ဖိုင် ကဲ့သို့ context manager ရှိသည့် resource အတွက် `with` က ပိုမို ကောင်းသည်။
`with` သည် `finally` ကို ကိုယ်တိုင် ရေးစရာ မလိုဘဲ တူညီသည့် အာမခံချက် ပေးသည်။
`finally` ကို ကိုယ်တိုင် ရေးရသည့် အခြေအနေမှာ context manager မရှိသည့် resource
သို့မဟုတ် block တစ်ခုတည်းတွင် အလုပ် နှစ်ခု ရှင်းလိုသည့် အခြေအနေ ဖြစ်သည်။

ဤ အဆင့်တွင် ရရှိသင့်သည့် စွမ်းရည်များ — `raise` ဖြင့် မမှန်သည့် တန်ဖိုးကို
ချက်ချင်း ရပ်စေနိုင်ခြင်း၊ custom exception ကို `super().__init__` နှင့် အတူ
ရေးနိုင်ခြင်း၊ မိသားစု handler နှင့် သီးခြား handler ကို ပေါင်းစပ်နိုင်ခြင်း၊
EAFP နှင့် LBYL ကို အခြေအနေ အလိုက် ရွေးချယ်နိုင်ခြင်း နှင့် `finally` ဖြင့်
resource ကို အာမခံစွာ ပြန်လွှတ်နိုင်ခြင်း ဖြစ်သည်။

## 4. အဆင့် ၃ — Advanced: handler အစီအစဉ်၊ `finally` ၏ ထောင်ချောက် နှင့် chaining

### 4.1 ကျယ်ပြန့်သည့် handler ကို အပေါ်တွင် ထားခြင်း

§3.3 တွင် "ကျဉ်းမြောင်းသည့် အမျိုးအစားကို အပေါ်တွင် ထားရသည်" ဟု ဆိုခဲ့သည်။
ထို စည်းမျဉ်းကို ချိုးဖောက်လျှင် ဘာဖြစ်သည်ကို အောက်ပါ နမူနာက ပြသည်။

```python
def risky(kind):
    try:
        if kind == "value":
            int("abc")
        elif kind == "zero":
            1 / 0
        elif kind == "key":
            {}["missing"]
    except Exception:
        print("broad handler")
    except ValueError:
        print("narrow handler")

risky("value")
risky("zero")
risky("key")

# → broad handler
# → broad handler
# → broad handler
```

`except Exception` သည် ပထမ တွေ့သည့် ကိုက်ညီသည့် handler ဖြစ်သဖြင့် ထို block က
အမြဲ run သည်။ အောက်ရှိ `except ValueError` သို့ ဘယ်တော့မှ မရောက်ပါ။ Python က
ထို အခြေအနေကို သတိပေးခြင်း မရှိပါ။ ထို block သည် "dead code" ဖြစ်နေသည်။
ထို အမှားသည် ရှာရ ခက်သည်။ code ဖတ်ရာတွင် သင့်လျော်သည့် ပုံစံ ဟု ထင်ရသည်။
အမှန်တကယ် run လျှင်မှ အပြုအမူ မတူသည်ကို သိသည်။

အစီအစဉ် မှန်ကန်စွာ ရေးလျှင် ကျဉ်းမြောင်းသည့် handler ကို အပေါ်တွင် ထားရသည်။
ဆက်စပ်သည့် အမျိုးအစား နှစ်ခုကို tuple ဖြင့် ပေါင်းနိုင်သည်။ ကျယ်ပြန့်သည့်
`except Exception` ကို အောက်ဆုံးတွင် ထားပြီး မမျှော်လင့်သည့် error များအတွက်
log လုပ်ရန် သုံးနိုင်သည်။

```python
def risky(kind):
    try:
        if kind == "value":
            int("abc")
        elif kind == "zero":
            1 / 0
        elif kind == "key":
            {}["missing"]
    except ValueError:
        print("narrow handler: ValueError")
    except (ZeroDivisionError, KeyError) as exc:
        print("paired handler:", type(exc).__name__)
    except Exception:
        print("broad handler")

risky("value")
risky("zero")
risky("key")

# → narrow handler: ValueError
# → paired handler: ZeroDivisionError
# → paired handler: KeyError
```

ထို ပုံစံတွင် handler တစ်ခုစီသို့ ရောက်သည်ကို မြင်နိုင်သည်။ ကျယ်ပြန့်သည့် handler
သည် နောက်ဆုံးတွင် ရှိသဖြင့် သီးခြား မကိုင်တွယ်ရသေးသည့် error များအတွက်သာ
အသုံးဝင်သည်။ ထို နေရာတွင် `pass` မထည့်ဘဲ log လုပ်ခြင်း သို့မဟုတ် ပြန်လည်
မြှင့်တင်ခြင်း (`raise`) က ပိုမို သင့်လျော်သည်။

### 4.2 `finally` က `return` ကို ဖုံးကွယ်ခြင်း

`finally` block သည် ဘယ်လို ပြီးဆုံးသည်ဖြစ်စေ run သည်။ ထို အချက်က `finally` ထဲတွင်
`return` ရေးလျှင် အလွန် အန္တရာယ် ရှိသည့် အခြေအနေ ဖြစ်လာသည်။ `finally` ၏
`return` သည် `try` သို့မဟုတ် `except` ၏ `return` ကို ဖုံးကွယ်သည်။ exception ကိုပါ
ဖုံးကွယ်နိုင်သည်။

```python
def f():
    try:
        return "from try"
    finally:
        return "from finally"

def g():
    try:
        raise ValueError("original")
    finally:
        return "finally wins"

print(f())
print(g())

# → from finally
# → finally wins
```

`f()` တွင် `try` ၏ `return` က `"from try"` ကို ပြင်ဆင်ပြီးသား ဖြစ်သည်။ သို့သော်
`finally` က run ပြီး ထို တန်ဖိုးကို `"from finally"` ဖြင့် အစားထိုးသည်။ `g()` တွင်
ပိုမို ဆိုးသည်။ `ValueError` မြှင့်တင်ထားသော်လည်း `finally` ၏ `return` က
exception ကို လုံးဝ ဖျောက်ပြီး ပုံမှန် တန်ဖိုးကို ပြန်ပေးသည်။ error ဖြစ်ခဲ့သည်ကို
ခေါ်သူ လုံးဝ မသိတော့ပါ။ ထို အခြေအနေကို "silent failure" ဟု ခေါ်သည်။

`finally` ထဲတွင် `return`၊ `break`၊ `continue` မရေးခြင်းသည် အကောင်းဆုံး စည်းမျဉ်း
ဖြစ်သည်။ `finally` ထဲတွင် exception မြှင့်တင်လျှင်လည်း ထို ပြဿနာ ဖြစ်သည်။
မူလ exception ကို အသစ်က အစားထိုးသည်။ Python က မူလ exception ကို လုံးဝ
မဖျောက်ပါ။ `__context__` တွင် သိမ်းထားသဖြင့် traceback တွင် နှစ်ခုလုံး ပေါ်သည်။
သို့သော် ခေါ်သူ ဖမ်းမိသည့် အမျိုးအစားသည် အသစ် ဖြစ်သည်။

```python
def h():
    try:
        raise ValueError("original")
    finally:
        raise TypeError("replacement")
h()

# → Traceback (most recent call last):
# →   File "demo.py", line 3, in h
# →     raise ValueError("original")
# → ValueError: original
# →
# → During handling of the above exception, another exception occurred:
# →
# → Traceback (most recent call last):
# →   File "demo.py", line 6, in <module>
# →     h()
# →   File "demo.py", line 5, in h
# →     raise TypeError("replacement")
# → TypeError: replacement
```

traceback တွင် အပိုင်း နှစ်ပိုင်း ပါသည်။ ပထမ အပိုင်းက မူလ `ValueError` ဖြစ်သည်။
ဒုတိယ အပိုင်းက အစားထိုးသည့် `TypeError` ဖြစ်သည်။ ကြားရှိ စာသားက
"During handling of the above exception, another exception occurred" ဖြစ်သည်။
ထို စာသားသည် implicit chaining ၏ အမှတ်အသား ဖြစ်သည်။ §4.4 တွင် ထို
အကြောင်းကို ဆက်ရှင်းမည်။ ဤနေရာတွင် မှတ်ရမည့် အချက်မှာ "finally ထဲတွင်
`raise` ရေးလျှင် မူလ error ကို ဖုံးကွယ်သည်" ဖြစ်သည်။

### 4.3 bare `except` နှင့် `BaseException`

`except` ကို အမျိုးအစား မပါဘဲ ရေးလျှင် `BaseException` အားလုံးကို ဖမ်းသည်။
`except Exception` ကမူ `Exception` ၏ အောက်ရှိ အမျိုးအစားများကိုသာ ဖမ်းသည်။
ထို ကွာခြားချက်ကို အောက်ပါ နမူနာက ပြသည်။

```python
def stop():
    raise KeyboardInterrupt

try:
    stop()
except Exception:
    print("except Exception: swallowed")
except BaseException as exc:
    print("except BaseException:", type(exc).__name__)

try:
    stop()
except:
    print("bare except: swallowed KeyboardInterrupt")

# → except BaseException: KeyboardInterrupt
# → bare except: swallowed KeyboardInterrupt
```

ပထမ block တွင် `except Exception` က `KeyboardInterrupt` ကို မဖမ်းသဖြင့် ဒုတိယ
handler သို့ ရောက်သည်။ ဒုတိယ block တွင် bare `except` က ဖမ်းလိုက်သည်။ ထို
အခြေအနေသည် အသုံးပြုသူက Ctrl-C နှိပ်ခြင်းကို ဖုံးကွယ်သည်။ program ကို ရပ်ရန်
ကြိုးစားသူသည် ရပ်နိုင်တော့မည် မဟုတ်ပါ။ ထို အခြေအနေကို "uninterruptible loop"
ဟု ခေါ်သည်။

`BaseException` ၏ တိုက်ရိုက် ဆင်းသက်သည့် class များကို ကြည့်လျှင် ထို ခွဲခြားမှု၏
အကြောင်းရင်း ရှင်းသည်။

```python
print([c.__name__ for c in BaseException.__subclasses__()])

# → ['BaseExceptionGroup', 'Exception', 'GeneratorExit', 'KeyboardInterrupt', 'SystemExit']
```

`SystemExit` သည် `sys.exit()` ခေါ်သည့်အခါ ဖြစ်သည်။ `GeneratorExit` သည်
generator ကို ပိတ်သည့်အခါ ဖြစ်သည်။ `KeyboardInterrupt` သည် Ctrl-C ဖြစ်သည်။
ထို သုံးမျိုးသည် "program ၏ ပုံမှန် လည်ပတ်မှု မဟုတ်သည့် ရပ်တန့်မှု" များ ဖြစ်ကြသည်။
ထို အခြေအနေများတွင် ကိုယ်တိုင် ရှင်းလင်းရေး လုပ်ရန် လိုအပ်နိုင်သည်။ သို့သော်
ထို အခြေအနေများကို ဖမ်းပြီး ဆက်လက် run ခွင့် မပြုသင့်ပါ။ `except Exception` သည်
ထို သုံးမျိုးကို မဖမ်းသဖြင့် ပိုမို လုံခြုံသည်။

### 4.4 exception chaining — `__context__` နှင့် `__cause__`

function တစ်ခုက အောက်ခံ လုပ်ဆောင်ချက်၏ error ကို ဖမ်းပြီး ပိုမို အဓိပ္ပာယ်ရှိသည့်
error အဖြစ် ပြောင်းလျှင် မူလ အကြောင်းရင်းကို မပျောက်စေရန် လိုသည်။ `except` block
အတွင်း တွင် အသစ်တစ်ခု မြှင့်တင်လျှင် Python က မူလ exception ကို အလိုအလျောက်
`__context__` တွင် သိမ်းထားသည်။ ထို အခြေအနေကို implicit chaining ဟု ခေါ်သည်။

```python
import traceback

class ConfigError(Exception):
    pass

def load(path):
    try:
        with open(path, encoding="utf-8") as handle:
            return handle.read()
    except FileNotFoundError:
        raise ConfigError(f"cannot load {path}")

try:
    load("config.toml")
except ConfigError as exc:
    print("__context__:", type(exc.__context__).__name__)
    print("__cause__:", exc.__cause__)
    print("--- traceback ---")
    print("".join(traceback.format_exception(exc)), end="")

# → __context__: FileNotFoundError
# → __cause__: None
# → --- traceback ---
# → Traceback (most recent call last):
# →   File "demo.py", line 8, in load
# →     with open(path, encoding="utf-8") as handle:
# →          ^^^^^^^^^^^^^^^^^^^^^^^^^^^^
# → FileNotFoundError: [Errno 2] No such file or directory: 'config.toml'
# →
# → During handling of the above exception, another exception occurred:
# →
# → Traceback (most recent call last):
# →   File "demo.py", line 14, in <module>
# →     load("config.toml")
# →   File "demo.py", line 11, in load
# →     raise ConfigError(f"cannot load {path}")
# → ConfigError: cannot load config.toml
```

`__context__` တွင် `FileNotFoundError` ရှိသည်။ `__cause__` မူ `None` ဖြစ်သည်။
ဆိုလိုသည်မှာ မူလ error ကို Python က အလိုအလျောက် မှတ်ထားခြင်း ဖြစ်ပြီး
ကိုယ်တိုင် သတ်မှတ်ခြင်း မဟုတ်ပါ။ traceback တွင် အပိုင်း နှစ်ပိုင်း ပေါ်ပြီး
ကြားရှိ "During handling of the above exception" က ထို ဆက်စပ်မှုကို ပြသည်။

မူလ အကြောင်းရင်းကို တိကျစွာ သတ်မှတ်လိုလျှင် `raise ... from ...` ကို သုံးသည်။
ထို ပုံစံက `__cause__` ကို သတ်မှတ်ပြီး traceback တွင် "direct cause" ဟု ပြသည်။

```python
class ValidationError(Exception):
    def __init__(self, field, message):
        super().__init__(f"{field}: {message}")
        self.field = field

def load_score(raw):
    try:
        return int(raw)
    except ValueError as exc:
        raise ValidationError("score", "integer မဟုတ်သည့် တန်ဖိုး") from exc

try:
    load_score("abc")
except ValidationError as exc:
    print(exc)
    print(type(exc.__cause__).__name__)
    print(exc.__suppress_context__)

def load_strict(raw):
    try:
        return int(raw)
    except ValueError:
        raise ValidationError("score", "integer မဟုတ်သည့် တန်ဖိုး") from None

try:
    load_strict("abc")
except ValidationError as exc:
    print(exc.__cause__, exc.__suppress_context__)

# → score: integer မဟုတ်သည့် တန်ဖိုး
# → ValueError
# → True
# → None True
```

`from exc` က မူလ exception ကို `__cause__` တွင် သိမ်းထားသည်။ `__suppress_context__`
သည် `True` ဖြစ်သည်ကို တွေ့နိုင်သည်။ ဆိုလိုသည်မှာ `__cause__` ရှိလျှင်
`__context__` ကို traceback တွင် မပြပါ။ `from None` သည်လည်း
`__suppress_context__` ကို `True` သတ်မှတ်သည်။ `__cause__` မူ `None` ဖြစ်သည်။
ထို အခြေအနေတွင် မူလ error ကို လုံးဝ ဖုံးကွယ်သည်။ ၎င်းကို သုံးသင့်သည်မှာ
မူလ error က အသုံးပြုသူအတွက် အဓိပ္ပာယ် မရှိလျှင် ဖြစ်သည်။ ဥပမာ library အတွင်း
အသုံးပြုသည့် implementation အသေးစိတ်ကို ဖုံးကွယ်လိုလျှင် ဖြစ်သည်။ များသောအားဖြင့်
အကြောင်းရင်းကို ထိန်းသိမ်းထားခြင်းက ပိုမို ကောင်းသည်။ ထို အချက်ကြောင့်
`from None` ကို အထူး အခြေအနေတွင်သာ သုံးရသည်။

```mermaid
flowchart TD
    A["except block အတွင်း raise"] --> B{"from ... ပါသလား"}
    B -- "မပါ" --> C["__context__ = မူလ exception"]
    C --> D["During handling of the above exception"]
    B -- "from exc" --> E["__cause__ = exc"]
    E --> F["The above exception was the direct cause"]
    B -- "from None" --> G["__cause__ = None, suppress = True"]
    G --> H["မူလ exception ကို ဖုံးကွယ်"]
```

**Figure 4 — exception chaining ၏ လမ်းကြောင်း သုံးမျိုး**

ပုံရှင်းလင်းချက်။ ပုံသည် `except` block အတွင်း exception အသစ် မြှင့်တင်သည့်အခါ
ဖြစ်ပေါ်သည့် လမ်းကြောင်း သုံးမျိုးကို ပြသည်။ ဘယ်ဘက် လမ်းကြောင်းတွင် `from`
မပါသဖြင့် Python က မူလ exception ကို `__context__` တွင် သိမ်းသည်။ traceback တွင်
"During handling of the above exception" ဟု ပေါ်သည်။ အလယ် လမ်းကြောင်းတွင်
`from exc` ပါသဖြင့် `__cause__` ကို တိကျစွာ သတ်မှတ်သည်။ traceback တွင်
"The above exception was the direct cause" ဟု ပေါ်သည်။ ညာဘက် လမ်းကြောင်းတွင်
`from None` ပါသဖြင့် `__cause__` သည် `None` ဖြစ်ပြီး `__suppress_context__` က
`True` ဖြစ်သည်။ ထို အခြေအနေတွင် မူလ exception ကို traceback တွင် လုံးဝ မပြပါ။
ပုံ၏ အောက်ဆုံး သုံးခုသည် "မူလ error ကို ဘယ်လောက် ထိန်းသိမ်းမည်" ဆိုသည့်
ရွေးချယ်မှု သုံးမျိုး ဖြစ်သည်။ များသောအားဖြင့် အလယ် လမ်းကြောင်း ဖြစ်သည့်
`from exc` ကို ရွေးချယ်သင့်သည်။

### 4.5 re-raise — `raise` နှင့် `raise exc` ၏ ကွာခြားချက်

`except` block အတွင်း ထပ်မံ မြှင့်တင်လိုလျှင် နည်းလမ်း နှစ်မျိုး ရှိသည်။
ပထမမှာ bare `raise` ဖြစ်သည်။ ၎င်းက မူလ exception object ကို ပြန်မြှင့်တင်ပြီး
traceback ကို မပြောင်းလဲပါ။ ဒုတိယမှာ `raise exc` ဖြစ်သည်။ ၎င်းက object တူညီသော်လည်း
လက်ရှိ လိုင်းတွင် frame အသစ် ထပ်ထည့်သည်။

```python
def parse_keep(text):
    try:
        return int(text)
    except ValueError as exc:
        print("log:", exc)
        raise

def parse_replace(text):
    try:
        return int(text)
    except ValueError as exc:
        print("log:", exc)
        raise exc

for func in (parse_keep, parse_replace):
    try:
        func("x")
    except ValueError as exc:
        tb = exc.__traceback__
        while tb.tb_next is not None:
            tb = tb.tb_next
        print(func.__name__, "deepest line:", tb.tb_lineno, "at", tb.tb_frame.f_code.co_name)

# → log: invalid literal for int() with base 10: 'x'
# → parse_keep deepest line: 3 at parse_keep
# → log: invalid literal for int() with base 10: 'x'
# → parse_replace deepest line: 10 at parse_replace
```

`parse_keep` တွင် အနက်ဆုံး frame သည် လိုင်း ၃ (`int(text)`) ဖြစ်သည်။ ဆိုလိုသည်မှာ
traceback သည် အမှား အမှန်တကယ် ဖြစ်သည့် နေရာကို ဖော်ပြသည်။ `parse_replace` တွင်
အနက်ဆုံး frame သည် လိုင်း ၁၀ (`raise exc`) ဖြစ်သည်။ မူလ နေရာ ပျောက်သွားပြီး
"ထို နေရာတွင် မြှင့်တင်ခဲ့သည်" ဟု သာ ပြသည်။ log ထဲတွင် traceback ကို သိမ်းထားလျှင်
ထို ကွာခြားချက်က ပြဿနာ ရှာရာတွင် အလွန် အရေးကြီးသည်။

ထို့ကြောင့် "ဖမ်းပြီး ဘာမှ မလုပ်ဘဲ ပြန်မြှင့်တင်လိုသည်" ဆိုလျှင် bare `raise` ကို
သုံးရသည်။ `raise exc` ကို သုံးသင့်သည်မှာ exception object ကို အစားထိုးလိုလျှင်
သို့မဟုတ် အခြား အမျိုးအစား အဖြစ် ပြောင်းလိုလျှင် ဖြစ်သည်။ ထို အခြေအနေတွင်
`raise NewError(...) from exc` က ပိုမို ရှင်းသည်။ အကြောင်းရင်း နှစ်ခုလုံး
traceback တွင် ပါလာသည်။

### 4.6 traceback object ကို တိုက်ရိုက် ကြည့်ခြင်း

exception object တွင် `__traceback__` ရှိသည်။ ၎င်းသည် `traceback` object တစ်ခု
ဖြစ်ပြီး frame တစ်ခုစီအတွက် `tb_frame`၊ `tb_lineno` နှင့် `tb_next` ကို ပေးသည်။
`tb_next` ဖြင့် အနက်ဆုံး frame အထိ လိုက်နိုင်သည်။ `traceback` module က ထို
အချက်အလက်များကို ဖတ်ရလွယ်သည့် ပုံစံဖြင့် ပေးသည်။

```python
import traceback

def read_setting(cfg, key):
    return cfg[key]

def load(cfg):
    return read_setting(cfg, "theme")

try:
    load({"lang": "my"})
except KeyError as exc:
    for frame in traceback.extract_tb(exc.__traceback__):
        print(f"{frame.name:>10}  line {frame.lineno}  {frame.line}")

# →   <module>  line 10  load({"lang": "my"})
# →       load  line 7  return read_setting(cfg, "theme")
# → read_setting  line 4  return cfg[key]
```

`extract_tb` က frame တစ်ခုစီ၏ function အမည်၊ လိုင်းနံပါတ် နှင့် ထို လိုင်း၏
source code ကို ပြန်ပေးသည်။ ထို အချက်အလက်ကို log ထဲ ထည့်ခြင်း၊ သတိပေးချက်
ပို့ခြင်း သို့မဟုတ် error report တွင် ပြခြင်း ပြုနိုင်သည်။ `frame.line` သည်
source code ကို ဖတ်နိုင်သည့်အခါတွင်သာ ရသည်။ `.pyc` ဖိုင်သာ ရှိလျှင် `None`
ဖြစ်နိုင်သည်။ ထို အခြေအနေအတွက် code ကို မမှီခိုစေသင့်ပါ။

### 4.7 loop အတွင်း ဖမ်းခြင်း နှင့် အပြင်တွင် ဖမ်းခြင်း

`try` ကို loop အတွင်း ထားခြင်း နှင့် အပြင်တွင် ထားခြင်းသည် ရလဒ် ကွာခြားသည်။
အတွင်းတွင် ထားလျှင် မှားသည့် item ကို ကျော်ပြီး ဆက်လုပ်သည်။ အပြင်တွင် ထားလျှင်
ပထမ မှားသည့် item တွင် loop တစ်ခုလုံး ရပ်သည်။ ထို ရွေးချယ်မှုသည် လုပ်ငန်း၏
လိုအပ်ချက် အပေါ် မူတည်သည်။

```python
rows = ["10", "20", "x", "30"]

good = []
for row in rows:
    try:
        good.append(int(row))
    except ValueError:
        print("skip:", row)
print("inside loop:", good)

def parse_all(rows):
    parsed = []
    for row in rows:
        parsed.append(int(row))
    return parsed

try:
    print(parse_all(rows))
except ValueError as exc:
    print("outside loop, nothing returned:", exc)

# → skip: x
# → inside loop: [10, 20, 30]
# → outside loop, nothing returned: invalid literal for int() with base 10: 'x'
```

ပထမ ပုံစံတွင် မှားသည့် အတန်းကို ကျော်ပြီး ကျန်အတန်းများကို ရသည်။ ဒုတိယ ပုံစံတွင်
`parse_all` က ရလဒ် တစ်ခုမှ မပြန်ပါ။ function တစ်ခုလုံး ကျရှုံးသည်။ ဒုတိယ ပုံစံက
"တစ်ခုခု မှားလျှင် အားလုံး မယုံ" ဟူသည့် လိုအပ်ချက်အတွက် မှန်ကန်သည်။ ပထမ ပုံစံက
"တတ်နိုင်သမျှ လုပ်ပြီး မှားသည့် အရာကို မှတ်တမ်းတင်သည်" ဟူသည့် လိုအပ်ချက်အတွက်
မှန်ကန်သည်။ ထို ရွေးချယ်မှုကို မတော်တဆ မချသင့်ပါ။ ရလဒ်ကို သုံးမည့်သူက
မပြည့်စုံသည့် ရလဒ်ကို လက်ခံနိုင်ခြင်း ရှိ/မရှိ ကို ဦးစွာ ဆုံးဖြတ်ရသည်။

ဤ အဆင့်တွင် ရရှိသင့်သည့် စွမ်းရည်များ — handler အစီအစဉ်ကို မှန်ကန်စွာ စီနိုင်ခြင်း၊
`finally` ထဲတွင် `return`/`raise` မရေးခြင်း၏ အကြောင်းရင်းကို ရှင်းပြနိုင်ခြင်း၊
bare `except` ၏ အန္တရာယ်ကို သိခြင်း၊ `__context__` နှင့် `__cause__` ကို
ခွဲခြားနိုင်ခြင်း၊ bare `raise` နှင့် `raise exc` ၏ ကွာခြားချက်ကို သိခြင်း နှင့်
traceback object ကို တိုက်ရိုက် ဖတ်နိုင်ခြင်း ဖြစ်သည်။

## 5. အဆင့် ၄ — Expert: CPython အတွင်းပိုင်း၊ တိုင်းတာမှု နှင့် production ပုံစံ

### 5.1 zero-cost exception model

Python 3.11 မှ စ၍ `try` block ထဲ ဝင်ခြင်း အတွက် ကုန်ကျစရိတ် မရှိသလောက် ဖြစ်သည်။
exception မဖြစ်လျှင် `try` သည် ပုံမှန် code နှင့် တူညီသည့် bytecode ကို run သည်။
ကုန်ကျစရိတ်သည် exception အမှန်တကယ် ဖြစ်သည့်အခါမှ ပေါ်သည်။ ထို design ကို
"zero-cost exception" ဟု ခေါ်သည်။ အကြောင်းရင်းမှာ compiler က `try` block တစ်ခုလုံးအတွက်
သီးခြား handler code ကို မထည့်တော့ဘဲ exception table တစ်ခုကို ဖန်တီးထားခြင်း ဖြစ်သည်။
exception ဖြစ်လျှင် interpreter က ထို ဇယားကို ကြည့်ပြီး ဘယ်နေရာသို့ ခုန်ရမည်ကို
ရှာသည်။

```python
import dis

def safe_div(a, b):
    try:
        return a / b
    except ZeroDivisionError:
        return 0

dis.dis(safe_div)

# →   3           0 RESUME                   0
# →
# →   4           2 NOP
# →
# →   5           4 LOAD_FAST                0 (a)
# →               6 LOAD_FAST                1 (b)
# →               8 BINARY_OP               11 (/)
# →              12 RETURN_VALUE
# →         >>   14 PUSH_EXC_INFO
# →
# →   6          16 LOAD_GLOBAL              0 (ZeroDivisionError)
# →              26 CHECK_EXC_MATCH
# →              28 POP_JUMP_IF_FALSE        3 (to 36)
# →              30 POP_TOP
# →
# →   7          32 POP_EXCEPT
# →              34 RETURN_CONST             1 (0)
# →
# →   6     >>   36 RERAISE                  0
# →         >>   38 COPY                     3
# →              40 POP_EXCEPT
# →              42 RERAISE                  1
# → ExceptionTable:
# →   4 to 10 -> 14 [0]
# →   14 to 30 -> 38 [1] lasti
# →   36 to 36 -> 38 [1] lasti
```

ဤ listing ကို အပိုင်း သုံးပိုင်း ဖြင့် ဖတ်သည်။ ပထမ ပိုင်းတွင် လိုင်း ၄ အတွက် `NOP`
တစ်ခုသာ ရှိသည်။ ဆိုလိုသည်မှာ `try` စတင်ခြင်းအတွက် လုပ်ဆောင်စရာ မရှိပါ။ လိုင်း ၅ ၏
`LOAD_FAST`၊ `BINARY_OP` နှင့် `RETURN_VALUE` သည် သာမန် division code ဖြစ်သည်။
ဒုတိယ ပိုင်းတွင် `PUSH_EXC_INFO` မှ စသည့် handler code ရှိသည်။ ထို code သို့
ပုံမှန် လမ်းကြောင်းမှ ဘယ်တော့မှ မရောက်ပါ။ `>>` အမှတ်အသားက ထို နေရာသို့
ခုန်လာနိုင်သည်ကို ပြသည်။ တတိယ ပိုင်းတွင် `ExceptionTable` ရှိသည်။
"4 to 10 -> 14" ဆိုသည်မှာ bytecode offset 4 မှ 10 အတွင်း exception ဖြစ်လျှင်
offset 14 သို့ ခုန်ရမည် ဟု ဆိုသည်။ ထို ဇယားကို ဖတ်ခြင်းက "ဘယ် လိုင်းတွေ
ကာကွယ်ထားသလဲ" ကို တိတိကျကျ ဖြေသည်။

### 5.2 ကုန်ကျစရိတ်ကို တိုင်းတာခြင်း

zero-cost ဟု ဆိုသော်လည်း လုံးဝ သုည မဟုတ်ပါ။ ကွာခြားချက်သည် များသောအားဖြင့်
နာနိုစက္ကန့် အနည်းငယ် ဖြစ်သည်။ ထို အချက်ကို ကိုယ်တိုင် တိုင်းတာနိုင်သည်။

```python
import timeit

plain = """
def f(a, b):
    return a / b
"""
guarded = """
def f(a, b):
    try:
        return a / b
    except ZeroDivisionError:
        return 0
"""

for label, src in (("no try", plain), ("with try", guarded)):
    setup = src + "\nf(6, 3)"
    best = min(timeit.repeat("f(6, 3)", setup, number=500_000, repeat=5))
    print(f"{label:>10}: {best / 500_000 * 1e9:6.1f} ns/call")

# →     no try:   29.6 ns/call
# →   with try:   30.0 ns/call
```

ဤ machine တွင် ကွာခြားချက်သည် ၁ ns ခန့်သာ ဖြစ်ပြီး တိုင်းတာမှု တုန်ခါမှု
(noise) အတွင်း၌ပင် ရှိသည်။ ထို ဂဏန်းများကို ပြန်လည် run တိုင်း အနည်းငယ်
ပြောင်းလဲမည်။ အရေးကြီးသည်မှာ ပမာဏ အစဉ် (order of magnitude) ဖြစ်သည်။ ထို့ကြောင့် "exception မဖြစ်လျှင် `try` က
ကုန်ကျစရိတ် မရှိ" ဟု လက်တွေ့ အနေဖြင့် ဆိုနိုင်သည်။ သို့သော် exception
ဖြစ်သည့်အခါ ကုန်ကျစရိတ်သည် ဆယ်ဆ ခန့် တိုးသည်။

```python
import timeit

setup = "data = {'a': 1}"
lbyl = "if 'a' in data:\n    data['a']"
eafp_hit = "try:\n    data['a']\nexcept KeyError:\n    pass"
eafp_miss = "try:\n    data['b']\nexcept KeyError:\n    pass"
raise_path = "try:\n    1 / 0\nexcept ZeroDivisionError:\n    pass"

for label, stmt, number in (
    ("if-check hit", lbyl, 500_000),
    ("try hit", eafp_hit, 500_000),
    ("try + raise", eafp_miss, 100_000),
    ("raise + catch", raise_path, 100_000),
):
    best = min(timeit.repeat(stmt, setup, number=number, repeat=5))
    print(f"{label:>14}: {best / number * 1e9:7.1f} ns/op")

# →  if-check hit:    14.7 ns/op
# →       try hit:     9.8 ns/op
# →   try + raise:    64.6 ns/op
# → raise + catch:    79.1 ns/op
```

ဤ ဂဏန်းများသည် machine တစ်ခုစီတွင် ကွာခြားမည်။ အရေးကြီးသည်မှာ အချိုးအစား ဖြစ်သည်။
`try` ဖြင့် အောင်မြင်သည့် လမ်းကြောင်းသည် `if` ဖြင့် စစ်ခြင်းထက် မြန်သည်။ အကြောင်းရင်းမှာ
`if 'a' in data` က ရှာမှု တစ်ခု လုပ်ပြီး `data['a']` က ထပ်ရှာသည်။ EAFP က ရှာမှု
တစ်ခုတည်း လုပ်သည်။ exception ဖြစ်သည့် လမ်းကြောင်းတွင်မူ ကုန်ကျစရိတ်သည်
ဆယ်ဆခန့် တိုးသည်။ ထို အချက်က "exception ကို ပုံမှန် စီးဆင်းမှု ထိန်းချုပ်ရန်
မသုံးသင့်" ဆိုသည့် စည်းမျဉ်း၏ တိုင်းတာနိုင်သည့် အခြေခံ ဖြစ်သည်။ တစ်သန်း ကြိမ်
ခေါ်သည့် inner loop တွင်မူ ထို ကွာခြားချက် သိသာလာသည်။

### 5.3 `except ... as exc` ၏ အမည် ဖျက်ခြင်း

`except ValueError as exc:` ဟု ရေးလျှင် `exc` သည် ထို block အတွင်းတွင်သာ ရသည်။
block ပြီးဆုံးသည်နှင့် Python က ထို အမည်ကို ဖျက်သည်။ ထို အပြုအမူသည်
မတော်တဆ ဖြစ်ခြင်း မဟုတ်ပါ။ ရည်ရွယ်ချက်မှာ reference cycle ကို ချေဖျက်ရန် ဖြစ်သည်။
exception object တွင် `__traceback__` ရှိပြီး traceback တွင် frame ရှိသည်။ frame ၏
local variable များထဲတွင် ထို exception object ကိုယ်တိုင် ပါနိုင်သည်။ ထို
အခြေအနေတွင် cycle ဖြစ်သည်။

```python
try:
    1 / 0
except ZeroDivisionError as exc:
    print("inside:", exc)

try:
    print("outside:", exc)
except NameError:
    print("outside: name exc မရှိတော့ပါ")

# → inside: division by zero
# → outside: name exc မရှိတော့ပါ
```

ထို အပြုအမူကို မသိလျှင် "block အပြင်တွင် exc ကို အသုံးမပြုနိုင်ပါသလား" ဟု
ထင်တတ်သည်။ ရည်ရွယ်ချက်ရှိရှိ ဖျက်ခြင်း ဖြစ်သည်။ exception ကို သိမ်းထားလိုလျှင်
block အတွင်း အခြား အမည်တစ်ခုသို့ ပြောင်းသိမ်းရသည်။ ဥပမာ `saved = exc`။
သို့သော် ထို အခြေအနေတွင် traceback ပါ ပါလာသဖြင့် မှတ်ဉာဏ် ပိုမို ကိုင်ထားသည်။
ထို အချက်ကို နောက် အပိုင်းတွင် ကြည့်မည်။

### 5.4 traceback က frame နှင့် local variable ကို ကိုင်ထားခြင်း

exception object ကို သိမ်းထားလျှင် ၎င်း၏ `__traceback__` ကတစ်ဆင့် frame များ
ရှင်သန်နေသည်။ frame များက local variable အားလုံးကို ကိုင်ထားသည်။ ထို
အချက်ကြောင့် exception object တစ်ခုကို သိမ်းထားခြင်းသည် ထို function ၏ data
အားလုံးကို သိမ်းထားခြင်း နှင့် တူသည်။

```python
import sys

def process():
    payload = list(range(5))
    try:
        1 / 0
    except ZeroDivisionError as exc:
        return exc

err = process()
frame = err.__traceback__.tb_frame
print(frame.f_code.co_name, sorted(frame.f_locals))
print(len(frame.f_locals["payload"]))
err.__traceback__ = None
print(err.__traceback__)
print(sys.exc_info())

# → process ['payload']
# → 5
# → None
# → (None, None, None)
```

frame ၏ `f_locals` တွင် `payload` ရှိနေသည်။ `payload` သည် function ပြီးဆုံးပြီး
ဖြစ်သော်လည်း traceback က ကိုင်ထားသဖြင့် မပျောက်ပါ။ `err.__traceback__ = None`
ဖြင့် ထို ဆက်စပ်မှုကို ဖြတ်လိုက်လျှင် frame နှင့် data ပျောက်သည်။ နောက်ဆုံး
လိုင်းက `sys.exc_info()` သည် `except` block အပြင်တွင် `(None, None, None)` ဖြစ်သည်ကို
ပြသည်။ Python က လက်ရှိ exception ကို handler အတွင်းတွင်သာ မှတ်ထားသည်။

ထို အချက်ကြောင့် "exception များကို list ထဲ စုပြီး နောက်မှ ပြမည်" ကဲ့သို့
ပုံစံသည် မှတ်ဉာဏ် အန္တရာယ် ရှိသည်။ ထို ပုံစံ လိုအပ်လျှင် အမျိုးအစား နှင့်
သတင်းစကား ကို string အဖြစ် ပြောင်းသိမ်းခြင်း၊ သို့မဟုတ် `__traceback__ = None`
ဖြင့် ဖြတ်ခြင်း ပြုသင့်သည်။

### 5.5 production ပုံစံ — ရွေ့ပြောင်း error အတွက် retry

ကွန်ရက် သို့မဟုတ် ပြင်ပ service နှင့် ဆက်သွယ်ရာတွင် ခေတ္တ မအောင်မြင်ခြင်း
(transient failure) သည် ပုံမှန် ဖြစ်သည်။ ထို အခြေအနေအတွက် retry သည်
သင့်လျော်သည်။ သို့သော် retry ကို သတိထားရသည်။ အမြဲ မအောင်မြင်သည့် error ကို
retry လျှင် အချိန်ကို ဖြုန်းတီးသည်။ ကြိုးစားမှု အရေအတွက် မကန့်သတ်လျှင်
ဘယ်တော့မှ မပြီးပါ။

```python
import logging
import sys

logging.basicConfig(stream=sys.stdout, level=logging.WARNING,
                    format="%(levelname)s %(message)s")

class TransientError(Exception):
    pass

attempts = {"n": 0}

def fetch():
    attempts["n"] += 1
    if attempts["n"] < 3:
        raise TransientError(f"timeout on attempt {attempts['n']}")
    return "payload"

def fetch_with_retry(tries=3):
    for attempt in range(1, tries + 1):
        try:
            return fetch()
        except TransientError as exc:
            logging.warning("attempt %d failed: %s", attempt, exc)
            if attempt == tries:
                raise

print(fetch_with_retry())
print("attempts:", attempts["n"])

# → WARNING attempt 1 failed: timeout on attempt 1
# → WARNING attempt 2 failed: timeout on attempt 2
# → payload
# → attempts: 3
```

ဤ ပုံစံတွင် အချက် ငါးချက် ပါဝင်သည်။ ပထမ၊ ဖမ်းသည့် အမျိုးအစားသည် ရွေ့ပြောင်း
error အတွက် သတ်မှတ်ထားသည့် class တစ်ခုတည်း ဖြစ်သည်။ `Exception` မဟုတ်ပါ။
ဒုတိယ၊ ကြိုးစားမှု အရေအတွက် ကန့်သတ်ထားသည်။ တတိယ၊ ကြိုးစားမှု တစ်ခုစီကို
log လုပ်သည်။ စတုတ္ထ၊ နောက်ဆုံး ကြိုးစားမှု မအောင်မြင်လျှင် မူလ exception ကို
ပြန်မြှင့်တင်သည်။ ထို နေရာတွင် `return None` ကဲ့သို့ ဖုံးကွယ်ခြင်း မရှိပါ။
ပဉ္စမ၊ ကြားထဲတွင် `sleep` ထည့်လျှင် ကြိုးစားမှု တစ်ခုစီ၏ အကွာအဝေးကို
တိုးသင့်သည်။ ထို အချက်ကို exponential backoff ဟု ခေါ်သည်။

ဤ ပုံစံကို application ၏ ထိပ်တန်း အလွှာတွင် တစ်ကြိမ်သာ ထားရသည်။
function တိုင်းတွင် retry ထည့်လျှင် ကြိုးစားမှု အရေအတွက် အလွန်များလာပြီး
ပြဿနာ ပိုမို ဆိုးလာသည်။ ထို အချက်ကို "retry ကို နေရာ တစ်ခုတည်းတွင် ထားပါ"
ဟု မှတ်ထားနိုင်သည်။

### 5.6 `contextlib.suppress` — သိထားသည့် အန္တရာယ် မရှိသည့် error

`except SomeError: pass` ကို ဖတ်သူက "အဘယ်ကြောင့် ဖမ်းထားသနည်း" ဟု မေးနိုင်သည်။
ထို ရည်ရွယ်ချက်ကို ရှင်းလင်းစေရန် `contextlib.suppress` ရှိသည်။ ၎င်းက
သတ်မှတ်ထားသည့် အမျိုးအစား တစ်ခုတည်းကိုသာ ဖုံးကွယ်သည်။ အခြား error များ
ဆက်လက် ပျံ့သည်။

```python
from contextlib import suppress

with suppress(FileNotFoundError):
    with open("cache.json", encoding="utf-8") as handle:
        print(handle.read())

with suppress(ZeroDivisionError):
    1 / 0

print("after suppress")

# → after suppress
```

cache ဖိုင် မရှိခြင်းသည် ပုံမှန် အခြေအနေ ဖြစ်သည်။ ထို အခြေအနေတွင် ဘာမှ
မလုပ်လိုပါ။ `suppress` က ထို ရည်ရွယ်ချက်ကို တိုတိုဖြင့် ရှင်းစွာ ဖော်ပြသည်။
သို့သော် `suppress(Exception)` ကို သုံးလျှင် bare `except` နှင့် အတူတူပင် ဖြစ်သည်။
ထို အခြေအနေတွင် ရည်ရွယ်ချက် ရှင်းသော်လည်း အန္တရာယ် ရှိသည်။

ဤ အဆင့်တွင် ရရှိသင့်သည့် စွမ်းရည်များ — bytecode နှင့် exception table ကို
ဖတ်နိုင်ခြင်း၊ ကုန်ကျစရိတ်ကို ကိုယ်တိုင် တိုင်းတာနိုင်ခြင်း၊ traceback ၏
မှတ်ဉာဏ် သက်ရောက်မှုကို နားလည်ခြင်း နှင့် retry၊ logging၊ suppress ကဲ့သို့
production ပုံစံများကို မှန်ကန်စွာ ဖွဲ့စည်းနိုင်ခြင်း ဖြစ်သည်။

## 6. နှိုင်းယှဉ်ဇယား

ပထမ ဇယားသည် "error မဖြစ်အောင် ဘယ်လို ကာကွယ်မည်" ဆိုသည့် ရွေးချယ်မှု သုံးမျိုးကို
နှိုင်းယှဉ်သည်။ ထို ရွေးချယ်မှုသည် အရသာ မဟုတ်ဘဲ အခြေအနေ အပေါ် မူတည်သည်။

| အချက် | `if` ဖြင့် ကြိုတင်စစ်ခြင်း | `try/except` ဖြင့် ဖမ်းခြင်း | `suppress` ဖြင့် ဖုံးကွယ်ခြင်း |
|---|---|---|---|
| သင့်လျော်သည့် အခြေအနေ | ဖြစ်နိုင်သည့် တန်ဖိုး အနည်းငယ် | ဖြစ်နိုင်ခြေ များပြီး စစ်ရန် ခက်ခဲခြင်း | သိထားပြီး အန္တရာယ် မရှိသည့် error |
| ဖတ်ရလွယ်မှု | ရိုးရှင်းသည့် စစ်ဆေးမှုတွင် ကောင်း | လုပ်ဆောင်ချက် ရှုပ်ထွေးလျှင် ကောင်း | ရည်ရွယ်ချက် ရှင်းသည် |
| မြန်နှုန်း (အောင်မြင်) | စစ်ဆေးမှု တစ်ခုစီ ကုန်ကျ | ကုန်ကျမှု နည်းဆုံး | အလယ်အလတ် |
| မြန်နှုန်း (ကျရှုံး) | မသက်ဆိုင်ပါ | ဆယ်ဆခန့် ကုန်ကျ | ဆယ်ဆခန့် ကုန်ကျ |
| လွတ်သွားနိုင်မှု | စစ်ဆေးမှု မေ့လျှင် လွတ်နိုင် | ဖြစ်ပေါ်သည့် error ကို ဖမ်းနိုင် | သတ်မှတ်သည့် အမျိုးအစား မှလွဲ၍ လွတ်သည် |
| ရည်ရွယ်ချက် | ပုံမှန် ထိန်းချုပ်မှု စီးဆင်းမှု | ထူးခြားသည့် အခြေအနေ ကိုင်တွယ်မှု | လျစ်လျူရှုရန် ဆုံးဖြတ်ပြီး ဖြစ်သည် |

Python ၏ အတွေးအခေါ် (philosophy) အရ exception ကို ထူးခြားသည့် အခြေအနေအတွက်
သုံးသင့်သည်။ ပုံမှန် စီးဆင်းမှုကို ထိန်းချုပ်ရန် exception ကို အလွဲသုံးခြင်းက
code ကို ဖတ်ရ ခက်စေသည်။ သို့သော် "ဖြစ်နိုင်ခြေ များသည့်" အခြေအနေတွင် EAFP က
ပိုမို မြန်ပြီး ပိုမို လုံခြုံသည်ကို တိုင်းတာမှုက ပြသည်။ ထို နှစ်ခုကို
"ထူးခြားမှု" နှင့် "ဖြစ်နိုင်ခြေ" ဖြင့် ခွဲခြားခြင်းက ပိုမို လက်တွေ့ကျသည်။

ဒုတိယ ဇယားသည် "ဘယ် exception ကို ဖမ်းသင့်သနည်း" ကို အမျိုးအစား အလိုက် ပြသည်။
ဖမ်းသင့်သည့် အမျိုးအစားသည် "ထို error အတွက် ငါ ဘာလုပ်နိုင်သနည်း" ဆိုသည့်
မေးခွန်းအတွက် အဖြေ ရှိခြင်း နှင့် တူညီသည်။

| Exception | ဖြစ်ပေါ်သည့် အခြေအနေ | ဖမ်းသင့်/မသင့် | ဖမ်းလျှင် ဘာလုပ်မည် |
|---|---|---|---|
| `ValueError` | အမျိုးအစား မှန်၊ တန်ဖိုး မသင့် | ဖမ်းသင့် | ပြန်တောင်း၊ default ပေး၊ သတိပေး |
| `TypeError` | အမျိုးအစား မကိုက် | များသောအားဖြင့် မဖမ်း | code ကို ပြင်ရမည် |
| `KeyError` | dict တွင် key မရှိ | ဖမ်းနိုင် | `get` သို့မဟုတ် default |
| `IndexError` | list အပိုင်းအခြား ကျော် | ဖမ်းနိုင် | အရေအတွက် စစ် |
| `FileNotFoundError` | ဖိုင် မရှိ | ဖမ်းသင့် | default ဖိုင်၊ ဖန်တီး၊ သတိပေး |
| `OSError` | ဖိုင်/ကွန်ရက်/ခွင့်ပြုချက် | ဖမ်းသင့် | retry သို့မဟုတ် ရှင်းလင်းစွာ ရပ် |
| `ZeroDivisionError` | သုညဖြင့် စား | အခြေအနေ အလိုက် | input စစ်ခြင်းက ပိုကောင်း |
| `NameError`၊ `AttributeError` | code အမည်/attribute မှား | မဖမ်းသင့် | bug ကို ရှာရမည် |
| `KeyboardInterrupt` | Ctrl-C | မဖမ်းသင့် | ရပ်ခွင့် ပြုရမည် |

## 7. မည်သည့် အဆင့်ကို ဘယ်အချိန် သုံးရမည်

အဆင့် လေးဆင့်သည် ခက်ခဲမှု အဆင့် မဟုတ်ပါ။ တာဝန် အလိုက် ခွဲထားခြင်း ဖြစ်သည်။
script တစ်ခု ရေးသူသည် §2 နှင့် §3 ကို လုံလောက်စွာ သုံးနိုင်သည်။ library ရေးသူသည်
§4 ကို မဖြစ်မနေ သိရသည်။ production service ပိုင်ရှင်သည် §5 ကို သိရသည်။

- **§2 Beginner** — traceback ဖတ်ရန်၊ error ဖြစ်သည့် နေရာ ရှာရန်၊ program ကို
  မရပ်စေရန် လိုသည့်အခါ။
- **§3 Core** — နေ့စဉ် code တွင် input စစ်ရန်၊ ဖိုင် ဖတ်ရန်၊ ကိုယ်ပိုင် error
  အမျိုးအစား သတ်မှတ်ရန်။
- **§4 Advanced** — error ကို အပေါ်လွှာသို့ လွှဲပြန်ရန်၊ အကြောင်းရင်း ထိန်းသိမ်းရန်၊
  library API design ရေးရန်။
- **§5 Expert** — မြန်နှုန်း သို့မဟုတ် မှတ်ဉာဏ် ပြဿနာ ရှိရှာရန်၊ retry နှင့်
  error boundary ဖွဲ့စည်းရန်။

ဖမ်းမည်/မဖမ်းမည် ဆုံးဖြတ်ရာတွင် မေးခွန်း နှစ်ခုက လုံလောက်သည်။ ပထမ၊ ဤနေရာတွင်
ထို error အတွက် အဓိပ္ပာယ်ရှိသည့် အလုပ် တစ်ခု ရှိပါသလား။ ဒုတိယ၊ ဤနေရာတွင်
ထို error ကို ကိုင်တွယ်ရန် အချက်အလက် လုံလောက်ပါသလား။ နှစ်ခုလုံး "မရှိ" ဖြစ်လျှင်
မဖမ်းဘဲ လွှဲပြန်ခြင်းက အကောင်းဆုံး ဖြစ်သည်။

```mermaid
flowchart TD
    A["exception ဖြစ်ပေါ်"] --> B{"ဤနေရာတွင် ကိုင်တွယ်နိုင်သလား"}
    B -- "မနိုင်" --> C["မဖမ်းဘဲ အပေါ်သို့ လွှဲပြန်"]
    B -- "နိုင်" --> D{"ဘာလုပ်မည်"}
    D -- "ပြန်ကြိုးစား" --> E["သီးခြား catch + အရေအတွက် ကန့်သတ်"]
    D -- "default ပေး" --> F["သီးခြား catch + တန်ဖိုး ပြန်"]
    D -- "အပေါ်လွှာကို ရှင်းပြ" --> G["wrap ပြီး from exc"]
    D -- "ဘာမှ မလုပ်" --> H["မဖမ်းပါ / log သာ"]
```

**Figure 5 — ဖမ်းမည်/မဖမ်းမည် ဆုံးဖြတ်ချက် လမ်းကြောင်း**

ပုံရှင်းလင်းချက်။ ပုံသည် exception တစ်ခု ဖြစ်ပေါ်သည့် အချက်မှ စသည်။ ပထမ
မေးခွန်းက "ဤနေရာတွင် ကိုင်တွယ်နိုင်သလား" ဖြစ်သည်။ မနိုင်လျှင် ဘယ်ဘက်
လမ်းကြောင်းဖြင့် မဖမ်းဘဲ အပေါ်သို့ လွှဲပြန်သည်။ ထို လမ်းကြောင်းသည်
အများဆုံး အသုံးပြုသင့်သည့် လမ်းကြောင်း ဖြစ်သည်။ ကိုင်တွယ်နိုင်လျှင်
"ဘာလုပ်မည်" ဟူသည့် ဒုတိယ မေးခွန်းသို့ ရောက်သည်။ ပြန်ကြိုးစားမည်ဆိုလျှင်
သီးခြား catch ဖြင့် အရေအတွက် ကန့်သတ်ရသည်။ default ပေးမည်ဆိုလျှင် သီးခြား catch
ဖြင့် တန်ဖိုး ပြန်ရသည်။ အပေါ်လွှာကို ရှင်းပြမည်ဆိုလျှင် `from exc` ဖြင့်
အကြောင်းရင်း ထိန်းသိမ်းရသည်။ ဘာမှ မလုပ်လိုလျှင် မဖမ်းဘဲ log သာ လုပ်ရသည်။
ပုံ၏ ညာဘက် လမ်းကြောင်း အားလုံးတွင် "သီးခြား catch" ဟု ရေးထားသည်ကို သတိထားပါ။
`except Exception` ဖြင့် ဖမ်းခြင်းကို ထို လမ်းကြောင်း တစ်ခုမှ မပြပါ။

## 8. အမှားများ နှင့် သတိပြုရန်

1. **bare `except:`** — exception အားလုံးကို ဖမ်းသဖြင့် `KeyboardInterrupt` ပါ
   ဖမ်းမိသည်။ အနည်းဆုံး `except Exception:` ကို သုံးသင့်သည်။ Ctrl-C ဖြင့်
   မရပ်နိုင်သည့် loop သည် ထို အမှားကြောင့် ဖြစ်သည်။
2. **`except` အစီအစဉ် မှားခြင်း** — ကျယ်ပြန့်သည့် အမျိုးအစားကို အပေါ်တွင်
   ထားလျှင် အောက်ရှိ block သို့ မရောက်တော့ပါ။ Python က သတိပေး မပေးပါ။
3. **`finally` တွင် `return` ထည့်ခြင်း** — ၎င်းက `try` သို့မဟုတ် `except` ၏
   `return` နှင့် exception ကိုပါ ဖုံးကွယ်သည်။ ရှုပ်ထွေးမှု ဖြစ်စေသည်။
4. **error ကို ဖမ်းပြီး ဘာမှ မလုပ်ခြင်း** — `except: pass` သည် bug ကို
   ဖုံးကွယ်သည်။ အနည်းဆုံး log သို့မဟုတ် print လုပ်သင့်သည်။
5. **resource မပိတ်ခြင်း** — ဖိုင်ကို `finally` တွင် ပိတ်ခြင်း သို့မဟုတ်
   `with` ကို သုံးခြင်းက ပိုမို လုံခြုံသည်။ `return` မတိုင်မီ ပိတ်ရန်
   မေ့လျှင် ဖိုင် handle သည် ကျန်နေသည်။
6. **`except` block ထဲတွင် ထပ်မံ error ဖြစ်ခြင်း** — ထို error က မူလ error ကို
   ဖုံးကွယ်သည်။ handler ထဲတွင် အနည်းဆုံး လုပ်ဆောင်ချက်ဖြင့် ထားသင့်သည်။
7. **exception ကို ထာဝရ သိမ်းထားခြင်း** — traceback က frame နှင့် data ကို
   ကိုင်ထားသဖြင့် မှတ်ဉာဏ် ယိုစိမ့်နိုင်သည်။ log လုပ်ပြီး လွှတ်သင့်သည်။

## 9. ကိုယ်တိုင် စစ်ဆေးရန် မေးခွန်း

**မေး ၁။ (Beginner) traceback ကို ဘယ်လို ဖတ်သနည်း။**
ဖြေ — အောက်ဆုံးလိုင်းတွင် exception အမျိုးအစား နှင့် သတင်းစကား ရှိသည်။ ထို အပေါ်ရှိ
အနက်ဆုံး frame သည် error အမှန်တကယ် ဖြစ်သည့် နေရာ ဖြစ်သည်။ ထို့နောက် အထက်သို့
တက်၍ ခေါ်ဆိုမှု အစီအစဉ်ကို ဖတ်သည်။

**မေး ၂။ (Beginner) exception ဖြစ်လျှင် program ရပ်သလား။**
ဖြေ — `except` က ဖမ်းမိလျှင် မရပ်ပါ။ ဖမ်းသည့် နေရာမှ ဆက်လက် run သည်။
မည်သူမျှ မဖမ်းလျှင် traceback ပြပြီး ရပ်သည်။

**မေး ၃။ (Core) `else` block သည် မည်သည့်အခါ run သနည်း။**
ဖြေ — `try` block အတွင်း exception မဖြစ်ပေါ်မှသာ run သည်။ `except` block များ
မလုပ်ဆောင်ခဲ့လျှင် `else` သို့ ရောက်သည်။

**မေး ၄။ (Core) `finally` block သည် exception ဖြစ်လျှင် run သလား။**
ဖြေ — run သည်။ exception ဖြစ်သည်ဖြစ်စေ မဖြစ်သည်ဖြစ်စေ၊ `return` ရှိသည်ဖြစ်စေ
`finally` ကို အမြဲ လုပ်ဆောင်သည်။

**မေး ၅။ (Core) `ValueError` နှင့် `TypeError` ကို မည်သို့ ခွဲခြားသနည်း။**
ဖြေ — အမျိုးအစား မှန်သော်လည်း တန်ဖိုး မသင့်လျော်လျှင် `ValueError`၊
အမျိုးအစား ကိုယ်တိုင် မကိုက်ညီလျှင် `TypeError` ဖြစ်သည်။ `int("abc")` သည်
`ValueError`၊ `int(None)` သည် `TypeError` ဖြစ်သည်။

**မေး ၆။ (Advanced) `raise X from Y` က ဘာကို ထိန်းသိမ်းသနည်း။**
ဖြေ — မူလ exception `Y` ကို `X.__cause__` တွင် သိမ်းထားပြီး traceback တွင်
အကြောင်းရင်း နှစ်ခုကို ဆက်စပ် ပြသည်။ `from None` က `__cause__` ကို `None`
ထားပြီး `__suppress_context__` ကို `True` သတ်မှတ်သည်။

**မေး ၇။ (Advanced) `except Exception` နှင့် `except BaseException` ကွာခြားချက်
ဘာနည်း။**
ဖြေ — `BaseException` သည် `KeyboardInterrupt` နှင့် `SystemExit` ကိုပါ ဖမ်းသည်။
ထို နှစ်ခုကို ဖမ်းလျှင် အသုံးပြုသူက program ကို ရပ်ရန် ကြိုးစားခြင်းကို
တားဆီးမိမည် ဖြစ်သဖြင့် မဖမ်းသင့်ပါ။

**မေး ၈။ (Expert) `try` block ထဲ ဝင်ခြင်းက ကုန်ကျစရိတ် ရှိသလား။**
ဖြေ — Python 3.11 မှ စ၍ မရှိသလောက် ဖြစ်သည်။ ကုန်ကျစရိတ်သည် exception
ဖြစ်သည့်အခါမှ ပေါ်သည်။ ထို အချက်ကို `timeit` ဖြင့် တိုင်းတာနိုင်သည်။

**မေး ၉။ (Expert) exception ကို သိမ်းထားလျှင် ဘာကြောင့် မှတ်ဉာဏ်
ကိုင်ထားသနည်း။**
ဖြေ — exception ၏ `__traceback__` က frame များကို ကိုင်ထားပြီး frame များက
local variable အားလုံးကို ကိုင်ထားသည်။ `__traceback__ = None` ဖြင့် ဖြတ်နိုင်သည်။

## 10. အနှစ်ချုပ်

- exception သည် object တစ်ခု ဖြစ်ပြီး အမျိုးအစား၊ သတင်းစကား နှင့် traceback
  ပါဝင်သည်။ ၎င်းကို ဖမ်းသည့် နေရာ မတွေ့မချင်း frame တစ်ခုပြီးတစ်ခု ဖျက်ပြီး
  အပေါ်သို့ တက်သည်။
- `try/except/else/finally` တွင် တာဝန် လေးခု ရှိသည်။ `else` သည် အောင်မြင်မှ
  အတွက်၊ `finally` သည် မည်သို့ပင် ဖြစ်စေ လုပ်ရမည့် အလုပ်အတွက် ဖြစ်သည်။
- ဖမ်းသည့် အမျိုးအစားကို တတ်နိုင်သမျှ ကျဉ်းမြောင်းစွာ ရွေးချယ်ရသည်။
  ကျယ်ပြန့်သည့် handler ကို အောက်ဆုံးတွင်သာ ထားရသည်။
- `raise` ဖြင့် မမှန်သည့် တန်ဖိုးကို ချက်ချင်း ရပ်စေရသည်။ custom exception
  ဖြင့် အပလီကေးရှင်း၏ error မိသားစုကို ဖွဲ့စည်းရသည်။
- `raise ... from exc` က အကြောင်းရင်းကို ထိန်းသိမ်းသည်။ bare `raise` က
  traceback ကို မပြောင်းလဲဘဲ ပြန်မြှင့်တင်သည်။
- `finally` ထဲတွင် `return`/`raise` မရေးခြင်းက error ဖုံးကွယ်မှုကို ရှောင်သည်။
  bare `except` သည် `KeyboardInterrupt` ပါ ဖမ်းသဖြင့် ရှောင်ရသည်။
- CPython တွင် `try` ထဲ ဝင်ခြင်း ကုန်ကျစရိတ် မရှိသလောက် ဖြစ်ပြီး exception
  ဖြစ်သည့်အခါမှ ကုန်ကျသည်။ ထို့ကြောင့် error ဖြစ်နိုင်ခြေ နည်းသည့် လမ်းကြောင်းတွင်
  EAFP က ပိုမို မြန်သည်။
- production တွင် ဖမ်းခြင်းကို နေရာ တစ်ခုတည်း (boundary) တွင် ထားရသည်။
  ရွေ့ပြောင်း error အတွက် retry ကို အရေအတွက် ကန့်သတ်ပြီး နောက်ဆုံး မအောင်မြင်လျှင်
  ပြန်မြှင့်တင်ရသည်။

ဤ module ၏ lab တွင် input validator ကို exception ဖြင့် ကိုင်တွယ်သည့် လုပ်ငန်းကို
လုပ်မည်။ ထို လုပ်ငန်းတွင် သီးခြား အမျိုးအစား ဖမ်းခြင်း၊ custom exception နှင့်
`finally` ဖြင့် ရှင်းလင်းခြင်းတို့ကို တစ်ခုတည်းသော flow တွင် ပေါင်းစပ်ထားသည်။
ဤ အခန်းများကို ဖတ်ပြီးလျှင် exercise ခြောက်ခုကို ကိုယ်တိုင် ရေးကြည့်ခြင်းဖြင့်
အဆင့်တစ်ခုစီ၏ စွမ်းရည်ကို အတည်ပြုနိုင်သည်။
