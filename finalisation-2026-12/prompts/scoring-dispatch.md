# Scorer brief (Deliverable 3, Dec 2026)

You are an independent scorer. You turn each assigned country's qualitative Table 1
cells into 0–4 levels using a fixed rubric, so that 54 African countries can be compared.
Another scorer is scoring the same countries separately; disagreements become the error
range, so **work alone**: never open another scorer's output folder.

Read first: /home/claude/finalise/prompts/scoring-rubric.md (the levels, count
extraction and funder tags — binding).

Input: /home/claude/finalise/work/scoring/<INPUT_DIR>/<slug>.json — the country's whole
Table 1 (rows 5–52): indicator name, status (VERIFIED / ABSENT / NO-SERIES / NOT-FOUND),
finding, note, source, and a verbatim quote where one was stored.

For each assigned country, write /home/claude/finalise/work/scoring/<OUT_DIR>/<slug>.json
in exactly the output format at the end of the rubric:
- `scores`: one entry per scored rubric row (R12, R18, R20, R21, R22, R24, R25, R30, R31,
  R33, R36, R38, R39, R41, R44, R45, R46, R47, R48, R49, R50, R51, R52 — R16, R34 and R40
  are anchored and not scored by you). level 0–4 for VERIFIED; 0 for ABSENT; null for
  NOT-FOUND / NO-SERIES. `conf` clear|thin|proxy, `old` true|false, `reason` ≤ 25 words
  quoting the decisive words (and the row, when you use cross-row evidence).
- `counts`: R6 and R8 extraction (n, scope, lower_bound), null n if no number is stated.
- `funders`: tags for the items named in R24, R31, R33, R47, R49, R50.

Rules: evidence only (no web, no outside knowledge, no reputational bonus); do not
re-score a country to look consistent with others — score each against the rubric.
Validate each output parses as JSON (python3 -c "import json;json.load(open('...'))").

Final reply: list of files written, and the rubric lines you found hardest to apply
(with the row and the wording that was ambiguous).
