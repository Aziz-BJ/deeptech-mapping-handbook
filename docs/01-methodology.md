# 01 — Methodology (end to end)

This is the whole process for taking one country from "empty" to "done,"
in order. Each phase links to the doc with the exact detail.

## Phase 0 — Orient (do once, not per country)

Before building any country, understand the workbook. Open and read, in full:

- **General presentation** tab — the project's objective and the six deliverables.
- **(1) Criteria & Indicators Framework** tab — defines every Table 1 indicator
  and its expected data type, and the CRM (Table 2) column guidelines. This is
  what makes findings *comparable* across countries.
- **(2) Country Workplan** tab — the master list of countries and their status.
- **(3) Country Template To Duplicate** tab — the blank template every country
  tab is a copy of.
- One or two **completed** country tabs (Morocco is the richest) to see the bar.

`docs/SKILL-reference.md` contains the distilled version of all of the above so
you don't have to re-derive it. Read it once.

**Why this matters:** the early countries skipped this and filled cells from
generic web knowledge. Comparable, framework-aligned data is the difference.

## Phase 1 — Research (before the sheet)

Do **all** fact-finding before you type anything into Google Sheets.

- Run the research brief in `docs/02-research-prompt.md` for the country (one
  country, or a pair). If you're using an agent, dispatch it as an independent
  research task and have it **write a markdown file**, e.g. `research_kenya.md`.
- Shape the output like `templates/research-output-template.md`.
- Enforce the data-quality rules (`docs/05-data-quality-rules.md`) *inside* the
  research step — every number carries a real source URL, blanks where
  unverified, cumulative-vs-annual labelled, dated figures flagged.
- Expect **less** from less-developed markets. A lean, correct tab beats a full,
  half-invented one. (Morocco-tier countries are the exception — go deep.)

Output of this phase: a sourced research file you can map straight onto rows.

## Phase 2 — Create the tab

Mechanics in `docs/04-data-entry-pipeline.md`. In summary:

1. **Duplicate the last country tab** (right-click its sheet tab → Duplicate).
   The copy — "Copy of X" — lands at the end of the country block automatically,
   which is where you want it. (Duplicating a *finished* tab is fine; you clear
   its data next.)
2. **Rename** the copy to the country (double-click the tab, select all, type).
3. **Clear the inherited data** in three ranges (this preserves the template's
   labels, dropdown validation and formatting):
   - `D5:F52`  (Table 1 findings/notes/sources)
   - `C57:I96` (Table 2 actor rows)
   - `C101:E107` (Table 3 readings)
4. **Overwrite the four titles** with the new country name (see
   `docs/03-sheet-reference.md` for exact strings, including the template's
   `Counntry` spelling which is kept for consistency).

## Phase 3 — Fill the three tables

Row/column map: `docs/03-sheet-reference.md`. Typing mechanics:
`docs/04-data-entry-pipeline.md`.

- **Table 1** (rows 5–52): fill only the indicators you have a reliable source
  for; leave the rest blank. Columns D (finding), E (note), F (source URL).
- **Table 2** (rows 57–96): a few strong, verifiable actors per band beat many
  weak ones. Column E is a **dropdown** — type one of the 14 exact allowed
  values. Leave column H (General Contact) **blank**, always.
- **Table 3** (rows 101–107): the seven-line preliminary reading — overall
  maturity, strengths, gaps, most promising areas, ecosystem model,
  classification, what to investigate next.

## Phase 3.5 — Cross-check the sources (the gate)

**Do this before anything reaches the sheet.** Independently re-verify every
sourced row: the URL must resolve *and* the page must actually state the claim.
Second-source the load-bearing figures (R&D %, funding totals, ecosystem rank).
Verdict each row `PASS / FLAG / FAIL / UNVERIFIABLE`; correct or blank the FLAGs,
and never enter a FAIL.

Running the **MoE pipeline** (`../moe/`) does this with a dedicated
[Cross-Check / Verification agent](../moe/agents/crosscheck-verification-expert.md).
It is worth it: on Namibia it caught a wrong university enrolment/faculty count,
an unsupported "52%" statistic, an over-stated institute headcount and a stale
ranking — in research that had already been treated as finished.

## Phase 4 — Verify and close out

`docs/08-verification.md`. Screenshot each band, confirm the sector chips render,
confirm titles and the Table 3 header say the right country, confirm blanks are
intentional (not accidental deletions). Then set the country to **Done** in the
Country Workplan tab.

## Phase 5 — Optional polish

`07-source-link-highlighting.md`: upgrade Table 1 source URLs so a click
jumps to and highlights the exact figure on the page. Nice-to-have, not required.
