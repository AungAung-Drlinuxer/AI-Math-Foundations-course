/**
 * Module 13 lab — discriminated unions: one literal field tags every variant.
 *
 * Every exercise is a plain function so it can be imported and tested.
 * Run as a script to self-check all six exercises:
 *     node modules/13_discriminated_unions/lab.ts
 *
 * Node runs this file directly through its type-stripping support; the types
 * are erased before execution. No randomness, no clock, no network.
 */
import assert from "node:assert/strict";

/** Asynchronous UI state: loading has no payload, success has data, error has a message. */
type AsyncState<T> =
  | { status: "loading" }
  | { status: "success"; data: T }
  | { status: "error"; message: string };

/** Reducer action: the discriminant is `type`. */
type CounterAction =
  | { type: "increment"; by: number }
  | { type: "decrement"; by: number }
  | { type: "reset" };

/** Notification variant: the discriminant is `channel`. */
type Notification =
  | { channel: "email"; to: string; subject: string }
  | { channel: "sms"; to: string; text: string }
  | { channel: "push"; deviceId: string };

/** Shape variant: the discriminant is `kind`. */
type Shape =
  | { kind: "circle"; radius: number }
  | { kind: "rect"; width: number; height: number }
  | { kind: "square"; side: number };

/** The result union from lesson 5 is the smallest discriminated union. */
type Result<T> = { ok: true; data: T } | { ok: false; error: string };

/** An old payload with optional fields that allowed impossible states. */
type LegacyState = { status: string; data?: number };

function _assertNever(value: never): never {
  throw new Error(`Unhandled variant: ${JSON.stringify(value)}`);
}

export function exercise_1(state: AsyncState<number>): string {
  // EX_1 — switch on the discriminant; each branch sees only its own fields.
  switch (state.status) {
    case "loading":
      return "loading";
    case "success":
      return `success: ${state.data}`;
    case "error":
      return `error: ${state.message}`;
  }
}

export function exercise_2(count: number, action: CounterAction): number {
  // EX_2 — a reducer: same state type in and out, action decides the branch.
  switch (action.type) {
    case "increment":
      return count + action.by;
    case "decrement":
      return count - action.by;
    case "reset":
      return 0;
    default:
      return _assertNever(action);
  }
}

export function exercise_3(notification: Notification): string {
  // EX_3 — one handler per channel variant.
  switch (notification.channel) {
    case "email":
      return `email -> ${notification.to}: ${notification.subject}`;
    case "sms":
      return `sms -> ${notification.to}: ${notification.text}`;
    case "push":
      return `push -> ${notification.deviceId}`;
    default:
      return _assertNever(notification);
  }
}

export function exercise_4(shape: Shape): number {
  // EX_4 — exhaustive switch with a never default; area rounded to two decimals.
  let area: number;
  switch (shape.kind) {
    case "circle":
      area = Math.PI * shape.radius ** 2;
      break;
    case "rect":
      area = shape.width * shape.height;
      break;
    case "square":
      area = shape.side ** 2;
      break;
    default:
      return _assertNever(shape);
  }
  return Math.round(area * 100) / 100;
}

export function exercise_5(result: Result<number>): string {
  // EX_5 — the boolean discriminant `ok` splits data from error.
  return result.ok ? `ok: ${result.data}` : `error: ${result.error}`;
}

export function exercise_6(legacy: LegacyState): AsyncState<number> {
  // EX_6 — narrow a loose object into exactly one valid variant.
  if (legacy.status === "loading") {
    return { status: "loading" };
  }
  if (legacy.status === "success" && legacy.data !== undefined) {
    return { status: "success", data: legacy.data };
  }
  return { status: "error", message: `invalid legacy status: ${legacy.status}` };
}

function main(): void {
  const checks: Array<[string, () => void]> = [
    ["Exercise 1", () => {
      assert.equal(exercise_1({ status: "loading" }), "loading");
      assert.equal(exercise_1({ status: "success", data: 42 }), "success: 42");
      assert.equal(exercise_1({ status: "error", message: "timeout" }), "error: timeout");
    }],
    ["Exercise 2", () => {
      assert.equal(exercise_2(0, { type: "increment", by: 5 }), 5);
      assert.equal(exercise_2(5, { type: "decrement", by: 2 }), 3);
      assert.equal(exercise_2(9, { type: "reset" }), 0);
    }],
    ["Exercise 3", () => {
      assert.equal(
        exercise_3({ channel: "email", to: "ada@example.com", subject: "Lesson 8" }),
        "email -> ada@example.com: Lesson 8",
      );
      assert.equal(exercise_3({ channel: "sms", to: "+950000", text: "code 1234" }), "sms -> +950000: code 1234");
      assert.equal(exercise_3({ channel: "push", deviceId: "d-7" }), "push -> d-7");
    }],
    ["Exercise 4", () => {
      assert.equal(exercise_4({ kind: "circle", radius: 2 }), 12.57);
      assert.equal(exercise_4({ kind: "rect", width: 3, height: 4 }), 12);
      assert.equal(exercise_4({ kind: "square", side: 2.5 }), 6.25);
      assert.equal(exercise_4({ kind: "rect", width: 0.1, height: 0.2 }), 0.02);
    }],
    ["Exercise 5", () => {
      assert.equal(exercise_5({ ok: true, data: 42 }), "ok: 42");
      assert.equal(exercise_5({ ok: false, error: "not found" }), "error: not found");
    }],
    ["Exercise 6", () => {
      assert.deepEqual(exercise_6({ status: "loading" }), { status: "loading" });
      assert.deepEqual(exercise_6({ status: "success", data: 42 }), { status: "success", data: 42 });
      assert.deepEqual(exercise_6({ status: "success" }), {
        status: "error",
        message: "invalid legacy status: success",
      });
      assert.deepEqual(exercise_6({ status: "paused", data: 1 }), {
        status: "error",
        message: "invalid legacy status: paused",
      });
    }],
  ];

  for (const [label, run] of checks) {
    run();
    console.log(`[PASS] ${label}`);
  }
  console.log(`[PASS] All ${checks.length}/${checks.length} exercises passed successfully.`);
}

main();
