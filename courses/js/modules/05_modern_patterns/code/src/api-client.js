// api-client.js — fetch + JSON + AbortController + local fixture fallback
// GET: https://openlibrary.org/search.json (key မလို)။ POST/abort ကို local stand-in ဖြင့် ပြသည်။
// Run: node src/api-client.js
import assert from "node:assert/strict";
import { searchFixture } from "./fixture.js";

const BASE = "https://openlibrary.org/search.json";

export async function searchBooks(query, { limit = 3, timeoutMs = 8000 } = {}) {
  const controller = new AbortController();
  const timer = setTimeout(() => controller.abort(), timeoutMs);
  try {
    const url = `${BASE}?q=${encodeURIComponent(query)}&limit=${limit}`;
    const res = await fetch(url, { signal: controller.signal });
    if (!res.ok) {
      throw new Error(`HTTP ${res.status}`); // fetch သည် 404 တွင် reject မလုပ်ပါ
    }
    const data = await res.json();
    return { source: "live", numFound: data.numFound, docs: data.docs ?? [] };
  } catch (err) {
    const reason = err.name === "AbortError" ? "timeout/abort" : err.message;
    console.log(`FALLBACK network failed (${reason}) -> using local fixture`);
    return { source: "fixture", numFound: searchFixture.numFound, docs: searchFixture.docs };
  } finally {
    clearTimeout(timer);
  }
}

function mapDoc(doc) {
  return {
    title: doc?.title ?? "(untitled)",
    author: doc?.author_name?.[0] ?? "(unknown author)",
    year: doc?.first_publish_year ?? null,
  };
}

// POST with JSON body — Open Library သည် read-only ဖြစ်၍ local stand-in ဖြင့် ပြသည်။
async function postJsonStandIn(url, payload) {
  const body = JSON.stringify(payload);
  // server မဖွင့်ပါ — request ပုံစံကို ပြပြီး echo response ပြန်သည်။
  return {
    request: { method: "POST", url, headers: { "content-type": "application/json" }, body },
    response: { status: 201, json: { id: 1, ...payload } },
  };
}

// AbortController — in-flight request ကို cancel လုပ်ခြင်း (deterministic local demo)
async function abortDemo() {
  const controller = new AbortController();
  const slow = new Promise((resolve, reject) => {
    const t = setTimeout(() => resolve("too late"), 5000);
    controller.signal.addEventListener("abort", () => {
      clearTimeout(t);
      reject(new DOMException("The operation was aborted.", "AbortError"));
    });
  });
  setTimeout(() => controller.abort(), 20);
  try {
    await slow;
  } catch (err) {
    return err.name;
  }
}

const result = await searchBooks("javascript");
console.log(`GET source=${result.source} numFound=${result.numFound}`);
for (const doc of result.docs.slice(0, 3)) {
  console.log("BOOK", JSON.stringify(mapDoc(doc)));
}
assert.ok(result.docs.length >= 1);

const post = await postJsonStandIn("https://example.test/api/books", { title: "New Book" });
console.log("POST request body =", post.request.body);
console.log("POST response     =", post.response.status, JSON.stringify(post.response.json));

const abortName = await abortDemo();
console.log("ABORT caught error name =", abortName);
assert.equal(abortName, "AbortError");
console.log("API-CLIENT-OK");
