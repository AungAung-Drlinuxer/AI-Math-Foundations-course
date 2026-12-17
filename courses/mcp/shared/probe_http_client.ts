import { Client } from "@modelcontextprotocol/sdk/client/index.js";
import { StreamableHTTPClientTransport } from "@modelcontextprotocol/sdk/client/streamableHttp.js";
import jwt from "jsonwebtoken";

const token = jwt.sign({ sub: "probe", scope: "read write" }, "probe-secret", { expiresIn: "1h" });
const client = new Client({ name: "http-probe-client", version: "1.0.0" });
const transport = new StreamableHTTPClientTransport(new URL("http://127.0.0.1:3999/mcp"), {
  requestInit: { headers: { Authorization: `Bearer ${token}` } },
});
await client.connect(transport);
const tools = await client.listTools();
console.log("HTTP TOOLS:", tools.tools.map((t) => t.name).join(","));
const res = await client.callTool({ name: "echo", arguments: { text: "မင်္ဂလာပါ" } });
console.log("HTTP CALL:", JSON.stringify(res.content));
await client.close();
console.log("HTTP-PROBE-OK");