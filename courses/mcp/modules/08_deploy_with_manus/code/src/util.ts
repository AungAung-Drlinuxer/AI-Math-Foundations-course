import type {
  CallToolResult,
  CompatibilityCallToolResult,
} from "@modelcontextprotocol/sdk/types.js";

// callTool's default result type is a union that includes the legacy
// { toolResult } shape, so narrow on "content" before reading it.
export function printTextContent(
  label: string,
  res: CallToolResult | CompatibilityCallToolResult,
): void {
  if (!("content" in res) || !Array.isArray(res.content)) return;
  for (const c of res.content) {
    if (c.type === "text") console.log(`${label}\n${c.text}`);
  }
}
