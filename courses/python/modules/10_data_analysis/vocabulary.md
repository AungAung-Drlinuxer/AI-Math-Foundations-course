# Module 10 — Vocabulary

ဤ module တွင် သုံးထားသည့် technical term များကို English အတိုင်းထားပြီး မြန်မာလို အတိုချုပ် ရှင်းပြထားသည်။

| Term | မြန်မာ ရှင်းလင်းချက် | တွေ့ရသည့်နေရာ |
|---|---|---|
| **ndarray** | NumPy ၏ အခြေခံ object ဖြစ်ပြီး dtype တူညီသည့် ကိန်းများကို တစ်ဆက်တည်း memory block တစ်ခုတွင် သိမ်းထားသည်။ | 3. Beginner |
| **shape** | အတိုင်းအတာ တစ်ခုစီ၏ အရေအတွက်ကို ပြသည့် tuple ဖြစ်ပြီး `(2, 3)` ကဲ့သို့ ဖြစ်သည်။ | 3. Beginner |
| **dtype** | ndarray သို့မဟုတ် ကော်လံ တစ်ခုရှိ တန်ဖိုး တစ်ခုစီ၏ အမျိုးအစား။ | 4. Core |
| **vectorized operation** | loop မလိုဘဲ array တစ်ခုလုံးကို တစ်ပြိုင်နက် တွက်ချက်ခြင်း။ | 4. Core |
| **broadcasting** | shape မတူသည့် array နှစ်ခုကို တွက်ရာတွင် သေးငယ်သည့် array ကို ကူးယူဖြန့်သည့် စည်းမျဉ်း။ | 4. Core |
| **Boolean indexing** | boolean array ကို index အဖြစ် ပေး၍ condition ကိုက်ညီသည့် တန်ဖိုးများ ဆွဲထုတ်ခြင်း။ | 4. Core |
| **ufunc** | `np.sqrt`, `np.log` ကဲ့သို့ array တစ်ခုလုံးကို တစ်ပြိုင်နက် တွက်သည့် universal function။ | 4. Core |
| **Series** | index label ပါသည့် အတိုင်းအတာ တစ်ခုတည်း (1-D) array ဖြစ်ပြီး ဇယား၏ ကော်လံ တစ်ခုနှင့် တူသည်။ | 4. Core |
| **DataFrame** | label ပါသည့် အတိုင်းအတာ နှစ်ခု (2-D) ဇယား ဖြစ်ပြီး ကော်လံ တစ်ခုစီသည် Series ဖြစ်သည်။ | 4. Core |
| **`read_csv`** | CSV ဖိုင်ကို DataFrame အဖြစ် ဖတ်သည့် pandas function။ | 4. Core |
| **`loc` / `iloc`** | `loc` သည် label ဖြင့်၊ `iloc` သည် အနေအထား (position) ဖြင့် ဖတ်သည်။ | 4. Core |
| **NaN** | ကွက်လပ်တန်ဖိုးကို ကိုယ်စားပြုသည့် float တန်ဖိုး ဖြစ်ပြီး ၎င်းကိုယ်တိုင်နှင့် `==` ဖြင့် တူညီမှု မရှိပါ။ | 5. Advanced |
| **`isnull()` / `isna()`** | တန်ဖိုးတစ်ခုစီ ကွက်လပ် ဟုတ်/မဟုတ် စစ်သည့် method နှစ်ခု။ | 4. Core |
| **`fillna()` / `dropna()`** | ကွက်လပ်ကို သတ်မှတ်တန်ဖိုးဖြင့် ဖြည့်ခြင်းနှင့် ကွက်လပ်ပါသည့် အတန်းကို ဖျက်ခြင်း။ | 4. Core |
| **groupby** | ကော်လံတန်ဖိုးအလိုက် အုပ်စုဖွဲ့ပြီး split, apply, combine သုံးဆင့်ဖြင့် အနှစ်ချုပ်သည်။ | 4. Core |
| **`agg`** | အုပ်စုတစ်ခုစီတွင် function များစွာကို တစ်ပြိုင်နက် တွက်ပြီး DataFrame ပြန်ပေးသည်။ | 4. Core |
| **merge** | DataFrame နှစ်ခုကို key ဖြင့် ပေါင်းခြင်း ဖြစ်ပြီး `how` တွင် inner/left/right/outer ရှိသည်။ | 4. Core |
| **index alignment** | Series နှစ်ခု တွက်ရာတွင် position အလိုက် မဟုတ်ဘဲ label အလိုက် ချိန်ညှိခြင်း။ | 5. Advanced |
| **histogram** | ကိန်း အနေအထားကို bin များအလိုက် အရေအတွက် ပြသည့် ဂရပ်။ | 4. Core |
| **heatmap** | ကွက်တစ်ခုစီကို အရောင်ဖြင့် ပြသည့် seaborn ဂရပ် ဖြစ်ပြီး correlation အတွက် အသုံးများသည်။ | 4. Core |
| **`defaultdict`** | pandas မရှိလျှင် groupby ကို stdlib ဖြင့် အစားထိုး ရေးရာတွင် သုံးသည့် collection။ | 4. Core |
