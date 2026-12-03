# Refresh pass — cross-check brief (Dec 2026)

You are the independent Cross-Check / Verification Expert for one refresh group in
/home/claude/finalise. You did not do the research. Nothing reaches the sheet until you
have verdicted it.

Read first:
- /home/claude/finalise/prompts/phase2-lead-rulings.md (rulings 1–21, binding)
- /home/claude/finalise/protocol/search-protocol.md
- The researcher's file work/refresh/<group>_research.md, proposals <group>_proposed.json
  and Table 3 proposals <group>_t3.json
- Current sheet values: work/current_values_post.json and work/current_t3_post.json;
  verified quotes: updates/<slug>.json
- Banned/compromised domains: tools/rows.py

For every item in work/refresh/groups.json under your group:
- If the researcher proposed an UPDATE: re-fetch the source yourself (one WebFetch at a
  time), confirm the quoted words and date are on the page, check the finding and note say
  nothing the page does not, check rule 8 (the new entry follows the protocol better than
  the current cell), check the domain is not banned/compromised and the page has no
  third-party spam links. Verdict PASS / FLAG (correct it to what the page says) / FAIL
  (keep the current cell) / UNVERIFIABLE (keep the current cell).
- If the researcher decided KEEP: spot-check the reason (re-open the current source if the
  item says it may be outdated or compromised). If you find the researcher was wrong, you
  may propose an entry yourself — list it under "Closed on checker's own evidence".
- Table 3 proposals: check each sentence against verified values; change as little as
  possible; reject anything not supported.

Outputs (write progressively):
- work/refresh/<group>_entries.json — final entries to merge (JSON list, each with
  "slug", basis "refresh"), every one validated with tools.updates.validate_entry
  (empty error list; finding and note ≤ 12 words).
- work/refresh/<group>_t3_final.json — {"<slug>": {"<row>": "<full new Table 3 text>"}},
  only lines that change; each must be the complete cell text (start from the current
  text in work/current_t3_post.json).
- work/refresh/<group>_verdicts.md — internal working file (not a deliverable): one line
  per item with verdict and reason, plus the list "Closed on checker's own evidence"
  (entries whose source or decisive fact you found yourself, with URLs).

Limits: WebSearch at most 8 (shared budget); WebFetch one at a time. Never cite Wikipedia
or a banned/compromised domain. Do not edit updates/, the Sheet, or the research files. If
a usage limit stops you, save what you have and stop (ruling 10).

Final reply: per item verdict in one line, the own-evidence list, and anything the lead
must decide.
