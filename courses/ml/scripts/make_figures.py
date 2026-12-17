#!/usr/bin/env python3
"""Generate the ML course's own SVG plates and the cover.

Every figure is drawn here from data/math (no third-party art): the course
ships this script so a reader can change a label or a colour and rebuild.

    python3 scripts/make_figures.py
"""
from __future__ import annotations

import math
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
        f'<filter id="sh" x="-20%" y="-20%" width="140%" height="140%"><feDropShadow dx="0" dy="2" stdDeviation="3" flood-color="#0f172a" flood-opacity="0.08"/></filter>'
        f'</defs>'
        f'<rect width="{w}" height="{h}" rx="18" fill="url(#bg)"/>'
        f'{body}</svg>'
    )


def t(x: float, y: float, s: str, size: float = 14, fill=None, weight: int = 400, anchor: str = "start", opacity: float = 1.0):
    return (f'<text x="{x:.1f}" y="{y:.1f}" font-size="{size}" fill="{fill or C["ink"]}" font-weight="{weight}" '
            f'text-anchor="{anchor}" opacity="{opacity}">{escape(s)}</text>')


def line(x1: float, y1: float, x2: float, y2: float, stroke=None, width: float = 1.5, dash=None, opacity: float = 1.0, marker=None):
    d = f' stroke-dasharray="{dash}"' if dash else ""
    m = f' marker-end="url(#{marker})"' if marker else ""
    return (f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{stroke or C["line"]}" '
            f'stroke-width="{width}" opacity="{opacity}"{d}{m}/>')


def circle(cx: float, cy: float, r: float, fill: str, stroke: str = "none", sw: float = 0, opacity: float = 1.0):
    return f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{r:.1f}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}" opacity="{opacity}"/>'


def rect(x: float, y: float, w: float, h: float, fill: str, rx: float = 10, stroke: str = "none", sw: float = 0, opacity: float = 1.0, filt: bool = False):
    f = ' filter="url(#sh)"' if filt else ""
    return (f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" rx="{rx}" fill="{fill}" '
            f'stroke="{stroke}" stroke-width="{sw}" opacity="{opacity}"{f}/>')


def polyline(pts, stroke: str, width: float = 2.5, dash=None, opacity: float = 1.0):
    d = " ".join(f"{x:.1f},{y:.1f}" for x, y in pts)
    da = f' stroke-dasharray="{dash}"' if dash else ""
    return (f'<polyline points="{d}" fill="none" stroke="{stroke}" stroke-width="{width}" '
            f'stroke-linejoin="round" stroke-linecap="round" opacity="{opacity}"{da}/>')


def polygon(pts, fill: str, opacity: float = 1.0, stroke: str = "none", sw: float = 0):
    d = " ".join(f"{x:.1f},{y:.1f}" for x, y in pts)
    return f'<polygon points="{d}" fill="{fill}" opacity="{opacity}" stroke="{stroke}" stroke-width="{sw}"/>'


def header(num: str, title: str, tag: str, w: int = 960):
    return (
        rect(28, 24, 52, 30, C["blue"], rx=8)
        + t(54, 44, num, 15, "#ffffff", 700, "middle")
        + t(94, 41, title, 21, C["ink"], 700)
        + t(94, 62, tag, 13, C["muted"], 400)
        + rect(w - 150, 30, 122, 24, "#e2e8f4", rx=12)
        + t(w - 89, 46, "ML Fundamentals", 10.5, C["navy"], 600, "middle")
    )


def frame(w=960, h=440):
    return rect(16, 16, w - 32, h - 32, C["card"], rx=16, stroke="#e2e8f0", sw=1)


class Plot:
    """Small axes helper: data coords -> svg coords inside a box."""

    def __init__(self, x, y, w, h, xlim, ylim, xlabel="", ylabel=""):
        self.x, self.y, self.w, self.h = x, y, w, h
        self.x0, self.x1 = xlim
        self.y0, self.y1 = ylim
        self.body = ""
        self.body += line(x, y + h, x + w, y + h, C["muted"], 1.5)
        self.body += line(x, y, x, y + h, C["muted"], 1.5)
        for i in range(5):
            gx = x + w * i / 4
            self.body += line(gx, y, gx, y + h, C["grid"], 1, dash="2 4", opacity=0.7)
            gy = y + h * i / 4
            self.body += line(x, gy, x + w, gy, C["grid"], 1, dash="2 4", opacity=0.7)
        if xlabel:
            self.body += t(x + w / 2, y + h + 26, xlabel, 12, C["muted"], 500, "middle")
        if ylabel:
            self.body += t(x - 10, y - 8, ylabel, 12, C["muted"], 500)

    def px(self, dx):
        return self.x + (dx - self.x0) / (self.x1 - self.x0) * self.w

    def py(self, dy):
        return self.y + self.h - (dy - self.y0) / (self.y1 - self.y0) * self.h

    def pt(self, dx, dy, r=4.5, fill=None, stroke="none", sw=0, opacity=1.0):
        self.body += circle(self.px(dx), self.py(dy), r, fill or C["blue"], stroke, sw, opacity)

    def curve(self, f, n=80, stroke=None, width=2.5, dash=None):
        pts = []
        for i in range(n + 1):
            dx = self.x0 + (self.x1 - self.x0) * i / n
            pts.append((self.px(dx), self.py(f(dx))))
        self.body += polyline(pts, stroke or C["blue"], width, dash)

    def seg(self, dx1, dy1, dx2, dy2, stroke=None, width=2, dash=None, marker=None, opacity=1.0):
        self.body += line(self.px(dx1), self.py(dy1), self.px(dx2), self.py(dy2), stroke, width, dash, opacity=opacity, marker=marker)


def box(x: float, y: float, w: float, h: float, label: str, sub: str = "", fill=None, stroke=None):
    b = rect(x, y, w, h, fill or "#eff6ff", rx=10, stroke=stroke or C["blue"], sw=1.5, filt=True)
    b += t(x + w / 2, y + (h / 2 if not sub else h / 2 - 4), label, 13.5, C["ink"], 600, "middle")
    if sub:
        b += t(x + w / 2, y + h / 2 + 14, sub, 11, C["muted"], 400, "middle")
    return b


