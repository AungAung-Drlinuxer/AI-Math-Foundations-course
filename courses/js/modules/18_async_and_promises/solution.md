# Module 18 — အဖြေ

## Exercise 1 — `async` function ၏ return type

```ts
export async function exercise_1(name: string): Promise<string> {
  return `Hello, ${name}!`;
}
```

`async` function သည် ရိုးရိုး စာသားကို ပြန်သော်လည်း runtime က ၎င်းကို
`Promise.resolve(...)` ဖြင့် ထုပ်ပိုးသည်။ ထို့ကြောင့် `exercise_1("Ada")` သည်
`Promise` instance ဖြစ်ပြီး တန်ဖိုးကို `await` သို့မဟုတ် `.then()` ဖြင့်သာ ရနိုင်သည်။
Return type ကို `Promise<string>` ဟု ရှင်းလင်းစွာ ရေးထားသဖြင့် function ကို
ခေါ်သော နေရာတိုင်းသည် `await` လုပ်ရန် သိသည်။

## Exercise 2 — `await` ဖြင့် unwrap လုပ်ခြင်း

```ts
async function _exercise_2_load(id: number | null): Promise<number | null> {
  return id === null ? null : id + 1;
}

export async function exercise_2(id: number | null): Promise<number> {
  const loaded = await _exercise_2_load(id);
  return loaded === null ? 0 : loaded * 2;
}
```

`await` သည် `Promise<number | null>` ကို `number | null` သို့ unwrap လုပ်သည်။
ထို နောက်တွင်သာ `loaded === null` စစ်ဆေးမှုကို လုပ်နိုင်သည်။ `await` မလုပ်ဘဲ
`loaded` ကို သုံးလျှင် ၎င်းသည် `Promise` object ဖြစ်နေမည်။ Narrowing သည်
`await` ပြီးနောက် ရလာသော တန်ဖိုးအပေါ်တွင် လုပ်ဆောင်သည်။

## Exercise 3 — `Promise.all` နှင့် tuple type

```ts
async function _exercise_3_name(id: number): Promise<string> {
  return `user-${id}`;
}

async function _exercise_3_score(id: number): Promise<number> {
  return id * 10;
}

export async function exercise_3(id: number): Promise<[string, number]> {
  const [name, score] = await Promise.all([_exercise_3_name(id), _exercise_3_score(id)]);
  return [name, score];
}
```

`Promise.all` သည် tuple ကို ရလဒ်အဖြစ် ပြန်သည်။ Array literal ကို တိုက်ရိုက်
ပေးသောကြောင့် TypeScript က `[string, number]` ဟု တိကျစွာ တွက်ချက်သည်။
`await` ပြီးနောက် destructuring ဖြင့် `name` သည် `string`, `score` သည် `number`
ဖြစ်ကြောင်း သိသည်။

## Exercise 4 — Rejection ကို `unknown` အဖြစ် ကိုင်တွယ်ခြင်း

```ts
async function _exercise_4_load(mode: string): Promise<string> {
  if (mode === "ok") return "payload";
  if (mode === "raw") throw "plain rejection";
  throw new Error("missing input");
}

export async function exercise_4(mode: string): Promise<string> {
  try {
    await _exercise_4_load(mode);
    return "ok";
  } catch (error: unknown) {
    if (error instanceof Error) return `failed: ${error.message}`;
    return "failed: non-error";
  }
}
```

`strict` mode တွင် `catch` ၏ variable သည် `unknown` ဖြစ်သည်။ `error.message` ကို
တိုက်ရိုက် ဖတ်လျှင် `tsc` က TS18046 error ပေးသည်။ `error instanceof Error` စစ်ဆေးမှု
သည် narrow လုပ်ပေးသဖြင့် `message` ကို လုံခြုံစွာ ဖတ်နိုင်သည်။ String ဖြင့်
reject လုပ်ထားသော case တွင် `instanceof Error` သည် `false` ဖြစ်သဖြင့် fallback
စာသား ပြန်သည်။

## Exercise 5 — Result union ပြန်သော async function

```ts
export type LoadResult =
  | { ok: true; data: { id: number; name: string } }
  | { ok: false; error: string };

export async function exercise_5(id: number): Promise<LoadResult> {
  try {
    if (id <= 0) throw new Error("invalid id");
    return { ok: true, data: { id, name: `user-${id}` } };
  } catch (error: unknown) {
    return { ok: false, error: error instanceof Error ? error.message : "unknown error" };
  }
}
```

မျှော်လင့်နိုင်သော failure ကို `throw` မလုပ်ဘဲ return တန်ဖိုးအဖြစ် ပြန်သည်။
ထို့ကြောင့် ခေါ်သော နေရာတွင် `result.ok` ကို စစ်ပြီး `data` သို့မဟုတ် `error` ကို
narrowing ဖြင့် ဖတ်နိုင်သည်။ Try/catch ကို အတွင်းတွင်သာ ထားသဖြင့် rejection
သည် ဤ function ၏ boundary ကို မကျော်ပါ။

## Exercise 6 — `Promise.allSettled` ဖြင့် batch ကို ကိုင်တွယ်ခြင်း

```ts
async function _exercise_6_load(id: number): Promise<string> {
  if (id <= 0) throw new Error("bad id");
  return `item-${id}`;
}

export async function exercise_6(ids: number[]): Promise<string[]> {
  const settled = await Promise.allSettled(ids.map((id) => _exercise_6_load(id)));
  return ids.map((id, index) => {
    const entry = settled[index];
    if (entry === undefined) return `${id}:missing`;
    return entry.status === "fulfilled" ? `${id}:${entry.value}` : `${id}:missing`;
  });
}
```

`Promise.allSettled` သည် တစ်ခု reject ဖြစ်လျှင်လည်း အားလုံး၏ ရလဒ်ကို
`{ status: "fulfilled", value } | { status: "rejected", reason }` array အဖြစ် ပြန်သည်။
`entry.status` ကို စစ်ပြီးမှ `entry.value` ကို ဖတ်နိုင်သည်။ Id အစဉ်အတိုင်း ရလဒ်
ထုတ်ရန် `ids` ပေါ်တွင် map လုပ်ပြီး `settled` ကို index ဖြင့် ဖတ်သည်။

## စမ်းသပ်ခြင်း

```bash
node modules/18_async_and_promises/lab.ts
```

လိုအပ်သည့် ရလဒ် —

```
[PASS] Exercise 1
[PASS] Exercise 2
[PASS] Exercise 3
[PASS] Exercise 4
[PASS] Exercise 5
[PASS] Exercise 6
[PASS] All 6/6 exercises passed successfully.
```
