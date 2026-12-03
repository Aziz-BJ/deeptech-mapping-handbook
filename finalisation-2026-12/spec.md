# Research finalisation before clustering — design spec

Date: 2026-12-01 · Owner: Aziz · Status: approved in chat (1 Dec 2026)
Parent project: DeepTech Ecosystem Mapping, step 3 (country clustering). This is
sub-project 1 of 2. Sub-project 2 (the clustering method itself) resumes only
when this spec's exit criteria are met.

## 1. Objective

Bring every country's Table 1 snapshot to a final, documented state for the
indicators the clustering will score, then build one clean dataset from it.
That dataset is the only input the clustering step needs.

## 2. Scope

**In scope: 40 Table 1 rows, all 54 country tabs.**

| Band | In-scope rows |
|---|---|
| R&D | 5 R&D % GDP · 6 STEM universities · 7 publications · 8 research centres · 9 researchers/million · 11 patents · 12 research commercialisation |
| Talent | 13 STEM graduates · 14 PhD graduates · 16 DeepTech talent pool · 18 university clubs · 20 diaspora (driver signal only) |
| Funding | 21 angel networks · 22 DeepTech investors · 23 annual startup funding · 24 grants · 25 corporate funding |
| Startups | 26 exits · 27 active startups · 30 size & maturity |
| Infrastructure | 31 tech parks/labs · 32 technology adoption · 33 hubs · 34 HPC/AI compute · 35 manufacturing base · 36 openness |
| Policy | 37 business environment · 38 Startup Act · 39 government programmes · 40 IP protection · 41 national strategy |
| Market | 44 corporate innovation · 45 PPPs · 46 industry demand |
| Ecosystem support | 47 DeepTech programmes · 48 events · 49 accelerators · 50 incubators/hubs · 51 mentorship · 52 donor support (driver signal only) |

**Out of scope (8 rows), with reasons recorded for the method note:**
- R10 research focus areas, R29 founder background, R42 ministry in charge,
  R43 key industries: descriptive; cannot be ranked. Kept in the sheet for
  Table 3 and recommendations.
- R15 engineers & scientists: duplicates R9.
- R19 gender balance: measures inclusiveness, not readiness.
- R17 brain drain: no comparable data (mostly decades-old figures).
- R28 startup survival rate: published for almost no African country (49/54 blank).

Also out of scope: Table 2 (actor map). Table 3 is touched only where a line
contradicts a newly verified value.

Baseline (sheet as of 1 Dec 2026, unchanged since 19 Nov): 721 blank Table 1
cells, of which **540 are in scope**; **40** filled numeric values are older than
2016 or cumulative (R9 ×14, R5 ×12, R23 ×9, R35 ×4, R11 ×1). Tunisia and Cabo
Verde have no in-scope blanks; Eritrea has the most (23).

## 3. Cell statuses (every in-scope cell ends in exactly one)

| Status | Meaning | Sheet: Finding (D) | Note (E) | Source (F) |
|---|---|---|---|---|
| VERIFIED | Value passed the cross-check gate | value (with year) | interpretation as now | URL |
| ABSENT | A source explicitly states it does not exist | `None (<year>)` | what the source says | URL |
| NO-SERIES | The designated international series has no value for this country in any year | blank | `No data: <series> empty for all years` | series URL |
| NOT-FOUND | The full search list for this indicator (search protocol) was run; nothing verifiable | blank | `Not found after full source check (Dec 2026)` | blank |

"Not checked" is not allowed at the finish. "None found" without a source that
states absence is NOT-FOUND, never ABSENT.

## 4. Harmonisation rule (numeric rows)

For R5, R7, R9, R11, R13, R14, R23, R32, R35, R37: one primary source and one
reference-year rule for all 54 countries, fixed in the search protocol.

- Prefer the same year for every country. Where a series is sparse, use the
  latest available value and record its year.
- Values older than 2016 trigger a search for newer data; if none exists, keep
  the value and label it `latest available`.
- R23 must be an **annual** figure from one tracker for one year; cumulative
  totals (e.g. StartupList lifetime totals) are replaced, or moved to the note.
- Known trap: OAPI member states file patents regionally, so an empty national
  patent series means NO-SERIES, not zero.
- R37: Doing Business is discontinued and B-READY covers few African countries;
  the protocol names one uniform measure for all 54 and labels it as a proxy.

## 5. Process (handbook repo MoE pipeline, scoped to open rows)

**Phase 0 — Search protocol.** One document listing, per in-scope row, the
primary source(s), the reference-year rule, and the minimum list of sources that
must be checked before NOT-FOUND is allowed. Also adds the dataset's context
fields (population, GDP, fragile/conflict list, small-island list).

**Phase 1 — Numeric harmonisation (by indicator, all 54 countries).** A research
expert pulls each numeric series for all countries; an independent cross-check
expert re-fetches and verdicts. Deviation from the repo: organised by indicator,
not by country, so each series comes from one source and one year.

**Phase 2 — Country gap-closing (by country, waves of ~6).** Per country:
Research A (R&D · Talent · Infrastructure) and Research B (Funding · Startups ·
Policy · Market · Ecosystem) in parallel, limited to that country's open
in-scope rows and following the protocol → independent Cross-Check (PASS / FLAG /
FAIL / UNVERIFIABLE; two bounces max, then a closed blank) → Synthesis (row
payload + any Table 3 correction) → Sheet entry (synthetic paste + read-back, as
in the Oct run) → QA (repo `docs/08`). Wave order: most open rows first,
recomputed after Phase 1.

**Phase 3 — Dataset.** Read the sheet back (gviz), build `clustering-input.csv`
and the coverage report.

Standing rules: every agent on the strong model; the verifier is never the agent
that researched; blanks beat guesses; banned-source and compromised-domain lists
from the mapping skill apply; one browser agent drives the sheet at a time; no
tabs are created or deleted; verdict reports are not saved as deliverables.

## 6. Outputs and locations

Project "Deeptech OST", folder `claude/research-finalisation/`:
- `spec-2026-12-01.md` (this file) and the implementation plan
- `search-protocol.md` (Phase 0)
- `progress.md` — per-country status and wave log
- `clustering-input.csv` and `coverage-report.md` (Phase 3)
- Updated per-country research files in `claude/research/<country>.md`

The handbook repo is read-only from this session; files meant for it are
prepared in the project for Aziz to push.

## 7. Exit criteria

1. Every in-scope cell of all 54 tabs is VERIFIED, ABSENT, NO-SERIES or NOT-FOUND.
2. Numeric rows meet §4.
3. Each updated tab passes QA; each country's research file is updated.
4. `clustering-input.csv` exists: one row per country × in-scope indicator with
   value, unit, year, source URL, source type, status; plus the context fields.
5. Coverage report: share of VERIFIED/ABSENT per indicator and per country.

**Next action after exit:** resume the clustering design (scoring guide, error
ranges, simulation, clusters) using `clustering-input.csv`. Nothing else.

## 8. Risks

- Search budget (200 WebSearch per turn, shared) and fetch limits → waves of ~6.
- Browser access to the sheet may be unavailable at entry time → entry waits;
  research and verification continue.
- Same-name country traps (Niger/Nigeria, Sudan/South Sudan, Guinea variants,
  the two Congos).
- Session limits can stop agents mid-run → resume rather than restart; progress
  file records state.
