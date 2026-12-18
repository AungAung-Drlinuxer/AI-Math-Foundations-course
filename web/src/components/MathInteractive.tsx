"use client";

import { useMemo, useState } from "react";

/* ---------------------------------------------------------------------------
   Interactive maths demos — one per AI Math topic, all client-side (SVG +
   state), no external libraries. Each demo states the idea, the formula and
   what to try, and shows live numbers that match the course.
   --------------------------------------------------------------------------- */

function Slider({
  label,
  value,
  min,
  max,
  step,
  onChange,
  suffix = "",
}: {
  label: string;
  value: number;
  min: number;
  max: number;
  step: number;
  onChange: (v: number) => void;
  suffix?: string;
}) {
  return (
    <label className="demo-slider">
      <span className="demo-slider-label">
        {label} = <b>{value}</b>
        {suffix}
      </span>
      <input type="range" min={min} max={max} step={step} value={value} onChange={(e) => onChange(Number(e.target.value))} />
    </label>
  );
}

function Demo({
  id,
  title,
  module: mod,
  idea,
  formula,
  tryIt,
  children,
}: {
  id: string;
  title: string;
  module: string;
  idea: string;
  formula: string;
  tryIt: string;
  children: React.ReactNode;
}) {
  return (
    <section className="demo" id={id}>
      <header className="demo-head">
        <h3>{title}</h3>
        <span className="demo-module">{mod}</span>
      </header>
      <p className="demo-idea">{idea}</p>
      <div className="demo-formula" dangerouslySetInnerHTML={{ __html: formula }} />
      <div className="demo-body">{children}</div>
      <p className="demo-try">
        <b>စမ်းကြည့်ပါ —</b> {tryIt}
      </p>
    </section>
  );
}

/* 1 ─ vectors, dot product, norm */
function VectorDemo() {
  const [ax, setAx] = useState(3);
  const [ay, setAy] = useState(1);
  const [bx, setBx] = useState(1);
  const [by, setBy] = useState(3);
  const S = 26;
  const cx = 150;
  const cy = 150;
  const dot = ax * bx + ay * by;
  const na = Math.hypot(ax, ay);
  const nb = Math.hypot(bx, by);
  const cos = na && nb ? dot / (na * nb) : 0;
  const angle = (Math.acos(Math.max(-1, Math.min(1, cos))) * 180) / Math.PI;
  const P = (x: number, y: number) => `${cx + x * S},${cy - y * S}`;
  return (
    <>
      <svg viewBox="0 0 300 300" className="demo-svg">
        <defs>
          <marker id="arrow-a" markerWidth="8" markerHeight="8" refX="6" refY="3" orient="auto">
            <path d="M0,0 L6,3 L0,6 z" fill="#4f46e5" />
          </marker>
          <marker id="arrow-b" markerWidth="8" markerHeight="8" refX="6" refY="3" orient="auto">
            <path d="M0,0 L6,3 L0,6 z" fill="#0f766e" />
          </marker>
        </defs>
        <line x1="0" y1={cy} x2="300" y2={cy} stroke="#e4dfd1" />
        <line x1={cx} y1="0" x2={cx} y2="300" stroke="#e4dfd1" />
        <line x1={cx} y1={cy} x2={cx + (ax + bx) * S} y2={cy - (ay + by) * S} stroke="#94a3b8" strokeDasharray="4 4" />
        <line x1={cx} y1={cy} x2={P(ax, ay).split(",")[0]} y2={P(ax, ay).split(",")[1]} stroke="#4f46e5" strokeWidth="2.5" markerEnd="url(#arrow-a)" />
        <line x1={cx} y1={cy} x2={P(bx, by).split(",")[0]} y2={P(bx, by).split(",")[1]} stroke="#0f766e" strokeWidth="2.5" markerEnd="url(#arrow-b)" />
      </svg>
      <div className="demo-controls">
        <Slider label="a.x" value={ax} min={-5} max={5} step={1} onChange={setAx} />
        <Slider label="a.y" value={ay} min={-5} max={5} step={1} onChange={setAy} />
        <Slider label="b.x" value={bx} min={-5} max={5} step={1} onChange={setBx} />
        <Slider label="b.y" value={by} min={-5} max={5} step={1} onChange={setBy} />
        <ul className="demo-readout">
          <li>
            a = ({ax}, {ay}), b = ({bx}, {by})
          </li>
          <li>a · b = {dot}</li>
          <li>
            |a| = {na.toFixed(2)}, |b| = {nb.toFixed(2)}
          </li>
          <li>
            cos θ = {cos.toFixed(3)} → θ ≈ {angle.toFixed(1)}°
          </li>
        </ul>
      </div>
    </>
  );
}