def arrow(x1: float, y1: float, x2: float, y2: float, stroke=None):
    return line(x1, y1, x2, y2, stroke or C["muted"], 1.8, marker="arr")


def save(name: str, body: list, title: str, w: int = 960, h: int = 440):
    (OUT / name).write_text(svg(w, h, "".join(body), title))
    print("wrote", name)


# ---------------------------------------------------------------- cover
def cover():
    w, h = 960, 460
    b = [frame(w, h)]
    b.append(rect(28, 24, 52, 30, C["violet"], rx=8))
    b.append(t(54, 44, "ML", 14, "#ffffff", 700, "middle"))
    b.append(t(94, 45, "ML Fundamentals: From Scratch to Production", 24, C["ink"], 700))
    b.append(t(94, 70, "Classical algorithms, honest evaluation, production discipline — 21 modules, 84 exercises", 13, C["muted"]))
    stages = [
        ("Fundamentals", "01", C["blue"]),
        ("Classical algorithms", "02–09", C["violet"]),
        ("Data quality", "10–11, 15–16", C["amber"]),
        ("Evaluation & tuning", "12–14, 17", C["green"]),
        ("Production", "18–21", C["pink"]),
    ]
    x = 48
    for label, rng, col in stages:
        b.append(rect(x, 130, 160, 84, "#ffffff", rx=12, stroke=col, sw=2, filt=True))
        b.append(t(x + 80, 162, label, 13.5, C["ink"], 700, "middle"))
        b.append(t(x + 80, 186, rng, 12, col, 600, "middle"))
        if x < 700:
            b.append(arrow(x + 162, 172, x + 186, 172))
        x += 186
    b.append(t(48, 268, "Every algorithm is implemented from zero with standard-library Python:", 14, C["ink"], 600))
    items = ["gradient descent", "Gini split", "kernel trick", "EM", "PSI drift", "point-in-time join"]
    x = 48
    for it in items:
        wd = 14 + len(it) * 7.4
        b.append(rect(x, 288, wd, 30, "#eef2ff", rx=15))
        b.append(t(x + wd / 2, 308, it, 12, C["navy"], 600, "middle"))
        x += wd + 14
    b.append(t(48, 366, "Source: aiengineeringfromscratch.com — Phase 02: ML Fundamentals (MIT).", 12.5, C["muted"]))
    b.append(t(48, 388, "Burmese edition — formal register, run-verified labs, vocabulary + quiz per module.", 12.5, C["muted"]))
    save("cover.svg", b, "ML Fundamentals course cover", w, h)


# ---------------------------------------------------------------- ch01
def ch01():
    b = [frame(), header("01", "What Is Machine Learning", "rules vs learned models — nearest centroid on toy data")]
    p = Plot(70, 100, 380, 260, (0, 10), (0, 10), "feature x1", "feature x2")
    rng = random.Random(7)
    a = [(rng.gauss(3, 0.8), rng.gauss(3, 0.8)) for _ in range(14)]
    c = [(rng.gauss(7, 0.8), rng.gauss(7, 0.8)) for _ in range(14)]
    for x, y in a:
        p.pt(x, y, 4.5, C["blue"])
    for x, y in c:
        p.pt(x, y, 4.5, C["amber"])
    ca = (sum(x for x, _ in a) / len(a), sum(y for _, y in a) / len(a))
    cc = (sum(x for x, _ in c) / len(c), sum(y for _, y in c) / len(c))
    p.pt(*ca, 8, C["navy"], "#ffffff", 2)
    p.pt(*cc, 8, C["red"], "#ffffff", 2)
    p.seg(0, 10, 10, 0, C["muted"], 1.5, dash="5 4")
    p.body += t(p.px(ca[0]) + 12, p.py(ca[1]) - 8, "centroid A", 11, C["navy"], 600)
    p.body += t(p.px(cc[0]) + 12, p.py(cc[1]) - 8, "centroid B", 11, C["red"], 600)
    b.append(p.body)
    b.append(box(520, 110, 380, 64, "Rules: if x1 > 5 then B", "hand-written, brittle", "#fef2f2", C["red"]))
    b.append(box(520, 196, 380, 64, "Learned: nearest centroid", "data decides the boundary", "#eff6ff", C["blue"]))
    b.append(arrow(710, 174, 710, 196))
    b.append(t(520, 300, "train / test split — the test set must never", 13, C["ink"], 600))
    b.append(t(520, 320, "influence the learned centroids (leakage).", 13, C["ink"], 600))
    b.append(t(520, 352, "1-NN: train accuracy 1.0, test accuracy drops", 12.5, C["muted"]))
    b.append(t(520, 370, "on noise — the first taste of overfitting.", 12.5, C["muted"]))
    save("ch01_ml_paradigms.svg", b, "Nearest centroid classifier and learning paradigms")


# ---------------------------------------------------------------- ch02
def ch02():
    b = [frame(), header("02", "Linear Regression", "MSE, gradient descent, normal equation, ridge, R²")]
    p = Plot(70, 100, 400, 260, (0, 10), (0, 24), "x", "y")
    rng = random.Random(42)
    pts = [(i * 0.9 + 0.5, 2 * (i * 0.9 + 0.5) + 1 + rng.gauss(0, 1.1)) for i in range(10)]
    for x, y in pts:
        p.pt(x, y, 4.5, C["blue"])
    p.seg(0, 1, 10, 21, C["red"], 2.5)
    for x, y in pts[:6]:
        p.seg(x, y, x, 2 * x + 1, C["muted"], 1.2, dash="3 3")
    p.body += t(p.px(6.4), p.py(2 * 6.4 + 1) - 12, "y = wx + b", 13, C["red"], 700)
    b.append(p.body)
    b.append(t(540, 120, "loss  L(w,b) = (1/n) Σ (yᵢ − ŷᵢ)²", 14, C["ink"], 600))
    b.append(t(540, 148, "update  w ← w − η ∂L/∂w", 14, C["blue"], 600))
    b.append(t(540, 170, "        b ← b − η ∂L/∂b", 14, C["blue"], 600))
    q = Plot(540, 200, 340, 150, (0, 60), (0, 40), "step", "MSE")
    q.curve(lambda s: 34 * math.exp(-s / 12) + 1.2, stroke=C["violet"])
    b.append(q.body)
    b.append(t(540, 388, "dashed lines = residuals; ridge shrinks w when λ grows", 12, C["muted"]))
    save("ch02_regression_line.svg", b, "Linear regression fit and gradient descent loss curve")


