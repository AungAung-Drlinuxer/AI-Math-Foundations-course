import { renderMarkdown, type MdContext } from "@/lib/markdown";
import Mermaid from "./Mermaid";

export default function MarkdownView({ md, ctx }: { md: string; ctx?: MdContext }) {
  const html = renderMarkdown(md, ctx);
  return (
    <div className="md-wrap">
      <article className="md" dangerouslySetInnerHTML={{ __html: html }} />
      <Mermaid html={html} />
    </div>
  );
}