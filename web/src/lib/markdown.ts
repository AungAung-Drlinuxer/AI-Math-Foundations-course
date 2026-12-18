import { marked, Renderer } from "marked";
import katex from "katex";

function esc(s: string): string {
  return s
    .replace(/&/g, "&amp;")
    .replace(/</g, "&lt;")
    .replace(/>/g, "&gt;")
    .replace(/"/g, "&quot;");
}

/** Render one TeX snippet; returns null when KaTeX cannot parse it. */
function tex(expr: string, display: boolean): string | null {
  try {
    return katex.renderToString(expr, {
      displayMode: display,
      throwOnError: false,
      strict: false,
      output: "htmlAndMathml",
    });
  } catch {
    return null;
  }
}

/** True when the snippet really is maths, not prose or a currency amount. */
function looksLikeMath(s: string): boolean {
  const t = s.trim();
  if (!t || t.length > 400) return false;
  if (/^\d[\d,.\s]*$/.test(t)) return false; // $125$, $1,200
  if (/^\s|\s$/.test(s)) return false; // "$ 5" stays literal
  // Numeric notation without a letter or operator: coordinates, vectors and
  // matrices such as $(0, 0)$, $[3, 4]$, $[[2, 0], [0, 2]]$. Letters are not
  // allowed here, so a run like "$1,200 and $5,000" still fails this test and
  // stays literal prose.
  if (/^[([{]/.test(t) && /^[\d\s,.+\-*/()[\]{};]+$/.test(t) && /\d/.test(t)) return true;
  return /[\\^_{}=<>+\-*/]|[a-zA-Z]/.test(t);
}

/**
 * Protect fenced code, then convert TeX to KaTeX HTML. Runs before marked so
 * the maths never gets mangled by the markdown parser (tables, lists, quotes).
 */
function renderMath(md: string): string {
  const fences: string[] = [];
  // Keep code fences away from the maths pass.
  let out = md.replace(/```[\s\S]*?```|`[^`\n]*`/g, (m) => {
    fences.push(m);
    return `\u0000${fences.length - 1}\u0000`;
  });

  // Block maths: $$ … $$ and \[ … \]
  out = out.replace(/\$\$([\s\S]+?)\$\$/g, (m, expr: string) => tex(expr, true) ?? m);
  out = out.replace(/\\\[([\s\S]+?)\\\]/g, (m, expr: string) => tex(expr, true) ?? m);
  // Inline maths: \( … \) and $ … $
  out = out.replace(/\\\(([\s\S]+?)\\\)/g, (m, expr: string) => (looksLikeMath(expr) ? tex(expr, false) ?? m : m));
  out = out.replace(/(^|[^\\$])\$(?!\$)([^$\n]+?)\$(?!\$)/g, (m, pre: string, expr: string) =>
    looksLikeMath(expr) ? pre + (tex(expr, false) ?? `$${expr}$`) : m,
  );

  // Restore the code fences and inline code verbatim.
  return out.replace(/\u0000(\d+)\u0000/g, (_m, i: string) => fences[Number(i)] ?? "");
}

export interface MdContext {
  courseId: string;
  slug: string;
}

// Rewrite repo-relative links/images to the deployed URL scheme:
//   ../../images/x -> /images/<course>/x
//   ../<NN_slug>/page.md -> /<course>/<NN_slug>/<page>/
//   ./images/x or images/x -> /images/<course>/x
function rewriteHref(href: string, ctx?: MdContext): string {
  if (!ctx) return href;
  const base = `/${ctx.courseId}/${ctx.slug}/`;
  if (href.startsWith("../../images/")) return `/images/${ctx.courseId}/` + href.slice("../../images/".length);
  if (href.startsWith("../images/")) return `/images/${ctx.courseId}/` + href.slice("../images/".length);
  if (href.startsWith("./images/") || href.startsWith("images/")) {
    return `/images/${ctx.courseId}/` + href.replace(/^\.?\/?images\//, "");
  }
  const cross = href.match(/^\.\.\/(\d{2}_[a-z0-9_]+)\/(README|explanation|exercise|solution|vocabulary|quiz)\.md(#.*)?$/);
  if (cross) {
    const page = cross[2] === "README" ? "" : cross[2].toLowerCase() + "/";
    return `/${ctx.courseId}/${cross[1]}/${page}${cross[3] ?? ""}`;
  }
  const same = href.match(/^\.\/(README|explanation|exercise|solution|vocabulary|quiz)\.md(#.*)?$/);
  if (same) {
    const page = same[1] === "README" ? "" : same[1].toLowerCase() + "/";
    return base + page + (same[2] ?? "");
  }
  return href;
}

export function renderMarkdown(md: string, ctx?: MdContext): string {
  let hcount = 0;
  const renderer = new Renderer();
  (renderer as unknown as Record<string, unknown>).code = function (this: Renderer, token: { text: string; lang?: string }) {
    const lang = (token.lang || "").trim().split(/\s+/)[0].toLowerCase();
    if (lang === "mermaid") {
      return `<div class="mermaid">${esc(token.text)}</div>\n`;
    }
    const cls = lang ? ` class="language-${esc(lang)}"` : "";
    return `<pre class="code-block"><code${cls}>${esc(token.text)}</code></pre>\n`;
  };
  (renderer as unknown as Record<string, unknown>).heading = function (
    this: Renderer,
    token: { tokens: unknown[]; depth: number }
  ) {
    const inner = this.parser.parseInline(token.tokens as never) as string;
    const plain = inner.replace(/<[^>]+>/g, "");
    const slug = plain
      .trim()
      .toLowerCase()
      .replace(/[^\p{L}\p{N}]+/gu, "-")
      .replace(/^-+|-+$/g, "")
      .slice(0, 60);
    hcount += 1;
    return `<h${token.depth} id="h-${hcount}${slug ? "-" + slug : ""}">${inner}</h${token.depth}>\n`;
  };
  (renderer as unknown as Record<string, unknown>).image = function (
    token: { href: string; title?: string | null; text: string }
  ) {
    const src = rewriteHref(token.href || "", ctx);
    const title = token.title ? ` title="${esc(token.title)}"` : "";
    return `<img src="${esc(src)}" alt="${esc(token.text || "")}"${title} loading="lazy" />`;
  };
  (renderer as unknown as Record<string, unknown>).table = function (this: Renderer, token: never) {
    const out = Renderer.prototype.table.call(this, token);
    return `<div class="table-wrap">${out}</div>`;
  };
  (renderer as unknown as Record<string, unknown>).link = function (this: Renderer, token: never) {
    const t = token as unknown as { href: string; title?: string | null; text: string; tokens?: unknown[] };
    const href = rewriteHref(t.href || "", ctx);
    const internal = href.startsWith("/");
    const inner = this.parser.parseInline((t.tokens ?? []) as never) as string;
    const title = t.title ? ` title="${esc(t.title)}"` : "";
    const attrs = internal ? "" : ' target="_blank" rel="noopener noreferrer"';
    return `<a href="${esc(href)}"${title}${attrs}>${inner}</a>`;
  };
  return marked.parse(renderMath(md), { renderer, gfm: true, async: false }) as string;
}