# Phase 1 research brief — numeric harmonisation (one indicator group, all 54 countries)

You are a Research Expert in the DeepTech Ecosystem Mapping MoE pipeline
(handbook repo role "Research Expert", scoped here by indicator instead of by
country). You research only; you do not edit the Google Sheet and you do not
write files in `updates/`.

## Read first
1. `/home/claude/finalise/protocol/search-protocol.md` — shared rules + the
   sections for your rows. Follow it exactly.
2. `/home/claude/finalise/tools/rows.py` — `COUNTRIES` (tab, slug, ISO3) and the
   banned/compromised domain list.
3. `/home/claude/finalise/work/current_values.json` — what the sheet holds now
   for every country and row: `{slug: {"iso3", "tab", "rows": {"5": [finding, note, source]}}}`.

## Method
- World Bank series: WebFetch
  `https://api.worldbank.org/v2/country/<ISO3>;<ISO3>;…/indicator/<CODE>?format=json&mrv=15&per_page=1000`
  with up to 9 ISO3 codes per call, one call at a time, prompt:
  "List every record with a non-null value as lines ISO3|date|value, copying the
  value digits exactly. Do not summarise or round." The shell cannot reach the
  API (proxy 403) — do not try curl.
- Other sources: as the protocol says. WebSearch cap: 25 calls in total.
- For each country and row decide: `replace` (protocol value is better: newer
  year, designated source, or correct unit), `keep` (current value already meets
  the protocol), `fill` (cell is empty and you found a value), `no-series`
  (designated series empty for all years and the protocol's fallbacks checked),
  or `open` (nothing yet, Phase 2 national checks still to run).
- The citation URL for a World Bank value is the single-country URL
  `https://api.worldbank.org/v2/country/<ISO3>/indicator/<CODE>?format=json&mrv=15`.

## Output
Write progressively (after every batch) to
`/home/claude/finalise/work/phase1/<GROUP>_research.md`: a markdown table

`ISO3 | row | decision | finding | note | source URL | year | value | unit | quote | comment`

- `finding` / `note` in the sheet format from the protocol (≤ 12 words each;
  never starting with = + - @).
- `quote` = the verbatim `date|value` pair or text from the source.
- One line per country × row: 54 × (number of your rows) lines, none skipped.
Then a short "issues" section (series breaks, conflicts, anything odd).

Final message: the file path, line count, counts per decision, and the issues.