# ---------------------------------------------------------------- ch03
def ch03():
    b = [frame(), header("03", "Logistic Regression", "sigmoid, binary cross-entropy, decision boundary")]
    p = Plot(70, 100, 400, 260, (-6, 6), (-0.05, 1.05), "z = w·x + b", "P(y=1)")
    p.curve(lambda z: 1 / (1 + math.exp(-z)), stroke=C["blue"], width=3)
    p.seg(-6, 0.5, 6, 0.5, C["muted"], 1.2, dash="4 4")
    p.seg(0, 0, 0, 1, C["muted"], 1.2, dash="4 4")
    p.pt(0, 0.5, 6, C["red"], "#ffffff", 2)
    p.body += t(p.px(0) + 10, p.py(0.5) - 10, "threshold 0.5", 12, C["red"], 600)
    p.body += t(p.px(3.2), p.py(0.93), "σ(z) = 1 / (1 + e⁻ᶻ)", 13, C["blue"], 700)
    b.append(p.body)
    b.append(t(540, 120, "BCE = −[y log p + (1−y) log(1−p)]", 14, C["ink"], 600))
    b.append(t(540, 150, "p = 0.5  →  loss = ln 2 ≈ 0.693", 13, C["muted"]))
    q = Plot(540, 190, 340, 160, (0.01, 0.99), (0, 4.5), "p", "loss")
    q.curve(lambda pp: -math.log(pp), stroke=C["red"])
    q.curve(lambda pp: -math.log(1 - pp), stroke=C["blue"])
    b.append(q.body)
    b.append(t(540, 388, "red: y=1 loss  ·  blue: y=0 loss — confident errors are punished hard", 11.5, C["muted"]))
    save("ch03_sigmoid.svg", b, "Sigmoid function and binary cross-entropy loss")


# ---------------------------------------------------------------- ch04
def ch04():
    b = [frame(), header("04", "KNN and Distances", "k nearest neighbors vote — scaling changes the answer")]
    p = Plot(70, 100, 400, 260, (0, 10), (0, 10), "x1", "x2")
    rng = random.Random(3)
    a = [(rng.gauss(3, 0.9), rng.gauss(3, 0.9)) for _ in range(10)]
    c = [(rng.gauss(7, 0.9), rng.gauss(6.5, 0.9)) for _ in range(10)]
    for x, y in a:
        p.pt(x, y, 4.5, C["blue"])
    for x, y in c:
        p.pt(x, y, 4.5, C["amber"])
    qx, qy = 5.0, 4.6
    allpts = [(x, y, "A") for x, y in a] + [(x, y, "B") for x, y in c]
    allpts.sort(key=lambda r: math.dist((r[0], r[1]), (qx, qy)))
    p.body += circle(p.px(qx), p.py(qy), 62, "none", C["violet"], 2, 0.8)
    for x, y, cls in allpts[:3]:
        p.seg(qx, qy, x, y, C["violet"], 1.6, dash="3 3")
    p.pt(qx, qy, 7, C["red"], "#ffffff", 2)
    p.body += t(p.px(qx) + 12, p.py(qy) + 4, "query (k=3)", 12, C["red"], 700)
    b.append(p.body)
    b.append(box(520, 110, 380, 58, "Euclidean  √Σ(xᵢ−zᵢ)²", "sensitive to feature scale", "#eff6ff", C["blue"]))
    b.append(box(520, 184, 380, 58, "Manhattan  Σ|xᵢ−zᵢ|", "robust to outliers", "#f5f3ff", C["violet"]))
    b.append(box(520, 258, 380, 58, "Chebyshev  max|xᵢ−zᵢ|", "grid / king moves", "#fffbeb", C["amber"]))
    b.append(t(520, 352, "Unscaled units (kg vs mm) let one feature", 12.5, C["ink"], 600))
    b.append(t(520, 372, "dominate the distance — standardize first.", 12.5, C["ink"], 600))
    save("ch04_knn_neighbors.svg", b, "K-nearest neighbors query with three distance metrics")


# ---------------------------------------------------------------- ch05
def ch05():
    b = [frame(), header("05", "Naive Bayes", "prior × likelihood → posterior, Laplace smoothing, log-space")]
    b.append(box(70, 110, 240, 70, "P(spam) = 0.4", "prior", "#eff6ff", C["blue"]))
    b.append(box(370, 110, 240, 70, "P(word|spam)", "likelihood per class", "#f5f3ff", C["violet"]))
    b.append(box(670, 110, 230, 70, "P(spam|word)", "posterior", "#ecfdf5", C["green"]))
    b.append(arrow(310, 145, 370, 145))
    b.append(arrow(610, 145, 670, 145))
    b.append(t(70, 226, "P(A|B) = P(B|A) · P(A) / P(B)", 16, C["ink"], 700))
    rows = [("free", 0.7, 0.1), ("meeting", 0.1, 0.6), ("win", 0.6, 0.05)]
    y = 260
    b.append(t(70, y - 8, "word", 12, C["muted"], 600))
    b.append(t(220, y - 8, "P(word|spam)", 12, C["red"], 600))
    b.append(t(400, y - 8, "P(word|ham)", 12, C["blue"], 600))
    for word, ps, ph in rows:
        b.append(t(70, y + 16, word, 13, C["ink"], 600))
        b.append(rect(220, y + 4, ps * 200, 14, C["red"], rx=4, opacity=0.8))
        b.append(t(220 + ps * 200 + 8, y + 16, f"{ps:.2f}", 11.5, C["muted"]))
        b.append(rect(400, y + 4, ph * 200, 14, C["blue"], rx=4, opacity=0.8))
        b.append(t(400 + ph * 200 + 8, y + 16, f"{ph:.2f}", 11.5, C["muted"]))
        y += 30
    b.append(t(640, 268, "naive assumption:", 13, C["ink"], 700))
    b.append(t(640, 290, "words independent given class", 12.5, C["muted"]))
    b.append(t(640, 322, "Laplace: (count + 1) / (N + V)", 12.5, C["muted"]))
    b.append(t(640, 344, "log-space: Σ log p — no underflow", 12.5, C["muted"]))
    save("ch05_bayes_spam.svg", b, "Bayes rule applied to spam classification")


