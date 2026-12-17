// Module 01 — What Is JavaScript: language, engine, host environment.
// Run: node src/environments.js
console.log("ENGINE-V8:", process.versions.v8);
console.log("HOST-NODE:", process.version);
console.log("FETCH-TYPE:", typeof fetch);
console.log("STRUCTUREDCLONE-TYPE:", typeof structuredClone);
console.log("DOM-TYPE:", typeof document); // undefined in Node — no DOM here
console.log("ENVIRONMENTS-OK");
