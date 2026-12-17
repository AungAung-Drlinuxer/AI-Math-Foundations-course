// fixture.js — Open Library search.json ၏ local stand-in (network မရလျှင် သုံးသည်)
// ပုံစံသည် https://openlibrary.org/search.json?q=javascript&limit=3 ၏ အစစ်အမှန် response နှင့် တူသည်။
export const searchFixture = {
  numFound: 3021,
  start: 0,
  numFoundExact: true,
  q: "javascript",
  docs: [
    {
      title: "JavaScript: The Definitive Guide",
      author_name: ["David Flanagan"],
      first_publish_year: 1996,
      edition_count: 23,
    },
    {
      title: "Eloquent JavaScript",
      author_name: ["Marijn Haverbeke"],
      first_publish_year: 2011,
      edition_count: 12,
    },
    {
      title: "You Don't Know JS Yet",
      author_name: ["Kyle Simpson"],
      first_publish_year: 2020,
      edition_count: 6,
    },
  ],
};