# ---------------------------------------------------------------- ch06
def ch06():
    b = [frame(), header("06", "Decision Trees", "Gini / entropy, best split, stopping, random forest")]
    b.append(box(380, 100, 220, 58, "x1 ≤ 5.0 ?", "Gini 0.50 → 0.09", "#eff6ff", C["blue"]))
    b.append(box(150, 210, 200, 58, "leaf: class A", "Gini 0.0 · n=12", "#ecfdf5", C["green"]))
    b.append(box(620, 210, 200, 58, "x2 ≤ 3.0 ?", "Gini 0.32", "#f5f3ff", C["violet"]))
    b.append(box(520, 320, 170, 52, "leaf: B", "n=8", "#fffbeb", C["amber"]))
    b.append(box(720, 320, 170, 52, "leaf: A", "n=3", "#ecfdf5", C["green"]))
    b.append(arrow(430, 158, 260, 210))
    b.append(arrow(550, 158, 700, 210))
    b.append(arrow(670, 268, 610, 320))
    b.append(arrow(760, 268, 800, 320))
    b.append(t(300, 190, "yes", 12, C["muted"], 600))
    b.append(t(640, 190, "no", 12, C["muted"], 600))
    b.append(t(70, 120, "Gini = 1 − Σ pₖ²", 14, C["ink"], 700))
    b.append(t(70, 146, "entropy = −Σ pₖ log₂ pₖ", 13, C["muted"]))
    b.append(t(70, 300, "Random forest:", 13.5, C["ink"], 700))
    b.append(t(70, 322, "bootstrap rows +", 12.5, C["muted"]))
    b.append(t(70, 342, "random feature subset", 12.5, C["muted"]))
    b.append(t(70, 362, "→ majority vote", 12.5, C["muted"]))
    save("ch06_tree_split.svg", b, "Decision tree splits with Gini impurity")


# ---------------------------------------------------------------- ch07
def ch07():
    b = [frame(), header("07", "Support Vector Machines", "maximum margin, hinge loss, C, kernel trick")]
    p = Plot(70, 100, 420, 260, (0, 10), (0, 10), "x1", "x2")
    rng = random.Random(11)
    a = [(rng.gauss(2.6, 0.7), rng.gauss(3.0, 0.7)) for _ in range(10)]
    c = [(rng.gauss(7.2, 0.7), rng.gauss(7.0, 0.7)) for _ in range(10)]
    for x, y in a:
        p.pt(x, y, 4.5, C["blue"])
    for x, y in c:
        p.pt(x, y, 4.5, C["amber"])
    # boundary x1+x2=10 with margin band x1+x2 in [8.6, 11.4]
    p.seg(0, 10, 10, 0, C["red"], 2.5)
    p.seg(0, 8.6, 8.6, 0, C["muted"], 1.3, dash="4 4")
    p.seg(1.4, 10, 10, 1.4, C["muted"], 1.3, dash="4 4")
    for x, y in a:
        if abs(x + y - 8.6) < 0.9:
            p.body += circle(p.px(x), p.py(y), 8, "none", C["red"], 2)
    for x, y in c:
        if abs(x + y - 11.4) < 0.9:
            p.body += circle(p.px(x), p.py(y), 8, "none", C["red"], 2)
    b.append(p.body)
    b.append(t(540, 120, "maximize margin 2/‖w‖", 14.5, C["ink"], 700))
    b.append(t(540, 148, "hinge: max(0, 1 − yᵢ(w·xᵢ+b))", 13, C["muted"]))
    b.append(t(540, 176, "C small → wide margin, more errors", 12.5, C["muted"]))
    b.append(t(540, 196, "C large → narrow margin, fewer errors", 12.5, C["muted"]))
    b.append(box(540, 230, 350, 64, "kernel trick", "K(x,z) = (x·z + 1)² — no explicit map", "#f5f3ff", C["violet"]))
    b.append(t(540, 330, "red circles = support vectors:", 12.5, C["ink"], 600))
    b.append(t(540, 350, "only they define the boundary.", 12.5, C["ink"], 600))
    save("ch07_svm_margin.svg", b, "SVM maximum margin with support vectors")


# ---------------------------------------------------------------- ch08
def ch08():
    b = [frame(), header("08", "Ensemble Methods", "bagging, AdaBoost, gradient boosting, voting")]
    models = [("tree 1", "bootstrap sample 1"), ("tree 2", "bootstrap sample 2"), ("tree 3", "bootstrap sample 3")]
    y = 110
    for name, sub in models:
        b.append(box(70, y, 220, 56, name, sub, "#eff6ff", C["blue"]))
        b.append(arrow(290, y + 28, 420, 200))
        y += 76
    b.append(box(420, 172, 200, 60, "majority vote", "hard / soft voting", "#ecfdf5", C["green"]))
    b.append(arrow(620, 202, 700, 202))
    b.append(box(700, 172, 200, 60, "prediction", "variance ↓", "#fffbeb", C["amber"]))
    b.append(t(70, 366, "Bagging: parallel, reduces variance", 12.5, C["muted"]))
    b.append(t(380, 366, "AdaBoost: reweight errors", 12.5, C["muted"]))
    b.append(t(660, 366, "Boosting: fit residuals", 12.5, C["muted"]))
    b.append(t(70, 392, "Weak learners (stumps) + sequential correction = strong learner.", 13, C["ink"], 600))
    save("ch08_ensemble_votes.svg", b, "Bagging ensemble with majority voting")


