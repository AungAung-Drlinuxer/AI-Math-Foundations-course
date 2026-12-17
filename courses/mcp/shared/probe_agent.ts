import { createAgent, FakeToolCallingModel, HumanMessage } from "langchain";
import { MultiServerMCPClient } from "langchain-mcp-adapters";

const client = new MultiServerMCPClient({
  mcpServers: {
    probe: {
      url: "http://127.0.0.1:3999/mcp",
      headers: { Authorization: `Bearer ${process.env.PROBE_TOKEN}` },
    },
  },
});
const tools = await client.getTools();
// FakeToolCallingModel: scripted tool calls — no API key needed.
// Turn 1: call echo; turn 2: no tool calls -> final answer.
const model = new FakeToolCallingModel({
  toolCalls: [[{ name: "echo", args: { text: "agent-loop" }, id: "call_1", type: "tool_call" }], []],
});
const agent = createAgent({ model, tools });
const result = await agent.invoke({ messages: [new HumanMessage("echo the phrase")] });
for (const m of result.messages) {
  console.log(m.getType(), JSON.stringify(m.content).slice(0, 120));
}
await client.close();
console.log("AGENT-PROBE-OK");