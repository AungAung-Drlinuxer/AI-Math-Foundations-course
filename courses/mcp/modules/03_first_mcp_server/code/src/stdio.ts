import { StdioServerTransport } from "@modelcontextprotocol/sdk/server/stdio.js";
import { buildServer } from "./server.js";

// STDIO entry point — host (Cursor, Claude Desktop) က child process အဖြစ် spawn သည်။
// stdout သည် protocol channel ဖြစ်သဖြင့် log ကို stderr သို့သာ ရေးရမည်။
const server = buildServer();
await server.connect(new StdioServerTransport());
console.error("calculator server ready on stdio");
