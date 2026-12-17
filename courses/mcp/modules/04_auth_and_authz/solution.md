# Module 04 — Solution

Exercise ၄ ခုစီ၏ အဖြေ။ Code အားလုံးကို တကယ် run စစ်ပြီး ရလဒ်များကို အောက်တွင် ကူးထည့်ထားသည်။ Run command များ —

```bash
python3 modules/04_auth_and_authz/lab.py
cd modules/04_auth_and_authz/code && npx tsc --noEmit && npx tsx src/demo.ts
```

## Exercise 1 ၏ အဖြေ — JWT HS256 manual sign/verify

`lab.py` မှ အဓိက function များ —

```python
def b64url_encode(data: bytes) -> str:
    return base64.urlsafe_b64encode(data).rstrip(b"=").decode("ascii")


def jwt_sign(payload: dict, secret: str) -> str:
    header = {"alg": "HS256", "typ": "JWT"}
    h = b64url_encode(json.dumps(header, separators=(",", ":")).encode())
    p = b64url_encode(json.dumps(payload, separators=(",", ":")).encode())
    signing_input = f"{h}.{p}".encode("ascii")
    sig = hmac.new(secret.encode(), signing_input, hashlib.sha256).digest()
    return f"{h}.{p}.{b64url_encode(sig)}"


def jwt_verify(token: str, secret: str, now: int) -> dict:
    parts = token.split(".")
    if len(parts) != 3:
        raise ValueError("malformed token")
    h, p, s = parts
    header = json.loads(b64url_decode(h))
    if header.get("alg") != "HS256":
        raise ValueError("unsupported alg")
    expected = hmac.new(secret.encode(), f"{h}.{p}".encode("ascii"), hashlib.sha256).digest()
    if not hmac.compare_digest(expected, b64url_decode(s)):
        raise ValueError("bad signature")
    payload = json.loads(b64url_decode(p))
    if "exp" in payload and now >= payload["exp"]:
        raise ValueError("token expired")
    return payload
```

Library ဖြင့် sign ထားသော token (`src/fixed-token.ts` မှ) ကို manual verify ဖြင့် စစ်သည့် တကယ် run ရလဒ် —

```
exercise_1:
  manual sign -> verify round-trip: OK
  jsonwebtoken-signed token verified by manual HMAC: OK
  tampered payload rejected (bad signature): OK
  wrong secret rejected: OK
[OK] exercise_1 — JWT HS256 manual sign/verify + library token cross-check
```

အဓိကအချက် — signature သည် compact JSON (`separators=(",", ":")`) ပေါ်တွင် တွက်ရမည်။ Whitespace ပါသော JSON ဖြင့် encode လျှင် signature မကိုက်တော့ပါ။

## Exercise 2 ၏ အဖြေ — Scope logic

```python
def required_scope(method: str, tool_name: str | None) -> str | None:
    tool_scopes = {"list_notes": "notes:read", "add_note": "notes:write"}
    if method == "tools/call":
        return tool_scopes.get(tool_name or "")
    if method in ("resources/read", "prompts/get"):
        return "notes:read"
    return None
```

TypeScript ဘက်ရှိ `scopeMiddleware` (`code/src/auth.ts`) သည် ထို logic အတိုင်း ဖြစ်သည် —

```typescript
const TOOL_SCOPES: Record<string, string> = {
  list_notes: "notes:read",
  add_note: "notes:write",
};

export function scopeMiddleware(req: Request, res: Response, next: NextFunction): void {
  const payload = res.locals.payload as TokenPayload;
  const granted = new Set((payload.scope ?? "").split(/\s+/).filter(Boolean));
  const body = req.body;
  let required: string | undefined;
  if (body?.method === "tools/call") {
    required = TOOL_SCOPES[body.params?.name as string];
  } else if (body?.method === "resources/read" || body?.method === "prompts/get") {
    required = "notes:read";
  }
  if (required && !granted.has(required)) {
    res.status(403).json({ error: "insufficient scope", required });
    return;
  }
  next();
}
```

တကယ် run ရလဒ် —

```
exercise_2:
  required scope per method/tool: OK
  read-only grant allows list_notes, denies add_note: OK
[OK] exercise_2 — scope parsing and required-scope decision
```

