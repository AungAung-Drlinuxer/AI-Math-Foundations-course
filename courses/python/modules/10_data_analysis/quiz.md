# Module 10 — Quiz

မေးခွန်း 6 ခု။ ရွေးချယ်စရာ 4 ခုစီ။ အဖြေမှန်နှင့် ရှင်းလင်းချက်ကို အောက်တွင် ဖော်ပြထားသည်။

**မေးခွန်း 1။** Series နှင့် DataFrame ၏ ဆက်စပ်မှုကို မှန်ကန်စွာ ဖော်ပြသည့် အချက်သည် အဘယ်နည်း။

- A. Series သည် အတိုင်းအတာ နှစ်ခု ရှိသည်။
- B. DataFrame ၏ ကော်လံ အားလုံးသည် dtype တူရမည်။
- C. DataFrame ၏ ကော်လံ တစ်ခုသည် Series ဖြစ်သည်။
- D. Series တွင် `to_csv` method ရှိသည်။

**အဖြေ — C။** DataFrame ၏ ကော်လံ တစ်ခုစီသည် Series တစ်ခု ဖြစ်သည်။ Series သည် အတိုင်းအတာ တစ်ခု ရှိပြီး `to_csv` ကဲ့သို့ DataFrame method မရှိသည်။

**မေးခွန်း 2။** `np.array([[1, 2, 3], [4, 5, 6]])` ၏ `shape` နှင့် `size` သည် အဘယ်နည်း။

- A. shape `(2, 3)`၊ size `6`
- B. shape `(3, 2)`၊ size `6`
- C. shape `(2, 3)`၊ size `2`
- D. shape `(6,)`၊ size `6`

**အဖြေ — A။** array တွင် အတန်း 2 ခု၊ ကော်လံ 3 ခု ရှိသဖြင့် `shape` သည် `(2, 3)` ဖြစ်သည်။ `size` သည် စုစုပေါင်း တန်ဖိုး အရေအတွက် ဖြစ်သည့်အတွက် `2 × 3 = 6` ဖြစ်သည်။

**မေးခွန်း 3။** lab data တွင် `category` အလိုက် ပျမ်းမျှ `revenue` ကို တွက်ရာ `Clothing` ၏ တန်ဖိုးသည် အဘယ်နည်း။

- A. `49.50`
- B. `302.03`
- C. `1005.03`
- D. `164.17`

**အဖြေ — D။** lab ၏ `defaultdict(list)` နှင့် `statistics.mean` ဖြင့် အုပ်စုဖွဲ့ တွက်လျှင် `Clothing` ၏ ပျမ်းမျှ revenue သည် `164.17` ဖြစ်သည်။ pandas တွင် `df.groupby("category")["revenue"].mean()` နှင့် ညီသည်။

**မေးခွန်း 4။** lab ၏ 24 ကြောင်း sales table ကို `Kettle` ပါသည့် product master နှင့် `how="outer"` ဖြင့် ပေါင်းလျှင် အတန်း မည်မျှ ရသနည်း။

- A. `24`
- B. `25`
- C. `26`
- D. `12`

**အဖြေ — B။** sales တွင် ပါသည့် product အားလုံး master ၌ ပါသဖြင့် `inner` နှင့် `left` တွင် အတန်း `24` ရသည်။ master တွင်သာ ပါသည့် `Kettle` ကို `outer` က ထည့်သဖြင့် အတန်း `25` ရသည်။

**မေးခွန်း 5။** ndarray ၏ view နှင့် copy အကြောင်း မှန်ကန်သည့် အချက်သည် အဘယ်နည်း။

- A. slice နှစ်မျိုးလုံးသည် copy ဖြစ်သည်။
- B. `arr[arr > 2]` သည် view ဖြစ်သည်။
- C. `arr[1:4]` ကို ပြင်လျှင် `arr` ပြောင်းသည်၊ `arr[arr > 2]` ကို ပြင်လျှင် `arr` မ ပြောင်းပါ။
- D. `arr[1:4].copy()` သည် မူလ array ကို ထိသည်။

**အဖြေ — C။** `arr[1:4]` သည် view ဖြစ်သဖြင့် ၎င်းကို ပြင်လျှင် မူလ `arr` ပါ ပြောင်းသည်။ boolean indexing (`arr[arr > 2]`) သည် copy အသစ် ဖန်တီးသဖြင့် ၎င်းကို ပြင်လျှင် မူလ `arr` မ ပြောင်းပါ။

**မေးခွန်း 6။** stdlib တွင် `statistics.pstdev` နှင့် တန်ဖိုး တူညီသည့် ခေါ်ဆိုမှုသည် အဘယ်နည်း။

- A. pandas ၏ `df["x"].std()` (ddof=1)
- B. NumPy ၏ `np.std(data, ddof=0)`
- C. `statistics.stdev`
- D. pandas ၏ `df["x"].var()`

**အဖြေ — B။** `statistics.pstdev` သည် `ddof=0` (population) ဖြစ်ပြီး NumPy ၏ မူလ `np.std` (ddof=0) နှင့် တူသည်။ pandas ၏ `.std()` သည် `ddof=1` (sample) ဖြစ်သဖြင့် `statistics.stdev` နှင့် တူသည်။
