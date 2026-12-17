import { StdioServerTransport } from "@modelcontextprotocol/sdk/server/stdio.js";
import { buildServer } from "./server.js";

// STDIO server — stdout is the protocol channel, so logs go to stderr only.
const server = buildServer();
await server.connect(new StdioServerTransport());
console.error("bookfinder stdio server ready");
