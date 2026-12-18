# Module 08 — Classes နှင့် Objects

ဤ module သည် object-oriented programming (OOP) ၏ အခြေခံ သဘောတရားများကို
ရှင်းလင်းသည်။ ရှင်းလင်းချက်၊ လေ့ကျင့်ခန်း ခြောက်ခု၊ အဖြေများ နှင့်
run နိုင်သည့် lab တစ်ခု ပါဝင်သည်။

## ဤ module က ဘာကို ဖုံးလွှမ်းသည်

- class နှင့် object ဆိုသည်မှာ ဘာဖြစ်သည်၊ `__init__` နှင့် `self` ၏
  အခန်းကဏ္ဍ။
- instance attribute နှင့် class attribute ကွာခြားချက်။
- inheritance၊ `super()` နှင့် method overriding။
- polymorphism နှင့် abstract base class (`abc`)။
- encapsulation — `_`၊ `__` name mangling နှင့် `@property`။
- magic method (`__str__`၊ `__repr__`၊ `__len__`၊ `__eq__`) နှင့် operator
  overloading (`__add__`)။

## ဤ module ပြီးဆုံးလျှင် လုပ်နိုင်လာမည့် အရာများ

- data နှင့် အပြုအမူကို class တစ်ခုတည်းတွင် ထုပ်ပိုးနိုင်မည်။
- parent class ၏ code ကို ဆက်ခံပြီး child class တွင် ထပ်ဖြည့်နိုင်မည်။
- object အမျိုးအစား မတူညီသည့် အရာများကို တူညီသည့် ပုံစံဖြင့်
  ကိုင်တွယ်နိုင်မည်။
- attribute ကို property ဖြင့် ကာကွယ်ပြီး တန်ဖိုး စစ်ဆေးနိုင်မည်။
- ကိုယ်ပိုင် class အတွက် `+`၊ `==`၊ `len()` ကဲ့သို့ လုပ်ဆောင်ချက်များကို
  သတ်မှတ်နိုင်မည်။
- class အဆင့်ဆင့်ကို abstract class ဖြင့် စည်းမျဉ်း ချနိုင်မည်။

## သင်ခန်းစာ စာရင်း

1. data နှင့် လုပ်ဆောင်ချက် ကွဲနေခြင်း၏ ပြဿနာ။
2. class၊ object နှင့် `__init__`။
3. instance attribute နှင့် class attribute။
4. inheritance နှင့် `super()`။
5. method overriding နှင့် polymorphism။
6. abstract base class။
7. encapsulation နှင့် property။
8. magic method နှင့် operator overloading။

## ဖိုင်တစ်ခုစီ၏ အခန်းကဏ္ဍ

| ဖိုင် | အခန်းကဏ္ဍ |
|---|---|
| `README.md` | module ၏ ရည်မှန်းချက် နှင့် ဖိုင်များ၏ အခန်းကဏ္ဍ |
| `explanation.md` | သီအိုရီ၊ diagram ငါးခု၊ run နိုင်သည့် နမူနာများ၊ self-check |
| `exercise.md` | ကိုယ်တိုင် ရေးရမည့် လေ့ကျင့်ခန်း ခြောက်ခု |
| `solution.md` | လေ့ကျင့်ခန်း တစ်ခုစီ၏ အဖြေ နှင့် မျှော်လင့်ရလဒ် |
| `lab.py` | အလိုအလျောက် စစ်ဆေးသည့် lab (standard library သာ) |

## Run လုပ်ခြင်း

```bash
python3 modules/08_classes_objects/lab.py
```

မျှော်လင့်ရသည့် နောက်ဆုံးလိုင်း —

```text
[PASS] All 6/6 exercises passed successfully.
```

lab သည် ပြင်ပ package မလိုအပ်ပါ။ Python 3.12 တွင် တိုက်ရိုက် run နိုင်သည်။
