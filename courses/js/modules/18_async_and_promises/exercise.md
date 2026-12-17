# Module 18 — လေ့ကျင့်ခန်း

လေ့ကျင့်ခန်း တစ်ခုစီကို `modules/18_async_and_promises/lab.ts` ထဲတွင် function တစ်ခုအဖြစ်
ရေးရမည်။ function အမည်ကို သတ်မှတ်ထားသည့်အတိုင်း အတိအကျ သုံးရမည်။ helper function
များကို `_exercise_N_<name>` ပုံစံဖြင့် အမည်ပေးရမည်။ လေ့ကျင့်ခန်း အားလုံးသည်
`Promise` ပြန်သော async function များ ဖြစ်သည်။

## Exercise 1 — `async` function ၏ return type

`export async function exercise_1(name: string): Promise<string>` ကို ရေးပါ။

- `Hello, <name>!` ကို Promise အဖြစ် ပြန်ရမည်။
- ခေါ်ချိန်တွင် ရလာသော တန်ဖိုးသည် `Promise` instance ဖြစ်ရမည်။
- `await` လုပ်ပြီးမှ စာသားကို ရမည်။

လိုအပ်သည့် ရလဒ် — `await exercise_1("Ada")` သည် `"Hello, Ada!"` ဖြစ်ရမည်။
`exercise_1("Ada") instanceof Promise` သည် `true` ဖြစ်ရမည်။

## Exercise 2 — `await` ဖြင့် unwrap လုပ်ခြင်း

`export async function exercise_2(id: number | null): Promise<number>` ကို ရေးပါ။

- helper function တစ်ခုသည် `Promise<number | null>` ကို ပြန်သည် — `id` သည် `null`
  ဖြစ်လျှင် `null`, မဟုတ်လျှင် `id + 1` ဖြစ်သည်။
- ထို Promise ကို `await` ဖြင့် ရယူပြီး ရလာသော တန်ဖိုးကို စစ်ရမည်။
- `null` ဖြစ်လျှင် `0` ပြန်ရမည်။ မဟုတ်လျှင် `(id + 1) * 2` ပြန်ရမည်။

လိုအပ်သည့် ရလဒ် — `await exercise_2(null)` သည် `0`, `await exercise_2(4)` သည်
`10`, `await exercise_2(0)` သည် `2` ဖြစ်ရမည်။

## Exercise 3 — `Promise.all` နှင့် tuple type

`export async function exercise_3(id: number): Promise<[string, number]>` ကို ရေးပါ။

- helper တစ်ခုသည် `user-<id>` စာသားကို `Promise<string>` အဖြစ် ပြန်သည်။
- အခြား helper တစ်ခုသည် `id * 10` ကို `Promise<number>` အဖြစ် ပြန်သည်။
- နှစ်ခုကို `Promise.all` ဖြင့် တစ်ပြိုင်နက် စောင့်ပြီး `[name, score]` tuple ကို
  ပြန်ရမည်။

လိုအပ်သည့် ရလဒ် — `await exercise_3(2)` သည် `["user-2", 20]`,
`await exercise_3(7)` သည် `["user-7", 70]` ဖြစ်ရမည်။ ရလဒ်ကို
`[string, number]` အဖြစ် တိုက်ရိုက် assign လုပ်နိုင်ရမည်။

## Exercise 4 — Rejection ကို `unknown` အဖြစ် ကိုင်တွယ်ခြင်း

`export async function exercise_4(mode: string): Promise<string>` ကို ရေးပါ။

- helper function သည် `mode === "ok"` ဖြစ်လျှင် resolve လုပ်သည်။
- `mode === "raw"` ဖြစ်လျှင် Error မဟုတ်သော စာသားတန်ဖိုးဖြင့် reject လုပ်သည်။
- ကျန်အားလုံးအတွက် `new Error("missing input")` ဖြင့် reject လုပ်သည်။
- `try` / `catch` ထဲတွင် error ကို `unknown` အဖြစ် ခံယူပြီး `instanceof Error` ဖြင့်
  narrow လုပ်ရမည်။
- resolve ဖြစ်လျှင် `"ok"` ပြန်ရမည်။ Error ဖြစ်လျှင် `failed: <message>` ပြန်ရမည်။
  Error မဟုတ်သော တန်ဖိုးဖြစ်လျှင် `"failed: non-error"` ပြန်ရမည်။

လိုအပ်သည့် ရလဒ် — `await exercise_4("ok")` သည် `"ok"`,
`await exercise_4("")` သည် `"failed: missing input"`,
`await exercise_4("raw")` သည် `"failed: non-error"` ဖြစ်ရမည်။

## Exercise 5 — Result union ပြန်သော async function

`LoadResult` union type ကို ကြေငြာပြီး
`export async function exercise_5(id: number): Promise<LoadResult>` ကို ရေးပါ။

- union သည် `{ ok: true; data: { id: number; name: string } }` နှင့်
  `{ ok: false; error: string }` နှစ်မျိုး ဖြစ်ရမည်။
- `id <= 0` ဖြစ်လျှင် `{ ok: false, error: "invalid id" }` ပြန်ရမည်။
- မဟုတ်လျှင် `{ ok: true, data: { id, name: "user-<id>" } }` ပြန်ရမည်။
- failure ကို `throw` မလုပ်ဘဲ return တန်ဖိုးအဖြစ် ပြန်ရမည်။

လိုအပ်သည့် ရလဒ် — `await exercise_5(0)` သည် `{ ok: false, error: "invalid id" }`,
`await exercise_5(3)` သည် `{ ok: true, data: { id: 3, name: "user-3" } }` ဖြစ်ရမည်။

## Exercise 6 — `Promise.allSettled` ဖြင့် batch ကို ကိုင်တွယ်ခြင်း

`export async function exercise_6(ids: number[]): Promise<string[]>` ကို ရေးပါ။

- helper function သည် `id <= 0` ဖြစ်လျှင် reject လုပ်သည်။ မဟုတ်လျှင်
  `item-<id>` ကို resolve လုပ်သည်။
- `ids` အားလုံးကို `Promise.allSettled` ဖြင့် စောင့်ရမည်။
- id အစဉ်အတိုင်း ရလဒ် စာသား တစ်ခုချင်း ပြန်ရမည် — အောင်မြင်လျှင် `<id>:<value>`,
  မအောင်မြင်လျှင် `<id>:missing` ဖြစ်သည်။
- `ids` ဗလာဖြစ်လျှင် `[]` ပြန်ရမည်။

လိုအပ်သည့် ရလဒ် — `await exercise_6([1, 0, 3])` သည်
`["1:item-1", "0:missing", "3:item-3"]`, `await exercise_6([])` သည် `[]` ဖြစ်ရမည်။