/* 2 ─ a 2×2 matrix as a transformation */
function MatrixDemo() {
  const [a, setA] = useState(1);
  const [b, setB] = useState(0.5);
  const [c, setC] = useState(0.5);
  const [d, setD] = useState(1);
  const S = 60;
  const cx = 150;
  const cy = 150;
  const det = a * d - b * c;
  const P = (x: number, y: number) => `${cx + x * S},${cy - y * S}`;
  const e1 = P(a, b);
  const e2 = P(c, d);
  const o = P(a + c, b + d);
  return (
    <>
      <svg viewBox="0 0 300 300" className="demo-svg">
        <line x1="0" y1={cy} x2="300" y2={cy} stroke="#e4dfd1" />
        <line x1={cx} y1="0" x2={cx} y2="300" stroke="#e4dfd1" />
        <polygon points={`${cx},${cy} ${e1} ${o} ${e2}`} fill="#4f46e5" opacity="0.25" />
        <line x1={cx} y1={cy} x2={e1.split(",")[0]} y2={e1.split(",")[1]} stroke="#4f46e5" strokeWidth="2.5" />
        <line x1={cx} y1={cy} x2={e2.split(",")[0]} y2={e2.split(",")[1]} stroke="#0f766e" strokeWidth="2.5" />
      </svg>
      <div className="demo-controls">
        <Slider label="a" value={a} min={-2} max={2} step={0.1} onChange={setA} />
        <Slider label="b" value={b} min={-2} max={2} step={0.1} onChange={setB} />
        <Slider label="c" value={c} min={-2} max={2} step={0.1} onChange={setC} />
        <Slider label="d" value={d} min={-2} max={2} step={0.1} onChange={setD} />
        <ul className="demo-readout">
          <li>
            det = ad − bc = <b>{det.toFixed(2)}</b>
          </li>
          <li>{Math.abs(det) < 0.05 ? "det ≈ 0 → matrix သည် information ဆုံးရှုံးသည် (inverse မရှိ)" : "inverse ရှိသည်"}</li>
          <li>
            trace = a + d = {(a + d).toFixed(2)}
          </li>
        </ul>
      </div>
    </>
  );
}

