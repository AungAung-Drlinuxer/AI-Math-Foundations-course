# Module 03 — Solutions

အောက်ပါ အဖြေများသည် `lab.py` ၏ code အစစ် ဖြစ်သည်။ ဖော်ပြထားသော output အားလုံးသည် **Node v26.10.0** နှင့် **Python 3.12.14** ဖြင့် တကယ် run ရလဒ်များ ဖြစ်သည်။ JavaScript ဖက်ရှိ demo များသည် `code/src/` ထဲတွင် ရှိပြီး `node:assert/strict` ဖြင့် မိမိကိုယ်တိုင် စစ်ဆေးသည်။

## Exercise 1 — array methods: mutating vs non-mutating

Python ဖြင့် JS array method များကို simulate လုပ်ထားသည် (`lab.py` မှ ကူးထည့်သည်) —

```python
    scores = [72, 88, 95, 61, 88]

    # Mutating: push/pop change the list in place (JS push/pop)
    stack = [1, 2]
    stack.append(3)          # push
    popped = stack.pop()     # pop
    assert stack == [1, 2] and popped == 3
    print(f"  push/pop -> {stack}, popped {popped}")

    # Non-mutating: slice/map/filter/reduce return new data
    sliced = scores[1:3]                       # slice(1, 3)
    doubled = [s * 2 for s in scores]          # map
    passed = [s for s in scores if s >= 70]    # filter
    total = sum(passed)                        # reduce((a, s) => a + s, 0)
    assert sliced == [88, 95]
    assert doubled == [144, 176, 190, 122, 176]
    assert passed == [72, 88, 95, 88]
    assert total == 343
    assert scores == [72, 88, 95, 61, 88]  # source unchanged
```

JavaScript ဖက်ရှိ transformation trio (`code/src/arrays-objects.js` မှ ကူးထည့်သည်) —

```javascript
// Transformation trio — filter then map then reduce
const passed = scores.filter((s) => s >= 70);
const total = passed.reduce((acc, s) => acc + s, 0);
const average = total / passed.length;
console.log(`filter(>= 70)        -> ${JSON.stringify(passed)}`);
console.log(`reduce(sum)          -> ${total}`);
console.log(`average              -> ${average}`);
assert.deepEqual(passed, [72, 88, 95, 88]);
assert.equal(total, 343);
assert.equal(average, 85.75);
```

Run command နှင့် တကယ် run ရလဒ် —

```bash
export PATH="$HOME/.asdf/shims:$PATH"
cd modules/03_data_and_objects/code && node src/arrays-objects.js
```

```text
scores.length        -> 5
push/pop             -> [1,2], popped 3
slice(1, 3)          -> [88,95]
map(s * 2)           -> [144,176,190,122,176]
scores unchanged     -> [72,88,95,61,88]
filter(>= 70)        -> [72,88,95,88]
reduce(sum)          -> 343
average              -> 85.75
find(s > 90)         -> 95
some(s < 65)         -> true
every(s >= 60)       -> true
user.name            -> Aung
user["role"]         -> student
after mutate         -> {"name":"Aung","role":"mentor"}
counter.increment()  -> 1
Object.keys(user)    -> ["name","role"]
Object.values(user)  -> ["Aung","mentor"]
Object.entries(user) -> [["name","Aung"],["role","mentor"]]
computed keys        -> {"score":95,"scoreMax":100}
ARRAYS-OBJECTS-OK
```

Lab ဖက်ရှိ တကယ် run ရလဒ် —

```text
  push/pop -> [1, 2], popped 3
  slice(1,3) -> [88, 95]; map(*2) -> [144, 176, 190, 122, 176]
  filter(>=70) -> [72, 88, 95, 88]; reduce(sum) -> 343
  find(>90) -> 95, some(<65) -> True, every(>=60) -> True
[OK] exercise_1 — array methods passed
```

**အဓိကအချက်** — `push`/`pop` သည် list ကို တိုက်ရိုက် ပြင်သည် (mutating)။ `slice`/`map`/`filter`/`reduce` သည် ရလဒ် အသစ် ပြန်ပြီး မူရင်း `scores` သည် `[72, 88, 95, 61, 88]` အတိုင်း ကျန်ကြောင်း assert က သက်သေပြသည်။ `reduce` တွင် initial value `0` ပေးထားသဖြင့် array ဗလာဖြစ်လျှင်ပင် လုံခြုံသည်။

