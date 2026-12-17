#!/usr/bin/env python3
"""Generate the SVG plates for the MCP Full Course (stdlib only).

    python3 scripts/make_figures.py
"""
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "images"

BG = "#0f172a"
PANEL = "#1e293b"
LINE = "#334155"
TEXT = "#e2e8f0"
MUTED = "#94a3b8"
ACCENT = "#38bdf8"
ACCENT2 = "#a78bfa"
GOOD = "#34d399"
WARN = "#fbbf24"

FONT = "font-family='Segoe UI, Noto Sans Myanmar, sans-serif'"


def svg(w, h, body):
    return (
        f"<svg xmlns='http://www.w3.org/2000/svg' width='{w}' height='{h}' viewBox='0 0 {w} {h}'>"
        f"<rect width='{w}' height='{h}' fill='{BG}'/>{body}</svg>"
    )


def box(x, y, w, h, label, sub="", fill=PANEL, stroke=LINE, tcolor=TEXT, fs=15):
    s = f"<rect x='{x}' y='{y}' width='{w}' height='{h}' rx='10' fill='{fill}' stroke='{stroke}' stroke-width='1.5'/>"
    s += f"<text x='{x + w / 2}' y='{y + h / 2 - (6 if sub else -5)}' text-anchor='middle' fill='{tcolor}' font-size='{fs}' font-weight='600' {FONT}>{label}</text>"
    if sub:
        s += f"<text x='{x + w / 2}' y='{y + h / 2 + 16}' text-anchor='middle' fill='{MUTED}' font-size='12' {FONT}>{sub}</text>"
    return s


def arrow(x1, y1, x2, y2, color=ACCENT, label="", dashed=False):
    dash = " stroke-dasharray='6 4'" if dashed else ""
    s = f"<line x1='{x1}' y1='{y1}' x2='{x2}' y2='{y2}' stroke='{color}' stroke-width='2'{dash} marker-end='url(#arr)'/>"
    if label:
        mx, my = (x1 + x2) / 2, (y1 + y2) / 2
        s += f"<text x='{mx}' y='{my - 8}' text-anchor='middle' fill='{color}' font-size='12' {FONT}>{label}</text>"
    return s


def title(w, text, sub=""):
    s = f"<text x='{w / 2}' y='38' text-anchor='middle' fill='{TEXT}' font-size='20' font-weight='700' {FONT}>{text}</text>"
    if sub:
        s += f"<text x='{w / 2}' y='62' text-anchor='middle' fill='{MUTED}' font-size='13' {FONT}>{sub}</text>"
    return s


DEFS = (
    "<defs><marker id='arr' viewBox='0 0 10 10' refX='9' refY='5' markerWidth='7' markerHeight='7' orient='auto-start-reverse'>"
    f"<path d='M 0 0 L 10 5 L 0 10 z' fill='{ACCENT}'/></marker></defs>"
)


def ch00():
    b = DEFS + title(960, "MCP Full Course — Course Map", "module 9 ခု · project 3 ခု · Tool များမှ Agent အထိ")
    xs = [40, 350, 660]
    labels = [
        ("အခြေခံ", ["00 Getting Started", "01 JS/TS/Node/Express", "02 MCP Fundamentals"]),
        ("တည်ဆောက်ခြင်း", ["03 First MCP Server", "04 Auth &amp; Authorization", "05 Custom MCP Client"]),
        ("Integration", ["06 n8n MCP", "07 LangChain Agent", "08 Deploy + Manus"]),
    ]
    for (x, (head, items)) in zip(xs, labels):
        b += f"<rect x='{x}' y='90' width='260' height='240' rx='12' fill='{PANEL}' stroke='{LINE}'/>"
        b += f"<text x='{x + 130}' y='120' text-anchor='middle' fill='{ACCENT}' font-size='16' font-weight='700' {FONT}>{head}</text>"
        for i, it in enumerate(items):
            b += f"<text x='{x + 130}' y='{160 + i * 44}' text-anchor='middle' fill='{TEXT}' font-size='14' {FONT}>{it}</text>"
    b += arrow(300, 210, 350, 210) + arrow(610, 210, 660, 210)
    b += f"<rect x='40' y='360' width='880' height='90' rx='12' fill='{PANEL}' stroke='{ACCENT2}'/>"
    b += f"<text x='480' y='390' text-anchor='middle' fill='{ACCENT2}' font-size='15' font-weight='700' {FONT}>Projects</text>"
    b += f"<text x='480' y='418' text-anchor='middle' fill='{TEXT}' font-size='13' {FONT}>Calculator Server (03) · Secure Notes Server + Client (04–05) · Bookfinder Server + Agent + Deploy (06–08)</text>"
    return svg(960, 480, b)


