#!/usr/bin/env python3
"""Generate the course's own SVG plates and the cover.

Every figure is drawn here from math (no third-party art): the course ships
this script so a reader can change a label or a colour and rebuild them.

    python3 scripts/make_figures.py
"""
from __future__ import annotations

import math
import os
import random
from html import escape
from pathlib import Path

OUT = Path(__file__).resolve().parent.parent / "images"
OUT.mkdir(exist_ok=True)

C = {
    "bg": "#f8fafc", "card": "#ffffff", "ink": "#0f172a", "muted": "#64748b",
    "grid": "#dce4ef", "line": "#cbd5e1", "blue": "#2563eb", "violet": "#7c3aed",
    "amber": "#f59e0b", "green": "#10b981", "red": "#ef4444", "pink": "#ec4899",
    "navy": "#1e293b",
}
FONT = "'Inter','Helvetica Neue',Helvetica,Arial,sans-serif"


def svg(w: int, h: int, body: str, title: str) -> str:
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" '
        f'role="img" aria-label="{escape(title)}" font-family="{FONT}">'
        f'<title>{escape(title)}</title>'
        f'<defs>'
        f'<linearGradient id="bg" x1="0" y1="0" x2="1" y2="1">'
        f'<stop offset="0" stop-color="#f8fafc"/><stop offset="1" stop-color="#eef3fb"/></linearGradient>'
        f'<marker id="arr" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">'
        f'<path d="M 0 0 L 10 5 L 0 10 z" fill="{C["ink"]}"/></marker>'
        f'<marker id="arrB" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">'
        f'<path d="M 0 0 L 10 5 L 0 10 z" fill="{C["blue"]}"/></marker>'
        f'<marker id="arrV" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">'
        f'<path d="M 0 0 L 10 5 L 0 10 z" fill="{C["violet"]}"/></marker>'
        f'<filter id="sh" x="-20%" y="-20%" width="140%" height="140%"><feDropShadow dx="0" dy="2" stdDeviation="3" flood-color="#0f172a" flood-opacity="0.08"/></filter>'
        f'</defs>'
        f'<rect width="{w}" height="{h}" rx="18" fill="url(#bg)"/>'
        f'{body}</svg>'
    )


def t(x, y, s, size=14, fill=None, weight=400, anchor="start", opacity=1.0, family=None):
    fam = f' font-family="{family}"' if family else ""
    return (f'<text x="{x:.1f}" y="{y:.1f}" font-size="{size}" fill="{fill or C["ink"]}" font-weight="{weight}" '
            f'text-anchor="{anchor}" opacity="{opacity}"{fam}>{escape(s)}</text>')


def line(x1, y1, x2, y2, stroke=None, width=1.5, dash=None, opacity=1.0, marker=None):
    d = f' stroke-dasharray="{dash}"' if dash else ""
    m = f' marker-end="url(#{marker})"' if marker else ""
    return (f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{stroke or C["line"]}" '
            f'stroke-width="{width}" opacity="{opacity}"{d}{m}/>')


def circle(cx, cy, r, fill, stroke="none", sw=0, opacity=1.0):
    return f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{r:.1f}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}" opacity="{opacity}"/>'


def rect(x, y, w, h, fill, rx=10, stroke="none", sw=0, opacity=1.0, filt=False):
    f = ' filter="url(#sh)"' if filt else ""
    return (f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" rx="{rx}" fill="{fill}" '
            f'stroke="{stroke}" stroke-width="{sw}" opacity="{opacity}"{f}/>')


def polyline(pts, stroke, width=2.5, dash=None, opacity=1.0):
    d = " ".join(f"{x:.1f},{y:.1f}" for x, y in pts)
    da = f' stroke-dasharray="{dash}"' if dash else ""
    return (f'<polyline points="{d}" fill="none" stroke="{stroke}" stroke-width="{width}" '
            f'stroke-linejoin="round" stroke-linecap="round" opacity="{opacity}"{da}/>')


def header(num: str, title: str, tag: str, w: int = 960):
    return (
        rect(28, 24, 52, 30, C["blue"], rx=8)
        + t(54, 44, num, 15, "#ffffff", 700, "middle")
        + t(94, 41, title, 21, C["ink"], 700)
        + t(94, 62, tag, 13, C["muted"], 400)
        + rect(w - 150, 30, 122, 24, "#e2e8f4", rx=12)
        + t(w - 89, 46, "AI Math Foundations", 10.5, C["navy"], 600, "middle")
    )


def frame(w=960, h=440) -> int:
    """Return the card backdrop for a plate."""
    return rect(16, 16, w - 32, h - 32, C["card"], rx=16, stroke="#e2e8f0", sw=1)


