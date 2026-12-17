// Bookfinder core logic — Open Library public API wrapper.
// No API key required. Node built-in fetch is used (Node v26.10.0).

export interface BookDoc {
  title?: string;
  author_name?: string[];
  first_publish_year?: number;
  key?: string;
}

export interface SearchOutcome {
  numFound: number;
  books: BookDoc[];
  source: "live" | "fixture";
}

// Real Open Library response captured live on 2026-12-17
// (q=the lord of the rings, limit=3). Used only as offline fallback.
export const FIXTURE_JSON = `{"numFound":1131,"start":0,"numFoundExact":true,"num_found":1131,"documentation_url":"https://openlibrary.org/dev/docs/api/search","q":"the lord of the rings","offset":null,"docs":[{"author_name":["J.R.R. Tolkien"],"first_publish_year":1954,"key":"/works/OL27448W","title":"The Lord of the Rings"},{"author_name":["J.R.R. Tolkien"],"first_publish_year":1954,"key":"/works/OL27513W","title":"The Fellowship of the Ring"},{"author_name":["J.R.R. Tolkien"],"first_publish_year":1954,"key":"/works/OL27479W","title":"The Two Towers"}]}`;

export function normalizeQuery(raw: string): string {
  return raw.trim().replace(/\s+/g, " ");
}

export function clampLimit(limit: number): number {
  return Math.min(20, Math.max(1, Math.floor(limit)));
}

export function buildSearchUrl(query: string, limit: number): string {
  const q = encodeURIComponent(normalizeQuery(query));
  return `https://openlibrary.org/search.json?q=${q}&limit=${clampLimit(limit)}&fields=title,author_name,first_publish_year,key`;
}

export function parseSearchPayload(
  payload: unknown,
  limit: number,
): { numFound: number; books: BookDoc[] } {
  if (typeof payload !== "object" || payload === null) {
    throw new Error("Open Library response is not an object");
  }
  const obj = payload as Record<string, unknown>;
  const numFound = typeof obj.numFound === "number" ? obj.numFound : 0;
  const docs = Array.isArray(obj.docs) ? obj.docs : [];
  const books: BookDoc[] = [];
  for (const d of docs) {
    if (typeof d !== "object" || d === null) continue;
    const doc = d as Record<string, unknown>;
    if (typeof doc.title !== "string") continue;
    books.push({
      title: doc.title,
      author_name: Array.isArray(doc.author_name)
        ? doc.author_name.filter((a): a is string => typeof a === "string")
        : undefined,
      first_publish_year:
        typeof doc.first_publish_year === "number" ? doc.first_publish_year : undefined,
      key: typeof doc.key === "string" ? doc.key : undefined,
    });
    if (books.length >= clampLimit(limit)) break;
  }
  return { numFound, books };
}

export function formatBooks(books: BookDoc[]): string {
  if (books.length === 0) return "No books found.";
  return books
    .map((b, i) => {
      const author = b.author_name && b.author_name.length > 0 ? b.author_name.join(", ") : "Unknown author";
      const year = b.first_publish_year ?? "n.d.";
      return `${i + 1}. ${b.title ?? "Untitled"} — ${author} (${year}) [${b.key ?? "no-key"}]`;
    })
    .join("\n");
}

export async function searchBooks(query: string, limit = 5): Promise<SearchOutcome> {
  const q = normalizeQuery(query);
  if (q === "") throw new Error("query must not be empty");
  const lim = clampLimit(limit);
  const url = buildSearchUrl(q, lim);
  try {
    const res = await fetch(url, {
      signal: AbortSignal.timeout(15000),
      headers: { Accept: "application/json" },
    });
    if (!res.ok) throw new Error(`Open Library HTTP ${res.status}`);
    const payload: unknown = await res.json();
    const parsed = parseSearchPayload(payload, lim);
    return { ...parsed, source: "live" };
  } catch {
    // Offline fallback — deterministic fixture captured from a real live run.
    const parsed = parseSearchPayload(JSON.parse(FIXTURE_JSON), lim);
    return { ...parsed, source: "fixture" };
  }
}
