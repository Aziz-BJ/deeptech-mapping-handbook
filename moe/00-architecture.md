# MoE architecture — a Mixture-of-Experts pipeline for country mapping

This is a **Mixture-of-Experts (MoE)** design for producing DeepTech country tabs.
Instead of one generalist doing research → entry → checking, the work is split
across **specialist agents**, each with a narrow mandate, coordinated by a
**router/orchestrator**, and gated by a **cross-checking agent** that
independently verifies every source before anything is accepted.

The point is accuracy. A generalist tends to "fill the sheet"; specialists with
narrow scopes go deeper and cite better, and an adversarial verifier catches the
mistakes the researchers didn't see. This isn't theory — see
[the live demo](#live-demonstration-it-works) where the cross-checker caught real
errors in already-"finished" research.

---

## The expert roster

| # | Expert | Mandate (narrow on purpose) | Spec |
|---|--------|------------------------------|------|
| 0 | **Orchestrator / Router** | Picks the next country, fans work out to experts, enforces the gate order, merges results. | [agents/orchestrator.md](agents/orchestrator.md) |
| 1 | **Context-Ingestion Expert** | Reads the workbook framework tabs once; emits the indicator definitions + actor rules the researchers must follow. | [agents/context-ingestion-expert.md](agents/context-ingestion-expert.md) |
| 2 | **Research Expert A — R&D · Talent · Infrastructure** | Only those three domains of Table 1. Deep, every figure sourced. | [agents/research-expert-rnd-talent-infra.md](agents/research-expert-rnd-talent-infra.md) |
| 3 | **Research Expert B — Funding · Output · Policy · Market · Ecosystem · Actors** | The rest of Table 1 plus the Table 2 actor map. | [agents/research-expert-funding-policy-actors.md](agents/research-expert-funding-policy-actors.md) |
| 4 | **Cross-Check / Verification Expert** ⭐ | Independently verifies every source URL and the fact it supports. The quality gate. | [agents/crosscheck-verification-expert.md](agents/crosscheck-verification-expert.md) |
| 5 | **Synthesis Expert** | Merges A+B, applies the cross-checker's verdicts (drops/annotates FLAG/FAIL rows), maps findings to the exact sheet rows, writes the Table 3 reading. | [agents/synthesis-expert.md](agents/synthesis-expert.md) |
| 6 | **Sheet-Entry Expert** | Executes the canvas-Google-Sheets data-entry pipeline to fill the tab. | [agents/sheet-entry-expert.md](agents/sheet-entry-expert.md) |
| 7 | **QA / Consistency Expert** | Final pass on the built tab: sector chips, blank column H, titles, band placement, classification vocabulary. | [agents/qa-consistency-expert.md](agents/qa-consistency-expert.md) |

Experts 2 and 3 are the "mixture" — you can add more (e.g., split Actors into its
own expert, or add a regional expert for Francophone vs Anglophone markets) and
the router just fans out to more of them. That's the MoE property: capacity
scales by adding narrow experts, not by making one agent broader.

---

## Data flow and the gate

```
                          ┌─────────────────────────┐
                          │  0. ORCHESTRATOR/ROUTER  │
                          │  picks country, fans out │
                          └────────────┬────────────┘
                                       │  (once per workbook)
                          ┌────────────▼────────────┐
                          │ 1. CONTEXT-INGESTION     │
                          │ framework → shared rules │
                          └────────────┬────────────┘
                                       │  parallel
                 ┌─────────────────────┼─────────────────────┐
                 ▼                                             ▼
   ┌──────────────────────────┐              ┌──────────────────────────────┐
   │ 2. RESEARCH A            │              │ 3. RESEARCH B                 │
   │ R&D · Talent · Infra     │              │ Funding · Output · Policy ·   │
   │ (sourced findings)       │              │ Market · Ecosystem · Actors   │
   └────────────┬─────────────┘              └───────────────┬──────────────┘
                └────────────────────┬───────────────────────┘
                                     ▼
                     ┌───────────────────────────────┐
                     │ 4. CROSS-CHECK / VERIFICATION ⭐│   ← THE GATE
                     │ re-fetch every URL, confirm the │
                     │ fact, 2nd-source key figures,   │
                     │ verdict each row PASS/FLAG/     │
                     │ FAIL/UNVERIFIABLE               │
                     └───────────────┬─────────────────┘
                        FAIL/FLAG → back to researcher (loop)
                                     │ PASS-set only
                                     ▼
                     ┌───────────────────────────────┐
                     │ 5. SYNTHESIS                    │
                     │ merge, map to rows, Table 3     │
                     └───────────────┬─────────────────┘
                                     ▼
                     ┌───────────────────────────────┐
                     │ 6. SHEET-ENTRY → 7. QA          │
                     └───────────────────────────────┘
```

**The rule that makes it work:** nothing reaches the sheet until the
cross-checker has verdicted it. Only `PASS` rows are entered as-is; `FLAG` rows
are entered only after correction (or dropped to a blank, per the blanks-over-
guesses rule); `FAIL` and unverifiable-critical rows never enter. The cross-check
is a **gate**, not a suggestion.

**Re-check stage (added Dec 2026).** When the cross-checker closes a cell, or
adds a note fact, using a source the researcher never cited, nobody independent
has checked that new source. In the finalisation pass, a third agent with no part
in the research or the cross-check re-fetched each such source and returned
`CONFIRM`, `CORRECT` or `REJECT`. Across the 7 waves it checked 42 items: 34
confirmed, 8 corrected (wording or a figure), 0 rejected. Lead rulings
(`finalisation-2026-12/prompts/phase2-lead-rulings.md`) record each recurring
judgement call once, so every country gets the same answer.

---

## Routing logic (what the orchestrator decides)

- **Country pick:** next Workplan row with status ≠ Done; Morocco-tier
  (research-rich) countries get an extra research expert and a higher source bar.
- **Fan-out:** always experts 2 + 3 in parallel; add a dedicated Actor-Map expert
  if the country has a dense ecosystem.
- **Gate order:** research → cross-check → (loop if needed) → synthesis → entry → QA.
- **Loop budget:** a row may bounce researcher⇄cross-checker at most twice; if
  still unverified, it becomes a blank with a note in the "data gaps" list.
- **Escalation:** if the cross-checker returns `FAIL` on a load-bearing figure
  (R&D %, funding, ranking), the country is held, not shipped.

---

## Why split research by domain (the MoE bet)

A single research pass optimizes for coverage and tends to accept the first
plausible source. Narrow experts:
- go deeper per domain (better sources, correct cumulative-vs-annual labelling),
- are cheaper to run in parallel, and
- make the cross-checker's job tractable because each hands over a small,
  well-scoped set of claims.

The verifier is deliberately a **different** agent from the researchers so it has
no incentive to defend their findings — it is adversarial by construction.

---

## Live demonstration (it works)

This architecture was run end-to-end on **Namibia** (a country whose research was
already "done" and published). See [`demo/`](demo/):

- `namibia_R1_rnd_talent_infra.md` — Research Expert A output.
- `namibia_R2_funding_policy_actors.md` — Research Expert B output.
- `namibia_crosscheck_report.md` — the Cross-Check Expert's verdict on the
  **previously published** `examples/research_namibia.md`.

**Cross-check tally: 24 PASS · 7 FLAG · 0 FAIL · 3 UNVERIFIABLE (34 rows).** No
dead links, no fabricated URLs. But it caught concrete errors that had already
passed a normal review:

1. NUST cited as "17,546 enrolments (2024), four faculties" — the cited page
   actually says **10,500 students** and **six faculties**.
2. NUST "52% STEM enrolment increase" — **not on the cited page**.
3. NGHRI "67 academics, 6 centres, 14 project areas" — the cited page shows only
   **4 named staff and 3 pilot projects**.
4. StartupBlink freshness mismatch — the live page now shows #94 / 52 startups /
   $8.44M, while the doc says #85 / 46 / $14.53M (the #85 rank is correct for the
   2025 index; the other values conflict with the current source).

Those are exactly the class of error a "looks fine" tab hides. The gate caught
them. That is the whole point of the system.

---

## How to run it

You don't need special infrastructure — this runs on any agent runner that can
spawn sub-agents (or a small team of people taking the roles). For each country:

1. Orchestrator picks the country and shares the Context-Ingestion output.
2. Dispatch Research A and Research B **in parallel**, each writing a markdown
   findings file.
3. Dispatch the Cross-Check Expert over the combined findings; it writes a
   verdict report.
4. Synthesis consumes findings **+ verdicts**, produces the row-mapped tab data
   and the Table 3 reading.
5. Sheet-Entry fills the tab; QA verifies; Orchestrator sets Workplan = Done.

Each `agents/*.md` file is a ready-to-paste role brief. The base method they all
build on is the handbook in [`../docs/`](../docs/).
