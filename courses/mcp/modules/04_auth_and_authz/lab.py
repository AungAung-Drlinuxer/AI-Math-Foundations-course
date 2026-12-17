#!/usr/bin/env python3
"""Module 04 — Auth & Authorization offline lab (standard library only).

JWT HS256 ကို hmac/hashlib/base64 ဖြင့် ကိုယ်တိုင် sign/verify ပြုလုပ်ပြီး
scope စစ်ဆေးမှုနှင့် HTTP response code ဆုံးဖြတ်ချက်များကို simulate လုပ်သည်။
Network မလိုပါ။ Deterministic ဖြစ်သည်။
"""
import base64
import hashlib
import hmac
import json
from typing import Any

SECRET = "course-demo-secret"  # course-local demo secret သာ ဖြစ်သည်
NOW = 1765900860  # fixed clock — deterministic စစ်ဆေးမှုအတွက်

# jsonwebtoken 9.0.3 ဖြင့် sign ထားသော token (iat/exp အသေ၊ src/fixed-token.ts)။
LIBRARY_TOKEN = (
    "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJzdWIiOiJsYWItdXNlciIsInNjb3BlIjoibm90ZXM6cmVhZCBub3Rlczp3cml0ZSIsImlhdCI6MTc2NTkwMDgwMCwiZXhwIjoxNzY1OTA0NDAwfQ.RBYbySfuqKhcTepA960hukdCieR2qRMQNO0VshffMGA"
)


def b64url_encode(data: bytes) -> str:
    return base64.urlsafe_b64encode(data).rstrip(b"=").decode("ascii")


def b64url_decode(text: str) -> bytes:
    pad = "=" * (-len(text) % 4)
    return base64.urlsafe_b64decode(text + pad)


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


def required_scope(method: str, tool_name: str | None) -> str | None:
    tool_scopes = {"list_notes": "notes:read", "add_note": "notes:write"}
    if method == "tools/call":
        return tool_scopes.get(tool_name or "")
    if method in ("resources/read", "prompts/get"):
        return "notes:read"
    return None


def decide_response(auth_header: str | None, method: str, tool_name: str | None) -> int:
    """Middleware အစဉ်အတိုင်း — 401 (auth) ပြီးမှ 403 (scope)၊ ပြီးမှ 200။"""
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


def exercise_1():
    """JWT HS256 ကိုယ်တိုင် sign/verify + library token cross-check။"""
    payload = {"sub": "lab-user", "scope": "notes:read notes:write", "iat": 1765900800, "exp": 1765904400}
    token = jwt_sign(payload, SECRET)
    verified = jwt_verify(token, SECRET, NOW)
    assert verified == payload, "round-trip payload mismatch"
    print("  manual sign -> verify round-trip: OK")

    # jsonwebtoken library ဖြင့် sign ထားသော token ကို manual verify ဖြင့် စစ်သည်။
    lib_payload = jwt_verify(LIBRARY_TOKEN, SECRET, NOW)
    assert lib_payload["sub"] == "lab-user"
    assert lib_payload["scope"] == "notes:read notes:write"
    assert lib_payload["iat"] == 1765900800 and lib_payload["exp"] == 1765904400
    print("  jsonwebtoken-signed token verified by manual HMAC: OK")

    # payload တစ်လုံးပြောင်းလျှင် signature မကိုက်တော့ကြောင်း စစ်သည်။
    h, p, s = token.split(".")
    tampered_payload = dict(payload)
    tampered_payload["scope"] = "notes:read notes:write admin:all"
    tampered = f"{h}.{b64url_encode(json.dumps(tampered_payload, separators=(',', ':')).encode())}.{s}"
    try:
        jwt_verify(tampered, SECRET, NOW)
        raise AssertionError("tampered token accepted")
    except ValueError as exc:
        assert str(exc) == "bad signature"
    print("  tampered payload rejected (bad signature): OK")

    # secret မှားလျှင်လည်း မအောင်မြင်ကြောင်း စစ်သည်။
    try:
        jwt_verify(token, "wrong-secret", NOW)
        raise AssertionError("wrong secret accepted")
    except ValueError:
        pass
    print("  wrong secret rejected: OK")


def exercise_2():
    """Scope string parse + tool/resource အလိုက် required scope ဆုံးဖြတ်ချက်။"""
    granted = set("notes:read notes:write".split())
    assert "notes:read" in granted and "notes:write" in granted
    assert required_scope("tools/call", "list_notes") == "notes:read"
    assert required_scope("tools/call", "add_note") == "notes:write"
    assert required_scope("resources/read", None) == "notes:read"
    assert required_scope("prompts/get", None) == "notes:read"
    assert required_scope("tools/list", None) is None
    print("  required scope per method/tool: OK")

    read_only = set("notes:read".split())
    assert required_scope("tools/call", "list_notes") in read_only
    assert required_scope("tools/call", "add_note") not in read_only
    empty: set[str] = set()
    assert required_scope("tools/call", "list_notes") not in empty
    print("  read-only grant allows list_notes, denies add_note: OK")


