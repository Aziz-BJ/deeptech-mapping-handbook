# 04 — Data-entry pipeline (canvas-rendered Google Sheets)

Google Sheets renders the grid on a `<canvas>`, so there is no clickable HTML
cell to write into. Everything goes through the **Name box** (the cell-reference
box at the top-left, under the toolbar) plus the keyboard. These steps are the
same whether a person or an agent performs them.

## The primitives

**Navigate to a cell/range**
1. Triple-click the Name box to select whatever's in it.
2. Type the reference (`D5`, or a range like `D5:F52`).
3. Press **Return**. The cursor is now on that cell / the range is selected.

**Write a free-text cell** (Table 1 D/E/F, Table 2 C/D/F/G/I, Table 3):
- Type the value → press **Delete** → press **Tab** (or **Enter**).
- The **Delete** removes any grey autocomplete suggestion Sheets pops up from
  other cells' contents. Skipping it can commit the *suggestion* instead of what
  you typed. This one keystroke prevents most data-corruption bugs.

**Write the Sector dropdown cell** (Table 2 column E):
- Type the **exact** allowed value → press **Tab**. **Do not press Delete here** —
  on a validated cell it can clear the entry. A correct value renders as a chip.

**Row navigation shortcuts:**
- **Tab** moves right one column.
- **Enter** (after tabbing across a row) returns to the **first column of the
  next row** — this lets you chain consecutive rows without touching the Name box.
- To skip the blank column **H** (General Contact), press **Tab** twice (through
  H, into I).

## Filling one Table 2 row (worked example)

Row 57, a government body. Columns C→I, H left blank:

```
Name box → C57 → Return
type "Ministry of Innovation & Technology (MInT)" → Delete → Tab   (C→D)
type "Government/Policy"                            → Delete → Tab   (D→E)
type "Innovation Policy & Ecosystem Support"        → Tab           (E→F, dropdown: no Delete)
type "Lead body for innovation & startup policy"    → Delete → Tab   (F→G)
type "http://www.mint.gov.et/"                      → Delete → Tab   (G→H)
Tab                                                 (skip blank H → I)
type "Runs Startup Proclamation"                    → Delete → Enter  (commit, drop to C58)
```

If the next actor is in the very next row, keep going from C58 without the Name
box. If it's in a different band, Name-box to that row.

## Creating the tab (full sequence)

1. **Duplicate:** right-click the *last country* sheet tab → **Duplicate**. A
   "Copy of X" tab appears at the end of the country block. (It carries X's data;
   you clear it next. Duplicating the last country avoids having to drag the new
   tab into position.)
2. **Rename:** double-click the "Copy of X" tab → **Cmd+A** (select all) → type
   the new country name → **Return**. (On macOS use Cmd+A, not Ctrl+A — Ctrl+A
   does not select the tab-name text and you'll end up with `NamibiaCopy of X`.)
3. **Clear inherited data:** Name-box each range → Return → **Delete**:
   `D5:F52`, then `C57:I96`, then `C101:E107`.
4. **Overwrite titles:** Name-box `B1` → type `Counntry Analysis: <Country>` →
   Delete → Return. Repeat for `B3` `(1) Country Snapshot — <Country>`, `B54`
   `(2) Country Snapshot — <Country>`, `C100` `<Country> — Preliminary Reading`.

## Batching (for agents)

If you're automating, execute long keystroke sequences as one batch action and
**screenshot at the end** to verify — don't screenshot between every keystroke.
A whole band (6–10 actor rows) is a good batch size. Re-screenshot after any
right-click menu because the window scale can shift and cached menu coordinates
go stale.

## Gotchas learned the hard way

- **Autocomplete corruption** — always Delete after typing a free-text cell.
- **Ctrl+A vs Cmd+A** when renaming a tab on macOS (see step 2).
- **Window rescale** — the browser's render scale can flip between actions,
  moving on-screen targets. Re-screenshot rather than trusting old coordinates;
  the **Name box** is scale-robust because you locate it fresh each time. If the
  sheet-tab strip scrolls out of view, that's a browser zoom/fullscreen issue —
  reset zoom to 100 % and exit fullscreen (a human has to do this; the page
  swallows Cmd+0).
- **Merged Table 3 cells** — write into column C of each row (101–107); the value
  fills the merged C:E block.
- **PDFs / dynamic pages** don't matter for data entry (you're typing the URL as
  text), only for the optional highlight step in doc 07.

## Bulk entry by script (used for the Dec 2026 finalisation pass)

For large updates (the Dec 2026 pass wrote 783 Table 1 cells and 114 Table 3
lines across 54 tabs), typing is too slow. The same Name-box idea works from a
script run in the page (Claude in Chrome `javascript_tool`):

1. **Navigate:** focus `#t-name-box`, set its value to `'Tab name'!D13`, dispatch
   a `keydown` Enter. The active element becomes the cell editor
   (`div.cell-input`). After switching tabs, jump to `A1` first and wait ~2.5 s.
2. **Paste:** dispatch a synthetic `paste` event whose `clipboardData` holds the
   block as TSV (Finding ⇥ Note ⇥ Source, one line per row). One paste fills the
   whole contiguous block, and an empty field clears its cell.
3. **Check:** jump back to the start cell and compare `#t-formula-bar-input` with
   the first field.

Only changed rows are pasted, as contiguous blocks
(`finalisation-2026-12/tools/patch.py`). Run the loop in the background in the
page and poll its progress. One block takes about 2.2 s.

**Getting the data into the page without retyping it:**
1. Upload the paste plan to Drive as a CSV of base64 chunks. This converts to a
   Google Sheet; prefix each chunk with a letter so a leading `+` or `=` isn't
   read as a formula.
2. Read it from the mapping sheet's own origin with
   `fetch('https://docs.google.com/spreadsheets/d/<id>/gviz/tq?tqx=out:csv&headers=0')`.
3. Decode it, and check its SHA-256 against the local file before pasting.

A Google Doc's `/export` does **not** work for this: it redirects to another
origin and the fetch fails. Trash the temporary file afterwards.

**Fallback when the fetch fails** (seen in the desktop app's built-in browser,
Dec 2026): split the minified JSON plan into parts of about 14,000 characters and
pass each part straight into the page with the JavaScript tool, as a
`String.raw` template string. Hash each part in the page
(`crypto.subtle.digest('SHA-256', new TextEncoder().encode(part))`) and paste
only if every hash matches the local file. Plan text containing a backtick or
`${` would break this; check for both first.

**Gotchas found in the run:**
- **Merged Table 3 cells:** the Name box reports `C102:E102`, so accept
  `cell` or `cell:…` as a successful jump.
- **Long tab names:** an `.xlsx` export cuts tab names to 31 characters, for
  example "Democratic Republic of the Cong". Always take tab names from the live
  page (`.docs-sheet-tab-name`), not from an export.
- **Error dialogs steal focus:** an unknown sheet name opens an "Invalid range"
  dialog, and every later paste silently goes to `<body>`. Check for a visible
  `[role=dialog]` and confirm the active element is `.cell-input` before each
  paste.
- **Odd Name-box labels:** some tabs (Tunisia) show labels like `D9B40` after a
  correct jump. Accept the label when it starts with the target cell and the
  next character is not a digit.
- **Verify by export, not screenshots:** after entry, export the workbook
  (Drive connector, `.xlsx`) and diff it against the stored updates
  (`tools/readback.py`). Also diff the whole workbook against the pre-entry
  export to prove nothing else changed.