/* 3 ─ derivative as the slope of the tangent */
function DerivativeDemo() {
  const [x0, setX0] = useState(1);
  const [fn, setFn] = useState<"sq" | "sin" | "exp">("sq");
  const f = (x: number) => (fn === "sq" ? x * x : fn === "sin" ? Math.sin(x) : Math.exp(x) * 0.4);
  const df = (x: number) => (fn === "sq" ? 2 * x : fn === "sin" ? Math.cos(x) : Math.exp(x) * 0.4);
  const label = fn === "sq" ? "f(x) = x²" : fn === "sin" ? "f(x) = sin x" : "f(x) = 0.4·eˣ";
  const S = 40;
  const cx = 150;
  const cy = 130;
  const P = (x: number, y: number) => `${cx + x * S},${cy - y * S}`;
  const pts = Array.from({ length: 121 }, (_, i) => {
    const x = -3.2 + (i * 6.4) / 120;
    return P(x, f(x));
  }).join(" ");
  const slope = df(x0);
  const x1 = x0 - 1.6;
  const x2 = x0 + 1.6;
  return (
    <>
      <svg viewBox="0 0 300 260" className="demo-svg">
        <line x1="0" y1={cy} x2="300" y2={cy} stroke="#e4dfd1" />
        <line x1={cx} y1="0" x2={cx} y2="260" stroke="#e4dfd1" />
        <polyline points={pts} fill="none" stroke="#4f46e5" strokeWidth="2.5" />
        <line
          x1={P(x1, f(x0) + slope * (x1 - x0)).split(",")[0]}
          y1={P(x1, f(x0) + slope * (x1 - x0)).split(",")[1]}
          x2={P(x2, f(x0) + slope * (x2 - x0)).split(",")[0]}
          y2={P(x2, f(x0) + slope * (x2 - x0)).split(",")[1]}
          stroke="#b45309"
          strokeWidth="2"
          strokeDasharray="5 4"
        />
        <circle cx={P(x0, f(x0)).split(",")[0]} cy={P(x0, f(x0)).split(",")[1]} r="5" fill="#b45309" />
      </svg>
      <div className="demo-controls">
        <div className="demo-row">
          <button type="button" className={`btn btn-small${fn === "sq" ? " btn-primary" : ""}`} onClick={() => setFn("sq")}>
            x²
          </button>
          <button type="button" className={`btn btn-small${fn === "sin" ? " btn-primary" : ""}`} onClick={() => setFn("sin")}>
            sin x
          </button>
          <button type="button" className={`btn btn-small${fn === "exp" ? " btn-primary" : ""}`} onClick={() => setFn("exp")}>
            0.4·eˣ
          </button>
        </div>
        <Slider label="x₀" value={x0} min={-3} max={3} step={0.1} onChange={setX0} />
        <ul className="demo-readout">
          <li>{label}</li>
          <li>
            f(x₀) = <b>{f(x0).toFixed(3)}</b>
          </li>
          <li>
            f′(x₀) = <b>{slope.toFixed(3)}</b> — tangent ၏ slope (မတ်စောက်မှု)
          </li>
          <li>{slope > 0 ? "တက်နေသည် (increasing)" : slope < 0 ? "ကျနေသည် (decreasing)" : "slope သုည — stationary point"}</li>
        </ul>
      </div>
    </>
  );
}

/* 4 ─ gradient descent on a quadratic */
function GradientDemo() {
  const [lr, setLr] = useState(0.15);
  const [steps, setSteps] = useState(4);
  const f = (x: number) => (x - 3) ** 2 + 1;
  const df = (x: number) => 2 * (x - 3);
  let x = -3.5;
  const path: number[] = [x];
  for (let i = 0; i < steps; i += 1) {
    x = x - lr * df(x);
    if (Math.abs(x) > 20) break;
    path.push(x);
  }
  const S = 26;
  const cx = 150;
  const cy = 210;
  const P = (vx: number, vy: number) => `${cx + vx * S},${cy - vy * 7}`;
  const curve = Array.from({ length: 141 }, (_, i) => {
    const v = -5.5 + (i * 11) / 140;
    return P(v, f(v));
  }).join(" ");
  return (
    <>
      <svg viewBox="0 0 300 260" className="demo-svg">
        <polyline points={curve} fill="none" stroke="#4f46e5" strokeWidth="2.5" />
        {path.map((px, i) => (
          <g key={i}>
            <circle cx={P(px, f(px)).split(",")[0]} cy={P(px, f(px)).split(",")[1]} r={i === 0 ? 5 : 4} fill={i === path.length - 1 ? "#0f766e" : "#b45309"} />
            {i < path.length - 1 ? (
              <line
                x1={P(path[i], f(path[i])).split(",")[0]}
                y1={P(path[i], f(path[i])).split(",")[1]}
                x2={P(path[i + 1], f(path[i + 1])).split(",")[0]}
                y2={P(path[i + 1], f(path[i + 1])).split(",")[1]}
                stroke="#b45309"
                strokeWidth="1.5"
                strokeDasharray="3 3"
              />
            ) : null}
          </g>
        ))}
        <line x1={P(3, 0).split(",")[0]} y1="20" x2={P(3, 0).split(",")[0]} y2={cy} stroke="#c7d2fe" strokeDasharray="4 4" />
      </svg>
      <div className="demo-controls">
        <Slider label="learning rate" value={lr} min={0.05} max={1.05} step={0.05} onChange={setLr} />
        <Slider label="steps" value={steps} min={1} max={12} step={1} onChange={setSteps} />
        <ul className="demo-readout">
          <li>
            f(x) = (x − 3)² + 1, f′(x) = 2(x − 3)
          </li>
          <li>
            နောက်ဆုံး x = <b>{path[path.length - 1].toFixed(3)}</b> (အနိမ့်ဆုံး x = 3)
          </li>
          <li>
            f(x) = <b>{f(path[path.length - 1]).toFixed(3)}</b> (အနိမ့်ဆုံး f = 1)
          </li>
          <li>{lr > 1 ? "learning rate ကြီးလွန်း → ခုန်ထွက်သွားသည် (diverge)" : lr < 0.1 ? "သေးလွန်း → နှေးသည်" : "သင့်တင့်သည်"}</li>
        </ul>
      </div>
    </>
  );
}