# ---------------------------------------------------------------- ch09
def ch09():
    b = [frame(), header("09", "Unsupervised Learning", "k-means, DBSCAN, GMM/EM, silhouette")]
    p = Plot(70, 100, 420, 260, (0, 10), (0, 10), "x1", "x2")
    rng = random.Random(5)
    groups = [((2.5, 3), C["blue"]), ((7, 7.5), C["amber"]), ((7.5, 2.5), C["green"])]
    cents = []
    for (cx, cy), col in groups:
        pts = [(rng.gauss(cx, 0.65), rng.gauss(cy, 0.65)) for _ in range(12)]
        for x, y in pts:
            p.pt(x, y, 4, col, opacity=0.85)
        mx, my = sum(x for x, _ in pts) / len(pts), sum(y for _, y in pts) / len(pts)
        cents.append((mx, my))
        p.pt(mx, my, 8, C["red"], "#ffffff", 2.5)
    b.append(p.body)
    b.append(t(540, 120, "Lloyd's algorithm:", 14, C["ink"], 700))
    b.append(box(540, 138, 350, 44, "1. assign to nearest centroid", "", "#eff6ff", C["blue"]))
    b.append(box(540, 194, 350, 44, "2. recompute centroids", "", "#f5f3ff", C["violet"]))
    b.append(arrow(715, 182, 715, 194))
    b.append(t(540, 268, "inertia decreases every iteration", 12.5, C["muted"]))
    b.append(t(540, 296, "DBSCAN: core / border / noise (−1)", 12.5, C["muted"]))
    b.append(t(540, 318, "GMM: soft membership via EM", 12.5, C["muted"]))
    b.append(t(540, 346, "silhouette s = (b − a) / max(a,b)", 13, C["ink"], 600))
    b.append(t(540, 372, "red rings = converged centroids", 12, C["muted"]))
    save("ch09_kmeans_clusters.svg", b, "K-means clustering with three converged centroids")


# ---------------------------------------------------------------- ch10
def ch10():
    b = [frame(), header("10", "Feature Engineering", "scaling, encoding, text features, leakage-safe imputation")]
    p = Plot(70, 110, 380, 230, (0, 5), (0, 1000), "feature", "raw value")
    vals = [("age", 34), ("income", 950), ("rooms", 4)]
    x = 0.6
    for name, v in vals:
        p.body += rect(p.px(x), p.py(v), 52, p.py(0) - p.py(v), C["blue"], rx=4, opacity=0.85)
        p.body += t(p.px(x) + 26, p.py(v) - 8, str(v), 11.5, C["ink"], 600, "middle")
        p.body += t(p.px(x) + 26, p.py(0) + 18, name, 11.5, C["muted"], 500, "middle")
        x += 1.5
    b.append(p.body)
    q = Plot(530, 110, 360, 230, (0, 5), (-2.2, 2.2), "feature", "z-score")
    zs = [("age", -0.6), ("income", 1.8), ("rooms", -1.2)]
    x = 0.6
    for name, z in zs:
        y0, y1 = q.py(0), q.py(z)
        q.body += rect(q.px(x), min(y0, y1), 52, abs(y1 - y0), C["green"] if z >= 0 else C["amber"], rx=4, opacity=0.85)
        q.body += t(q.px(x) + 26, min(y0, y1) - 8, f"{z:+.1f}", 11.5, C["ink"], 600, "middle")
        q.body += t(q.px(x) + 26, q.py(-2.2) + 18, name, 11.5, C["muted"], 500, "middle")
        x += 1.5
    q.seg(0, 0, 5, 0, C["muted"], 1.2)
    b.append(q.body)
    b.append(arrow(460, 225, 520, 225))
    b.append(t(465, 210, "z = (x−μ)/σ", 12, C["violet"], 700))
    b.append(t(70, 392, "μ, σ from TRAIN only — imputing with full-data statistics leaks the test set.", 13, C["red"], 600))
    save("ch10_feature_scaling.svg", b, "Raw features versus standardized z-scores")


# ---------------------------------------------------------------- ch11
def ch11():
    b = [frame(), header("11", "Feature Selection", "variance, mutual information, RFE, permutation importance")]
    feats = [("income", 0.31, C["blue"]), ("rooms", 0.22, C["blue"]), ("age", 0.09, C["violet"]),
             ("zip_code", 0.04, C["muted"]), ("random_noise", 0.005, C["red"])]
    y = 120
    b.append(t(70, y - 10, "permutation importance (accuracy drop when shuffled)", 13.5, C["ink"], 700))
    for name, imp, col in feats:
        b.append(t(70, y + 20, name, 13, C["ink"], 600))
        b.append(rect(240, y + 6, imp * 1300, 18, col, rx=5, opacity=0.85))
        b.append(t(240 + imp * 1300 + 10, y + 20, f"{imp:.3f}", 12, C["muted"]))
        y += 42
    b.append(box(660, 130, 240, 66, "filter", "variance / MI — fast, model-free", "#eff6ff", C["blue"]))
    b.append(box(660, 212, 240, 66, "wrapper", "RFE — uses the model, costly", "#f5f3ff", C["violet"]))
    b.append(box(660, 294, 240, 66, "embedded", "L1 / tree importance — in-training", "#ecfdf5", C["green"]))
    b.append(t(70, 392, "noise feature importance ≈ 0 — shuffle it and nothing changes.", 13, C["ink"], 600))
    save("ch11_feature_importance.svg", b, "Permutation importance bar chart and selection families")


# ---------------------------------------------------------------- ch12
def ch12():
    b = [frame(), header("12", "Model Evaluation", "k-fold, confusion matrix, ROC/AUC, regression metrics")]
    p = Plot(70, 100, 360, 260, (0, 1), (0, 1), "false positive rate", "true positive rate")
    pts = [(0, 0), (0.05, 0.45), (0.12, 0.7), (0.3, 0.88), (0.6, 0.97), (1, 1)]
    p.body += polygon([(p.px(0), p.py(0))] + [(p.px(x), p.py(y)) for x, y in pts] + [(p.px(1), p.py(0))], C["blue"], 0.12)
    p.body += polyline([(p.px(x), p.py(y)) for x, y in pts], C["blue"], 3)
    p.seg(0, 0, 1, 1, C["muted"], 1.4, dash="5 4")
    p.body += t(p.px(0.42), p.py(0.62), "AUC = 0.91", 14, C["blue"], 700)
    b.append(p.body)
    b.append(t(500, 116, "confusion matrix", 13.5, C["ink"], 700))
    cells = [("TP 45", "#ecfdf5", C["green"]), ("FP 5", "#fef2f2", C["red"]),
             ("FN 8", "#fffbeb", C["amber"]), ("TN 42", "#eff6ff", C["blue"])]
    pos = [(500, 130), (610, 130), (500, 190), (610, 190)]
    for (label, fill, stroke), (x, y) in zip(cells, pos):
        b.append(rect(x, y, 100, 52, fill, rx=8, stroke=stroke, sw=1.5))
        b.append(t(x + 50, y + 32, label, 13.5, C["ink"], 700, "middle"))
    b.append(t(740, 150, "precision = TP/(TP+FP)", 12.5, C["muted"]))
    b.append(t(740, 172, "recall = TP/(TP+FN)", 12.5, C["muted"]))
    b.append(t(740, 194, "F1 = 2PR/(P+R)", 12.5, C["muted"]))
    b.append(t(500, 286, "k-fold: every point is tested exactly once", 13, C["ink"], 600))
    folds = 5
    for i in range(folds):
        for j in range(folds):
            col = C["amber"] if j == i else "#e2e8f0"
            b.append(rect(500 + j * 44, 300 + i * 16, 40, 12, col, rx=3))
    b.append(t(740, 330, "amber = test fold", 11.5, C["muted"]))
    b.append(t(740, 350, "gray = train folds", 11.5, C["muted"]))
    save("ch12_roc_curve.svg", b, "ROC curve with AUC and confusion matrix")