def ch01():
    b = DEFS + title(960, "TypeScript Pipeline", "source → compile → run")
    b += box(60, 120, 200, 80, "server.ts", "TypeScript source")
    b += box(380, 120, 200, 80, "tsc", "type check + compile")
    b += box(700, 120, 200, 80, "server.js", "JavaScript output")
    b += arrow(260, 160, 380, 160, label="compile") + arrow(580, 160, 700, 160, label="emit")
    b += box(380, 260, 200, 80, "tsx", "compile + run (dev)", stroke=ACCENT2)
    b += arrow(160, 200, 380, 280, color=ACCENT2, dashed=True)
    b += box(700, 260, 200, 80, "Node.js v26", "runtime", stroke=GOOD)
    b += arrow(580, 300, 700, 300, color=GOOD)
    b += f"<text x='480' y='400' text-anchor='middle' fill='{MUTED}' font-size='13' {FONT}>Express = HTTP framework · package.json = dependencies · tsconfig.json = compiler options</text>"
    return svg(960, 430, b)


def ch02():
    b = DEFS + title(960, "MCP Architecture", "Host → Client → Server (JSON-RPC 2.0)")
    b += f"<rect x='50' y='100' width='380' height='280' rx='14' fill='{PANEL}' stroke='{ACCENT}' stroke-width='2'/>"
    b += f"<text x='240' y='130' text-anchor='middle' fill='{ACCENT}' font-size='16' font-weight='700' {FONT}>Host (Cursor / Claude Desktop)</text>"
    b += box(80, 160, 320, 60, "LLM", "model + user interface")
    b += box(80, 250, 145, 90, "Client A", "1:1 connection")
    b += box(255, 250, 145, 90, "Client B", "1:1 connection")
    b += box(540, 160, 360, 80, "Server A — local", "STDIO · files / calculator", stroke=GOOD)
    b += box(540, 280, 360, 80, "Server B — remote", "Streamable HTTP · API / database", stroke=WARN)
    b += arrow(400, 295, 540, 200, label="tools / resources / prompts")
    b += arrow(400, 320, 540, 320, label="JSON-RPC over HTTP")
    b += f"<text x='480' y='430' text-anchor='middle' fill='{MUTED}' font-size='13' {FONT}>capability တစ်ခုချင်းသည် server တစ်ခုနှင့် သီးသန့် ချိတ်ဆက်သည် — N×M integration ပြဿနာကို ဖြေရှင်းသည်</text>"
    return svg(960, 460, b)


def ch03():
    b = DEFS + title(960, "MCP Server Anatomy", "McpServer — capabilities 3 မျိုး")
    b += box(330, 100, 300, 70, "McpServer", "name + version", stroke=ACCENT)
    b += box(60, 240, 250, 110, "Tools", "model-controlled · side effects", stroke=GOOD)
    b += box(355, 240, 250, 110, "Resources", "app-controlled · read-only data", stroke=ACCENT2)
    b += box(650, 240, 250, 110, "Prompts", "user-controlled · templates", stroke=WARN)
    b += arrow(430, 170, 185, 240, color=GOOD) + arrow(480, 170, 480, 240, color=ACCENT2) + arrow(530, 170, 775, 240, color=WARN)
    b += f"<text x='185' y='380' text-anchor='middle' fill='{MUTED}' font-size='12' {FONT}>registerTool(name, schema, handler)</text>"
    b += f"<text x='480' y='380' text-anchor='middle' fill='{MUTED}' font-size='12' {FONT}>registerResource(name, uri, cb)</text>"
    b += f"<text x='775' y='380' text-anchor='middle' fill='{MUTED}' font-size='12' {FONT}>registerPrompt(name, args, cb)</text>"
    b += f"<text x='480' y='430' text-anchor='middle' fill='{TEXT}' font-size='13' {FONT}>Transport — STDIO (local) သို့မဟုတ် Streamable HTTP (remote)</text>"
    return svg(960, 460, b)


def ch04():
    b = DEFS + title(960, "JWT + Scope Authorization", "Bearer token ၏ ခရီး")
    b += box(50, 110, 180, 70, "Client", "Authorization header")
    b += box(300, 110, 340, 70, "eyJhbGci… . eyJzdWIi… . SflKxwRJ…", "header . payload . signature", stroke=ACCENT)
    b += box(710, 110, 200, 70, "MCP Server", "verify + scopes")
    b += arrow(230, 145, 300, 145) + arrow(640, 145, 710, 145)
    b += box(300, 230, 150, 80, "header", "alg: HS256", stroke=ACCENT2)
    b += box(470, 230, 170, 80, "payload", "sub, scope, exp", stroke=ACCENT2)
    b += box(660, 230, 180, 80, "signature", "HMAC-SHA256", stroke=ACCENT2)
    b += box(50, 360, 260, 70, "scope: notes:read", "list / read ခွင့်ပြု", stroke=GOOD)
    b += box(350, 360, 260, 70, "scope: notes:write", "create / delete ခွင့်ပြု", stroke=WARN)
    b += box(650, 360, 260, 70, "401 / 403", "token မရှိ / scope မလုံလောက်", stroke="#f87171")
    return svg(960, 470, b)


