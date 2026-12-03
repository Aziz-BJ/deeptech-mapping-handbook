# Research finalisation — progress log

Spec: `spec-2026-12-01.md` · Plan: `plan-2026-12-01.md` · Protocol: `search-protocol.md`

## Baseline (1 Dec 2026)
- In-scope cells: 2,160 (54 countries × 40 rows). Open: **540**. Filled values older than 2016 or cumulative: 40.
- Sheet unchanged since 19 Nov 2026 (re-confirmed against a fresh export on 3 Dec 2026: no Table 1 or Table 3 edits since).

## Phase 0 — done (1 Dec 2026)
- Search protocol for all 40 rows; agent briefs from the handbook repo's `moe/agents/` files plus a finalisation addendum.
- Tools tested: scope, status checker, hand-off validation, paste composer, dataset, coverage, virtual sheet state, numeric value parser (25 tests).

## Phase 1 — numeric harmonisation: done (1 Dec 2026)
241 verified changes (R5, R7, R9, R11, R13, R14, R23, R32, R35, R37). Context fields complete for 54 countries. 42 filled cells that broke the protocol joined Phase 2.

## Phase 2 — country waves: done (3 Dec 2026)
Researcher(s) → independent cross-check → re-check of facts the checker added from its own sources → write-up. Lead rulings 1–21 govern on-target tests, absence, dated evidence, exits, mentoring, startup acts, pan-African programmes and partial absence (ruling 21: "no STEM doctorates" while other doctorates exist is not ABSENT and never 0). R23 (2025 funding) was closed centrally from the Big Deal 2025 map.

| Wave | Countries | Status |
|---|---|---|
| 1 | Eritrea, São Tomé, CAR, Guinea-Bissau, Equatorial Guinea, South Sudan | Done |
| 2 | Tanzania, Egypt, Ghana, Côte d'Ivoire, Senegal, Chad | Done |
| 3 | Niger, Nigeria, Comoros, Kenya, South Africa, Burkina Faso, Eswatini, Gambia | Done |
| 4 | Togo, Sudan, Somalia, Seychelles, Madagascar, Gabon, Cameroon, Burundi | Done |
| 5 | Namibia, Mozambique, Morocco, Mali, Liberia, Congo, Algeria, Malawi | Done |
| 6 | Guinea, Zimbabwe, Uganda, Sierra Leone, Rwanda, Mauritania, Lesotho, Djibouti | Done (re-check 6: all confirmed) |
| 7 | Zambia, Benin, Libya, DRC, Botswana, Angola, Mauritius, Ethiopia | Done (re-check 7: 11 confirmed, 1 wording fix) |
| Mop-up | CAR (R20, R27), Equatorial Guinea (R22, R27), Cabo Verde (R14) | Done |

**Final totals (3 Dec 2026):** 783 verified changes held for the sheet — 605 VERIFIED, 60 NO-SERIES, 37 ABSENT, 81 NOT-FOUND — and 114 Table 3 corrections. **0 cells open.** Research write-ups exist for 53 countries (Tunisia was rebuilt separately in October).

**Still queued (not blocking):** a refresh list of ~75 filled cells found outdated or contradicted during research (mostly startup-tracker counts that moved, renamed or dissolved bodies, newer programmes), and 14 browser-only tasks (PDFs and dashboards that block automated reading).

## Sheet entry — done (3 Dec 2026)
All 783 Table 1 cells and 114 Table 3 lines pasted through Claude in Chrome (650 paste blocks, 3 Dec 2026, 14:15–14:55). Read-back from a fresh export: every change present, and a full-workbook comparison against the pre-entry export shows no other cell changed (A1 markers, Table 2 and all non-country tabs untouched).

## Phase 3 — dataset: built from the sheet read-back (3 Dec 2026)
- `clustering-input.csv`: 2,160 rows (54 × 40), 0 open. Rebuilt from the post-entry read-back. It matches the provisional version sent earlier the same day except one cell: Seychelles R23 (NOT-FOUND) correctly has no source in the sheet, while the provisional file still carried the old link.
- Numeric values: taken from the verified entry where one exists, otherwise parsed from the finding text (every parsed value hand-checked). Big Deal funding bands are kept as low/high ranges.
- `coverage-report.md`: 1,977 VERIFIED, 42 ABSENT, 60 NO-SERIES, 81 NOT-FOUND. Weakest rows: R26 exits (40%), R9 researchers (62%), R5 R&D spend (66%), R13 STEM graduates (72%). Weakest countries: CAR and Comoros (75%).
- Next: resume the clustering design (scoring guide → error ranges → simulation → clusters).
