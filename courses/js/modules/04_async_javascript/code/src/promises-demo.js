// promises-demo.js — Promise states, wrapping callbacks, chaining, fetch pattern
// Run: node src/promises-demo.js
import assert from "node:assert/strict";
import { delay } from "./tasks.js";

// 1) Three states — pending, fulfilled, rejected
const pending = new Promise(() => {}); // resolve မခေါ်ပါ — pending အဖြစ် ကျန်သည်
const fulfilled = Promise.resolve(42);
const rejected = Promise.reject(new Error("demo failure"));
rejected.catch(() => {}); // handled — unhandled rejection မဖြစ်စေရ
await delay(5);
console.log("STATE fulfilled value =", await fulfilled);
console.log("STATE rejected reason =", (await rejected.catch((e) => e)).message);
console.log("STATE pending stays pending (no resolve callback)");

// 2) Wrapping a callback API into a Promise
function readFileFake(name, cb) {
  setTimeout(() => cb(null, `contents of ${name}`), 5);
}
const readAsync = (name) =>
  new Promise((resolve, reject) => {
    readFileFake(name, (err, data) => (err ? reject(err) : resolve(data)));
  });
const text = await readAsync("notes.txt");
assert.equal(text, "contents of notes.txt");
console.log("WRAP callback -> Promise =", text);

// 3) Chaining .then — sequential async flow
const chained = await delay(5)
  .then(() => 10)
  .then((n) => n * 2)
  .then((n) => `value=${n}`);
assert.equal(chained, "value=20");
console.log("CHAIN", chained);

// 4) fetch pattern — response.ok စစ်ပြီးမှ json() parse (stand-in response object)
async function handleFetchLike(response) {
  if (!response.ok) {
    throw new Error(`HTTP ${response.status}`);
  }
  return response.json();
}
const good = await handleFetchLike({ ok: true, status: 200, json: async () => ({ sum: 7 }) });
console.log("FETCH-LIKE ok=true ->", JSON.stringify(good));
try {
  await handleFetchLike({ ok: false, status: 404, json: async () => ({}) });
} catch (err) {
  console.log("FETCH-LIKE ok=false ->", err.message);
}
assert.equal(pending instanceof Promise, true);
console.log("PROMISES-DEMO-OK");
