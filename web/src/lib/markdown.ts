import { marked, Renderer } from "marked";

function esc(s: string): string {
  return s
    .replace(/&/g, "&amp;")
    .replace(/</g, "&lt;")
    .replace(/>/g, "&gt;")
    .replace(/"/g, "&quot;");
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
  return marked.parse(md, { renderer, gfm: true, async: false }) as string;
}