/* 5 ─ Bayes update */
function BayesDemo() {
  const [prior, setPrior] = useState(0.1);
  const [sens, setSens] = useState(0.9);
  const [fpr, setFpr] = useState(0.08);
  const evidence = sens * prior + fpr * (1 - prior);
  const post = evidence ? (sens * prior) / evidence : 0;
  return (
    <>
      <div className="demo-bars">
        {[
          { k: "Prior P(H)", v: prior, c: "#94a3b8" },
          { k: "Posterior P(H|E)", v: post, c: "#4f46e5" },
          { k: "P(E) evidence", v: evidence, c: "#0f766e" },
        ].map((row) => (
          <div key={row.k} className="demo-bar">
            <span>{row.k}</span>
            <div className="bar">
              <span style={{ width: `${Math.max(2, row.v * 100)}%`, background: row.c }} />
            </div>
            <b>{(row.v * 100).toFixed(1)}%</b>
          </div>
        ))}
      </div>
      <div className="demo-controls">
        <Slider label="prior P(H)" value={prior} min={0.01} max={0.9} step={0.01} onChange={setPrior} />
        <Slider label="sensitivity P(E|H)" value={sens} min={0.5} max={1} step={0.01} onChange={setSens} />
        <Slider label="false positive P(E|¬H)" value={fpr} min={0.01} max={0.5} step={0.01} onChange={setFpr} />
        <ul className="demo-readout">
          <li>
            Posterior = {prior.toFixed(2)} × {sens.toFixed(2)} / {evidence.toFixed(3)} = <b>{(post * 100).toFixed(1)}%</b>
          </li>
          <li>ရောဂါ ရှားပါး (prior သေး) လျှင် false positive က posterior ကို ဆွဲချသည်</li>
        </ul>
      </div>
    </>
  );
}

/* 6 ─ softmax + temperature + entropy */
function SoftmaxDemo() {
  const [z1, setZ1] = useState(2);
  const [z2, setZ2] = useState(1);
  const [z3, setZ3] = useState(0);
  const [t, setT] = useState(1);
  const logits = [z1, z2, z3];
  const exps = logits.map((z) => Math.exp(z / t));
  const sum = exps.reduce((a, b2) => a + b2, 0);
  const probs = exps.map((e) => e / sum);
  const entropy = -probs.reduce((a, p) => a + (p > 0 ? p * Math.log(p) : 0), 0);
  return (
    <>
      <div className="demo-bars">
        {probs.map((p, i) => (
          <div key={i} className="demo-bar">
            <span>class {i + 1}</span>
            <div className="bar">
              <span style={{ width: `${Math.max(2, p * 100)}%`, background: ["#4f46e5", "#0f766e", "#b45309"][i] }} />
            </div>
            <b>{(p * 100).toFixed(1)}%</b>
          </div>
        ))}
      </div>
      <div className="demo-controls">
        <Slider label="z₁" value={z1} min={-3} max={5} step={0.5} onChange={setZ1} />
        <Slider label="z₂" value={z2} min={-3} max={5} step={0.5} onChange={setZ2} />
        <Slider label="z₃" value={z3} min={-3} max={5} step={0.5} onChange={setZ3} />
        <Slider label="temperature T" value={t} min={0.2} max={3} step={0.1} onChange={setT} />
        <ul className="demo-readout">
          <li>
            entropy = <b>{entropy.toFixed(3)}</b> nats (အများဆုံး ln 3 ≈ {Math.log(3).toFixed(3)})
          </li>
          <li>{t < 0.5 ? "T သေး → distribution ထက်မြက်သည် (sharp)" : t > 2 ? "T ကြီး → ညီညာသည် (flat)" : "T = 1 → ပုံမှန် softmax"}</li>
          <li>cross-entropy = −log p(အဖြေမှန်) — မေးခွန်း: class 1 အဖြေမှန်လျှင် −log {probs[0].toFixed(3)} = {(-Math.log(Math.max(probs[0], 1e-9))).toFixed(3)}</li>
        </ul>
      </div>
    </>
  );
}