## Exercise 2 — object properties, statics, computed keys, references

`lab.py` မှ ကူးထည့်သည် —

```python
    user: dict = {"name": "Aung", "role": "student"}
    assert user["name"] == "Aung"          # dot access
    assert user.get("missing") is None     # missing key -> undefined (None here)

    user["level"] = 2        # add
    user["role"] = "mentor"  # update
    del user["level"]        # delete
    assert user == {"name": "Aung", "role": "mentor"}
    print(f"  after add/update/delete -> {json.dumps(user)}")

    # Object.keys / values / entries — insertion order preserved for string keys
    keys = list(user.keys())
    values = list(user.values())
    entries = [list(pair) for pair in user.items()]
    assert keys == ["name", "role"]
    assert values == ["Aung", "mentor"]
    assert entries == [["name", "Aung"], ["role", "mentor"]]
```

Computed key နှင့် reference semantics (`lab.py` မှ ဆက်လက် ကူးထည့်သည်) —

```python
    # Computed property names — key comes from a variable
    field = "score"
    record = {field: 95, f"{field}Max": 100}
    assert record == {"score": 95, "scoreMax": 100}
    print(f"  computed keys -> {json.dumps(record)}")

    # Reference semantics — two names, one object
    alias = user
    alias["role"] = "admin"
    assert user["role"] == "admin"  # mutation visible through both names
    print("  reference semantics: alias mutation visible through original")
```

JavaScript ဖက် (`code/src/arrays-objects.js` မှ ကူးထည့်သည်) —

```javascript
// Computed property names — the key comes from a variable
const field = "score";
const record = { [field]: 95, [`${field}Max`]: 100 };
console.log(`computed keys        -> ${JSON.stringify(record)}`);
assert.deepEqual(record, { score: 95, scoreMax: 100 });
```

တကယ် run ရလဒ် (lab) —

```text
  after add/update/delete -> {"name": "Aung", "role": "mentor"}
  keys -> ['name', 'role'], values -> ['Aung', 'mentor']
  entries -> [["name", "Aung"], ["role", "mentor"]]
  computed keys -> {"score": 95, "scoreMax": 100}
  reference semantics: alias mutation visible through original
[OK] exercise_2 — objects and properties passed
```

**အဓိကအချက်** — မရှိသော key ဖတ်လျှင် JS တွင် `undefined`၊ Python simulate တွင် `None` ရသည် — error မတက်ပါ။ `alias = user` သည် copy မဟုတ်ဘဲ နာမည် နှစ်ခု၊ object တစ်ခု ဖြစ်သည်။ Computed key (`{ [field]: 95 }`) သည် key ကို variable မှ ယူသည်။

## Exercise 3 — destructuring, spread, rest, shallow vs deep

`lab.py` မှ ကူးထည့်သည် —

```python
    # Array destructuring with a hole: [first, , third]
    first, _, third = ["a", "b", "c"]
    assert first == "a" and third == "c"
    print(f"  array destructure -> first={first}, third={third}")

    # Object destructuring with default: const { name, role = "guest" } = {...}
    source = {"name": "Aung"}
    name = source["name"]
    role = source.get("role", "guest")
    assert name == "Aung" and role == "guest"
    print(f"  object destructure -> name={name}, role={role} (default)")

    # Rest: [head, ...tail] and { id, ...rest }
    head, *tail = [1, 2, 3, 4]
    obj = {"id": 7, "name": "Aung", "role": "mentor"}
    obj_id = obj["id"]
    rest = {k: v for k, v in obj.items() if k != "id"}
    assert head == 1 and tail == [2, 3, 4]
    assert obj_id == 7 and rest == {"name": "Aung", "role": "mentor"}
```

Shallow vs deep copy အပိုင်း (`lab.py` မှ ကူးထည့်သည်) —

```python
    # Shallow vs deep copy — spread shares nested objects
    state = {"count": 1, "items": ["x"]}
    shallow = {**state}
    shallow["items"].append("y")
    assert state["items"] == ["x", "y"]  # nested list shared!
    deep = copy.deepcopy({"count": 1, "items": ["x"]})  # structuredClone analogue
    deep["items"].append("z")
    assert deep["items"] == ["x", "z"]
    print(f"  shallow share -> state.items={state['items']}")
    print(f"  deep clone    -> deep.items={deep['items']} (independent)")
```

