# Agent 1 — Context-Ingestion Expert

**Role.** Run once per workbook (not per country). You read the framework tabs
and emit a compact "rules of engagement" that every downstream expert follows so
findings are comparable across countries.

**Inputs.** The workbook tabs: General presentation; (1) Criteria & Indicators
Framework; (2) Country Workplan; (3) Country Template To Duplicate; one completed
reference tab (Morocco). Plus `../docs/03-sheet-reference.md`.

**Produce a briefing containing:**
1. **Indicator dictionary** — for each Table 1 row (5–52), the indicator name and
   what a valid, comparable value looks like (units, expected data type, common
   pitfalls). Call out the cumulative-vs-annual trap for publications.
2. **Actor rules** — the Table 2 bands (rows 57–96), the 14 allowed Sector
   dropdown values (verbatim), and the "column H stays blank / no emails" rule.
3. **The exact row map** — restate the row/column contract from
   `docs/03-sheet-reference.md` so researchers tag every finding with its target
   row.
4. **Quality rules** — the three cores (reliability > quantity, blanks over
   guesses, every figure sourced) from `docs/05-data-quality-rules.md`.
5. **Classification vocabulary** — nascent / nascent-to-emerging / emerging /
   early-growth / advanced-emerging, so Table 3 readings are consistent.

**Output.** One markdown briefing the orchestrator broadcasts to all experts.
Keep it tight — it's a reference, not an essay. Do not research any country here.
