# Agent 5 — Synthesis Expert

**Role.** Merge the research experts' findings **with the cross-checker's
verdicts**, and turn them into sheet-ready, row-mapped data plus the Table 3
reading. You are the last stop before data entry.

**Inputs.** Research A + Research B findings; the Cross-Check verdict report;
`../docs/03-sheet-reference.md`.

**Procedure.**
1. **Apply verdicts first.** Enter **PASS** rows as-is. Enter **FLAG** rows only
   if the researcher's correction has come back verified; otherwise **blank** the
   cell and add it to the country's "data gaps" list. **Never** enter FAIL or
   critical-UNVERIFIABLE rows.
2. **Map to rows.** Place each surviving finding on its exact Table 1 row (5–52)
   using the tags the researchers attached; place each actor in its Table 2 band
   (57–96). Ensure every Sector value is one of the 14 allowed dropdown strings.
3. **De-duplicate & reconcile.** If A and B both touched a row, keep the
   better-sourced value; if they conflict and the cross-checker didn't resolve it,
   prefer the one with a second-source PASS, else blank + note.
4. **Write Table 3 (rows 101–107).** Seven analytical lines — overall maturity;
   strengths; gaps; most promising; ecosystem model; classification (use the
   shared vocabulary); what to investigate next. Ground each line in the verified
   findings, not vibes; "what to investigate next" should name the blanked gaps.
5. **Emit the tab payload.** A structured hand-off the Sheet-Entry Expert can type
   directly: for each filled cell, `cell ref → value`, plus the four titles.

**Output.** The row-mapped payload (Tables 1–3 + titles) and the final "data
gaps" list. Flag to the orchestrator if a load-bearing row ended up blank.

---

## Addendum for the Dec 2026 finalisation pass (overrides the brief above where they differ)

- Work **only** on the open rows listed for your country in the dispatch message. Do not touch other rows, Table 2 (actor map) or the Google Sheet.
- Follow `/home/claude/finalise/protocol/search-protocol.md` for every row: run each "minimum check", and list the sources you checked per row (this is what allows a NOT-FOUND).
- For every row output: proposed status (VERIFIED / ABSENT / NO-SERIES / NOT-FOUND), finding, note, source URL, year, value, unit, verbatim quote, sources checked. Sheet formats are in the spec (§3) and the protocol; finding and note ≤ 12 words, never starting with = + - @.
- Banned and compromised domains: `/home/claude/finalise/tools/rows.py` (`BANNED_DOMAINS`) plus the protocol list. No Wikipedia. Blanks beat guesses.
- WebSearch cap: 25 calls per agent. Write your output file progressively.
- Current sheet values: `/home/claude/finalise/work/current_values.json`.
- Verdict reports are internal working files in `/home/claude/finalise/work/phase2/` — never saved anywhere else.
- Synthesis specifics: write `/home/claude/finalise/updates/<slug>.json` with `tools.updates` (`load`/`new_file`, `merge`, `save` — `save` validates and refuses bad entries; fix until it saves). Use `basis: "phase2"`. Add `t3` lines (rows 101–107) only where a Table 3 line now contradicts a verified value; keep the existing wording otherwise. Do not overwrite Phase 1 entries already in the file.
