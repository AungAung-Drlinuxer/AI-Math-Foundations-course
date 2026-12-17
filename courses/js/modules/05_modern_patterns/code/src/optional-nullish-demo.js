// optional-nullish-demo.js — ?. နှင့် ?? ၏ အလုပ်လုပ်ပုံ + API mapper
// Run: node src/optional-nullish-demo.js
import assert from "node:assert/strict";

// 1) Optional chaining — null/undefined တွင် ရပ်တန့်ပြီး undefined ပြန်သည်
const user = { profile: { name: "Aung" } };
const empty = {};
console.log("?. deep value      =", user.profile?.name);
console.log("?. missing branch  =", empty.profile?.name);
console.log("?. call missing fn =", empty.save?.());
console.log("?. array index     =", empty.items?.[0]);
assert.equal(user.profile?.name, "Aung");
assert.equal(empty.profile?.name, undefined);

// 2) Nullish coalescing — null/undefined မှသာ default သုံးသည်
console.log("?? with 0   =", 0 ?? 99);
console.log("?? with ''  =", "" ?? "fallback");
console.log("|| with 0   =", 0 || 99);
console.log("|| with ''  =", "" || "fallback");
assert.equal(0 ?? 99, 0);
assert.equal(0 || 99, 99);

// 3) API mapper — ?. နှင့် ?? ပေါင်းပြီး incomplete payload ကို ဘေးကင်းစွာ ပြောင်းခြင်း
function mapBook(doc) {
  return {
    title: doc?.title ?? "(untitled)",
    author: doc?.author_name?.[0] ?? "(unknown author)",
    year: doc?.first_publish_year ?? null,
    editions: doc?.edition_count ?? 0,
  };
}
const incomplete = { title: "Draft Notes" }; // author/year မပါ
console.log("MAPPER incomplete ->", JSON.stringify(mapBook(incomplete)));
console.log("MAPPER null doc   ->", JSON.stringify(mapBook(null)));
assert.deepEqual(mapBook(incomplete), {
  title: "Draft Notes",
  author: "(unknown author)",
  year: null,
  editions: 0,
});

// 4) Logical operators နှင့် ပေါင်းသုံးခြင်း — ?? ကို || / && နှင့် တိုက်ရိုက်ရော၍ မရ (SyntaxError)
// ခွင်းကွင်းဖြင့် ခွဲရမည် — (a || b) ?? c
const flag = false;
const combined = (flag || null) ?? "default";
console.log("COMBINED (flag || null) ?? 'default' =", combined);
assert.equal(combined, "default");
console.log("OPTIONAL-NULLISH-OK");
