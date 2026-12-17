import assert from "node:assert/strict";
/**
 * Module 09 lab — type inference vs explicit annotations.
 *
 * Every exercise is a plain function so it can be imported and tested.
 * Run as a script to self-check all six exercises:
 *     node modules/09_inference_and_annotations/lab.ts
 *
 * The module-level constants use `as const` and `satisfies`, so its exported
 * types come from inference rather than duplicated annotations. No randomness,
 * no clock, no network.
 */

export const ROUTES = {
  home: "/",
  course: "/learn/typescript",
  lab: "/lab",
} as const;

export type RouteKey = keyof typeof ROUTES;

const MODES = {
  safe: { retries: 3, timeoutMs: 1500 },
  fast: { retries: 0, timeoutMs: 400 },
} satisfies Record<"safe" | "fast", { retries: number; timeoutMs: number }>;

export type Mode = keyof typeof MODES;

const DEFAULT_MODE = { mode: "safe" } satisfies { mode: Mode };

const LEVELS = ["debug", "info", "warn"] as const;

export type Level = (typeof LEVELS)[number];

export function exercise_1(labels: readonly string[]): string[] {
  // EX_1 — an empty array must be annotated; `[]` alone infers never[].
  const out: string[] = [];
  for (const label of labels) out.push(label.trim().toUpperCase());
  return out;
}

export function exercise_2(users: readonly { name: string; age: number }[]): string[] {
  // EX_2 — callback parameters of sort/map are contextually typed; no annotation needed.
  return [...users].sort((a, b) => a.age - b.age).map((user) => user.name);
}

export function exercise_3(key: RouteKey): string {
  // EX_3 — `as const` keeps ROUTES[key] a string union instead of widening to string.
  return ROUTES[key];
}

export function exercise_4(mode: Mode): string {
  // EX_4 — `satisfies` checked the shape on assignment; MODES keeps the
  // structure the Record<Mode, ...> context allows, DEFAULT_MODE.mode stays "safe".
  const config = MODES[mode];
  return `${config.retries} retries, ${config.timeoutMs} ms`;
}

export function exercise_5(level: Level): number {
  // EX_5 — `as const` on an array yields a readonly tuple, so its members form a union.
  return LEVELS.indexOf(level);
}

export function exercise_6(
  values: readonly number[],
  combine: (acc: number, value: number) => number,
  initial: number,
): number {
  // EX_6 — the callback parameter type makes `(a, b) => a + b` infer a and b as number.
  let acc = initial;
  for (const value of values) acc = combine(acc, value);
  return acc;
}

function main(): void {
  const checks: Array<[string, () => void]> = [
    ["Exercise 1", () => {
      assert.deepEqual(exercise_1(["a", " b "]), ["A", "B"]);
      assert.deepEqual(exercise_1([]), []);
      assert.deepEqual(exercise_1(["  "]), [""]);
    }],
    ["Exercise 2", () => {
      const users = [
        { name: "Bo", age: 40 },
        { name: "Ada", age: 30 },
        { name: "Cy", age: 35 },
      ];
      assert.deepEqual(exercise_2(users), ["Ada", "Cy", "Bo"]);
      assert.deepEqual(exercise_2([]), []);
      assert.deepEqual(users.map((user) => user.name), ["Bo", "Ada", "Cy"]);
    }],
    ["Exercise 3", () => {
      assert.equal(exercise_3("home"), "/");
      assert.equal(exercise_3("course"), "/learn/typescript");
      assert.equal(exercise_3("lab"), "/lab");
      assert.deepEqual(Object.keys(ROUTES), ["home", "course", "lab"]);
    }],
    ["Exercise 4", () => {
      assert.equal(exercise_4("safe"), "3 retries, 1500 ms");
      assert.equal(exercise_4("fast"), "0 retries, 400 ms");
      const exact: "safe" = DEFAULT_MODE.mode;
      assert.equal(exact, "safe");
    }],
    ["Exercise 5", () => {
      assert.equal(exercise_5("debug"), 0);
      assert.equal(exercise_5("info"), 1);
      assert.equal(exercise_5("warn"), 2);
      assert.deepEqual([...LEVELS], ["debug", "info", "warn"]);
    }],
    ["Exercise 6", () => {
      assert.equal(exercise_6([1, 2, 3], (a, b) => a + b, 0), 6);
      assert.equal(exercise_6([2, 3, 4], (a, b) => a * b, 1), 24);
      assert.equal(exercise_6([], (a, b) => a + b, 9), 9);
    }],
  ];

  for (const [label, run] of checks) {
    run();
    console.log(`[PASS] ${label}`);
  }
  console.log(`[PASS] All ${checks.length}/${checks.length} exercises passed successfully.`);
}

main();
