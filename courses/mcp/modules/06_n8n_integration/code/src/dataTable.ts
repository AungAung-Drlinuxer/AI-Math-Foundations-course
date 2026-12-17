// In-memory data table — n8n Data Table node ၏ local stand-in။
// n8n cloud account မလိုဘဲ insert/retrieve သဘောတရားကို တူညီစွာ သရုပ်ပြသည်။

export interface Book {
  id: number;
  title: string;
  author: string;
  year: number;
}

export interface BookInput {
  title: string;
  author: string;
  year: number;
}

export type ValidationResult =
  | { ok: true; value: BookInput }
  | { ok: false; error: string };

// Webhook payload validation — n8n workflow ထဲမှ validation node ၏ အလုပ်ကို ကိုယ်တိုင်ရေးထားသည်။
export function validateBookPayload(body: unknown): ValidationResult {
  if (typeof body !== "object" || body === null || Array.isArray(body)) {
    return { ok: false, error: "body must be a JSON object" };
  }
  const b = body as Record<string, unknown>;
  if (typeof b.title !== "string" || b.title.trim() === "") {
    return { ok: false, error: "title must be a non-empty string" };
  }
  if (typeof b.author !== "string" || b.author.trim() === "") {
    return { ok: false, error: "author must be a non-empty string" };
  }
  if (
    typeof b.year !== "number" ||
    !Number.isInteger(b.year) ||
    b.year < 1 ||
    b.year > 2100
  ) {
    return { ok: false, error: "year must be an integer between 1 and 2100" };
  }
  return { ok: true, value: { title: b.title, author: b.author, year: b.year } };
}

export function createDataTable() {
  const rows: Book[] = [];
  let nextId = 1;
  return {
    insert(input: BookInput): Book {
      const row: Book = { id: nextId, ...input };
      nextId += 1;
      rows.push(row);
      return row;
    },
    list(author?: string): Book[] {
      if (author === undefined) return [...rows];
      const needle = author.toLowerCase();
      return rows.filter((r) => r.author.toLowerCase() === needle);
    },
    count(): number {
      return rows.length;
    },
  };
}

export type DataTable = ReturnType<typeof createDataTable>;
