import { McpServer } from "@modelcontextprotocol/sdk/server/mcp.js";
import { z } from "zod";
import { searchBooks, formatBooks, normalizeQuery, clampLimit } from "./bookfinder.js";

// One McpServer instance per session — a Protocol cannot connect twice.
export function buildServer(): McpServer {
  const server = new McpServer({ name: "bookfinder", version: "1.0.0" });
  server.registerTool(
    "search_books",
    {
      description:
        "Search books via the Open Library public API (no API key). Returns title, author, first publish year and work key.",
      inputSchema: { query: z.string(), limit: z.number().optional() },
    },
    async ({ query, limit }) => {
      const q = normalizeQuery(query);
      if (q === "") {
        return { content: [{ type: "text", text: "Query must not be empty." }], isError: true };
      }
      const lim = clampLimit(limit ?? 5);
      const { numFound, books, source } = await searchBooks(q, lim);
      const text = `Found ${numFound} books (source: ${source}). Top ${books.length}:\n${formatBooks(books)}`;
      return { content: [{ type: "text", text }] };
    },
  );
  return server;
}
