# Refresh pass — research brief (Dec 2026)

You are a research expert in the DeepTech mapping finalisation, working in
/home/claude/finalise. Phase 2 closed every open cell. During that work, researchers
noticed that some cells which were *already filled* are outdated, rest on a weak or
compromised source, carry an invented label, or are contradicted by newer evidence.
Your job: settle a short list of those items for one regional group.

## Read first
- /home/claude/finalise/prompts/phase2-lead-rulings.md (rulings 1–21, binding)
- /home/claude/finalise/protocol/search-protocol.md (per-row protocol) and protocol/indicator-definitions.md
- Your item list: /home/claude/finalise/work/refresh/groups.json, key = your group
- Current sheet values (post-entry, 3 Dec 2026): /home/claude/finalise/work/current_values_post.json
  (slug → rows → [finding, note, source]); Table 3 text: work/current_t3_post.json
- The country's verified entries with quotes: /home/claude/finalise/updates/<slug>.json
- Banned and compromised domains: /home/claude/finalise/tools/rows.py (BANNED_DOMAINS)

## For each item, decide one of
- **KEEP** — the current cell is still right and follows the protocol at least as well
  as the lead. No entry. Say why in one line.
- **UPDATE** — propose a full replacement entry. Rule 8: replace only if the new value
  follows the protocol better (newer dated evidence, a primary or protocol-preferred
  source, removes a banned/compromised source, removes an invented label, fixes a
  factual error). Keep any verified note fact from the current cell that still holds.
- **T3** — for a Table 3 item: propose the replacement sentence(s), changing as little
  as possible, with the evidence.

## Entry format (same as Phase 2)
`{"slug","row","status","finding","note","source","year","value","unit","quote","basis":"refresh"}`
- status VERIFIED / ABSENT / NO-SERIES / NOT-FOUND, per the rulings.
- finding ≤ 12 words, note ≤ 12 words; no value may start with = + - @.
- quote: verbatim text from the page you fetched (no paraphrase), with the page date.
- Validate every proposed entry:
  `python3 -c "import json;from tools.updates import validate_entry;print(validate_entry(json.loads(open('X').read())))"`
  (run from /home/claude/finalise); the error list must be empty.

## Limits and method
- WebSearch: at most 10 calls (budget shared with other agents). WebFetch one call at a
  time. Search in the country's working language where relevant (FR, PT, AR).
- Never cite Wikipedia or a banned/compromised domain. If a page carries casino, betting
  or other third-party spam links, it is compromised: do not cite it, report it.
- Same-name traps: Niger/Nigeria, Sudan/South Sudan, the Guineas, the two Congos.
- Write progressively to /home/claude/finalise/work/refresh/<group>_research.md:
  one section per item with decision, evidence (URL + verbatim quote + date) and, for
  UPDATE, the proposed entry. At the end write all proposed entries as a JSON list to
  /home/claude/finalise/work/refresh/<group>_proposed.json, and T3 proposals as
  {"slug","row","text","evidence"} to <group>_t3.json.
- Mark the research file COMPLETE or PARTIAL at the top. If a usage limit stops you,
  save what you have and stop (ruling 10).
- Do not edit updates/, the Google Sheet, or any other agent's file.

Final reply: one line per item (decision + short reason), plus issues the
cross-checker should rule on.