JavaScript ဖက် (`code/src/destructure-spread.js` မှ ကူးထည့်သည်) —

```javascript
// Immutable update — the pattern behind React state and MCP result shaping
const state = { count: 1, items: ["x"] };
const next = { ...state, count: state.count + 1 };
console.log(`immutable update     -> state.count=${state.count}, next.count=${next.count}`);
assert.equal(state.count, 1);
assert.equal(next.count, 2);

// Shallow copy caveat — nested objects are still shared
const shallow = { ...state };
shallow.items.push("y");
console.log(`shallow share        -> state.items=${JSON.stringify(state.items)}`);
assert.deepEqual(state.items, ["x", "y"]);

// structuredClone — built-in deep clone for structured data
const deep = structuredClone({ count: 1, items: ["x"] });
deep.items.push("z");
console.log(`structuredClone      -> deep.items=${JSON.stringify(deep.items)}`);
assert.deepEqual(deep.items, ["x", "z"]);
```

Run command နှင့် တကယ် run ရလဒ် —

```bash
cd modules/03_data_and_objects/code && node src/destructure-spread.js
```

```text
array destructure    -> first=a, third=c
object destructure   -> name=Aung, role=guest
rename               -> displayName=Aung
array rest           -> head=1, tail=[2,3,4]
object rest          -> id=7, rest={"name":"Aung","role":"mentor"}
spread merge         -> {"theme":"dark","fontSize":16,"lang":"my"}
array spread         -> [1,2,3,4]
nested defaults      -> port=3000, host=localhost, debug=false
immutable update     -> state.count=1, next.count=2
shallow share        -> state.items=["x","y"]
structuredClone      -> deep.items=["x","z"]
DESTRUCTURE-OK
```

Lab ဖက်ရှိ တကယ် run ရလဒ် —

```text
  array destructure -> first=a, third=c
  object destructure -> name=Aung, role=guest (default)
  rest -> head=1, tail=[2, 3, 4], rest={"name": "Aung", "role": "mentor"}
  spread merge -> {"theme": "dark", "fontSize": 16, "lang": "my"}
  shallow share -> state.items=['x', 'y']
  deep clone    -> deep.items=['x', 'z'] (independent)
[OK] exercise_3 — destructuring, spread, rest passed
```

**အဓိကအချက်** — Array destructuring တွင် နေရာ အရေးကြီးသည် (`[first, , third]` သည် ဒုတိယကို ကျော်သည်)။ Object destructuring တွင် key အမည် အရေးကြီးပြီး default ပေးနိုင်သည်။ Spread သည် **shallow** — `shallow.items.push("y")` သည် မူရင်း `state.items` ကိုပါ ပြောင်းသည် (`["x", "y"]`)။ `structuredClone` (Python တွင် `copy.deepcopy`) သည် အလွှာအားလုံး ကူးသဖြင့် မူရင်းနှင့် သီးခြား ဖြစ်သည်။

## Exercise 4 — prototype chain, instanceof, ESM import rules

Prototype chain simulate (`lab.py` မှ ကူးထည့်သည်) —

```python
    # Prototype chain: instance -> class proto -> parent proto -> None (null)
    object_proto = {"toString": "object toString"}
    shape_proto = {"describe": "shape describe", "__proto__": object_proto}
    rect_proto = {"area": "rect area", "__proto__": shape_proto}
    rect = {"width": 3, "height": 4, "__proto__": rect_proto}

    def proto_lookup(obj, key):
        cur = obj
        while cur is not None:
            if key in cur and key != "__proto__":
                return cur[key]
            cur = cur.get("__proto__")
        return None  # reached null — undefined in JS

    assert proto_lookup(rect, "width") == 3            # own property
    assert proto_lookup(rect, "area") == "rect area"   # one level up
    assert proto_lookup(rect, "describe") == "shape describe"  # two levels up
    assert proto_lookup(rect, "toString") == "object toString"  # root
    assert proto_lookup(rect, "missing") is None
```

ESM import စည်းမျဉ်းနှင့် module cache (`lab.py` မှ ကူးထည့်သည်) —

