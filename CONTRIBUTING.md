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

## Definition of done
A country is done when it passes every box in `docs/08-verification.md` and its
Workplan status is set to **Done**.

## Progress log
Keep a running log so a successor sees state at a glance:

| Country | Tables 1/2/3 | Verified | Workplan = Done | Notes |
|---------|--------------|----------|-----------------|-------|
| Morocco | ✅ / ✅ / ✅ | ✅ | ⬜ | reference-quality; source links highlighted (partial) |
| Ethiopia | ✅ / ✅ / ✅ | ✅ | ⬜ | |
| Uganda | ✅ / ✅ / ✅ | ✅ | ⬜ | |
| Mauritius | ✅ / ✅ / ✅ | ✅ | ⬜ | |
| Tanzania | ✅ / ✅ / ✅ | ✅ | ⬜ | |
| Namibia | researched | ⬜ | ⬜ | tab not yet built |
| Cameroon | researched | ⬜ | ⬜ | tab not yet built |
| Zimbabwe | researched | ⬜ | ⬜ | tab not yet built |
| Botswana | researched | ⬜ | ⬜ | tab not yet built |
| Zambia | researched | ⬜ | ⬜ | tab not yet built |

Early countries (South Africa, Egypt, Kenya, Nigeria, Senegal, Côte d'Ivoire,
Ghana) predate this method — see `docs/06-backfill-plan.md`.

## Data handling
- Never commit personal data (contact emails etc.) — column H stays blank and no
  emails go in the repo either.
- If the Google Sheet is private, don't expose its ID or links in a public repo.
