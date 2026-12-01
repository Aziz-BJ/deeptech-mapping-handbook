# 04 — Data-entry pipeline (canvas-rendered Google Sheets)

Google Sheets renders the grid on a `<canvas>`, so there is no clickable HTML
cell to write into. Everything goes through the **Name box** (the cell-reference
box at the top-left, under the toolbar) plus the keyboard. These steps are the
same whether a person or an agent performs them.

## Preferred method (v3): synthetic paste

Sheets accepts a synthetic paste event on the active cell editor, so a whole block
(e.g. all of Table 1, 48 rows × 3 columns) goes in with one call, **blank cells
included** (so old data is cleared too).

1. Jump to the tab first (`'Tab'!A1`, wait ~2 s — a first paste can be dropped
   while a tab loads), then select the block's top-left cell via the Name box.
2. In the page, dispatch:
   ```js
   (()=>{const dt=new DataTransfer();dt.setData('text/plain', TSV);
   document.activeElement.dispatchEvent(new ClipboardEvent('paste',
     {clipboardData:dt,bubbles:true,cancelable:true}));return 'ok'})()
   ```
3. Blocks: Table 1 → `D5` (48×3), Table 2 → `C57` (40×7, column H empty),
   Table 3 → `C101` (7×1); titles are 1-cell pastes. `pipeline/mkbatch.py`
   generates the full action list from the verifier's TSVs.
4. Read the tab back via the gviz export and compare (`pipeline/mkcheck.py`).

**New tab:** duplicate the *last* country tab (lands at the end of the country
block), rename via right-click → Rename + select the name text with JS, then
run the full paste. **Tracker rows:** locate by screenshot of column D, not gviz
line numbers (off by one from row 13); Status option text is `Done ` (trailing space).

The keyboard primitives below remain the fallback for small fixes.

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
