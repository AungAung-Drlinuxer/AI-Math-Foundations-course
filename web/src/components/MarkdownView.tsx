import { renderMarkdown } from "@/lib/markdown";
import Mermaid from "./Mermaid";

export default function MarkdownView({ md }: { md: string }) {
  const html = renderMarkdown(md);
  return (
    <div className="md-wrap">
      <article className="md" dangerouslySetInnerHTML={{ __html: html }} />
      <Mermaid html={html} />
    </div>
  );
}
