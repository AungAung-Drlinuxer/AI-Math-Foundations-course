import { MultiServerMCPClient } from "langchain-mcp-adapters";
import jwt from "jsonwebtoken";

const token = jwt.sign({ sub: "probe", scope: "read write" }, "probe-secret", { expiresIn: "1h" });
const client = new MultiServerMCPClient({
  mcpServers: {
    probe: {
      url: "http://127.0.0.1:3999/mcp",
      headers: { Authorization: `Bearer ${token}` },
    },
  },
});
const tools = await client.getTools();
console.log("LANGCHAIN TOOLS:", tools.map((t) => t.name).join(","));
const echo = tools.find((t) => t.name === "echo");
if (!echo) throw new Error("echo tool not found");
console.log("SCHEMA:", JSON.stringify(echo.schema));
const out = await echo.invoke({ text: "adapter-probe" });
console.log("INVOKE:", JSON.stringify(out));
await client.close();
console.log("ADAPTER-PROBE-OK");