def ch05():
    b = DEFS + title(960, "Custom MCP Client Flow", "connect → discover → execute")
    steps = [
        ("1. connect", "initialize handshake"),
        ("2. listTools", "capability discovery"),
        ("3. callTool", "arguments + validation"),
        ("4. readResource", "data ဖတ်ခြင်း"),
        ("5. getPrompt", "template ရယူခြင်း"),
    ]
    for i, (h, s) in enumerate(steps):
        x = 40 + i * 182
        b += box(x, 140, 165, 90, h, s, stroke=ACCENT if i < 3 else ACCENT2)
        if i < 4:
            b += arrow(x + 165, 185, x + 182, 185)
    b += f"<text x='480' y='300' text-anchor='middle' fill='{MUTED}' font-size='13' {FONT}>Client သည် server ၏ capability ကို initialize အဆင့်တွင် သိရှိပြီး method တိုင်းကို JSON-RPC ဖြင့် ခေါ်သည်</text>"
    b += box(280, 340, 400, 70, "result / error", "content[] · isError flag", stroke=GOOD)
    return svg(960, 450, b)


def ch06():
    b = DEFS + title(960, "n8n → MCP Bridge", "workflow များကို tool အဖြစ် ထုတ်ပေးခြင်း")
    b += box(50, 130, 240, 90, "n8n Data Table", "books / records", stroke=ACCENT2)
    b += box(360, 130, 240, 90, "n8n Workflows", "insert / retrieve webhook", stroke=ACCENT2)
    b += box(670, 130, 240, 90, "Custom MCP Server", "webhook → tool", stroke=ACCENT)
    b += arrow(290, 175, 360, 175, color=ACCENT2) + arrow(600, 175, 670, 175)
    b += box(360, 290, 240, 80, "ChatGPT / Host", "MCP connector", stroke=GOOD)
    b += arrow(790, 220, 600, 310, color=GOOD, label="Streamable HTTP")
    b += f"<text x='480' y='420' text-anchor='middle' fill='{MUTED}' font-size='13' {FONT}>n8n workflow တစ်ခုသည် MCP tool တစ်ခု ဖြစ်လာသည် — AI သည် workflow ကို စကားလုံးဖြင့် ခေါ်နိုင်သည်</text>"
    return svg(960, 450, b)


def ch07():
    b = DEFS + title(960, "LangChain Agent Loop", "createAgent + MultiServerMCPClient")
    b += box(60, 120, 220, 80, "User message", "“ရှာပေးပါ…”")
    b += box(370, 120, 220, 80, "LLM (ChatOpenAI)", "tool selection", stroke=ACCENT)
    b += box(680, 120, 220, 80, "MCP Tools", "adapter → invoke", stroke=GOOD)
    b += arrow(280, 160, 370, 160) + arrow(590, 160, 680, 160, label="tool call")
    b += arrow(680, 200, 590, 240, color=GOOD, label="tool result")
    b += box(370, 250, 220, 80, "ToolMessage", "result → context", stroke=ACCENT2)
    b += arrow(370, 290, 280, 290, color=ACCENT2)
    b += box(60, 250, 220, 80, "Final answer", "loop ပြီးဆုံး", stroke=WARN)
    b += f"<text x='480' y='400' text-anchor='middle' fill='{MUTED}' font-size='13' {FONT}>agent သည် tool result ကို ပြန်ဖတ်ပြီး ထပ်ခေါ်ရမလား ဆုံးဖြတ်သည် — ReAct pattern</text>"
    return svg(960, 430, b)


def ch08():
    b = DEFS + title(960, "Bookfinder — Deploy Map", "Open Library API → MCP → Manus / Cursor")
    b += box(50, 120, 230, 80, "Open Library API", "search.json (public)", stroke=ACCENT2)
    b += box(360, 120, 240, 80, "Bookfinder MCP", "search_books tool", stroke=ACCENT)
    b += box(680, 120, 230, 80, "Deploy", "HTTPS endpoint", stroke=GOOD)
    b += arrow(280, 160, 360, 160, color=ACCENT2) + arrow(600, 160, 680, 160, color=GOOD)
    b += box(200, 280, 240, 80, "Manus", "custom plugin", stroke=WARN)
    b += box(520, 280, 240, 80, "Cursor", "mcp.json config", stroke=WARN)
    b += arrow(740, 200, 440, 300, color=WARN, label="remote MCP") + arrow(800, 200, 660, 280, color=WARN)
    b += f"<text x='480' y='420' text-anchor='middle' fill='{MUTED}' font-size='13' {FONT}>deploy ပြီးသော MCP server တစ်ခုသည် host မျိုးစုံမှ ချိတ်ဆက်နိုင်သည် — write once, connect everywhere</text>"
    return svg(960, 450, b)


PLATES = {
    "ch00_course_map.svg": ch00,
    "ch01_ts_pipeline.svg": ch01,
    "ch02_architecture.svg": ch02,
    "ch03_server_anatomy.svg": ch03,
    "ch04_jwt_scopes.svg": ch04,
    "ch05_client_flow.svg": ch05,
    "ch06_n8n_bridge.svg": ch06,
    "ch07_agent_loop.svg": ch07,
    "ch08_deploy_map.svg": ch08,
}


def main():
    OUT.mkdir(exist_ok=True)
    for name, fn in PLATES.items():
        (OUT / name).write_text(fn())
        print(f"[OK] {name}")
    print(f"{len(PLATES)} plates written to {OUT}")


if __name__ == "__main__":
    main()