/* 7 ─ PCA: the direction that keeps the most variance */
function PcaDemo() {
  const [angle, setAngle] = useState(30);
  const pts = Array.from({ length: 40 }, (_, i) => {
    const t = (i / 39) * 2 - 1;
    return [2.2 * t + 0.35 * Math.sin(i * 1.7), 0.9 * t + 0.3 * Math.cos(i * 2.1)];
  });
  const th = (angle * Math.PI) / 180;
  const ux = Math.cos(th);
  const uy = Math.sin(th);
  const proj = pts.map(([x, y]) => x * ux + y * uy);
  const mean = proj.reduce((a, b2) => a + b2, 0) / proj.length;
  const varr = proj.reduce((a, b2) => a + (b2 - mean) ** 2, 0) / proj.length;
  const totalVar = pts.reduce((a, [x, y]) => a + x * x + y * y, 0) / pts.length;
  const S = 46;
  const cx = 150;
  const cy = 150;
  const P = (x: number, y: number) => `${cx + x * S},${cy - y * S}`;
  return (
    <>
      <svg viewBox="0 0 300 300" className="demo-svg">
        <line x1="0" y1={cy} x2="300" y2={cy} stroke="#e4dfd1" />
        <line x1={cx} y1="0" x2={cx} y2="300" stroke="#e4dfd1" />
        <line
          x1={P(-ux * 3, -uy * 3).split(",")[0]}
          y1={P(-ux * 3, -uy * 3).split(",")[1]}
          x2={P(ux * 3, uy * 3).split(",")[0]}
          y2={P(ux * 3, uy * 3).split(",")[1]}
          stroke="#b45309"
          strokeWidth="2"
        />
        {pts.map(([x, y], i) => {
          const p = proj[i];
          return (
            <g key={i}>
              <line
                x1={P(x, y).split(",")[0]}
                y1={P(x, y).split(",")[1]}
                x2={P(p * ux, p * uy).split(",")[0]}
                y2={P(p * ux, p * uy).split(",")[1]}
                stroke="#c7d2fe"
                strokeWidth="1"
              />
              <circle cx={P(x, y).split(",")[0]} cy={P(x, y).split(",")[1]} r="3.2" fill="#4f46e5" />
              <rect x={Number(P(p * ux, p * uy).split(",")[0]) - 2} y={Number(P(p * ux, p * uy).split(",")[1]) - 2} width="4" height="4" fill="#b45309" />
            </g>
          );
        })}
      </svg>
      <div className="demo-controls">
        <Slider label="axis ထောင့်" value={angle} min={-90} max={90} step={1} onChange={setAngle} suffix="°" />
        <ul className="demo-readout">
          <li>
            projected variance = <b>{varr.toFixed(3)}</b>
          </li>
          <li>တစ်ခုလုံး၏ variance = {totalVar.toFixed(3)}</li>
          <li>
            ထိန်းသိမ်းမှု ≈ <b>{((varr / totalVar) * 100).toFixed(1)}%</b>
          </li>
          <li>အမြင့်ဆုံး ရသည့် ထောင့်သည် first principal component — projection အားလုံးထဲ variance အများဆုံး ဖြစ်သည်</li>
        </ul>
      </div>
    </>
  );
}

