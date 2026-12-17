// Workflow → MCP tool mapping။
// n8n workflow တစ်ခု (webhook trigger + data table node) ကို MCP tool descriptor တစ်ခုအဖြစ် ပြောင်းသည့် စည်းမျဉ်း။

export interface WorkflowNode {
  name: string;
  type: string;
  method?: "GET" | "POST";
  path?: string;
}

export interface WorkflowDefinition {
  name: string;
  nodes: WorkflowNode[];
}

export interface ToolDescriptor {
  name: string;
  description: string;
  inputSchema: Record<string, unknown>;
}

// n8n UI တွင် တည်ဆောက်မည့် workflow နှစ်ခု၏ ပုံစံ (node အမည်များသည် n8n ၏ node type အမည်များ ဖြစ်သည်)။
export const workflows: WorkflowDefinition[] = [
  {
    name: "books-insert",
    nodes: [
      {
        name: "Webhook",
        type: "n8n-nodes-base.webhook",
        method: "POST",
        path: "/webhook/books-insert",
      },
      { name: "Insert row", type: "n8n-nodes-base.dataTable" },
    ],
  },
  {
    name: "books-retrieve",
    nodes: [
      {
        name: "Webhook",
        type: "n8n-nodes-base.webhook",
        method: "GET",
        path: "/webhook/books-retrieve",
      },
      { name: "Get rows", type: "n8n-nodes-base.dataTable" },
    ],
  },
];

const INSERT_SCHEMA: Record<string, unknown> = {
  type: "object",
  properties: {
    title: { type: "string" },
    author: { type: "string" },
    year: { type: "integer" },
  },
  required: ["title", "author", "year"],
};

const RETRIEVE_SCHEMA: Record<string, unknown> = {
  type: "object",
  properties: {
    author: { type: "string" },
  },
  required: [],
};

// စည်းမျဉ်း — workflow အမည် "books-insert" မှ verb=insert, noun=books ကို ခွဲသည်။
// insert သည် row တစ်ခုတည်း ထည့်သဖြင့် singular "book" ကို သုံးသည်။
// retrieve သည် row များစွာ ပြန်ပေးသဖြင့် plural "books" ကို ထိန်းသည်။
export function workflowToTool(wf: WorkflowDefinition): ToolDescriptor {
  const webhook = wf.nodes.find((n) => n.type === "n8n-nodes-base.webhook");
  if (!webhook || !webhook.method || !webhook.path) {
    throw new Error(`workflow ${wf.name} has no webhook trigger`);
  }
  const [noun, verb] = wf.name.split("-");
  const toolName =
    verb === "insert" ? `insert_${noun.replace(/s$/, "")}` : `${verb}_${noun}`;
  const inputSchema = verb === "insert" ? INSERT_SCHEMA : RETRIEVE_SCHEMA;
  return {
    name: toolName,
    description: `n8n workflow "${wf.name}" — ${webhook.method} ${webhook.path}`,
    inputSchema,
  };
}
