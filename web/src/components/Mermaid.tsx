"use client";

import { useEffect } from "react";

export default function Mermaid({ html }: { html: string }) {
  useEffect(() => {
    let cancelled = false;
    (async () => {
      try {
        const mermaid = (await import("mermaid")).default;
        mermaid.initialize({
          startOnLoad: false,
          theme: "base",
          securityLevel: "strict",
          fontFamily: "'Noto Sans Myanmar', 'Padauk', 'Myanmar Text', system-ui, sans-serif",
          themeVariables: {
            primaryColor: "#eef2ff",
            primaryTextColor: "#1e293b",
            primaryBorderColor: "#6366f1",
            lineColor: "#64748b",
            secondaryColor: "#f5f3ff",
            tertiaryColor: "#f8fafc",
            fontSize: "15px",
            clusterBkg: "#f8fafc",
            clusterBorder: "#cbd5e1",
          },
        });
        if (cancelled) return;
        const nodes = Array.from(document.querySelectorAll<HTMLElement>(".md .mermaid"));
        // Render one diagram at a time so a single bad diagram cannot stop the rest,
        // and keep the source visible (with a marker) when one fails.
        for (const node of nodes) {
          if (node.dataset.rendered === "1") continue;
          try {
            await mermaid.run({ nodes: [node], suppressErrors: true });
            node.dataset.rendered = "1";
            if (!node.querySelector("svg")) throw new Error("no svg produced");
          } catch (e) {
            console.error("mermaid render failed", e);
            node.classList.add("mermaid-error");
            node.dataset.rendered = "error";
          }
        }
      } catch (e) {
        console.error("mermaid render failed", e);
      }
    })();
    return () => {
      cancelled = true;
    };
  }, [html]);

  return null;
}
