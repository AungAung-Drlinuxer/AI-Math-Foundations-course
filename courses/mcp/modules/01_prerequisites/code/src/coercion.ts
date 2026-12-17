// Module 01 — JavaScript type coercion နမူနာများ
// Run: npx tsx src/coercion.ts
// TypeScript strict mode သည် string + number ကဲ့သည့် coercion ကို compile မတိုင်မီ တားသည်။
// ထို့ကြောင့် runtime တန်ဖိုးများကို any အဖြစ် ကြေညာပြီး JavaScript ၏ coercion ကို ပြသည်။

const s: any = "3"; // runtime တွင် string ဖြစ်သော်လည်း type ကို စစ်မထားပါ
const n: any = 4;
const four: any = "4";
const one: any = 1;
const oneStr: any = "1";

console.log('COERCE "3" + 4      =', s + n); // string concatenation -> "34"
console.log('COERCE "3" - 4      =', s - n); // numeric subtraction -> -1
console.log('COERCE "3" * "4"    =', s * four); // both coerced to number -> 12
console.log('COERCE 1 == "1"     =', one == oneStr); // loose equality coerces -> true
console.log('COERCE 1 === "1"    =', one === oneStr); // strict equality: type must match -> false
console.log('COERCE Boolean("")  =', Boolean("")); // empty string is falsy
console.log('COERCE Boolean("0") =', Boolean("0")); // non-empty string is truthy
console.log("COERCE null == undefined  =", null == undefined);
console.log("COERCE null === undefined =", null === undefined);
console.log("COERCION-OK");