def exercise_3():
    """401 / 403 / 200 ဆုံးဖြတ်ချက်ကို အခြေအနေအလိုက် စစ်သည်။"""
    read_token = jwt_sign({"sub": "reader", "scope": "notes:read", "exp": NOW + 3600}, SECRET)
    write_token = jwt_sign({"sub": "writer", "scope": "notes:read notes:write", "exp": NOW + 3600}, SECRET)
    expired_token = jwt_sign({"sub": "old", "scope": "notes:read notes:write", "exp": NOW - 1}, SECRET)

    cases = [
        (None, "tools/call", "list_notes", 401),
        ("Bearer not-a-jwt", "tools/call", "list_notes", 401),
        (f"Bearer {expired_token}", "tools/call", "list_notes", 401),
        (f"Bearer {read_token}", "tools/call", "add_note", 403),
        (f"Bearer {read_token}", "tools/call", "list_notes", 200),
        (f"Bearer {write_token}", "tools/call", "add_note", 200),
        (f"Bearer {write_token}", "resources/read", None, 200),
        (f"Bearer {read_token}", "tools/list", None, 200),
    ]
    for auth, method, tool, expected in cases:
        got = decide_response(auth, method, tool)
        assert got == expected, f"{method}/{tool}: expected {expected}, got {got}"
        label = auth.split()[1][:12] + "..." if auth else "(none)"
        print(f"  {label:16s} {method:15s} {str(tool):10s} -> HTTP {got}")


def exercise_4():
    """End-to-end pipeline — token ထုတ်၊ request ပို့၊ middleware ဖြတ်၊ handler ရလဒ်။"""
    issued = {}
    for sub, scope in [("reader", "notes:read"), ("writer", "notes:read notes:write")]:
        issued[sub] = jwt_sign({"sub": sub, "scope": scope, "iat": NOW, "exp": NOW + 3600}, SECRET)
    print("  issued tokens for reader, writer")

    notes = [{"id": 1, "text": "note one"}]

    def handle(auth_header: str | None, method: str, params: dict) -> tuple[int, dict[str, Any]]:
        code = decide_response(auth_header, method, params.get("name"))
        if code != 200:
            return code, {"error": "missing token" if code == 401 else "insufficient scope"}
        if method == "tools/call" and params["name"] == "add_note":
            note = {"id": len(notes) + 1, "text": params["arguments"]["text"]}
            notes.append(note)
            return 200, {"content": [{"type": "text", "text": json.dumps(note)}]}
        if method == "tools/call" and params["name"] == "list_notes":
            return 200, {"content": [{"type": "text", "text": json.dumps(notes)}]}
        return 200, {"content": []}

    code, body = handle(None, "tools/call", {"name": "list_notes", "arguments": {}})
    assert code == 401 and body["error"] == "missing token"
    print("  no-token request -> 401 missing token")

    code, body = handle(f"Bearer {issued['reader']}", "tools/call", {"name": "add_note", "arguments": {"text": "x"}})
    assert code == 403 and body["error"] == "insufficient scope"
    assert len(notes) == 1, "403 request must not mutate state"
    print("  read-token add_note -> 403, store unchanged")

    code, body = handle(f"Bearer {issued['writer']}", "tools/call", {"name": "add_note", "arguments": {"text": "note two"}})
    assert code == 200 and len(notes) == 2
    print("  write-token add_note -> 200, store grew to 2")

    code, body = handle(f"Bearer {issued['reader']}", "tools/call", {"name": "list_notes", "arguments": {}})
    assert code == 200
    listed = json.loads(body["content"][0]["text"])
    assert [n["id"] for n in listed] == [1, 2]
    print("  read-token list_notes -> 200, sees both notes")


def main():
    exercises = [exercise_1, exercise_2, exercise_3, exercise_4]
    summaries = [
        "JWT HS256 manual sign/verify + library token cross-check",
        "scope parsing and required-scope decision",
        "401 vs 403 vs 200 response decision",
        "end-to-end auth pipeline simulation",
    ]
    for i, (fn, summary) in enumerate(zip(exercises, summaries), 1):
        print(f"exercise_{i}:")
        fn()
        print(f"[OK] exercise_{i} — {summary}")
    print("[PASS] All 4/4 exercises passed successfully.")


if __name__ == "__main__":
    main()
