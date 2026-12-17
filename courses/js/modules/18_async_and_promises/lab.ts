import assert from "node:assert/strict";
/**
 * Module 18 lab — typing async functions and Promises.
 *
 * Every exercise is a plain async function so it can be imported and tested.
 * Run as a script to self-check all six exercises:
 *     node modules/18_async_and_promises/lab.ts
 *
 * Node runs this file directly through its type-stripping support; the types
 * are erased before execution. No randomness, no clock, no network: every
 * Promise here resolves or rejects immediately and deterministically.
 */

export async function exercise_1(name: string): Promise<string> {
  // EX_1 — an async function always returns Promise<T>, even for a plain string.
  return `Hello, ${name}!`;
}

async function _exercise_2_load(id: number | null): Promise<number | null> {
  return id === null ? null : id + 1;
}

export async function exercise_2(id: number | null): Promise<number> {
  // EX_2 — await unwraps Promise<number | null>; the null check happens after the await.
  const loaded = await _exercise_2_load(id);
  return loaded === null ? 0 : loaded * 2;
}

async function _exercise_3_name(id: number): Promise<string> {
  return `user-${id}`;
}

async function _exercise_3_score(id: number): Promise<number> {
  return id * 10;
}

export async function exercise_3(id: number): Promise<[string, number]> {
  // EX_3 — Promise.all over a two-element array keeps the tuple type.
  const [name, score] = await Promise.all([_exercise_3_name(id), _exercise_3_score(id)]);
  return [name, score];
}

async function _exercise_4_load(mode: string): Promise<string> {
  if (mode === "ok") return "payload";
  if (mode === "raw") throw "plain rejection"; // a non-Error rejection
  throw new Error("missing input");
}

export async function exercise_4(mode: string): Promise<string> {
  // EX_4 — catch receives `unknown`; narrow it before reading `message`.
  try {
    await _exercise_4_load(mode);
    return "ok";
  } catch (error: unknown) {
    if (error instanceof Error) return `failed: ${error.message}`;
    return "failed: non-error";
  }
}

export type LoadResult =
  | { ok: true; data: { id: number; name: string } }
  | { ok: false; error: string };

export async function exercise_5(id: number): Promise<LoadResult> {
  // EX_5 — return a result union instead of letting an expected failure throw.
  try {
    if (id <= 0) throw new Error("invalid id");
    return { ok: true, data: { id, name: `user-${id}` } };
  } catch (error: unknown) {
    return { ok: false, error: error instanceof Error ? error.message : "unknown error" };
  }
}

async function _exercise_6_load(id: number): Promise<string> {
  if (id <= 0) throw new Error("bad id");
  return `item-${id}`;
}

export async function exercise_6(ids: number[]): Promise<string[]> {
  // EX_6 — Promise.allSettled keeps one failure from wiping out the batch.
  const settled = await Promise.allSettled(ids.map((id) => _exercise_6_load(id)));
  return ids.map((id, index) => {
    const entry = settled[index];
    if (entry === undefined) return `${id}:missing`;
    return entry.status === "fulfilled" ? `${id}:${entry.value}` : `${id}:missing`;
  });
}

async function main(): Promise<void> {
  const checks: Array<[string, () => Promise<void>]> = [
    ["Exercise 1", async () => {
      const pending = exercise_1("Ada");
      assert.ok(pending instanceof Promise);
      assert.equal(await pending, "Hello, Ada!");
      assert.equal(await exercise_1("Bo"), "Hello, Bo!");
    }],
    ["Exercise 2", async () => {
      assert.equal(await exercise_2(null), 0);
      assert.equal(await exercise_2(4), 10);
      assert.equal(await exercise_2(0), 2);
    }],
    ["Exercise 3", async () => {
      const tuple: [string, number] = await exercise_3(2);
      assert.deepEqual(tuple, ["user-2", 20]);
      assert.deepEqual(await exercise_3(7), ["user-7", 70]);
    }],
    ["Exercise 4", async () => {
      assert.equal(await exercise_4("ok"), "ok");
      assert.equal(await exercise_4(""), "failed: missing input");
      assert.equal(await exercise_4("raw"), "failed: non-error");
    }],
    ["Exercise 5", async () => {
      const bad = await exercise_5(0);
      assert.equal(bad.ok, false);
      if (!bad.ok) assert.equal(bad.error, "invalid id");
      const good = await exercise_5(3);
      assert.equal(good.ok, true);
      if (good.ok) {
        assert.equal(good.data.name, "user-3");
        assert.equal(good.data.id, 3);
      }
    }],
    ["Exercise 6", async () => {
      assert.deepEqual(await exercise_6([1, 0, 3]), ["1:item-1", "0:missing", "3:item-3"]);
      assert.deepEqual(await exercise_6([]), []);
    }],
  ];

  for (const [label, run] of checks) {
    await run();
    console.log(`[PASS] ${label}`);
  }
  console.log(`[PASS] All ${checks.length}/${checks.length} exercises passed successfully.`);
}

await main();
