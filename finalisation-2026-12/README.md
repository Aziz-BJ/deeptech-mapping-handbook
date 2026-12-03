# Research finalisation pass — December 2026

Run 1–3 Dec 2026 by Claude for Aziz. Its goal was to finish Table 1 before the
countries are clustered (Deliverable 3).

**Goal.** Every in-scope Table 1 cell must end in one of four statuses:
- **VERIFIED**: a value with a source URL.
- **ABSENT**: a source states the thing does not exist.
- **NO-SERIES**: the designated international series is empty for every year.
- **NOT-FOUND**: the full search list was run and nothing verifiable turned up.

In-scope means 40 rows × 54 countries = 2,160 cells. After that, the pass
builds the clustering dataset from the sheet itself.

## Result

| | Count |
|---|---|
| Open cells at the start (1 Dec) | 540, plus 40 filled cells with pre-2016 or cumulative values |
| Table 1 cells changed | **783**: 605 VERIFIED · 60 NO-SERIES · 37 ABSENT · 81 NOT-FOUND |
| Table 3 (mini-analysis) lines corrected | **114** |
| Open cells at the end | **0** |
| Entered in the sheet | 3 Dec 2026, through Claude in Chrome (650 paste blocks) |
| Read-back | Every change is present in a fresh export. A full-workbook diff against the pre-entry export shows no other cell changed. |

Coverage of the final dataset is 1,977 VERIFIED, 42 ABSENT, 60 NO-SERIES and
81 NOT-FOUND (`data/coverage-report.md`).

The weakest indicators are:
- R26 exits: 40% VERIFIED or ABSENT;
- R9 researchers per million: 62%;
- R5 R&D spend: 66%;
- R13 STEM graduates: 72%.

## How it ran

1. **Phase 0, setup.**
   - Search protocol for all 40 rows: `protocol/`.
   - Agent briefs adapted from `moe/agents/`, plus a finalisation addendum: `prompts/`.
   - Small tested Python tools: `tools/` and `tests/` (26 tests).
2. **Phase 1, numeric harmonisation** (241 changes). One source and one
   reference year for all 54 countries on R5, R7, R9, R11, R13, R14, R23, R32,
   R35 and R37.
   - Research files are in `data/research/phase1/`.
   - R23 (2025 startup funding) was closed centrally from the *Africa: The Big
     Deal* 2025 map, which was read twice independently: `data/r23-bigdeal/`.
3. **Phase 2, country waves.** Seven waves of 6–8 countries plus a mop-up of five
   cells, following the MoE pipeline in `moe/` with one added stage:
   - Researchers A and B, or a single researcher for small waves:
     `data/research/phase2/`.
   - An **independent cross-check** that re-fetches every source and gives each
     cell PASS, FLAG, FAIL or UNVERIFIABLE.
   - **New stage: re-check.** A third agent, not involved earlier, confirms any
     fact the cross-checker added from its own sources.
   - **Synthesis:** Table 3 corrections, plus a per-country write-up in
     `data/sections/` (53 countries; Tunisia was rebuilt separately in October).
   - **Lead rulings 1–21** settle recurring judgement calls the same way for
     every country (`prompts/phase2-lead-rulings.md`). Examples: what counts as
     on-target, when absence may be recorded, dated evidence, exits, mentoring,
     startup acts, and partial absence. Ruling 21: "no STEM doctorates", where
     other doctorates exist, is never recorded as 0.
4. **Entry and read-back.**
   - `tools/patch.py` composes the changed rows only, as contiguous blocks.
   - The blocks were pasted with the bulk method now documented in
     `docs/04-data-entry-pipeline.md` ("Bulk entry by script").
   - `tools/readback.py` checks a fresh export against `data/updates/`.
5. **Phase 3, dataset.**
   - `tools/dataset.py` builds `data/clustering-input.csv` from the post-entry
     read-back: 54 × 40 rows, with status, value, year, source and country
     context (population, GDP PPP, fragile-state and small-island flags).
   - Numeric values come from the verified entry. For cells that were already
     correct, they are parsed from the finding text (`tools/values.py`), and
     every parsed value was hand-checked.
   - Big Deal funding bands are kept as low/high ranges.

## What is in this folder

```
spec.md · plan.md · progress.md     design, task plan, run log
protocol/                           per-row search protocol + indicator definitions
prompts/                            agent briefs, dispatch templates, lead rulings 1–21
tools/ · tests/ · conftest.py       Python tools (python3 + openpyxl + pytest)
data/updates/<slug>.json            the 783 verified cell changes + Table 3 lines, per country
data/sections/<slug>.md             per-country write-up: every changed row with value, source, verbatim quote
data/research/phase1|phase2/        researcher files (value | note | URL | quote per row)
data/worklists/                     wave definitions (which rows were open where)
data/r23-bigdeal/                   the central 2025 funding read
data/sheet-before-table1|3.json     the sheet's values before the pass (for diffs)
data/clustering-input.csv           final dataset, built from the read-back
data/coverage-report.md             coverage by status, indicator and country
data/context.json                   ISO3 → population, GDP PPP, FCS and SIDS flags
data/refresh-list.md                ~75 already-filled cells found outdated during research (not yet acted on)
data/browser-tasks.md               14 sources that block automated reading and need a manual check
```

**Left out on purpose:**
- **Cross-check verdict logs and re-check results.** Aziz asked that verdict
  tables not be kept as deliverables. The audit trail is the research files plus
  the value, source and verbatim quote stored with every change.
- **Merged agent drafts and the generated paste plan.** Both can be rebuilt from
  `data/updates/`.

**Paths.** Prompts and research files mention `/home/claude/finalise/...`. That
was the working folder during the run; it maps to this folder.

## Reproduce

```bash
cd finalisation-2026-12
python3 -m pytest -q tests                      # 26 passed
# with a fresh .xlsx export of the sheet:
DEEPTECH_UPDATES=data/updates python3 -m tools.readback export.xlsx   # "0 countries with pending changes"
python3 -m tools.dataset export.xlsx data/updates data/context.json clustering-input.csv
```

Run from this folder. The dataset command reproduces `data/clustering-input.csv` byte for byte
from the 3 Dec post-entry export.

## Known limits

- **Refresh list not yet run.** About 75 cells that were already filled are out
  of date: startup-tracker counts moved, some bodies were dissolved or renamed,
  and newer programmes appeared. They were outside the "open cells" objective and
  are not yet corrected.
- **Browser-only sources.** 14 sources block automated reading and need a
  person to open them.
- **Where NOT-FOUND is common:** R26 exits (32 countries), R21 angel networks
  (10) and R14 PhD graduates (9). For exits it mostly reflects how few deeptech
  exits there are, but no page states that.
- **Project docs.** The per-country research docs in the "Deeptech OST" project
  were not updated with these write-ups; `data/sections/` holds them.
- **October run data.** This repo did not previously hold the October 2026 run
  data, and still doesn't. This folder holds the December pass only.
