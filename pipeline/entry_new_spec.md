# ENTRY spec for NEW countries (create tab + paste + tracker)

Read /home/claude/audit/entry_spec.md first — all its rules apply (only Chrome tab 899833259; paste via mkbatch.py; never type cell contents by keyboard; never delete tabs or data).
Load tools in ONE ToolSearch: `select:mcp__claude-in-chrome__browser_batch,mcp__claude-in-chrome__computer,mcp__claude-in-chrome__javascript_tool,mcp__claude-in-chrome__find`

## A. Create each tab (one at a time)
1. Open the ≡ all-sheets menu (bottom-left) to see true tab order. The country block ends just before "Deliverable 3 – Country Clusters". Note the LAST country tab.
2. Right-click that last country tab → Duplicate. The copy ("Copy of X") appears immediately to its right = the end of the country block. (Right-click and the menu click must be in the SAME browser_batch; re-read coordinates from a fresh screenshot; the context menu opens above the tab.)
3. Rename: double-click the new tab name, select all (ctrl+a), type the new country name exactly as given, Return. (Or right-click → Rename.)
4. Confirm in the ≡ menu that the new tab sits after the previous last country and before "Deliverable 3". If not, fix with right-click → Move left/right.
5. Immediately run the full paste for it: `python3 /home/claude/audit/mkbatch.py <slug> "<tab name>" "<display name>"` and execute the printed batch verbatim. The paste overwrites D5:F52, C57:I96 (incl. blanks), C101:C107 and titles B1/B3/B54/C100/B98, so nothing of the duplicated country may remain.
6. Verify with screenshots at D5, C57, C75, C87, C93 and C101: values match the new country's TSV; no text from the source country anywhere (also look at columns B–I rows 53–56 and 97–100). If anything stray remains, overwrite it via a 1-cell paste of an empty string.
Then the next country duplicates the tab you just made (it is now the last).

## B. Tracker
Open "(2) Country Workplan Sheet". For each country you built: Assigned To (column G) = Aziz, Status (column I) = Done — use the exact dropdown option text already used in that column (inspect an existing "Done" cell; it may carry a trailing space). Set by selecting the cell via the Name box and synthetic paste of the value (or pick from the dropdown). Don't change other rows.

## C. Report
Per country: tab created at position N, paste verified, tracker updated. Any issue.
