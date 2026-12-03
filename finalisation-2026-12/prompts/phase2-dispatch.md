# Phase 2 dispatch notes (orchestrator → agents)

Band split of a country's work list:
- Research A (R&D · Talent · Infrastructure): rows 5–9, 11–14, 16, 18, 20, 31–36
- Research B (Funding · Startups · Policy · Market · Ecosystem): rows 21–27, 30, 37–41, 44–52

Inputs every Phase 2 agent can read:
- Work lists: /home/claude/finalise/work/phase2/worklists.json  ({slug: [rows]})
- Current sheet values: /home/claude/finalise/work/current_values.json
- Verified Phase 1 changes not yet in the sheet: /home/claude/finalise/updates/<slug>.json
- Rework reasons: /home/claude/finalise/work/phase1/*_rework.json and *_verdicts.md
- Hints: /home/claude/finalise/work/phase2/hints.md
- Current Table 3 text: /home/claude/finalise/work/current_t3.json

Budgets: WebSearch ≤ 15 per research agent (prefer WebFetch of known source pages
named in the protocol); WebFetch one call at a time; retry server errors.

Outputs:
- Research A/B: /home/claude/finalise/work/phase2/<slug>_A.md, <slug>_B.md — table
  `row | proposed status | finding | note | source URL | year | value | unit | quote | sources checked`
- Cross-check: /home/claude/finalise/work/phase2/<slug>_entries.json (list of entries with
  "slug", basis "phase2", validated with tools.updates.validate_entry) + internal notes
  /home/claude/finalise/work/phase2/<slug>_verdicts.md; send-backs listed in the notes.
- Synthesis (one agent per wave): merges entries into updates/<slug>.json with
  tools.updates (merge + save), adds t3 corrections, and writes
  /home/claude/finalise/work/phase2/<slug>_research_section.md (the "Finalisation pass
  (Dec 2026)" section for the country's research file: every Phase 1 + Phase 2 row
  changed, with status, finding, URL and quote).
