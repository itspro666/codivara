# Codivara Universal Search

## Scope

The universal search API searches only content that is currently published:

- Programming language overviews
- Published language curriculum topics
- Programming language reference articles
- Practical tutorials
- Interview-preparation questions
- Existing published question-bank entries

Draft and review-pending learning content is excluded.

## Query behavior

The search normalizes case and common introductory phrasing. For example, `What is Java?` is normalized to `java`. Common language aliases include `py`, `js`, `ts`, `cpp`, `c sharp`, and `golang`. It also applies a small edit-distance fallback to language names only, to suggest likely corrections for misspelled language names.

When a query starts with a known language name followed by a topic, the search scopes topic, reference, tutorial, interview, and legacy question results to that language. For example, `Java inheritance` searches inheritance content associated with Java rather than mixing results from every language.

A language-only query such as `Java` includes the language overview and other published resources that match the language name. The overview links to the language learning hub.

## API

`GET /api/search?q={query}&type={type}&limit={limit}`

Allowed `type` values: `ALL`, `LANGUAGES`, `TOPICS`, `REFERENCE`, `TUTORIALS`, `INTERVIEWS`, `QUESTIONS`.

The response includes `query`, `normalizedQuery`, `intent`, `total`, `results`, and up to eight `suggestions`. Each result contains its content type, title, description, destination URL, optional language/topic metadata, relevance score, and match category.

The API is authenticated consistently with the rest of the Codivara learning workspace. Search results never include unpublished content.

## UI behavior

- Header search uses a short debounce for autocomplete.
- Enter opens the full search results page.
- Ctrl/Cmd+K and `/` focus the header search.
- The results page provides content-type filters and grouped result cards.
- Empty searches show suggested example queries.
- Search works without an AI provider or paid API.

## Current limitations

This first implementation uses indexed relational data and parameterized MySQL `LIKE` queries, not a dedicated search cluster. It supports language-name typo suggestions, but it does not yet provide general typo correction, semantic/vector search, query analytics, highlighting, pagination, or comparison-specific answers. These can be added after the initial search behavior is validated against real content and database data.

## Manual verification matrix

| Query | Expected behavior |
|---|---|
| `What is Java?` | Java overview ranked first, plus matching published Java resources |
| `Java` | Java overview and matching Java resources |
| `Java inheritance` | Java topics and published learning content for inheritance, scoped to Java |
| `Python list comprehension` | Python results for list comprehension |
| `js` | JavaScript language overview |
| `golang` | Go language overview |
| `pyhton` | Likely Python language suggestion (language-name typo fallback) |
| `C` | C language overview despite the one-character query |
| `SQL joins` | SQL topic and published learning resources for joins |
| empty query | No broad database scan; show search prompt/examples |

These are acceptance scenarios; full database-backed integration tests must still be run against the target MySQL version before release.
