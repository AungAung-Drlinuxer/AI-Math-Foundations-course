// Module 03 — ES Modules: named imports, default import, barrel, dynamic import()
import assert from "node:assert/strict";
// Named imports — direct from the file, .js extension required in Node ESM
import { clamp, mean } from "./lib/math-utils.js";
// Default import — any local name works
import Logger from "./lib/logger.js";
// Barrel import — one entry point re-exports the whole library
import { sum, round2, Logger as BarrelLogger } from "./lib/index.js";

const logger = new Logger("modules");
logger.log(`clamp(15, 0, 10)  -> ${clamp(15, 0, 10)}`);
logger.log(`mean([2, 4, 6])   -> ${mean([2, 4, 6])}`);
logger.log(`sum([1, 2, 3])    -> ${sum([1, 2, 3])}`);
logger.log(`round2(1.005)     -> ${round2(1.005)}`);
assert.equal(clamp(15, 0, 10), 10);
assert.equal(mean([2, 4, 6]), 4);
assert.equal(sum([1, 2, 3]), 6);

// The barrel's re-exported Logger is the same class binding
assert.equal(Logger, BarrelLogger);
logger.log("barrel Logger === direct Logger -> true");

// Dynamic import() — load a module on demand; returns a Promise
const mod = await import("./lib/math-utils.js");
logger.log(`dynamic import keys -> ${Object.keys(mod).sort().join(",")}`);
assert.equal(mod.mean([10, 20]), 15);

// Module namespace is cached — a second import returns the same object
const again = await import("./lib/math-utils.js");
assert.equal(mod, again);
logger.log("module cache: same namespace object -> true");

console.log("MODULES-OK");
