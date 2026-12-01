# Per-country checklist (print / copy this)

One country, start to finish. Full detail behind each step is in `docs/`.

## Research (docs/02)
- [ ] Ran the research brief for the country → `research_<country>.md`
- [ ] Every quantitative figure has a real source URL
- [ ] Unverifiable points left blank; "data gaps" list written
- [ ] Cumulative (SCImago) vs annual labelled; dated figures flagged

## Cross-check the sources (moe/ — the gate, do this BEFORE entry)
- [ ] Every sourced row independently re-verified: URL resolves **and** the page
      actually states the claim
- [ ] Load-bearing figures (R&D %, funding totals, ecosystem rank) confirmed
      against a second source
- [ ] Each row verdicted `PASS / FLAG / FAIL / UNVERIFIABLE`
- [ ] `FLAG` rows corrected or blanked; **no `FAIL` row enters the sheet**
- [ ] Verifier is a different agent from the researcher; **all agents on the strong model (no cheaper models)**
- [ ] Verifier output: paste-ready TSVs (48/40/7 lines) + gaps list, validated

## Create the tab (docs/04)
- [ ] Duplicated the last country tab
- [ ] Renamed the copy to the country (Cmd+A on the tab name, macOS)
- [ ] Cleared `D5:F52`, `C57:I96`, `C101:E107`
- [ ] Overwrote titles `B1`, `B3`, `B54`, `C100`, `B98` (standard wording in docs/SKILL-reference.md)

## Table 1 — Snapshot (docs/03 rows 5–52)
- [ ] Filled D/E/F only where sourced; left the rest blank
- [ ] Notes add interpretation, not restatement

## Table 2 — Actor map (docs/03 rows 57–96)
- [ ] Strong verifiable actors at the top of each band
- [ ] Sector (col E) is one of the 14 allowed values → renders as a chip
- [ ] Column H (contact) blank; websites real-or-blank
- [ ] Development-partner and data-source bands populated (often missed)

## Table 3 — Reading (docs/03 rows 101–107)
- [ ] All 7 lines written, analytical, 1–2 sentences
- [ ] Classification uses the shared vocabulary

## Verify & close (docs/08)
- [ ] Screenshot-checked all three tables; sector chips confirmed
- [ ] Blanks are intentional; no leftover source-country text
- [ ] Status set to **Done** in the Country Workplan tab
- [ ] Read-back check (gviz export vs TSVs) passed
- [ ] Tracker note written (K column, "strengths. Weaknesses: …")
- [ ] Research file + gaps saved for auditability (project + repo `data/`)

## Optional (docs/07)
- [ ] Added jump-to-text highlights to Table 1 headline source links
