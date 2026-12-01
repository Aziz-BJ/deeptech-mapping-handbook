# ENTRY spec — paste verified TSVs into the Google Sheet

You are the only agent driving the browser. Use ONLY the existing Chrome tab id 899833259 (the sheet,
already open). Never create/close/rename/move/delete tabs or sheets. Load tools in one ToolSearch call:
`select:mcp__claude-in-chrome__browser_batch,mcp__claude-in-chrome__computer,mcp__claude-in-chrome__javascript_tool`

For each country (slug, exact tab name, display name) in your task, in order:
1. Run `python3 /home/claude/audit/mkbatch.py <slug> "<tab name>" "<display name>"` (cwd /home/claude/audit).
   It prints a JSON array of browser_batch actions: for each block it selects the Name box (triple-click at 60,125),
   types `'Tab'!REF`, presses Return, then dispatches a synthetic paste of the TSV via javascript_tool.
   Blocks: t1 → D5 (48×3), t2 → C57 (40×7), t3 → C101 (7×1), titles → B1, B3, B54, C100.
2. Call browser_batch with exactly that array (copy it verbatim; do not alter the text).
3. Verify: jump to D5, C57 and C101 (Name box) and take a screenshot (scale 0.6) at each; confirm the first rows
   match the TSV, Sector cells show dropdown chips, blanks are blank. If the Name box is not at (60,125) in the
   screenshot, re-locate it and fix the coordinate in mkbatch.py.
4. If something went wrong (e.g. text landed in the wrong cell), fix by re-running that block; never leave stray text.

Notes: the paste fills blank cells too (clears old values) — that is intended. If a paste returns an error,
take a screenshot, click any grid cell once, then retry the block. Do not type cell contents by keyboard.
Report per country: done / issue.
