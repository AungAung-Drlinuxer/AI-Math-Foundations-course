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
        await mermaid.run({ nodes });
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