# ---------------------------------------------------------------- chapter 00
def ch00():
    w, h = 960, 460
    body = [frame(w, h), header("00", "Start Here: the language of math", "six symbols that unlock every later chapter")]
    cards = [
        ("Σ", "add them up", "Σ_{i=1}^{n} x_i = x_1 + x_2 + … + x_n", C["blue"]),
        ("∂", "how fast it changes", "∂L/∂w — slope of the loss along w", C["violet"]),
        ("log", "how many factors", "log₂ 8 = 3  because  2³ = 8", C["green"]),
        ("∈", "is a member of", "x ∈ ℝ  — x is a real number", C["amber"]),
        ("v ∈ ℝⁿ", "a list of n numbers", "v = [3, 4]  ·  |v| = 5", C["pink"]),
        ("A ∈ ℝᵐˣⁿ", "a table that moves space", "y = Wx + b — a linear layer", C["navy"]),
    ]
    for i, (sym, meaning, example, col) in enumerate(cards):
        cx = 60 + (i % 3) * 292
        cy = 100 + (i // 3) * 168
        body.append(rect(cx, cy, 272, 148, "#ffffff", rx=14, stroke="#e2e8f0", sw=1, filt=True))
        body.append(rect(cx, cy, 272, 6, col, rx=3))
        body.append(t(cx + 20, cy + 56, sym, 32, col, 800))
        body.append(t(cx + 20, cy + 86, meaning, 14, C["ink"], 700))
        body.append(t(cx + 20, cy + 114, example, 11.5, C["muted"]))
    (OUT / "ch00_notation_map.svg").write_text(svg(w, h, "".join(body), "Module 00 — six symbols of the math language"), encoding="utf-8")


# ---------------------------------------------------------------- chapter 01
def ch01():
    w, h = 960, 500
    body = [frame(w, h), header("01", "Space, Vectors & Matrices", "a matrix is a machine that moves every point in space")]

    def grid(ox, oy, scale, m, title, tint):
        parts = [rect(ox - 160, oy - 160, 320, 320, "#ffffff", rx=12, stroke="#e2e8f0", sw=1),
                 t(ox, oy + 190, title, 12.5, C["muted"], 600, "middle")]
        a, b, c, d = m

        def P(x, y):
            return (ox + (a * x + b * y) * scale, oy - (c * x + d * y) * scale)
        for i in range(-4, 5):
            parts.append(line(*P(i, -4), *P(i, 4), tint, 1.0, opacity=0.6))
            parts.append(line(*P(-4, i), *P(4, i), tint, 1.0, opacity=0.6))
        parts.append(line(*P(-4.4, 0), *P(4.4, 0), C["ink"], 1.3))
        parts.append(line(*P(0, -4.4), *P(0, 4.4), C["ink"], 1.3))
        e1, e2 = P(1.6, 0), P(0, 1.6)
        parts.append(line(*P(0, 0), *e1, C["blue"], 3.4, marker="arrB"))
        parts.append(line(*P(0, 0), *e2, C["red"], 3.4, marker="arrV"))
        parts.append(circle(*e1, 4.5, C["blue"]))
        parts.append(circle(*e2, 4.5, C["red"]))
        return parts

    body += grid(250, 236, 38, (1, 0, 0, 1), "before:  identity  [[1, 0], [0, 1]]", C["grid"])
    body.append(t(482, 228, "→", 40, C["ink"], 700, "middle"))
    body.append(t(482, 258, "A = [[1.5, 0.5],", 12, C["muted"], 600, "middle"))
    body.append(t(482, 274, "[0.2, 1.1]]", 12, C["muted"], 600, "middle"))
    body += grid(712, 236, 38, (1.5, 0.5, 0.2, 1.1), "after:  columns of A are where î and ĵ land", "#d7e3fb")
    body.append(rect(660, 446, 290, 34, "#eef2ff", rx=10, stroke="#c7d2fe", sw=1))
    body.append(t(805, 468, "det A = 1.55  →  area grows 1.55×", 13, C["violet"], 700, "middle"))
    body.append(t(84, 468, "a linear layer y = Wx + b applies exactly this to every input vector", 12.5, C["muted"], 400, "start"))
    (OUT / "ch01_space_grid.svg").write_text(svg(w, h, "".join(body), "Chapter 01 — a matrix moves the grid"), encoding="utf-8")


def ch01_det_area():
    w, h = 960, 440
    body = [frame(w, h), header("01", "Determinant: how area changes", "|det A| is the area scale factor; det = 0 flattens space into a line")]

    def panel(x0, title, m, scale, ox_off, oy_off, fill, edge, pill, pill_col):
        a, b, c, d = m
        y0 = 74
        parts = [rect(x0, y0, 256, 252, "#ffffff", rx=12, stroke="#e2e8f0", sw=1),
                 rect(x0 + 10, y0 + 10, 236, 24, "#f1f5f9", rx=8),
                 t(x0 + 128, y0 + 27, pill, 11.5, pill_col, 700, "middle"),
                 t(x0 + 128, y0 + 280, title, 11.5, C["ink"], 600, "middle")]

        def P(x, y):
            """Input point (x, y) mapped by the matrix, then to screen."""
            return (x0 + ox_off + (a * x + b * y) * scale, y0 + oy_off - (c * x + d * y) * scale)

        def Q(x, y):
            """Point already in output coordinates, mapped to screen."""
            return (x0 + ox_off + x * scale, y0 + oy_off - y * scale)

        def poly(pts, f, st, op=1.0, dash=None):
            da = f' stroke-dasharray="{dash}"' if dash else ""
            dstr = " ".join(f"{px:.1f},{py:.1f}" for px, py in pts)
            return f'<polygon points="{dstr}" fill="{f}" stroke="{st}" stroke-width="2" opacity="{op}"{da}/>'

        xmax = 2.3 if m != (2, 1, 4, 2) else 3.5
        ymax = 1.6 if m != (2, 1, 4, 2) else 6.4
        parts.append(line(*Q(-0.3, 0), *Q(xmax, 0), C["ink"], 1.2))
        parts.append(line(*Q(0, -0.3), *Q(0, ymax), C["ink"], 1.2))
        if m != (1, 0, 0, 1):
            parts.append(poly([Q(0, 0), Q(1, 0), Q(1, 1), Q(0, 1)], "none", C["muted"], 0.9, "4 4"))
        # parallelogram spanned by the images of the two unit vectors
        pts = [Q(0, 0), P(1, 0), P(1, 1), P(0, 1)]
        parts.append(poly(pts, fill, edge, 0.55))
        parts.append(poly(pts, "none", edge, 1.0))
        if m != (2, 1, 4, 2):
            parts.append(line(*Q(0, 0), *P(1, 0), C["blue"], 2.6, marker="arrB"))
            parts.append(line(*Q(0, 0), *P(0, 1), C["red"], 2.6, marker="arr"))
            parts.append(circle(*P(1, 0), 3.5, C["blue"]))
            parts.append(circle(*P(0, 1), 3.5, C["red"]))
        else:
            # collapsed: both columns lie on the same line through (0,0) and (3,6)
            parts.append(line(*Q(0, 0), *Q(3, 6), C["violet"], 3.2))
            parts.append(circle(*P(1, 0), 4, C["blue"]))
            parts.append(circle(*P(0, 1), 4, C["red"]))
            parts.append(t(x0 + 128, y0 + 300, "columns are parallel: (2, 4) = 2 · (1, 2)", 10.5, C["violet"], 600, "middle"))
        return parts

    body += panel(48, "identity", (1, 0, 0, 1), 96, 62, 228, "#dbeafe", C["blue"], "area = 1.00", C["blue"])
    body += panel(352, "A = [[1.5, 0.5], [0.2, 1.1]]", (1.5, 0.5, 0.2, 1.1), 74, 40, 216, "#e0e7ff", C["violet"], "det A = 1.55 → area = 1.55", C["violet"])
    body += panel(656, "B = [[2, 1], [4, 2]]", (2, 1, 4, 2), 33, 44, 228, "#fee2e2", C["red"], "det B = 0 → area = 0 (singular)", C["red"])
    body.append(t(84, 404, "|det A| = area scale factor  ·  sign of det = orientation  ·  det = 0 → dimension collapses and information is lost", 12.5, C["muted"], 500))
    (OUT / "ch01_det_area.svg").write_text(svg(w, h, "".join(body), "Chapter 01 — determinant as the area scale factor"), encoding="utf-8")


# ---------------------------------------------------------------- chapter 02
def ch02():
    w, h = 960, 460
    body = [frame(w, h), header("02", "Derivatives & Gradient Descent", "the derivative points uphill; we step the other way")]
    ox, oy, sx, sy = 350, 250, 78, 88

    def P(x, y):
        return (ox + x * sx, oy - y * sy)

    body.append(rect(70, 96, 560, 320, "#ffffff", rx=12, stroke="#e2e8f0", sw=1))
    # contours of f = x^2 + 3 y^2
    for lvl in (0.25, 0.6, 1.1, 1.8, 2.8, 4.0, 5.5):
        rx, ry = math.sqrt(lvl), math.sqrt(lvl / 3)
        pts = [P(rx * math.cos(a * math.pi / 60), ry * math.sin(a * math.pi / 60)) for a in range(121)]
        body.append(f'<polygon points="{" ".join(f"{x:.1f},{y:.1f}" for x, y in pts)}" fill="none" stroke="#c7d2fe" stroke-width="1.2"/>')
    x, y, lr = -3.2, 1.75, 0.19
    path = [P(x, y)]
    for _ in range(13):
        gx, gy = 2 * x, 6 * y
        x, y = x - lr * gx, y - lr * gy
        path.append(P(x, y))
    body.append(polyline(path, C["violet"], 3))
    for i, (px, py) in enumerate(path):
        body.append(circle(px, py, 4.2 if i in (0, len(path) - 1) else 3, C["violet"] if i else C["red"]))
    body.append(t(path[0][0] + 10, path[0][1] + 4, "start θ₀", 12.5, C["red"], 700))
    body.append(t(path[-1][0] + 10, path[-1][1] - 6, "minimum", 12.5, C["violet"], 700))
    body.append(t(110, 124, "loss f(θ₁, θ₂) = θ₁² + 3θ₂²", 14, C["ink"], 600))
    body.append(t(110, 144, "each dot: θ ← θ − η ∇f(θ),  η = 0.19", 12, C["muted"]))
    # right panel: chain rule graph
    bx = 668
    body.append(rect(bx, 96, 250, 320, "#ffffff", rx=12, stroke="#e2e8f0", sw=1))
    body.append(t(bx + 18, 126, "the chain rule on a graph", 14, C["ink"], 600))
    nodes = [("x", 120), ("u = Wx", 196), ("v = u + b", 268), ("L = loss(v)", 340)]
    for i, (nm, yy) in enumerate(nodes):
        body.append(rect(bx + 55, yy - 15, 140, 30, "#eef2ff" if i < 3 else "#fef3c7", rx=8,
                         stroke="#c7d2fe" if i < 3 else "#fcd34d", sw=1))
        body.append(t(bx + 125, yy + 5, nm, 12.5, C["ink"], 600, "middle"))
        if i:
            body.append(line(bx + 125, yy - 46, bx + 125, yy - 18, C["ink"], 1.8, marker="arr"))
            body.append(t(bx + 137, yy - 28, "∂", 15, C["blue"], 700))
            body.append(t(bx + 201, yy - 12, f"d{i}", 10.5, C["muted"], 500, "middle"))
    body.append(t(190, 366, "forward: values travel up  ·  backward: gradients travel down", 12.5, C["muted"]))
    body.append(t(190, 390, "∂L/∂x = (∂L/∂v)(∂v/∂u)(∂u/∂x) — a product of local derivatives", 12.5, C["ink"], 600))
    (OUT / "ch02_descent_path.svg").write_text(svg(w, h, "".join(body), "Chapter 02 — gradient descent and the chain rule"), encoding="utf-8")


# ---------------------------------------------------------------- chapter 03
def ch03():
    w, h = 960, 460
    body = [frame(w, h), header("03", "Probability, Bayes & Sampling", "probability is what we expect; Bayes is what we learn")]
    # tree: prior -> test -> joint
    nodes = {
        "D": (110, 240, "Disease", "1%", C["red"]),
        "H": (110, 340, "No disease", "99%", C["green"]),
        "+D": (410, 160, "test +", "0.95", C["red"]),
        "-D": (410, 250, "test −", "0.05", C["muted"]),
        "+H": (410, 320, "test +", "0.05", C["amber"]),
        "-H": (410, 405, "test −", "0.95", C["muted"]),
    }
    def link(a, b, lab, frac):
        x1, y1 = nodes[a][0] + 78, nodes[a][1]
        x2, y2 = nodes[b][0] - 78, nodes[b][1]
        mx, my = (x1 + x2) / 2, (y1 + y2) / 2
        body.append(line(x1, y1, x2, y2, C["line"], 1.8))
        body.append(rect(mx - 34, my - 11, 68, 20, "#ffffff", rx=6, stroke="#e2e8f0", sw=1))
        body.append(t(mx, my + 4, lab, 11.5, C["ink"], 600, "middle"))

    for k, (x, y, name, p, col) in nodes.items():
        body.append(rect(x - 74, y - 17, 148, 34, "#ffffff", rx=9, stroke=col, sw=1.6, filt=True))
        body.append(t(x - 62, y + 4, name, 12.5, C["ink"], 600))
        body.append(t(x + 62, y + 4, p, 12.5, col, 700, "end"))
    link("D", "+D", "P(+|D) =", 1)
    link("D", "-D", "P(−|D) =", 1)
    link("H", "+H", "P(+|H) =", 1)
    link("H", "-H", "P(−|H) =", 1)
    # joint column
    jx = 620
    body.append(t(jx + 90, 118, "joint weight", 12.5, C["muted"], 600, "middle"))
    joints = [("D and +", 0.01 * 0.95, C["red"], 150), ("D and −", 0.01 * 0.05, C["muted"], 203),
              ("H and +", 0.99 * 0.05, C["amber"], 296), ("H and −", 0.99 * 0.95, C["muted"], 349)]
    for i, (nm, val, col, yy) in enumerate(joints):
        body.append(rect(jx, yy - 19, 180, 32, "#ffffff", rx=8, stroke="#e2e8f0", sw=1))
        body.append(t(jx + 10, yy + 3, nm, 11.5, C["ink"], 500))
        body.append(t(jx + 170, yy + 3, f"{val:.4f}", 12, col, 700, "end"))
    body.append(rect(828, 118, 102, 34, "#fef3c7", rx=9, stroke="#fcd34d", sw=1.2))
    body.append(t(879, 140, "evidence", 12, "#92400e", 700, "middle"))
    body.append(line(796, 182, 878, 150, C["line"], 1.4, dash="4 4"))
    body.append(rect(634, 378, 292, 58, "#eef2ff", rx=12, stroke="#c7d2fe", sw=1.2))
    body.append(t(650, 404, "P(D | test +) =", 14, C["ink"], 600))
    body.append(t(910, 406, "0.161", 22, C["violet"], 700, "end"))
    body.append(t(650, 424, "0.0095 / (0.0095 + 0.0495)", 11.5, C["muted"]))
    body.append(t(110, 408, "a rare disease + a 95% accurate test", 12.5, C["ink"], 600))
    body.append(t(110, 428, "still leaves 5 positives out of 6 healthy", 12.5, C["muted"]))
    (OUT / "ch03_bayes_tree.svg").write_text(svg(w, h, "".join(body), "Chapter 03 — Bayes tree for a rare disease test"), encoding="utf-8")


# ---------------------------------------------------------------- chapter 04
def ch04():
    w, h = 960, 440
    body = [frame(w, h), header("04", "Information, Entropy & Loss", "surprise = −log p; entropy = how surprised you are on average")]
    body.append(rect(80, 96, 540, 300, "#ffffff", rx=12, stroke="#e2e8f0", sw=1))
    ox, oy, gw, gh = 130, 360, 450, 240

    def P(p, hval):
        return (ox + p * gw, oy - hval * gh)

    body.append(line(ox, oy, ox + gw + 12, oy, C["ink"], 1.4, marker="arr"))
    body.append(line(ox, oy, ox, oy - gh - 12, C["ink"], 1.4, marker="arr"))
    for p, lab in ((0.0, "0"), (0.25, "0.25"), (0.5, "0.5"), (0.75, "0.75"), (1.0, "1")):
        body.append(t(ox + p * gw, oy + 20, lab, 11.5, C["muted"], 500, "middle"))
    for hv, lab in ((0.0, "0"), (0.5, "0.5"), (1.0, "1 bit")):
        body.append(line(ox, oy - hv * gh, ox + gw, oy - hv * gh, C["grid"], 1, dash="3 4"))
        body.append(t(ox - 12, oy - hv * gh + 4, lab, 11.5, C["muted"], 500, "end"))
    pts = []
    for i in range(201):
        p = i / 200
        hv = 0 if p in (0, 1) else -(p * math.log2(p) + (1 - p) * math.log2(1 - p))
        pts.append(P(p, hv))
    body.append(polyline(pts, C["blue"], 3))
    cx, cy = P(0.5, 1.0)
    body.append(line(cx, cy, cx, oy, C["violet"], 1.3, dash="5 5"))
    body.append(circle(cx, cy, 5.5, C["violet"]))
    body.append(t(cx + 10, cy - 8, "p = 0.5 → H = 1 bit (max uncertainty)", 12.5, C["violet"], 600))
    px, py = P(0.1, -(0.1 * math.log2(0.1) + 0.9 * math.log2(0.9)))
    body.append(circle(px, py, 4.5, C["amber"]))
    body.append(t(px + 10, py + 4, "p = 0.1 → 0.47 bits", 12, "#92400e", 600))
    body.append(t(ox + gw / 2, oy + 42, "probability of heads, p", 12.5, C["muted"], 500, "middle"))
    body.append(f'<text x="58" y="230" font-size="12.5" fill="{C["muted"]}" text-anchor="middle" transform="rotate(-90 58 230)">H(p) in bits</text>')
    # right cards
    rx0 = 650
    cards = [
        ("H(p)", "−Σ p log p", "how uncertain the whole distribution is", C["blue"]),
        ("H(p, q)", "−Σ p log q", "cross-entropy: the loss of a classifier or LLM", C["violet"]),
        ("D(p ‖ q)", "Σ p log(p/q)", "KL divergence = cross-entropy − entropy ≥ 0", C["amber"]),
    ]
    for i, (nm, f, why, col) in enumerate(cards):
        y = 104 + i * 98
        body.append(rect(rx0, y, 262, 84, "#ffffff", rx=12, stroke="#e2e8f0", sw=1, filt=True))
        body.append(rect(rx0, y, 6, 84, col, rx=3))
        body.append(t(rx0 + 20, y + 28, nm, 15, col, 700))
        body.append(t(rx0 + 20, y + 50, f, 14, C["ink"], 600))
        body.append(t(rx0 + 20, y + 70, why, 10.8, C["muted"]))
    (OUT / "ch04_entropy_curve.svg").write_text(svg(w, h, "".join(body), "Chapter 04 — the binary entropy curve and its children"), encoding="utf-8")


# ---------------------------------------------------------------- chapter 05
def ch05():
    w, h = 960, 460
    body = [frame(w, h), header("05", "Finding Structure: PCA & SVD", "look from the right angle and the cloud becomes a line")]
    ox, oy, s = 470, 240, 85
    body.append(rect(70, 96, 800, 320, "#ffffff", rx=12, stroke="#e2e8f0", sw=1))

    def P(x, y):
        return (ox + x * s, oy - y * s)

    for i in range(-4, 5):
        body.append(line(*P(i, -3.3), *P(i, 3.3), C["grid"], 1, opacity=0.7))
        body.append(line(*P(-4.4, i * 0.88), *P(4.4, i * 0.88), C["grid"], 1, opacity=0.7))
    body.append(line(*P(-4.6, 0), *P(4.6, 0), C["ink"], 1.3))
    body.append(line(*P(0, -3.4), *P(0, 3.4), C["ink"], 1.3))
    rng = random.Random(7)
    pts = []
    for _ in range(70):
        u = rng.gauss(0, 1)
        v = rng.gauss(0, 0.35)
        x = 1.6 * u + 0.55 * v
        y = 0.75 * u - 0.2 * v
        pts.append((x, y))
    for x, y in pts:
        body.append(circle(*P(x, y), 4.2, C["blue"], opacity=0.55))
    # principal axes (already known from generation: direction (1.6, .75))
    vx, vy = 1.6, 0.75
    n = math.hypot(vx, vy); ux, uy = vx / n, vy / n
    body.append(line(*P(-3.9 * ux, -3.9 * uy), *P(3.9 * ux, 3.9 * uy), C["violet"], 3, marker="arrV"))
    body.append(t(*P(2.1 * ux + 0.15, 2.1 * uy + 0.35), "PC₁ — the direction of most variance", 12.5, C["violet"], 700))
    body.append(line(*P(0.9 * (-uy), 0.9 * ux), *P(-0.9 * (-uy), -0.9 * ux), C["amber"], 2.5))
    body.append(t(*P(-1.25 * (-uy), -1.25 * ux), "PC₂ ⊥ PC₁", 12, "#b45309", 600))
    body.append(circle(*P(0, 0), 5, C["ink"]))
    body.append(t(*P(-4.2, -3.0), "1. centre the data at the mean  2. covariance  3. eigenvectors  4. project", 12.5, C["muted"], 500))
    (OUT / "ch05_pca_axes.svg").write_text(svg(w, h, "".join(body), "Chapter 05 — principal components of a correlated cloud"), encoding="utf-8")


# ---------------------------------------------------------------- chapter 06
def ch06():
    w, h = 960, 440
    body = [frame(w, h), header("06", "Tensors & Numerical Stability", "float is a leaky abstraction — shift before you exponentiate")]
    body.append(rect(70, 96, 380, 300, "#ffffff", rx=12, stroke="#e2e8f0", sw=1))
    body.append(t(92, 126, "softmax([2.0, 1.0, 0.1])", 15, C["ink"], 700))
    vals = [0.659, 0.242, 0.099]
    labs = ["2.0", "1.0", "0.1"]
    cols = [C["blue"], C["violet"], C["amber"]]
    for i, (v, lab, col) in enumerate(zip(vals, labs, cols)):
        x = 118 + i * 108
        hh = v * 240
        body.append(rect(x, 356 - hh, 62, hh, col, rx=7, opacity=0.9))
        body.append(t(x + 31, 374 - hh - 10, f"{v:.3f}", 12.5, C["ink"], 700, "middle"))
        body.append(t(x + 31, 378, lab, 12, C["muted"], 500, "middle"))
    body.append(t(260, 404, "the bars sum to 1", 12, C["muted"], 500, "middle"))
    body.append(rect(490, 96, 400, 300, "#ffffff", rx=12, stroke="#e2e8f0", sw=1))
    body.append(t(512, 126, "now try logits [1000, 999, 998]", 15, C["ink"], 700))
    body.append(rect(512, 150, 356, 70, "#fef2f2", rx=10, stroke="#fecaca", sw=1.2))
    body.append(t(530, 178, "naive:  e^{1000} → inf", 14, C["red"], 700))
    body.append(t(530, 202, "inf / inf → nan ; the whole batch is lost", 12, "#7f1d1d"))
    body.append(t(690, 244, "↓", 22, C["muted"], 700, "middle"))
    body.append(t(690, 264, "subtract max, then exp", 11.5, C["muted"], 500, "middle"))
    body.append(rect(512, 278, 356, 92, "#ecfdf5", rx=10, stroke="#a7f3d0", sw=1.2))
    body.append(t(530, 306, "stable:  e^{0} = 1, e^{−1}, e^{−2}", 13.5, "#065f46", 700))
    body.append(t(530, 330, "→ [0.665, 0.245, 0.090] — same probabilities", 12.5, "#064e3b"))
    body.append(t(530, 354, "softmax(z) = softmax(z − max(z))", 12, "#065f46", 600))
    body.append(t(86, 414, "dtype: float32 / float16 / bfloat16 — each has a sign bit, exponent bits and mantissa bits", 12, C["muted"]))
    (OUT / "ch06_softmax_overflow.svg").write_text(svg(w, h, "".join(body), "Chapter 06 — naive softmax overflows; max-subtraction fixes it"), encoding="utf-8")


# ---------------------------------------------------------------- chapter 07
def ch07():
    w, h = 960, 440
    body = [frame(w, h), header("07", "Norms, Statistics & Convexity", "one valley or many — the shape of the loss decides what training can promise")]

    def curve(panel_x, f, title, subtitle, col, markers, ymap=(-1.4, 2.6)):
        lo, hi = ymap
        parts = [rect(panel_x, 96, 380, 300, "#ffffff", rx=12, stroke="#e2e8f0", sw=1),
                 t(panel_x + 18, 126, title, 15, C["ink"], 700),
                 t(panel_x + 18, 146, subtitle, 11.5, C["muted"])]
        xs = [-2.3 + i * 4.6 / 160 for i in range(161)]
        pts = []
        for x in xs:
            y = f(x)
            py = 340 - (y - lo) / (hi - lo) * 200
            pts.append((panel_x + 190 + x * 76, py))
        parts.append(line(panel_x + 30, 340 - (0 - lo) / (hi - lo) * 200, panel_x + 350, 340 - (0 - lo) / (hi - lo) * 200,
                          C["grid"], 1.2, dash="4 4"))
        parts.append(polyline(pts, col, 3))
        for mx, lab, mcol in markers:
            my = 340 - (f(mx) - lo) / (hi - lo) * 200
            px = panel_x + 190 + mx * 76
            parts.append(line(px, my, px, 340 - (0 - lo) / (hi - lo) * 200, mcol, 1.2, dash="4 4"))
            parts.append(circle(px, my, 5, mcol))
            parts.append(t(px, my - 12, lab, 11.5, mcol, 700, "middle"))
        return parts

    body += curve(70, lambda x: x * x, "convex:  f(x) = x²", "one valley — any descent ends at the global minimum", C["blue"],
                  [(0, "global", C["blue"])], ymap=(-0.4, 5.6))
    body += curve(510, lambda x: 0.25 * x ** 4 - 0.55 * x ** 2 + 0.15 * x + 0.9,
                  "non-convex:  a wiggly loss", "many valleys — where you start decides where you stop", C["violet"],
                  [(-0.85, "local min", C["amber"]), (0.95, "global min", C["violet"])], ymap=(-0.1, 5.6))
    body.append(t(480, 420, "convex ⇔ second derivative ≥ 0 along every direction (Hessian ⪰ 0)", 12.5, C["muted"], 600, "middle"))
    body.append(rect(70 + 18, 372, 344, 1, "#e2e8f0"))
    (OUT / "ch07_convex_valley.svg").write_text(svg(w, h, "".join(body), "Chapter 07 — convex valley vs a non-convex landscape"), encoding="utf-8")


# ---------------------------------------------------------------- chapter 08
def ch08():
    w, h = 960, 460
    body = [frame(w, h), header("08", "Waves, Graphs & Random Walks", "Fourier turns a signal into its ingredients; a graph is the shape of a relationship")]
    # top: square wave partial sums
    body.append(rect(70, 92, 820, 160, "#ffffff", rx=12, stroke="#e2e8f0", sw=1))
    body.append(t(88, 118, "a square wave, built from 1, 3 and 9 sine terms", 12.5, C["ink"], 600))
    ox, oy = 90, 218
    for i in (1, 3, 9):
        pts = []
        for k in range(481):
            x = k / 480
            s = sum((4 / math.pi) * math.sin(2 * math.pi * (2 * m - 1) * x) / (2 * m - 1) for m in range(1, i + 1))
            pts.append((ox + x * 760, oy - s * 30))
        body.append(polyline(pts, {1: C["amber"], 3: C["violet"], 9: C["blue"]}[i], 1.8, opacity=0.9))
    body.append(line(760, 112, 786, 112, C["amber"], 2))
    body.append(t(792, 116, "1 term", 11.5, "#b45309", 600))
    body.append(line(846, 112, 872, 112, C["violet"], 2))
    body.append(t(878, 116, "3 terms", 11.5, C["violet"], 600))
    body.append(line(760, 130, 786, 130, C["blue"], 2))
    body.append(t(792, 134, "9 terms", 11.5, C["blue"], 600))
    # bottom-left: random walk
    body.append(rect(70, 268, 400, 160, "#ffffff", rx=12, stroke="#e2e8f0", sw=1))
    body.append(t(88, 294, "a random walk: position ~ √n away from the start", 12.5, C["ink"], 600))
    rng = random.Random(11)
    x = y = 0
    pts = [(x, y)]
    for _ in range(90):
        x += rng.choice((-1, 1)); y += rng.choice((-1, 1))
        pts.append((x, y))
    mnx = min(p[0] for p in pts); mxx = max(p[0] for p in pts)
    mny = min(p[1] for p in pts); mxy = max(p[1] for p in pts)
    span = max(mxx - mnx, mxy - mny) or 1
    S = 110
    wx = 270 - (mxx - mnx) / 2 * S / span * 2 + 0
    wy = 350
    def W(px, py):
        return (270 + (px - (mnx + mxx) / 2) * S / span, 352 - (py - (mny + mxy) / 2) * S / span)
    body.append(polyline([W(*p) for p in pts], C["green"], 2))
    body.append(circle(*W(*pts[0]), 4.5, C["red"]))
    body.append(circle(*W(*pts[-1]), 4.5, C["green"]))
    # bottom-right: graph with BFS layers
    body.append(rect(500, 268, 390, 160, "#ffffff", rx=12, stroke="#e2e8f0", sw=1))
    body.append(t(518, 294, "BFS: the shortest number of edges from a start node", 12.5, C["ink"], 600))
    nodes = {"A": (560, 342), "B": (628, 318), "C": (636, 394), "D": (706, 346), "E": (760, 408), "F": (790, 322), "G": (852, 372)}
    edges = [("A", "B"), ("A", "C"), ("B", "D"), ("C", "D"), ("C", "E"), ("D", "F"), ("E", "G"), ("F", "G"), ("B", "C")]
    for a, b in edges:
        body.append(line(*nodes[a], *nodes[b], C["line"], 2))
    layer = {"A": 0, "B": 1, "C": 1, "D": 2, "E": 2, "F": 3, "G": 3}
    cols = [C["ink"], C["blue"], C["violet"], C["green"]]
    for nm, (nx, ny) in nodes.items():
        body.append(circle(nx, ny, 15, "#ffffff", cols[layer[nm]], 2.4))
        body.append(t(nx, ny + 5, nm, 13, cols[layer[nm]], 700, "middle"))
    (OUT / "ch08_fourier_walk.svg").write_text(svg(w, h, "".join(body), "Chapter 08 — Fourier synthesis, a random walk and BFS layers"), encoding="utf-8")


# ---------------------------------------------------------------- cover
def cover():
    w, h = 1200, 630
    body = [
        '<rect width="1200" height="630" fill="#0b1220"/>',
        '<defs><radialGradient id="glow" cx="0.8" cy="0.15" r="0.9"><stop offset="0" stop-color="#2563eb" stop-opacity="0.55"/>'
        '<stop offset="1" stop-color="#0b1220" stop-opacity="0"/></radialGradient>'
        '<linearGradient id="line" x1="0" x2="1"><stop offset="0" stop-color="#22d3ee"/><stop offset="1" stop-color="#a78bfa"/></linearGradient></defs>',
        '<rect width="1200" height="630" fill="url(#glow)"/>',
    ]
    for i in range(-6, 18):
        body.append(f'<line x1="{i*80}" y1="0" x2="{i*80-260}" y2="630" stroke="#1e293b" stroke-width="1" opacity="0.75"/>')
        body.append(f'<line x1="0" y1="{i*56}" x2="1200" y2="{i*56-220}" stroke="#1e293b" stroke-width="1" opacity="0.55"/>')
    body.append('<path d="M 720 470 C 820 220 980 160 1180 250" stroke="url(#line)" stroke-width="5" fill="none"/>')
    body.append('<path d="M 700 540 C 830 420 1010 380 1200 430" stroke="#22d3ee" stroke-width="2.5" fill="none" opacity="0.65"/>')
    for k in range(16):
        body.append(f'<circle cx="{760 + k*27}" cy="{300 + 80*((k%5)-2)/5 - 10*math.sin(k)}" r="4" fill="#a78bfa" opacity="0.8"/>')
    body.append('<text x="80" y="150" font-family="\'Inter\',Helvetica,Arial,sans-serif" font-size="15" letter-spacing="4" fill="#93c5fd" font-weight="600">PHASE 01 · MATH FOUNDATIONS</text>')
    body.append('<text x="80" y="245" font-family="\'Inter\',Helvetica,Arial,sans-serif" font-size="74" fill="#f8fafc" font-weight="800">The Math</text>')
    body.append('<text x="80" y="330" font-family="\'Inter\',Helvetica,Arial,sans-serif" font-size="74" fill="#f8fafc" font-weight="800">Behind AI</text>')
    body.append('<text x="80" y="392" font-family="\'Inter\',Helvetica,Arial,sans-serif" font-size="24" fill="#cbd5e1">ကိန်းများမှ ဉာဏ်ရည်တုသို့ — 8 acts, 22 ideas, history &amp; code</text>')
    body.append('<text x="80" y="545" font-family="\'Inter\',Helvetica,Arial,sans-serif" font-size="18" fill="#94a3b8">vectors · calculus · probability · information · eigenvalues · floats · convexity · waves</text>')
    body.append('<text x="80" y="580" font-family="\'Inter\',Helvetica,Arial,sans-serif" font-size="14" fill="#64748b">Burmese edition · adapted from aiengineeringfromscratch.com Phase 01 · MIT</text>')
    (OUT / "cover.svg").write_text(svg(w, h, "".join(body), "The Math Behind AI — cover"), encoding="utf-8")


if __name__ == "__main__":
    ch00(); ch01(); ch01_det_area(); ch02(); ch03(); ch04(); ch05(); ch06(); ch07(); ch08(); cover()
    print("wrote:", ", ".join(sorted(p.name for p in OUT.glob("*.svg"))))
