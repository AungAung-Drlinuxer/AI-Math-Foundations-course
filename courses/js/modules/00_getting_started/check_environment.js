// Module 00 — Environment check.
// Run from the repo root: node modules/00_getting_started/check_environment.js
// Plain script (no import/export), so it runs with or without "type": "module".

const results = [];

function check(name, ok, detail) {
  results.push(ok);
  console.log(`${ok ? "PASS" : "FAIL"}: ${name} (${detail})`);
}

const version = process.versions.node;
const major = Number(version.split(".")[0]);
check("node-version", major >= 18, `found ${version}, need 18 or newer`);
check("fetch", typeof fetch === "function", "global fetch is built in from Node 18");
check("structuredClone", typeof structuredClone === "function", "global structuredClone is built in");
check("bigint", typeof 10n === "bigint", "bigint literals are supported");

const roundTrip = JSON.parse(JSON.stringify({ course: "JavaScript Foundations", module: 0 }));
check("json", roundTrip.course === "JavaScript Foundations" && roundTrip.module === 0, "JSON round-trip works");

const failed = results.filter((ok) => !ok).length;
console.log(failed === 0 ? "ENV-OK" : `ENV-FAIL (${failed} checks failed)`);
process.exitCode = failed === 0 ? 0 : 1;
