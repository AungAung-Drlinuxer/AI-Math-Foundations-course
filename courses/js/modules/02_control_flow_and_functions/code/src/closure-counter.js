// Module 02 — Closures: counter factory, once, lexical scope, debounce preview
import assert from "node:assert/strict";

function createCounter(start = 0) {
  let count = start; // private state — only the returned functions can see it
  return {
    increment: () => {
      count += 1;
      return count;
    },
    decrement: () => {
      count -= 1;
      return count;
    },
    value: () => count,
    reset: () => {
      count = start;
      return count;
    },
  };
}

const a = createCounter(10);
const b = createCounter(0);
console.log(`a.increment() -> ${a.increment()}`);
console.log(`a.increment() -> ${a.increment()}`);
console.log(`b.increment() -> ${b.increment()}`);
console.log(`a.value()     -> ${a.value()}`);
console.log(`a.reset()     -> ${a.reset()}`);
assert.equal(a.value(), 10);
assert.equal(b.value(), 1);

// once — the closure remembers whether the wrapped function already ran
function once(fn) {
  let called = false;
  let result;
  return (...args) => {
    if (!called) {
      called = true;
      result = fn(...args);
    }
    return result;
  };
}

let runs = 0;
const initialize = once(() => {
  runs += 1;
  return "initialized";
});
console.log(`initialize()  -> ${initialize()}`);
console.log(`initialize()  -> ${initialize()}`);
console.log(`runs          -> ${runs}`);
assert.equal(runs, 1);

// Lexical scope — makeAdder's inner function remembers x
function makeAdder(x) {
  return (y) => x + y;
}
const add5 = makeAdder(5);
console.log(`add5(3)       -> ${add5(3)}`);
assert.equal(add5(3), 8);

// Debounce preview — closure + timer. MCP clients use this pattern to
// rate-limit expensive calls. The timer is injectable so the demo is
// deterministic and finishes in-process (no real waiting).
function debounce(fn, wait, timers = { set: setTimeout, clear: clearTimeout }) {
  let handle = null;
  return (...args) => {
    if (handle !== null) {
      timers.clear(handle);
    }
    handle = timers.set(() => {
      handle = null;
      fn(...args);
    }, wait);
  };
}

function fakeClock() {
  let now = 0;
  let seq = 0;
  const tasks = new Map();
  return {
    set: (fn, ms) => {
      seq += 1;
      tasks.set(seq, { at: now + ms, fn });
      return seq;
    },
    clear: (id) => tasks.delete(id),
    tick: (ms) => {
      now += ms;
      for (const [id, task] of [...tasks]) {
        if (task.at <= now) {
          tasks.delete(id);
          task.fn();
        }
      }
    },
  };
}

const clock = fakeClock();
const sent = [];
const send = debounce((x) => sent.push(x), 100, clock);
send("a");
clock.tick(50);
send("b");
clock.tick(50);
send("c");
clock.tick(100);
console.log(`debounce sent -> ${JSON.stringify(sent)}`);
assert.deepEqual(sent, ["c"]);

console.log("CLOSURE-OK");