# ---------------------------------------------------------------- ch13
def ch13():
    b = [frame(), header("13", "Bias–Variance", "decomposition, complexity, regularization, learning curves")]
    p = Plot(70, 100, 430, 260, (0, 10), (0, 10), "model complexity", "error")
    p.curve(lambda c: 8.5 * math.exp(-c / 2.2) + 0.6, stroke=C["blue"])
    p.curve(lambda c: 0.5 + 0.09 * (c - 4.2) ** 2 + (0.9 if c < 3 else 0), stroke=C["red"])
    p.body += t(p.px(1.0), p.py(6.4), "train error", 12.5, C["blue"], 700)
    p.body += t(p.px(7.6), p.py(6.0), "test error", 12.5, C["red"], 700)
    p.seg(4.2, 0, 4.2, 9.6, C["muted"], 1.2, dash="4 4")
    p.body += t(p.px(4.2) - 8, p.py(9.8), "sweet spot", 12, C["green"], 700, "end")
    b.append(p.body)
    b.append(t(560, 120, "E[(y − f̂)²] = bias² + variance + noise", 14, C["ink"], 700))
    b.append(box(560, 146, 330, 56, "high bias → underfit", "degree-1 line on curved data", "#fef2f2", C["red"]))
    b.append(box(560, 216, 330, 56, "high variance → overfit", "degree-15 polynomial on 12 points", "#fffbeb", C["amber"]))
    b.append(t(560, 308, "ridge λ ↑ → coefficients shrink,", 12.5, C["muted"]))
    b.append(t(560, 328, "variance ↓, bias ↑ — the U-curve moves", 12.5, C["muted"]))
    b.append(t(560, 360, "learning curves separate the two cases:", 12.5, C["ink"], 600))
    b.append(t(560, 380, "gap = variance, plateau = bias", 12.5, C["muted"]))
    save("ch13_bias_variance.svg", b, "Bias-variance tradeoff U-curve")


# ---------------------------------------------------------------- ch14
def ch14():
    b = [frame(), header("14", "Hyperparameter Tuning", "grid, random, Bayesian search, early stopping")]
    ks = [1, 3, 5, 7]
    scores = {(1, "eu"): 0.78, (1, "ma"): 0.74, (3, "eu"): 0.86, (3, "ma"): 0.82,
              (5, "eu"): 0.92, (5, "ma"): 0.88, (7, "eu"): 0.90, (7, "ma"): 0.85}
    b.append(t(70, 116, "grid search — validation accuracy", 13.5, C["ink"], 700))
    b.append(t(150, 146, "euclidean", 12, C["muted"], 600, "middle"))
    b.append(t(260, 146, "manhattan", 12, C["muted"], 600, "middle"))
    for i, k in enumerate(ks):
        y = 160 + i * 52
        b.append(t(80, y + 30, f"k={k}", 12.5, C["ink"], 600))
        for j, met in enumerate(["eu", "ma"]):
            s = scores[(k, met)]
            best = (k, met) == (5, "eu")
            fill = "#ecfdf5" if best else "#eff6ff"
            stroke = C["green"] if best else C["blue"]
            b.append(rect(110 + j * 110, y, 100, 44, fill, rx=8, stroke=stroke, sw=2 if best else 1))
            b.append(t(160 + j * 110, y + 28, f"{s:.2f}", 13.5, C["ink"], 700 if best else 500, "middle"))
    b.append(t(110, 392, "best: k=5, euclidean (0.92)", 12.5, C["green"], 700))
    b.append(box(480, 130, 410, 58, "random search", "same budget, samples the space — often finds good regions faster", "#f5f3ff", C["violet"]))
    b.append(box(480, 204, 410, 58, "Bayesian search", "surrogate model picks the next promising point", "#eff6ff", C["blue"]))
    b.append(box(480, 278, 410, 58, "early stopping", "stop when validation loss plateaus — keep best epoch", "#ecfdf5", C["green"]))
    b.append(t(480, 372, "nested CV: tune inside, estimate outside — no tuning bias", 12.5, C["ink"], 600))
    save("ch14_search_grid.svg", b, "Grid search score table and search strategies")


# ---------------------------------------------------------------- ch15
def ch15():
    b = [frame(), header("15", "Imbalanced Data", "accuracy trap, class weights, SMOTE, threshold tuning")]
    b.append(t(70, 116, "99 : 1 data — the accuracy trap", 13.5, C["ink"], 700))
    b.append(rect(70, 130, 396, 26, C["blue"], rx=6, opacity=0.85))
    b.append(rect(466, 130, 4, 26, C["red"], rx=2))
    b.append(t(70, 176, "all-negative classifier: accuracy 0.99, recall 0.00", 12.5, C["red"], 600))
    p = Plot(70, 210, 390, 150, (0, 1), (0, 1), "threshold", "score")
    p.curve(lambda th: max(0.05, 1 - th ** 1.6), stroke=C["blue"])
    p.curve(lambda th: 0.15 + 0.85 * th ** 0.7, stroke=C["red"])
    p.body += t(p.px(0.06), p.py(0.95), "precision", 11.5, C["blue"], 700)
    p.body += t(p.px(0.62), p.py(0.78), "recall", 11.5, C["red"], 700)
    b.append(p.body)
    b.append(box(530, 120, 360, 58, "class weights", "penalize minority errors harder → recall ↑", "#eff6ff", C["blue"]))
    b.append(box(530, 194, 360, 58, "SMOTE", "x_new = x + λ(x_neighbor − x), λ ∈ [0,1]", "#f5f3ff", C["violet"]))
    b.append(box(530, 268, 360, 58, "threshold tuning", "move the cut to maximize F1 for the task", "#ecfdf5", C["green"]))
    b.append(t(530, 366, "Report precision/recall per class — never accuracy alone.", 13, C["ink"], 600))
    save("ch15_imbalance_threshold.svg", b, "Class imbalance and precision-recall threshold tradeoff")


