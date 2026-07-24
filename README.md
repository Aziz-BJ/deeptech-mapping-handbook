# DeepTech Ecosystem Mapping — Contributor Handbook

A reproducible playbook for completing country tabs in the **DeepTech Ecosystem
Mapping Project** Google Sheet. It exists so anyone can pick up where the last
contributor stopped and produce country tabs of the **same quality and format**.

> The workbook maps the deep-tech / science-and-technology innovation ecosystem
> of African countries across three tables per country: a ~48-indicator snapshot,
> an actor map (the "CRM"), and a short preliminary reading.

---

## Why this repo exists (read this first)

Quality drifted **up** over time, and the reason was process, not luck. Early
countries (e.g. South Africa, Egypt, Kenya) were done **before** a disciplined
method existed — often only the actor map (Table 2) was filled, with lighter
sourcing. Later countries (Morocco, Ethiopia, Uganda, Mauritius, Tanzania,
Namibia…) are noticeably better because every one of them went through the same
pipeline:

1. **Read the whole workbook first** — not just a country tab, but the framework
   tabs that define what each indicator *means* and what a good actor looks like.
2. **Research before touching the sheet** — a structured research pass that
   produces a sourced markdown file per country, with a hard rule: *reliable
   sources over quantity, and blanks over guesses.*
3. **Build all three tables** to a fixed row/column map, with consistent titles.
4. **Verify** every band before moving on.

If you follow the pipeline, you inherit the quality. If you freestyle, you get
the early-country result. **Backfilling the older countries to this standard is
the single highest-value follow-up task** — see `docs/06-backfill-plan.md`.

---

## Repo structure

```
.
├── README.md                      ← you are here
├── docs/
│   ├── 01-methodology.md          End-to-end process, start to finish
│   ├── 02-research-prompt.md      The exact research brief to run per country
│   ├── 03-sheet-reference.md      Exact rows, columns, titles, dropdown values
│   ├── 04-data-entry-pipeline.md  How to type into the canvas-rendered sheet
│   ├── 05-data-quality-rules.md   The rules that produced the quality jump
│   ├── 06-backfill-plan.md        How to bring old countries up to standard
│   ├── 07-source-link-highlighting.md  Optional "jump-to-text" source links
│   ├── 08-verification.md         What to check before calling a country done
│   └── SKILL-reference.md         Deep reference (full workbook context)
├── templates/
│   └── research-output-template.md     Shape every research file to this
├── examples/
│   ├── research_ethiopia_uganda.md     Real research outputs — copy the bar
│   ├── research_mauritius_tanzania.md
│   └── research_namibia.md
└── CHECKLIST.md                   Per-country tick-list (print this)
```

Read the docs in numeric order the first time. After that, `CHECKLIST.md` plus
`docs/03-sheet-reference.md` are all you need per country.

---

## Quickstart (one country, ~condensed)

1. **Pick the next country** from the Country Workplan tab (status ≠ Done).
2. **Research it** → `docs/02-research-prompt.md`. Save output as
   `research_<country>.md` shaped like `templates/research-output-template.md`.
3. **Create the tab**: duplicate the last country tab, rename it, clear the old
   data, overwrite the four titles → `docs/04-data-entry-pipeline.md`.
4. **Fill Tables 1, 2, 3** using the row map in `docs/03-sheet-reference.md` and
   the rules in `docs/05-data-quality-rules.md`.
5. **Verify** → `docs/08-verification.md`, then set the country to **Done** in
   the Workplan tab.

---

## The workbook

- **File:** DeepTech Ecosystem Mapping Project – Intern Brief (Google Sheets).
- **Sheet ID:** `1ZjOmeWyPT711nFa1mVokLlozcVDZvvJsXeIKkUckzAk`
- Keep the ID out of any public README if the sheet is private. It's included
  here only because this handbook assumes the working team already has access.

---

## Tooling assumptions

The country-building work was done by driving Google Sheets through a browser
automation layer (screenshots + keyboard + a "name box" navigator) because the
grid is **canvas-rendered** — there is no HTML DOM to write to. A human doing
this by hand follows the *exact same steps* (name box, type, Tab, Enter); the
docs are written so either a person or an agent can execute them. If you prefer,
the same data can be entered via the Google Sheets API — the row/column map in
`docs/03-sheet-reference.md` is the contract either way.
