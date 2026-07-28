# Contributing

## Claiming work
- Check the **Country Workplan** tab for the next country with status ≠ Done.
- Announce it (issue / channel) so two people don't build the same tab.

## Doing the work
- Follow the numbered docs in `docs/` (start at `01-methodology.md`).
- Print `CHECKLIST.md` and tick it as you go.
- Save your research as `research_<country>.md` (see
  `templates/research-output-template.md`) and commit it under `examples/` so the
  sourcing is auditable.
- **Cross-check before entry.** Every sourced row must be verified before it
  reaches the sheet. Running the MoE pipeline (`moe/`) does this with a dedicated
  verification agent; solo contributors must at minimum re-open each source URL
  and confirm it actually states the figure. Commit the verdict report if you
  produced one.

## Running the MoE pipeline (optional, higher accuracy)
For maximum accuracy, split the work across the specialist agents in
[`moe/agents/`](moe/agents/): two parallel domain researchers → the
**Cross-Check / Verification Expert** (the gate) → synthesis → sheet entry → QA.
The architecture, routing rules and a real demo run are in
[`moe/00-architecture.md`](moe/00-architecture.md). Only `PASS` rows (or
corrected `FLAG` rows) may be entered; `FAIL` rows never are.

## Definition of done
A country is done when its sources have been cross-checked, it passes every box
in `docs/08-verification.md`, and its Workplan status is set to **Done**.

## Progress log
Keep a running log so a successor sees state at a glance.
*Cross-checked = sources independently re-verified (see `moe/`).*

| Country | Tables 1/2/3 | Cross-checked | Verified | Workplan = Done | Notes |
|---------|--------------|---------------|----------|-----------------|-------|
| Morocco | ✅ / ✅ / ✅ | ⬜ | ✅ | ⬜ | reference-quality; source links highlighted (partial) |
| Ethiopia | ✅ / ✅ / ✅ | ⬜ | ✅ | ⬜ | |
| Uganda | ✅ / ✅ / ✅ | ⬜ | ✅ | ⬜ | |
| Mauritius | ✅ / ✅ / ✅ | ⬜ | ✅ | ⬜ | |
| Tanzania | ✅ / ✅ / ✅ | ⬜ | ✅ | ⬜ | |
| Namibia | researched | ✅ | ⬜ | ⬜ | audited 24P/7F/0F/3U; corrections applied to research file; **tab not yet built** |
| Cameroon | researched | ⬜ | ⬜ | ⬜ | tab not yet built |
| Zimbabwe | researched | ⬜ | ⬜ | ⬜ | tab not yet built |
| Botswana | researched | ⬜ | ⬜ | ⬜ | tab not yet built |
| Zambia | researched | ⬜ | ⬜ | ⬜ | tab not yet built |

**Highest-value open work:** (1) build the five researched-but-unbuilt tabs;
(2) run the cross-check agent over Morocco→Tanzania (never audited); (3) backfill
the early countries per `docs/06-backfill-plan.md`.

Early countries (South Africa, Egypt, Kenya, Nigeria, Senegal, Côte d'Ivoire,
Ghana) predate this method — see `docs/06-backfill-plan.md`.

## Data handling
- Never commit personal data (contact emails etc.) — column H stays blank and no
  emails go in the repo either.
- If the Google Sheet is private, don't expose its ID or links in a public repo.
