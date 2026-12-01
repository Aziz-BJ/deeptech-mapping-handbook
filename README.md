# DeepTech Ecosystem Mapping — Contributor Handbook

> **Status: all 54 African countries are mapped and every Workplan row is Done (Oct 2026).**
> How it was done, what the audit found and how reliable it is: [`docs/09-full-run-2026-10.md`](docs/09-full-run-2026-10.md).
> Method is now **v3**: researcher → independent verifier → synthetic-paste entry → read-back, with **every agent on the strong model (no cheaper models)**.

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
├── docs/                          THE METHOD (read in order the first time)
│   ├── 01-methodology.md          End-to-end process, start to finish
│   ├── 02-research-prompt.md      The exact research brief to run per country
│   ├── 03-sheet-reference.md      Exact rows, columns, titles, dropdown values
│   ├── 04-data-entry-pipeline.md  How to type into the canvas-rendered sheet
│   ├── 05-data-quality-rules.md   The rules that produced the quality jump
│   ├── 06-backfill-plan.md        How to bring old countries up to standard
│   ├── 07-source-link-highlighting.md  Optional "jump-to-text" source links
│   ├── 08-verification.md         What to check before calling a country done
│   ├── 09-full-run-2026-10.md     The Oct-2026 54-country run, v3 method, reliability
│   └── SKILL-reference.md         Deep reference (full workbook context)
├── moe/                           THE MULTI-AGENT UPGRADE (optional, higher accuracy)
│   ├── 00-architecture.md         Expert roster, routing, the cross-check gate
│   ├── agents/                    8 ready-to-paste agent role briefs
│   └── demo/                      A real run — incl. errors the gate caught
├── pipeline/                      v3 AGENT SPECS + SCRIPTS (what actually ran)
│   ├── audit_spec.md / new_spec.md   Researcher briefs (audit / new country)
│   ├── verify_spec.md                Independent verifier → paste-ready TSVs
│   ├── entry_spec.md / entry_new_spec.md  Browser entry (synthetic paste, tab creation, tracker)
│   ├── mkbatch.py                    TSV → browser_batch paste actions
│   └── hashes.py, mkcheck.py, check.js  Read-back hash verification
├── data/2026-10-full-run/         Per-country research, gaps, pre-audit snapshots (53 countries)
├── templates/
│   └── research-output-template.md     Shape every research file to this
├── examples/
│   ├── research_ethiopia_uganda.md     Real research outputs — copy the bar
│   ├── research_mauritius_tanzania.md
│   └── research_namibia.md             (cross-check audited; corrections applied)
└── CHECKLIST.md                   Per-country tick-list (print this)
```

Read `docs/` in numeric order the first time. After that, `CHECKLIST.md` plus
`docs/03-sheet-reference.md` are all you need per country.

---

## Two ways to run this

**A. Solo / manual (baseline).** One person follows `docs/` start to finish.
Fully sufficient — this is how Morocco→Tanzania were built.

**C. v3 pipeline (what built all 54 countries).** Researcher → independent
verifier → synthetic-paste entry → read-back, all agents on the strong model.
See `pipeline/` and `docs/09-full-run-2026-10.md`.

**B. Mixture-of-Experts (higher accuracy).** Split the work across specialist
agents — two parallel domain researchers, then a **Cross-Check / Verification
agent** that independently re-fetches every source and verdicts each row
`PASS / FLAG / FAIL / UNVERIFIABLE` before anything reaches the sheet, then
synthesis → entry → QA. See **[`moe/`](moe/)**.

Why B exists: run against Namibia's already-"finished" research, the gate
returned **24 PASS · 7 FLAG · 0 FAIL · 3 UNVERIFIABLE** and caught real errors
(a wrong university enrolment and faculty count, an unsupported "52%" statistic,
an over-stated institute headcount, a stale ranking) that ordinary review had
missed. Those corrections are now applied in `examples/research_namibia.md`.
Whichever mode you use, the data-quality rules in `docs/05` are identical.

---

## Quickstart (one country, ~condensed)

1. **Pick the next country** from the Country Workplan tab (status ≠ Done).
2. **Research it** → `docs/02-research-prompt.md`. Save output as
   `research_<country>.md` shaped like `templates/research-output-template.md`.
   *(MoE mode: dispatch the two research experts in parallel — `moe/agents/`.)*
3. **Cross-check the sources** → run the verification pass before entry.
   *(MoE mode: `moe/agents/crosscheck-verification-expert.md`. Solo mode: at
   minimum re-open every source URL and confirm it states the figure.)*
4. **Create the tab**: duplicate the last country tab, rename it, clear the old
   data, overwrite the four titles → `docs/04-data-entry-pipeline.md`.
5. **Fill Tables 1, 2, 3** using the row map in `docs/03-sheet-reference.md` and
   the rules in `docs/05-data-quality-rules.md`. Enter only what passed step 3.
6. **Verify** → `docs/08-verification.md`, then set the country to **Done** in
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
