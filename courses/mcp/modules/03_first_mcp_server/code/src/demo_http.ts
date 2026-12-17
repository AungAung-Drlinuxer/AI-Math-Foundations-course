import { Client } from "@modelcontextprotocol/sdk/client/index.js";
import { StreamableHTTPClientTransport } from "@modelcontextprotocol/sdk/client/streamableHttp.js";
import { createCalculatorApp } from "./http_app.js";

// In-process demo — server ကို ဤ script ထဲတွင် start → client run → close။
// Background process ကျန်မနေစေရန် finally block တွင် အားလုံး ပိတ်သည်။
const app = createCalculatorApp();
const httpServer = app.listen(3903);
await new Promise<void>((resolve) => httpServer.once("listening", () => resolve()));
console.error("calculator http server listening on :3903");

const client = new Client({ name: "calculator-client", version: "1.0.0" });
const transport = new StreamableHTTPClientTransport(new URL("http://127.0.0.1:3903/mcp"));

try {
  await client.connect(transport);

  const tools = await client.listTools();
  console.log("TOOLS:", tools.tools.map((t) => t.name).join(","));

  const add = await client.callTool({ name: "add", arguments: { a: 12, b: 30 } });
  console.log("ADD:", JSON.stringify(add.content));

  const sub = await client.callTool({ name: "subtract", arguments: { a: 50, b: 8 } });
  console.log("SUBTRACT:", JSON.stringify(sub.content));

  const mul = await client.callTool({ name: "multiply", arguments: { a: 6, b: 7 } });
  console.log("MULTIPLY:", JSON.stringify(mul.content));

  const div = await client.callTool({ name: "divide", arguments: { a: 144, b: 12 } });
  console.log("DIVIDE:", JSON.stringify(div.content));

  const bad = await client.callTool({ name: "divide", arguments: { a: 5, b: 0 } });
  console.log("DIVIDE-ZERO isError:", bad.isError, JSON.stringify(bad.content));

  const invalid = await client.callTool({ name: "add", arguments: { a: "x", b: 2 } });
  console.log("INVALID-ARGS isError:", invalid.isError);

  const read = await client.readResource({ uri: "calc://history" });
  const first = read.contents[0];
  console.log("HISTORY:", "text" in first ? first.text : JSON.stringify(first));

  const prompts = await client.listPrompts();
  console.log("PROMPTS:", prompts.prompts.map((p) => p.name).join(","));
  const got = await client.getPrompt({
    name: "calc_prompt",
    arguments: { expression: "(12 + 30) / 6" },
  });
  console.log("PROMPT MSG:", JSON.stringify(got.messages));
} finally {
  await client.close();
  await new Promise<void>((resolve, reject) =>
    httpServer.close((err) => (err ? reject(err) : resolve())),
  );
}
console.log("HTTP-DEMO-OK");
