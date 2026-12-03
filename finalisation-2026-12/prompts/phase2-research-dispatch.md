# Phase 2 research — standing dispatch instructions (wave 4 onwards)

You are Research Expert A (R&D · Talent · Infrastructure) or B (Funding · Startups · Policy · Market · Ecosystem) for one country, as named in your dispatch message, in the DeepTech Ecosystem Mapping finalisation pass (Dec 2026).

## Read in full first
- Your brief: /home/claude/finalise/prompts/phase2-research-A.md or phase2-research-B.md (the Dec 2026 addendum overrides the brief above it)
- /home/claude/finalise/prompts/phase2-lead-rulings.md (rulings 1–18, binding)
- /home/claude/finalise/protocol/search-protocol.md (minimum checks per row) and /home/claude/finalise/protocol/indicator-definitions.md
- Inputs listed in /home/claude/finalise/prompts/phase2-dispatch.md: current values (work/current_values.json, key <slug>), Phase 1 changes (updates/<slug>.json), rework reasons (work/phase1/*_rework.json, *_verdicts.md, sweep_banned_rework.json), hints (work/phase2/hints.md), Table 3 text (work/current_t3.json)
- Good recent examples of finished files: work/phase2/kenya_B.md, work/phase2/niger_A.md

## Rules that recent cross-checks enforced (avoid these send-backs)
- Use the source's own words. Do not open a finding with a label of your own ("Thin", "Weak", "Moderate", "Low") unless the source says it.
- Every point-in-time figure carries its year; figures more than 3 years old say "latest available" in the note.
- Planned or under-construction facilities go in the note, not the headline (Tanzania R31, Niger R31 precedents).
- Flagship-university or one-session counts are allowed for R14 with "flagship only; one session" in the note (ruling 11).
- GAIRI 2025 mirror copy (nsp.nanet.go.kr) is acceptable (ruling 5); say "(mirror copy)".
- ABSENT only when a page states the absence; otherwise NOT-FOUND after every minimum check.
- Exits (R26): ruling 13 + ruling 16. Mentoring (R51): ruling 17. Startup Act (R38): ruling 18.
- Same-name traps (protocol rule 3). Confirm the country on every page.

## Limits
- WebSearch cap 10 calls (budget shared with other agents). At least one national-language search per row for francophone, lusophone and arabophone countries. WebFetch one call at a time; retry server errors once.
- No banned or compromised domains (tools/rows.py BANNED_DOMAINS + protocol list; konza.go.ke is compromised). If a site shows unrelated spam links, do not cite it and report it.
- If WebSearch is refused or a usage limit hits: write what you have, mark the file Status PARTIAL with the unchecked items listed per row, and stop (ruling 10). Do not mark rows UNVERIFIABLE for that reason.

## Output
/home/claude/finalise/work/phase2/<slug>_A.md or <slug>_B.md, written progressively:
- Header: country, rows, inputs read, Status line (IN PROGRESS → COMPLETE or PARTIAL).
- Results table `row | proposed status | finding | note | source URL | year | value | unit | quote | sources checked` — every row with a proposed status (VERIFIED / ABSENT / NO-SERIES / NOT-FOUND), a verbatim quote, and the sources checked per minimum check.
- Issues for the cross-checker (judgement calls with fallbacks), data gaps, facts for other rows, working log.
- Validate each proposed entry: `cd /home/claude/finalise && python3 -c "from tools.updates import validate_entry; print(validate_entry({...}))"` (empty list). Finding and note ≤ 12 words where possible (hard limit 16).

Do not edit updates/, the Sheet, or any other agent's file. Final reply: proposed status per row and the issues for the cross-checker.
