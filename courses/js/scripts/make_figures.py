#!/usr/bin/env python3
"""Generate the SVG plates for the JavaScript Foundations course (stdlib only).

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
    b = DEFS + title(960, "JavaScript Foundations — Course Map", "module 6 ခု · lesson 30 ခု · သုညမှ MCP အဆင့်သို့")
    xs = [40, 350, 660]
    labels = [
        ("အခြေခံ", ["00 Getting Started", "01 Runtime &amp; Syntax", "02 Control Flow &amp; Functions"]),
        ("Data နှင့် Async", ["03 Data &amp; Objects", "04 Async JavaScript", "05 Modern Patterns"]),
        ("ဆက်လက် လမ်းကြောင်း", ["MCP Full Course", "TypeScript Prerequisites", "Tool → Agent"]),
    ]
    for (x, (head, items)) in zip(xs, labels):
        b += f"<rect x='{x}' y='90' width='260' height='240' rx='12' fill='{PANEL}' stroke='{LINE}'/>"
        b += f"<text x='{x + 130}' y='120' text-anchor='middle' fill='{ACCENT}' font-size='16' font-weight='700' {FONT}>{head}</text>"
        for i, it in enumerate(items):
            b += f"<text x='{x + 130}' y='{160 + i * 44}' text-anchor='middle' fill='{TEXT}' font-size='14' {FONT}>{it}</text>"
    b += arrow(300, 210, 350, 210) + arrow(610, 210, 660, 210)
    b += f"<rect x='40' y='360' width='880' height='90' rx='12' fill='{PANEL}' stroke='{ACCENT2}'/>"
    b += f"<text x='480' y='390' text-anchor='middle' fill='{ACCENT2}' font-size='15' font-weight='700' {FONT}>Projects</text>"
    b += f"<text x='480' y='418' text-anchor='middle' fill='{TEXT}' font-size='13' {FONT}>Console Calculator + Closure Counter (01–02) · Data Pipeline + ES Library (03) · Async Runner + API Client (04–05)</text>"
    return svg(960, 480, b)


def ch01():
    b = DEFS + title(960, "Runtime &amp; Syntax — Value များ မည်သို့ နေထိုင်သနည်း", "source file → engine → execution")
    b += box(40, 100, 200, 80, "Source (.js)", "ES module / script")
    b += box(300, 100, 200, 80, "Engine (V8)", "parse → compile → run")
    b += box(560, 100, 180, 80, "Call Stack", "execution frames")
    b += box(780, 100, 140, 80, "Heap", "objects / closures")
    b += arrow(240, 140, 300, 140) + arrow(500, 140, 560, 140) + arrow(740, 140, 780, 140, dashed=True)
    b += box(40, 240, 270, 90, "Primitives", "string · number · boolean · null · undefined · symbol · bigint", stroke=GOOD)
    b += box(350, 240, 270, 90, "Objects", "reference semantics · {} [] function", stroke=ACCENT2)
    b += box(660, 240, 260, 90, "let / const / var", "block scope · TDZ · hoisting", stroke=WARN)
    b += f"<text x='480' y='390' text-anchor='middle' fill='{MUTED}' font-size='13' {FONT}>typeof သည် primitive family ကို ပြသည် · coercion သည် + နှင့် == တွင် သတိထားရမည်</text>"
    return svg(960, 430, b)


def ch02():
    b = DEFS + title(960, "Control Flow &amp; Functions — Scope နှင့် Closure", "lexical scope chain")
    b += box(40, 100, 880, 70, "Global Scope", "module top-level bindings", stroke=LINE)
    b += box(90, 200, 780, 70, "Function Scope — createCounter()", "local count (outer)", stroke=ACCENT)
    b += box(140, 300, 680, 70, "Inner Function — increment()", "closes over count", stroke=GOOD)
    b += arrow(480, 300, 480, 270, color=GOOD, label="lookup")
    b += arrow(480, 200, 480, 170, color=ACCENT, label="lookup")
    b += f"<text x='480' y='410' text-anchor='middle' fill='{MUTED}' font-size='13' {FONT}>closure သည် outer function ပြီးသွားသော်လည်း count ကို အသက်ရှင်စေသည် · var loop bug ကို let ဖြင့် ဖြေရှင်းသည်</text>"
    return svg(960, 450, b)


def ch03():
    b = DEFS + title(960, "Data &amp; Objects — Array Pipeline နှင့် Prototype Chain", "map · filter · reduce / lookup")
    b += box(40, 100, 160, 70, "books[]", "raw data")
    b += box(250, 100, 160, 70, "filter()", "condition")
    b += box(460, 100, 160, 70, "map()", "transform")
    b += box(670, 100, 160, 70, "reduce()", "aggregate")
    b += arrow(200, 135, 250, 135) + arrow(410, 135, 460, 135) + arrow(620, 135, 670, 135)
    b += box(40, 230, 250, 80, "instance", "new Book(...)", stroke=GOOD)
    b += box(340, 230, 250, 80, "Book.prototype", "methods", stroke=ACCENT)
    b += box(640, 230, 280, 80, "Object.prototype", "toString / hasOwnProperty", stroke=ACCENT2)
    b += arrow(290, 270, 340, 270, label="__proto__") + arrow(590, 270, 640, 270, label="__proto__")
    b += f"<text x='480' y='370' text-anchor='middle' fill='{MUTED}' font-size='13' {FONT}>destructuring + spread သည် data ကို မပြောင်းဘဲ ကူးယူသည် · ES module သည် import/export ဖြင့် ခွဲထုတ်သည်</text>"
    return svg(960, 410, b)


def ch04():
    b = DEFS + title(960, "Async JavaScript — Event Loop", "call stack · queues · microtask priority")
    b += box(40, 100, 240, 90, "Call Stack", "synchronous code", stroke=ACCENT)
    b += box(340, 100, 260, 90, "Microtask Queue", "Promise .then / await", stroke=GOOD)
    b += box(660, 100, 260, 90, "Task Queue", "setTimeout / I/O", stroke=WARN)
    b += arrow(340, 145, 280, 145, color=GOOD, label="first")
    b += arrow(660, 145, 600, 145, color=WARN, label="after", dashed=True)
    b += box(40, 250, 880, 80, "Event Loop", "stack အလွတ်ဖြစ်လျှင် microtask အားလုံး → task တစ်ခု → ပြန်လည် စစ်ဆေး", stroke=ACCENT2)
    b += f"<text x='480' y='380' text-anchor='middle' fill='{MUTED}' font-size='13' {FONT}>await သည် thread ကို မပိတ်ပါ · Promise.all / allSettled / race / any ဖြင့် fan-out ကို ထိန်းချုပ်သည်</text>"
    return svg(960, 420, b)


def ch05():
    b = DEFS + title(960, "Modern Patterns — API Client နှင့် Utility", "fetch · AbortController · debounce · throttle")
    b += box(40, 100, 220, 80, "fetch(url)", "GET / POST JSON")
    b += box(310, 100, 240, 80, "AbortController", "cancel in-flight", stroke=WARN)
    b += box(600, 100, 320, 80, "response.json()", "parse + validate", stroke=GOOD)
    b += arrow(260, 140, 310, 140) + arrow(550, 140, 600, 140)
    b += box(40, 240, 420, 90, "debounce(fn, ms)", "activity ရပ်ပြီးမှ တစ်ကြိမ်", stroke=ACCENT)
    b += box(500, 240, 420, 90, "throttle(fn, ms)", "interval တစ်ခုလျှင် အများဆုံး တစ်ကြိမ်", stroke=ACCENT2)
    b += f"<text x='480' y='390' text-anchor='middle' fill='{MUTED}' font-size='13' {FONT}>?. နှင့် ?? သည် null/undefined ကို ဘေးကင်းစွာ ကိုင်တွယ်သည် · structuredClone သည် deep copy ဖြစ်သည်</text>"
    return svg(960, 430, b)


PLATES = {
    "ch00_course_map.svg": ch00,
    "ch01_runtime_syntax.svg": ch01,
    "ch02_scope_closure.svg": ch02,
    "ch03_data_objects.svg": ch03,
    "ch04_event_loop.svg": ch04,
    "ch05_modern_patterns.svg": ch05,
}


def main():
    OUT.mkdir(exist_ok=True)
    for name, fn in PLATES.items():
        (OUT / name).write_text(fn())
        print("wrote", name)


if __name__ == "__main__":
    main()