# ---------------------------------------------------------------- ch16
def ch16():
    b = [frame(), header("16", "Anomaly Detection", "z-score, IQR, isolation forest, LOF, contamination")]
    p = Plot(70, 100, 420, 260, (0, 10), (0, 10), "x1", "x2")
    rng = random.Random(9)
    for _ in range(26):
        p.pt(rng.gauss(5, 1.1), rng.gauss(5, 1.1), 4, C["blue"], opacity=0.8)
    anomalies = [(1.0, 8.8), (9.2, 1.2), (8.9, 8.6)]
    for x, y in anomalies:
        p.pt(x, y, 6, C["red"], "#ffffff", 2)
    p.body += circle(p.px(5), p.py(5), 78, "none", C["muted"], 1.4, 0.7)
    b.append(p.body)
    b.append(t(540, 120, "isolation forest intuition:", 14, C["ink"], 700))
    b.append(t(540, 146, "anomalies are easy to isolate —", 12.5, C["muted"]))
    b.append(t(540, 166, "shorter random-split path length", 12.5, C["muted"]))
    bars = [("normal", 0.75, C["blue"]), ("borderline", 0.45, C["amber"]), ("anomaly", 0.18, C["red"])]
    y = 200
    for name, v, col in bars:
        b.append(t(540, y + 16, name, 12.5, C["ink"], 600))
        b.append(rect(660, y + 4, v * 220, 16, col, rx=5, opacity=0.85))
        b.append(t(660 + v * 220 + 8, y + 16, f"path {v:.2f}", 11.5, C["muted"]))
        y += 34
    b.append(t(540, 330, "z-score |z|>3 · IQR fences · LOF ratio", 12.5, C["muted"]))
    b.append(t(540, 356, "contamination sets the flagged fraction —", 12.5, C["ink"], 600))
    b.append(t(540, 376, "choose it from the expected anomaly rate.", 12.5, C["ink"], 600))
    save("ch16_anomaly_scores.svg", b, "Anomalies in a scatter plot and isolation path lengths")


# ---------------------------------------------------------------- ch17
def ch17():
    b = [frame(), header("17", "Time Series", "decomposition, stationarity, lags, walk-forward validation")]
    p = Plot(70, 100, 560, 240, (0, 48), (0, 30), "time t", "value")
    series = [12 + 0.18 * t + 4 * math.sin(t / 3.4) for t in range(49)]
    p.body += polyline([(p.px(t), p.py(v)) for t, v in enumerate(series)], C["blue"], 2.5)
    trend = [12 + 0.18 * t for t in range(49)]
    p.body += polyline([(p.px(t), p.py(v)) for t, v in enumerate(trend)], C["red"], 1.8, dash="6 4")
    for t0 in (12, 24, 36):
        p.seg(t0, 0, t0, 30, C["muted"], 1, dash="3 4", opacity=0.6)
    p.body += t(p.px(2), p.py(27), "walk-forward: train | test →", 12, C["muted"], 600)
    p.body += t(p.px(30), p.py(24.5), "trend", 12, C["red"], 700)
    b.append(p.body)
    b.append(t(680, 120, "value = trend", 13.5, C["ink"], 700))
    b.append(t(680, 142, "      + seasonality", 13.5, C["ink"], 700))
    b.append(t(680, 164, "      + residual", 13.5, C["ink"], 700))
    b.append(t(680, 200, "lags: y(t−1), y(t−2), y(t−7)", 12.5, C["muted"]))
    b.append(t(680, 224, "AR(1): ŷ = φ·y(t−1)", 12.5, C["muted"]))
    b.append(t(680, 258, "Never shuffle-split time:", 13, C["red"], 700))
    b.append(t(680, 280, "the future must stay", 12.5, C["muted"]))
    b.append(t(680, 300, "out of the training set.", 12.5, C["muted"]))
    b.append(t(70, 392, "expanding window: train grows, test always lies ahead — leakage-free by construction.", 13, C["ink"], 600))
    save("ch17_time_series_lags.svg", b, "Time series decomposition and walk-forward splits")


# ---------------------------------------------------------------- ch18
def ch18():
    b = [frame(), header("18", "ML Pipelines", "fit/transform contract, leakage guard, tracking, versioning")]
    steps = [("raw data", ""), ("fit scaler", "TRAIN only"), ("transform", "train + test"), ("train model", ""), ("evaluate", "held-out")]
    x = 50
    for i, (label, sub) in enumerate(steps):
        b.append(box(x, 130, 158, 66, label, sub, "#eff6ff" if i != 1 else "#fef2f2", C["blue"] if i != 1 else C["red"]))
        if i < len(steps) - 1:
            b.append(arrow(x + 158, 163, x + 176, 163))
        x += 176
    b.append(t(50, 240, "Pipeline contract: fit learns parameters, transform applies them —", 13.5, C["ink"], 600))
    b.append(t(50, 262, "the same fitted object serves training and inference.", 13.5, C["ink"], 600))
    b.append(box(50, 292, 270, 66, "experiment tracking", "params + metrics + seed per run", "#f5f3ff", C["violet"]))
    b.append(box(345, 292, 270, 66, "versioning", "data hash + code hash → run ID", "#ecfdf5", C["green"]))
    b.append(box(640, 292, 260, 66, "reproducibility", "same inputs → same outputs", "#fffbeb", C["amber"]))
    b.append(t(50, 396, "Fitting the scaler on all data before splitting is the classic leakage bug.", 13, C["red"], 600))
    save("ch18_pipeline_flow.svg", b, "ML pipeline stages with leakage guard")