/* 8 ─ Fourier: build a square wave from harmonics */
function FourierDemo() {
  const [n, setN] = useState(1);
  const S = 46;
  const cx = 150;
  const cy = 130;
  const P = (x: number, y: number) => `${cx + x * S},${cy - y * S}`;
  const partial = (x: number) => {
    let s = 0;
    for (let k = 1; k <= n; k += 2) s += (4 / (Math.PI * k)) * Math.sin(k * x);
    return s;
  };
  const approx = Array.from({ length: 141 }, (_, i) => {
    const x = -3.1 + (i * 6.2) / 140;
    return P(x, partial(x));
  }).join(" ");
  const square = Array.from({ length: 141 }, (_, i) => {
    const x = -3.1 + (i * 6.2) / 140;
    return P(x, x >= 0 && x < Math.PI ? 1 : x < 0 && x > -Math.PI ? -1 : 1);
  }).join(" ");
  return (
    <>
      <svg viewBox="0 0 300 260" className="demo-svg">
        <line x1="0" y1={cy} x2="300" y2={cy} stroke="#e4dfd1" />
        <line x1={cx} y1="0" x2={cx} y2="260" stroke="#e4dfd1" />
        <polyline points={square} fill="none" stroke="#94a3b8" strokeWidth="2" strokeDasharray="4 4" />
        <polyline points={approx} fill="none" stroke="#4f46e5" strokeWidth="2.5" />
      </svg>
      <div className="demo-controls">
        <Slider label="harmonics ဖြတ်တောက်မှု" value={n} min={1} max={51} step={2} onChange={setN} />
        <ul className="demo-readout">
          <li>sum = (4/π) · Σ sin((2k−1)x) / (2k−1) — term {Math.ceil(n / 2)} ခု</li>
          <li>term များလာလျှင် square wave (အစက်ဖြတ်လိုင်း) နှင့် ပိုတူလာသည်</li>
          <li>မည်သည့် signal ကိုမျှ sine/cosine အစုဖြင့် ပြန်ဖြည့်နိုင်သည် — Fourier transform ၏ အခြေခံ</li>
        </ul>
      </div>
    </>
  );
}

/* 9 ─ floating point reality */
function PrecisionDemo() {
  const [a, setA] = useState(0.1);
  const [b, setB] = useState(0.2);
  const [count, setCount] = useState(0.1);
  const steps = 10;
  let acc = 0;
  for (let i = 0; i < steps; i += 1) acc += count;
  const exact = count * steps;
  return (
    <>
      <div className="demo-controls">
        <Slider label="a" value={a} min={0.01} max={0.9} step={0.01} onChange={setA} />
        <Slider label="b" value={b} min={0.01} max={0.9} step={0.01} onChange={setB} />
        <Slider label="တစ်ကြိမ်စီ ပေါင်းသည့်တန်ဖိုး" value={count} min={0.01} max={0.9} step={0.01} onChange={setCount} />
        <ul className="demo-readout">
          <li>
            {a} + {b} = <b>{(a + b).toFixed(17)}</b>
          </li>
          <li>
            {a} + {b} === {a + b} → {String(a + b) === String(a + b) ? "တူသည်" : "—"}
          </li>
          <li>
            {count} ကို {steps} ကြိမ် ပေါင်း = <b>{acc.toFixed(17)}</b> (တိကျသည့် အဖြေ {exact.toFixed(17)})
          </li>
          <li>
            ကွာဟမှု = <b>{(acc - exact).toExponential(3)}</b> — float တွင် ဤကဲ့သို့ စုပုံ error ဖြစ်သည်
          </li>
        </ul>
      </div>
    </>
  );
}

