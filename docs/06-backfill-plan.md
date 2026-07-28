# 06 — Backfill plan (bring the early countries up to standard)

The early countries were built before this method existed and are the weakest
tabs in the workbook. Upgrading them is the highest-value follow-up work.

## Which countries, and what's wrong

Priority order (worst first). Confirm current state against the sheet before
starting — some may have been partially improved since.

| Country | Typical gap | Priority |
|---------|-------------|----------|
| South Africa | Actor map (Table 2) only; Tables 1 & 3 thin/absent; light sourcing | High |
| Egypt | Same pattern — Table 2-led, snapshot/reading underdeveloped | High |
| Kenya | Same pattern | High |
| Nigeria | Table 2 filled early; snapshot/reading need the full pass | Medium |
| Senegal | Table 2 filled early | Medium |
| Côte d'Ivoire | Table 2 filled early | Medium |
| Ghana | Table 2 filled early | Medium |

(Tunisia, Algeria, Somalia, Rwanda and everything from Morocco onward were built
with the full pipeline and are the reference standard.)

> **Fastest way to audit an existing country:** point the
> [Cross-Check / Verification agent](../moe/agents/crosscheck-verification-expert.md)
> at its research file or tab. It returns a per-row `PASS/FLAG/FAIL` report and a
> prioritized must-fix list, which *is* your backfill work order. See
> [`../moe/demo/namibia_crosscheck_report.md`](../moe/demo/namibia_crosscheck_report.md)
> for what that output looks like.

## How to backfill one country

Do **not** rebuild the tab from scratch — you'd lose good actor data. Instead:

1. **Audit.** Open the tab. Note which of Tables 1 / 2 / 3 are missing or thin,
   and spot-check existing cells for unsourced figures.
2. **Re-research** with `docs/02-research-prompt.md`, producing a fresh
   `research_<country>.md`. Even for actor-mapped countries, the snapshot
   (Table 1) and reading (Table 3) usually need to be built from zero.
3. **Fill the gaps** using `docs/03-sheet-reference.md`:
   - Add/complete **Table 1** (rows 5–52) with sourced findings.
   - **Reconcile Table 2** — keep good existing actors, add missing bands
     (research institutes, development partners, data source are often absent in
     early tabs), and add a source/stat note where an actor has none. Fix any
     Sector cell that isn't one of the 14 allowed dropdown values.
   - Write **Table 3** (rows 101–107) if absent.
4. **Apply the quality rules** (`docs/05`): source every number, blank the
   unverifiable, label cumulative figures, add years to dated data.
5. **Verify** (`docs/08`) and leave the Workplan status as it is (already Done)
   or add a note that it was upgraded.

## Consistency sweep (do this once across all countries)

After backfilling, run a quick cross-country pass to catch drift:

- Titles present and correctly named on every tab (`B1`, `B3`, `B54`, `C100`).
- Column H (General Contact) blank everywhere.
- Every Table 2 Sector cell is one of the 14 allowed values (renders as a chip).
- No invented URLs; cumulative publication counts labelled.
- Table 3 classification uses the shared vocabulary (`docs/05`).
