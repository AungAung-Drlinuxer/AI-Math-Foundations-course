import { marked, Renderer } from "marked";

function esc(s: string): string {
  return s
    .replace(/&/g, "&amp;")
    .replace(/</g, "&lt;")
    .replace(/>/g, "&gt;")
    .replace(/"/g, "&quot;");
}

export function renderMarkdown(md: string): string {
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
    let src = token.href || "";
    if (src.startsWith("../../images/")) src = "/images/" + src.slice("../../images/".length);
    else if (src.startsWith("./images/") || src.startsWith("images/")) src = "/images/" + src.replace(/^\.?\/?images\//, "");
    const title = token.title ? ` title="${esc(token.title)}"` : "";
    return `<img src="${esc(src)}" alt="${esc(token.text || "")}"${title} loading="lazy" />`;
  };

  (renderer as unknown as Record<string, unknown>).table = function (this: Renderer, token: never) {
    const out = Renderer.prototype.table.call(this, token);
    return `<div class="table-wrap">${out}</div>\n`;
  };

  (renderer as unknown as Record<string, unknown>).link = function (this: Renderer, token: never) {
    const out = Renderer.prototype.link.call(this, token);
    return out.replace("<a ", '<a target="_blank" rel="noopener noreferrer" ');
  };

  return marked.parse(md, { renderer, gfm: true, async: false }) as string;
}
