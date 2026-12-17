// clone-immutable-demo.js — shallow copy, structuredClone, immutable update
// Run: node src/clone-immutable-demo.js
import assert from "node:assert/strict";

const state = {
  user: { name: "Aung", prefs: { theme: "dark", fontSize: 14 } },
  tags: ["js", "mcp"],
};

// 1) Shallow copy — spread သည် တစ်လွှာသာ copy သည်၊ nested object များ မျှသုံးနေဆဲ
const shallow = { ...state };
shallow.user.prefs.theme = "light";
console.log("SHALLOW original theme after edit =", state.user.prefs.theme);
assert.equal(state.user.prefs.theme, "light"); // မူရင်းပါ ပြောင်းသွားသည် — အန္တရာယ်
state.user.prefs.theme = "dark"; // ပြန်ထားသည်

// 2) structuredClone — built-in deep clone (nested အားလုံး သီးခြား)
const deep = structuredClone(state);
deep.user.prefs.theme = "light";
deep.tags.push("async");
console.log("DEEP original theme =", state.user.prefs.theme, "| original tags =", JSON.stringify(state.tags));
assert.equal(state.user.prefs.theme, "dark");
assert.deepEqual(state.tags, ["js", "mcp"]);
assert.equal(deep.user.prefs.theme, "light");

// 3) Immutable update — ပြောင်းသည့် branch ကိုသာ အသစ်တည်ဆောက်ခြင်း
const next = {
  ...state,
  user: {
    ...state.user,
    prefs: { ...state.user.prefs, fontSize: 16 },
  },
};
console.log("IMMUTABLE old fontSize =", state.user.prefs.fontSize, "| new fontSize =", next.user.prefs.fontSize);
assert.equal(state.user.prefs.fontSize, 14);
assert.equal(next.user.prefs.fontSize, 16);
assert.notEqual(next, state);
assert.notEqual(next.user, state.user);
assert.equal(next.tags, state.tags); // မပြောင်းသည့် branch သည် reference မျှသုံးသည် — change detection အတွက် ကောင်းသည်

// 4) structuredClone ၏ ကန့်သတ်ချက် — function ပါလျှင် DataCloneError
try {
  structuredClone({ fn: () => 1 });
} catch (err) {
  console.log("CLONE LIMIT function ->", err.name);
  assert.equal(err.name, "DataCloneError");
}

// Map/Set/Date သည် structuredClone တွင် ပါဝင်သည် (JSON round-trip တွင် ပျောက်သည်)
const rich = structuredClone({ when: new Date(0), set: new Set([1, 2]), map: new Map([["k", "v"]]) });
console.log("CLONE RICH Date/Set/Map ->", rich.when.toISOString(), rich.set.size, rich.map.get("k"));
const viaJson = JSON.parse(JSON.stringify({ when: new Date(0), set: new Set([1, 2]) }));
console.log("JSON ROUNDTRIP loses types ->", typeof viaJson.when, JSON.stringify(viaJson.set));
console.log("CLONE-IMMUTABLE-OK");
