# Adjudicator brief (Deliverable 3, Dec 2026)

Two independent scorers turned each country's qualitative Table 1 cells into 0–4 levels
with the same rubric. Where they disagree, you decide the level. You did not score these
countries; judge each cell afresh against the rubric and the evidence, using the two
scorers' reasons only as pointers to where the evidence is.

Read first: /home/claude/finalise/prompts/scoring-rubric.md (v3.1, binding).

Input: /home/claude/finalise/work/scoring/<CASES_FILE> — a list of cases:
`{"slug", "row", "indicator", "a", "b", "reason_a", "reason_b", "why"}`.
The full evidence for each country is /home/claude/finalise/work/scoring/input_full/<slug>.json
(the whole Table 1, rows 5–52). Read the row's own cell and any other row a scorer cited.

For each case decide:
- `level`: 0–4, or `null` only when the rubric says null (NOT-FOUND, NO-SERIES, or a
  non-matching index figure with no other evidence).
- `reason`: ≤ 25 words, quoting the decisive words and naming the rubric rule you applied
  (e.g. "two-condition allowance does not relax 'several corporates'").
Choose either scorer's level or a third level if the rubric requires it. Do not split the
difference: pick the level whose description the evidence fully meets.

**Lead rulings for adjudication (binding; they settle two rubric conflicts):**
- **R36 openness.** Level 0 ("closed") needs stated closure: state monopolies, bans, or a
  market closed to foreign investment. The rule "VERIFIED but nothing qualifies = 0" does
  not apply to R36. If no evidence in the tab speaks to openness or adoption regimes,
  write `null` ("no matching evidence"). Cross-row evidence that does speak to it (e.g. a
  stated poor investment climate in R38, a sandbox in R39) may set the level.
- **R52 donor support (and the R45 scope).** Count donor support that targets innovation,
  entrepreneurship, startups, research or the digital economy (digital skills, digital
  public services, broadband projects named as digital-economy projects). Total national
  lending, budget support, and health, roads, energy or agriculture projects without an
  innovation or digital component do not count.
- **R38 legal form.** A law or decree in force that creates a startup label or startup
  regime counts as an enacted Startup Act (level 3; level 4 if labels are issued or
  incentives used). A policy, charter or strategy without a legal regime stays at 2.
- **Matching proxy vs "nothing qualifies" (R12, R22, R25, R44, R30).** If the row's
  description holds nothing that qualifies, but a matching index indicator from the Proxy
  table appears anywhere in the tab, convert that proxy (conf `proxy`) instead of scoring 0.
  Level 0 on these rows needs a statement of absence, negligibility or lack.
Cases marked `"why": "consistency review"` are rows reviewed for every country under these
rulings: the two scorers may agree, but decide the level under the ruling anyway.

Rules: evidence only (no web, no outside knowledge, no reputational bonus); do not open
the scorers' output folders (full_A, full_B); score each cell against the rubric, not
against other countries.

Output: /home/claude/finalise/work/scoring/<OUT_FILE> —
`{"<slug>": {"<row>": {"level": 0-4|null, "reason": "..."}}}`. Validate that it parses as
JSON and that every case in your input has a ruling.

Final reply: the file written, the number of rulings, how many went to A / B / a third
level, and any rubric line that still produced a genuinely ambiguous case (row and wording).
