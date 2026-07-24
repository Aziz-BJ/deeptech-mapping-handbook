# Live demo — a real MoE run on Namibia

These three files are actual outputs from running the pipeline, not mock-ups.

| File | Produced by | What it is |
|------|-------------|------------|
| `namibia_R1_rnd_talent_infra.md` | Research Expert A | Independent, sourced findings for R&D · Talent · Infrastructure. |
| `namibia_R2_funding_policy_actors.md` | Research Expert B | Independent, sourced findings for Funding · Output · Policy · Market · Ecosystem · the actor map. |
| `namibia_crosscheck_report.md` | Cross-Check / Verification Expert | Verdicts on the **previously published** `../../examples/research_namibia.md`. |

## What the cross-checker found

Verdict tally: **24 PASS · 7 FLAG · 0 FAIL · 3 UNVERIFIABLE** across 34 sourced
rows. No dead links, no fabricated URLs — but it caught real, specific errors in
research that had already been treated as finished:

1. **NUST enrolment/faculties** — cited "17,546 enrolments (2024), four
   faculties"; the cited page actually says **10,500 students / six faculties**.
2. **NUST "52% STEM enrolment increase"** — not on the cited page.
3. **NGHRI "67 academics, 6 centres, 14 project areas"** — the cited page shows
   only **4 named staff and 3 pilot projects**.
4. **StartupBlink freshness drift** — the live source now reads #94 / 52 startups
   / $8.44M, versus the doc's #85 / 46 / $14.53M (the #85 rank is correct for the
   2025 index; the rest conflicts with the current page — pin to a dated report).
5. Lower priority: H.E.S.S. personnel stats aren't on the exact cited sub-page;
   a "21 projects (9 done, 10 underway)" claim sums to 19 and is unverifiable.

It also **confirmed the load-bearing figures exactly** (R&D 0.65% GDP 2022 and
0.35% 2014, researchers 224.8/million, internet 64.9% — pulled straight from the
World Bank API; SCImago 9,008 cumulative docs; uranium 12% / 3rd globally;
JABU $15M Series A; Hyphen ~$10bn green-hydrogen) via independent second sources.

That mix — pass the true, flag the wrong, refuse to rubber-stamp the
un-fetchable — is exactly what the gate is for.