export default function MathInteractive() {
  const demos = useMemo(
    () => [
      { id: "vectors", label: "Vector နှင့် dot product", module: "01 Space & matrices" },
      { id: "matrix", label: "Matrix သည် transformation", module: "01 Space & matrices" },
      { id: "derivative", label: "Derivative = tangent slope", module: "02 Change & learning" },
      { id: "gradient", label: "Gradient descent", module: "02 Change & learning" },
      { id: "bayes", label: "Bayes update", module: "03 Uncertainty & evidence" },
      { id: "softmax", label: "Softmax, temperature, entropy", module: "04 Information & loss" },
      { id: "pca", label: "PCA projection", module: "05 Structure (PCA/SVD)" },
      { id: "precision", label: "Floating point error", module: "06 Numbers in the machine" },
      { id: "fourier", label: "Fourier — sine များ ပေါင်းခြင်း", module: "08 Waves, graphs, random" },
    ],
    [],
  );
  return (
    <div className="interactive">
      <section className="practice-head">
        <div>
          <div className="hero-kicker">Math · Interactive</div>
          <h1 className="practice-title">သင်္ချာကို လက်ဖြင့် စမ်းကြည့်ခြင်း</h1>
          <p className="practice-lead">
            ဤစာမျက်နှာရှိ demo တိုင်းသည် သင်၏ browser ထဲတွင်သာ run သည် (install မလို၊ internet မလို)။
            slider များကို ရွှေ့ပြီး ကိန်းဂဏန်း ပြောင်းလဲပုံကို ကြည့်ပါ — formula တစ်ခုချင်းစီသည် ဘာကို
            လုပ်နေသည်ကို လက်တွေ့ မြင်ရမည်။
          </p>
        </div>
        <div className="practice-stats">
          <div>
            <strong>{demos.length}</strong>
            <span>Demo</span>
          </div>
          <div>
            <strong>0</strong>
            <span>Install</span>
          </div>
        </div>
      </section>

      <nav className="demo-nav" aria-label="Demos">
        {demos.map((d) => (
          <a key={d.id} href={`#${d.id}`} className="demo-nav-link">
            {d.label}
          </a>
        ))}
      </nav>

      <Demo
        id="vectors"
        title="Vector နှင့် dot product"
        module={demos[0].module}
        idea="Vector နှစ်ခုကို ပေါင်းခြင်း၊ အလျား (norm) တိုင်းခြင်းနှင့် dot product ဖြင့် ထောင့် တွက်ခြင်းကို တစ်နေရာတည်းတွင် ကြည့်နိုင်သည်။"
        formula={'<span class="katex-inline"></span>a · b = a₁b₁ + a₂b₂ = |a||b| cos θ'}
        tryIt="b ကို a နှင့် တူညီအောင် ချိန်ပါ — dot product အမြင့်ဆုံး ဖြစ်ပြီး θ = 0° ဖြစ်လာမည်။ b ကို ထောင့်မှန်ထားပါ — dot product = 0 ဖြစ်လာမည် (orthogonal)။"
      >
        <VectorDemo />
      </Demo>

      <Demo
        id="matrix"
        title="Matrix သည် transformation တစ်ခု"
        module={demos[1].module}
        idea="2×2 matrix သည် plane ကို ဆွဲဆန့်၊ လှည့်၊ လှန်သည့် လုပ်ဆောင်ချက် ဖြစ်သည်။ Column နှစ်ခုသည် basis vector နှစ်ခု (1,0) နှင့် (0,1) ရောက်သည့်နေရာ ဖြစ်သည်။"
        formula={""}
        tryIt="det ကို 0 အောင် ချိန်ပါ (b·c = a·d) — ဧရိယာ သုည ဖြစ်သွားပြီး information ဆုံးရှုံးသည်။ det သည် ဧရိယာ ဘယ်နှစ်ဆ ဖြစ်သည်ကို ပြသည်။"
      >
        <MatrixDemo />
      </Demo>

      <Demo
        id="derivative"
        title="Derivative = tangent ၏ slope"
        module={demos[2].module}
        idea="Derivative သည် လုပ်ဆောင်ချက်တစ်ခု ပြောင်းလဲနှုန်း ဖြစ်သည်။ ပုံတွင် tangent မျဉ်း၏ မတ်စောက်မှုကို ကြည့်ပါ။"
        formula={""}
        tryIt="x² အတွက် x₀ = 0 ချိန်ပါ — slope = 0 (အနိမ့်ဆုံး)။ x₀ ကို ကြီးအောင် ရွှေ့ပါ — slope ကြီးလာမည် (ပိုမတ်စောက်)။ sin ကို ရွေးပြီး slope သည် အမှတ်တွင် ဘယ်လို လှည့်နေသည်ကို ကြည့်ပါ။"
      >
        <DerivativeDemo />
      </Demo>

      <Demo
        id="gradient"
        title="Gradient descent ဖြင့် အနိမ့်ဆုံး ရှာခြင်း"
        module={demos[3].module}
        idea="Training ဆိုသည်မှာ loss ကို အနိမ့်ဆုံးဖြစ်စေသည့် parameter ကို ရှာခြင်း ဖြစ်သည်။ Gradient descent သည် slope ၏ ဆန့်ကျင်ဘက် လားရာသို့ လှမ်းလှမ်း ရွေ့သည်။"
        formula={""}
        tryIt="learning rate ကို 1 ကျော်အောင် တင်ပါ — လုံးသည် ဘယ်/ညာ ခုန်ပြီး မရောက်တော့ပါ (diverge)။ 0.15 ခန့်တွင် အနိမ့်ဆုံးသို့ အမြန်ဆုံး ရောက်သည်ကို မြင်ရမည်။"
      >
        <GradientDemo />
      </Demo>

      <Demo
        id="bayes"
        title="Bayes update — သက်သေသစ် ရလျှင် ယုံကြည်ချက် ပြောင်းခြင်း"
        module={demos[4].module}
        idea="Prior (ယခင် ယုံကြည်ချက်) နှင့် likelihood (သက်သေ၏ ဖြစ်နိုင်ခြေ) ကို ပေါင်းပြီး posterior ကို ရသည်။"
        formula={""}
        tryIt="prior ကို 0.5 ချိန်ပါ — posterior သည် sensitivity အနီး ရောက်သည်။ prior ကို 0.02 (ရှားပါးရောဂါ) ချိန်ပါ — false positive ကြောင့် posterior သည် များစွာ မတက်တော့ပါ။"
      >
        <BayesDemo />
      </Demo>

      <Demo
        id="softmax"
        title="Softmax, temperature နှင့် entropy"
        module={demos[5].module}
        idea="Logit များကို probability အဖြစ် ပြောင်းသည့် လုပ်ဆောင်ချက် — မော်ဒယ်၏ ရွေးချယ်မှုနှင့် loss (cross-entropy) ကို ဤနေရာတွင် တွက်သည်။"
        formula={""}
        tryIt="z₁ ကို မြှင့်ပါ — class 1 ၏ probability တက်၍ entropy ကျသည် (မော်ဒယ် ယုံကြည်မှု တက်)။ temperature ကို 2.5 တင်ပါ — distribution ညီညာသွားပြီး entropy ln 3 အနီး ရောက်သည်။"
      >
        <SoftmaxDemo />
      </Demo>

      <Demo
        id="pca"
        title="PCA — variance အများဆုံး လားရာ"
        module={demos[6].module}
        idea="Data များကို မျဉ်းတစ်ကြောင်းပေါ် ချပြီး (projection) dimension လျှော့သည်။ မည်သည့်လားရာကို ရွေးသည်သည် အရေးကြီးသည် — variance အများဆုံး ထိန်းသိမ်းသည့် လားရာကို ရွေးရသည်။"
        formula={""}
        tryIt="ထောင့်ကို ရွှေ့ပြီး ထိန်းသိမ်းမှု % ကို စောင့်ကြည့်ပါ — အများဆုံး ရသည့် ထောင့်သည် first principal component ဖြစ်သည်။"
      >
        <PcaDemo />
      </Demo>

      <Demo
        id="precision"
        title="Floating point — 0.1 + 0.2 ကိစ္စ"
        module={demos[7].module}
        idea="ကွန်ပျူတာသည် ဒသမကိန်းများကို အနီးဆုံး binary float အဖြစ် သိမ်းသည်။ ထို့ကြောင့် ကိန်းအနည်းငယ် လွဲမှားသည်။"
        formula={""}
        tryIt="0.1 နှင့် 0.2 ဖြင့် ပေါင်းကြည့်ပါ — ရလဒ်သည် 0.30000000000000004 ဖြစ်သည်။ ထို့ကြောင့် float နှစ်ခုကို == ဖြင့် တိုက်ရိုက် နှိုင်းယှဉ်ခြင်းမှာ အန္တရာယ် ရှိသည် (abs(a−b) < ε ကို သုံးရမည်)။"
      >
        <PrecisionDemo />
      </Demo>

      <Demo
        id="fourier"
        title="Fourier — sine များ ပေါင်းခြင်း"
        module={demos[8].module}
        idea="မည်သည့် signal ကိုမျှ sine/cosine များ၏ အစုအဖြစ် ရေးနိုင်သည်။ Term များလာလျှင် မူရင်း signal နှင့် ပိုတူလာသည်။"
        formula={""}
        tryIt="harmonic အရေအတွက် ကို ၁ မှ ၅၁ အထိ တင်ပါ — အစက်ဖြတ်လိုင်း (square wave) နှင့် တူလာသည်ကို မြင်ရမည်။"
      >
        <FourierDemo />
      </Demo>
    </div>
  );
}