# ---------------------------------------------------------------- ch19
def ch19():
    b = [frame(), header("19", "Feature Stores", "entities, point-in-time joins, training-serving skew")]
    b.append(line(70, 200, 890, 200, C["muted"], 2))
    for tx, label in [(150, "t1"), (350, "t2"), (550, "t3"), (750, "t4")]:
        b.append(line(tx, 194, tx, 206, C["muted"], 2))
        b.append(t(tx, 226, label, 12, C["muted"], 600, "middle"))
    events = [(150, "label: churn", C["red"]), (550, "label: buy", C["red"])]
    for tx, label, col in events:
        b.append(circle(tx, 200, 7, col, "#ffffff", 2))
        b.append(t(tx, 178, label, 11.5, col, 700, "middle"))
    feats = [(100, "f: visits=3"), (300, "f: visits=5"), (500, "f: visits=9"), (700, "f: visits=12")]
    for tx, label in feats:
        b.append(rect(tx - 44, 262, 88, 34, "#eff6ff", rx=8, stroke=C["blue"], sw=1.2))
        b.append(t(tx, 284, label, 10.5, C["ink"], 600, "middle"))
    b.append(arrow(150, 208, 106, 262, C["green"]))
    b.append(arrow(550, 208, 506, 262, C["green"]))
    b.append(line(300, 262, 150, 210, C["red"], 1.6, dash="4 3"))
    b.append(t(170, 246, "future feature — forbidden", 11.5, C["red"], 700))
    b.append(t(70, 120, "point-in-time (as-of) join: each label sees only features", 14, C["ink"], 700))
    b.append(t(70, 142, "whose event time ≤ label time.", 14, C["ink"], 700))
    b.append(box(70, 330, 390, 62, "offline store", "batch features for training", "#f5f3ff", C["violet"]))
    b.append(box(500, 330, 390, 62, "online store", "low-latency features for serving", "#ecfdf5", C["green"]))
    b.append(t(480, 366, "=", 20, C["ink"], 700, "middle"))
    b.append(t(70, 414, "Same definitions both sides — parity tests catch training-serving skew.", 12.5, C["muted"]))
    save("ch19_point_in_time.svg", b, "Point-in-time feature join on an event timeline")


# ---------------------------------------------------------------- ch20
def ch20():
    b = [frame(), header("20", "ML System Design", "task framing, baselines, budgets, deployment patterns")]
    steps = [("problem", "task + metric"), ("baseline", "majority / mean"), ("train", "offline pipeline"),
             ("evaluate", "held-out + slices"), ("deploy", "shadow → canary"), ("monitor", "drift + latency")]
    x = 44
    for i, (label, sub) in enumerate(steps):
        col = [C["blue"], C["muted"], C["violet"], C["green"], C["amber"], C["pink"]][i]
        b.append(box(x, 120, 136, 70, label, sub, "#ffffff", col))
        if i < len(steps) - 1:
            b.append(arrow(x + 136, 155, x + 148, 155))
        x += 148
    b.append(t(70, 240, "Gate: the model must beat the baseline on the chosen metric —", 13.5, C["ink"], 600))
    b.append(t(70, 262, "otherwise ship the baseline, not the model.", 13.5, C["ink"], 600))
    b.append(box(70, 292, 260, 64, "latency budget", "p95 ≤ 100 ms or fallback", "#eff6ff", C["blue"]))
    b.append(box(350, 292, 260, 64, "shadow deploy", "log old vs new, no user impact", "#f5f3ff", C["violet"]))
    b.append(box(630, 292, 270, 64, "canary", "small traffic slice, watch metrics", "#ecfdf5", C["green"]))
    b.append(t(70, 396, "Design decisions are trade-offs: accuracy vs latency vs cost vs freshness.", 13, C["muted"]))
    save("ch20_system_design.svg", b, "ML system design lifecycle")


# ---------------------------------------------------------------- ch21
def ch21():
    b = [frame(), header("21", "Monitoring and Drift", "PSI, KS, chi-square, windows, retraining triggers")]
    ref = [0.10, 0.22, 0.34, 0.22, 0.12]
    cur = [0.06, 0.14, 0.26, 0.30, 0.24]
    p = Plot(70, 110, 400, 230, (0, 5), (0, 0.4), "feature bin", "proportion")
    for i, (r, c) in enumerate(zip(ref, cur)):
        p.body += rect(p.px(i + 0.12), p.py(r), 30, p.py(0) - p.py(r), C["blue"], rx=3, opacity=0.75)
        p.body += rect(p.px(i + 0.52), p.py(c), 30, p.py(0) - p.py(c), C["red"], rx=3, opacity=0.75)
    p.body += t(p.px(0.2), p.py(0.375), "reference", 11.5, C["blue"], 700)
    p.body += t(p.px(2.4), p.py(0.375), "current", 11.5, C["red"], 700)
    b.append(p.body)
    psi = sum((c - r) * math.log(c / r) for r, c in zip(ref, cur))
    b.append(t(530, 124, "PSI = Σ (cur − ref) · ln(cur/ref)", 14, C["ink"], 700))
    b.append(t(530, 152, f"this window: PSI = {psi:.3f}", 13.5, C["red"], 700))
    b.append(box(530, 176, 360, 52, "PSI < 0.1 stable", "0.1–0.2 moderate · > 0.2 significant", "#ecfdf5", C["green"]))
    b.append(t(530, 262, "KS: max gap between empirical CDFs", 12.5, C["muted"]))
    b.append(t(530, 284, "chi-square: categorical frequency shift", 12.5, C["muted"]))
    b.append(t(530, 316, "data drift ≠ concept drift:", 13, C["ink"], 700))
    b.append(t(530, 338, "P(x) changes vs P(y|x) changes", 12.5, C["muted"]))
    b.append(t(530, 370, "trigger = drift score + performance drop", 12.5, C["ink"], 600))
    b.append(t(70, 392, "Window size matters: too short = noisy alarms, too long = slow detection.", 13, C["muted"]))
    save("ch21_drift_psi.svg", b, "Population stability index between reference and current distributions")


def main():
    cover()
    for fn in (ch01, ch02, ch03, ch04, ch05, ch06, ch07, ch08, ch09, ch10,
               ch11, ch12, ch13, ch14, ch15, ch16, ch17, ch18, ch19, ch20, ch21):
        fn()
    print(f"[DONE] {len(list(OUT.glob('*.svg')))} SVG files in {OUT}")


if __name__ == "__main__":
    main()