## Exercise 3 ၏ အဖြေ — 401/403/200 ဆုံးဖြတ်ချက်

```python
def decide_response(auth_header: str | None, method: str, tool_name: str | None) -> int:
    if not auth_header or not auth_header.startswith("Bearer "):
        return 401
    try:
        payload = jwt_verify(auth_header[len("Bearer "):], SECRET, NOW)
    except ValueError:
        return 401
    granted = set((payload.get("scope") or "").split())
    need = required_scope(method, tool_name)
    if need is not None and need not in granted:
        return 403
    return 200
```

အခြေအနေ ၈ မျိုး၏ တကယ် run ရလဒ် —

```
exercise_3:
  (none)           tools/call      list_notes -> HTTP 401
  not-a-jwt...     tools/call      list_notes -> HTTP 401
  eyJhbGciOiJI...  tools/call      list_notes -> HTTP 401
  eyJhbGciOiJI...  tools/call      add_note   -> HTTP 403
  eyJhbGciOiJI...  tools/call      list_notes -> HTTP 200
  eyJhbGciOiJI...  tools/call      add_note   -> HTTP 200
  eyJhbGciOiJI...  resources/read  None       -> HTTP 200
  eyJhbGciOiJI...  tools/list      None       -> HTTP 200
[OK] exercise_3 — 401 vs 403 vs 200 response decision
```

Demo ၏ raw HTTP request များကလည်း ထို code များကို အတည်ပြုသည် —

```
[raw] no token -> HTTP 401 {"error":"missing token"}
[raw] read token + add_note -> HTTP 403 {"error":"insufficient scope","required":"notes:write"}
```

## Exercise 4 ၏ အဖြေ — End-to-end pipeline

Lab ၏ pipeline သည် token ထုတ်ခြင်း၊ middleware ဖြတ်ခြင်း၊ handler run ခြင်းကို အစဉ်လိုက် simulate လုပ်သည်။ တကယ် run ရလဒ် —

```
exercise_4:
  issued tokens for reader, writer
  no-token request -> 401 missing token
  read-token add_note -> 403, store unchanged
  write-token add_note -> 200, store grew to 2
  read-token list_notes -> 200, sees both notes
[OK] exercise_4 — end-to-end auth pipeline simulation
[PASS] All 4/4 exercises passed successfully.
```

TypeScript demo (`npx tsx src/demo.ts`) ၏ တကယ် run ရလဒ် — server in-process start၊ client သုံးခု run၊ ပြန်ပိတ် —

```
[server] secure-notes listening on http://127.0.0.1:3904/mcp
[write-client] tools: list_notes,add_note
[write-client] add_note: [{"type":"text","text":"{\"id\":2,\"text\":\"ဒုတိယ မှတ်စု — write scope ဖြင့် ရေးသည်။\"}"}]
[read-client] tools: list_notes,add_note
[read-client] list_notes: [{"type":"text","text":"[{\"id\":1,\"text\":\"ပထမ မှတ်စု — MCP server ကို JWT ဖြင့် ကာကွယ်ထားသည်။\"},{\"id\":2,\"text\":\"ဒုတိယ မှတ်စု — write scope ဖြင့် ရေးသည်။\"}]"}]
[read-client] add_note rejected: Streamable HTTP error: Error POSTing to endpoint: {"error":"insufficient scope","required":"notes:write"}
[no-token] connect rejected: Streamable HTTP error: Error POSTing to endpoint: {"error":"missing token"}
[raw] no token -> HTTP 401 {"error":"missing token"}
[raw] read token + add_note -> HTTP 403 {"error":"insufficient scope","required":"notes:write"}
AUTH-DEMO-OK
```

`npx tsc --noEmit` သည် error 0 ဖြင့် ပြီးဆုံးသည်။ Lab ၏ 403 case တွင် store မပြောင်းလဲကြောင်း assert ဖြင့် စစ်ထားသကဲ့သို့ demo တွင်လည်း read-client ၏ `add_note` ကြိုးစားမှုသည် server ၏ notes store ကို မထိတွေ့ပါ — middleware က handler မရောက်မီ ငြင်းသောကြောင့် ဖြစ်သည်။
