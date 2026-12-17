// Module 03 — Prototypes and Classes
import assert from "node:assert/strict";

// Prototype chain lookup — missing properties walk up the chain
const animalProto = {
  describe() {
    return `${this.name} is an animal`;
  },
};
const dog = Object.create(animalProto);
dog.name = "Rex";
console.log(`dog.describe()       -> ${dog.describe()}`);
console.log(`own "describe"?      -> ${Object.hasOwn(dog, "describe")}`);
console.log(`proto is animalProto -> ${Object.getPrototypeOf(dog) === animalProto}`);
assert.equal(Object.hasOwn(dog, "describe"), false);
assert.equal(Object.getPrototypeOf(dog), animalProto);

// Constructor functions — the pre-class pattern
function Tool(name) {
  this.name = name;
}
Tool.prototype.label = function () {
  return `tool:${this.name}`;
};
const hammer = new Tool("hammer");
console.log(`constructor fn       -> ${hammer.label()}`);
assert.equal(hammer.label(), "tool:hammer");

// class syntax — readable sugar over the same prototype mechanism
class Shape {
  constructor(name) {
    this.name = name;
  }
  area() {
    return 0;
  }
  describe() {
    return `${this.name} area=${this.area()}`;
  }
}

class Rectangle extends Shape {
  constructor(width, height) {
    super("rectangle"); // must call super before using this
    this.width = width;
    this.height = height;
  }
  area() {
    return this.width * this.height;
  }
}

const rect = new Rectangle(3, 4);
console.log(`rect.describe()      -> ${rect.describe()}`);
console.log(`rect.area()          -> ${rect.area()}`);
assert.equal(rect.area(), 12);

// instanceof walks the prototype chain
console.log(`rect instanceof Rectangle -> ${rect instanceof Rectangle}`);
console.log(`rect instanceof Shape     -> ${rect instanceof Shape}`);
console.log(`rect instanceof Object    -> ${rect instanceof Object}`);
assert.equal(rect instanceof Rectangle, true);
assert.equal(rect instanceof Shape, true);
assert.equal(rect instanceof Object, true);

// Methods live on the prototype, shared by every instance
const r2 = new Rectangle(5, 6);
console.log(`shared area method   -> ${rect.area === r2.area}`);
assert.equal(rect.area, r2.area);

console.log("PROTOTYPES-OK");