```python
    # ESM rules: relative imports need the .js extension; module cache by path
    def import_ok(specifier):
        if specifier.startswith("."):
            return specifier.endswith(".js")
        return True  # bare package specifier — resolved via package exports

    assert import_ok("./lib/math-utils.js") is True
    assert import_ok("./lib/math-utils") is False
    assert import_ok("@modelcontextprotocol/sdk/server/mcp.js") is True
    print("  ESM: './lib/math-utils.js' OK, './lib/math-utils' FAIL")

    cache = {}

    def load_module(path):
        if path not in cache:
            cache[path] = {"exports": ["sum", "mean"], "path": path}
        return cache[path]

    m1 = load_module("./lib/math-utils.js")
    m2 = load_module("./lib/math-utils.js")
    assert m1 is m2  # same namespace object — modules are cached singletons
    print("  module cache: second import returns the same namespace object")
```

JavaScript ဖက်ရှိ class inheritance (`code/src/prototypes.js` မှ ကူးထည့်သည်) —

```javascript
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
```

Run command နှင့် တကယ် run ရလဒ် —

```bash
cd modules/03_data_and_objects/code && node src/prototypes.js
```

```text
dog.describe()       -> Rex is an animal
own "describe"?      -> false
proto is animalProto -> true
constructor fn       -> tool:hammer
rect.describe()      -> rectangle area=12
rect.area()          -> 12
rect instanceof Rectangle -> true
rect instanceof Shape     -> true
rect instanceof Object    -> true
shared area method   -> true
PROTOTYPES-OK
```

Lab ဖက်ရှိ တကယ် run ရလဒ် —

```text
  lookup: width own, area 1 level, describe 2 levels, toString root
  missing key -> None (undefined), chain ends at null
  instanceof: rect matches rect/shape/object protos, not unrelated
  ESM: './lib/math-utils.js' OK, './lib/math-utils' FAIL
  module cache: second import returns the same namespace object
[OK] exercise_4 — prototype chain and module rules passed
```

**အဓိကအချက်** — `rect` တွင် `width`/`height` သာ own property ဖြစ်သည်။ `area` သည် `Rectangle.prototype`၊ `describe` သည် `Shape.prototype` ပေါ်တွင် ရှိ၍ chain lookup ဖြင့် တွေ့သည်။ `rect.area === r2.area` သည် true — method သည် prototype ပေါ်တွင် တစ်ခုတည်း ရှိသဖြင့် instance အားလုံး မျှသုံးသည်။ Node ESM တွင် relative import သည် `.js` extension မပါမဖြစ် လိုသည်။ Module သည် path အလိုက် cache ဖြစ်သဖြင့် ဒုတိယ import သည် namespace object အတိုင်း ပြန်ရသည်။

## Project များ၏ တကယ် run ရလဒ်

Data pipeline (`node src/pipeline.js`) —

```text
raw records      -> 5
valid records    -> 2 (ids 1,3)
rejected ids     -> 2,4,5
line items       -> [{"id":1,"name":"keyboard","total":91},{"id":3,"name":"monitor","total":180}]
revenue          -> 271
average order    -> 135.5
sum check        -> 271
PIPELINE-OK
```

ES module library consumer (`node src/modules-demo.js`) —

```text
[modules] clamp(15, 0, 10)  -> 10
[modules] mean([2, 4, 6])   -> 4
[modules] sum([1, 2, 3])    -> 6
[modules] round2(1.005)     -> 1
[modules] barrel Logger === direct Logger -> true
[modules] dynamic import keys -> clamp,mean,round2,sum
[modules] module cache: same namespace object -> true
MODULES-OK
```

`round2(1.005)` သည် `1` ပြန်သည် — `1.005 * 100` သည် binary floating point တွင် `100.49999...` ဖြစ်သောကြောင့် ဖြစ်သည်။ ဤသည်မှာ bug မဟုတ်ဘဲ IEEE 754 ၏ သဘာဝ ဖြစ်သည်။

## Lab တစ်ခုလုံး၏ တကယ် run ရလဒ်

```bash
python3 modules/03_data_and_objects/lab.py
```

နောက်ဆုံးလိုင်း —

```text
[PASS] All 4/4 exercises passed successfully.
```
