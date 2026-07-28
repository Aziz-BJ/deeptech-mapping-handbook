# 08 — Verification (before you call a country done)

Run this every time. It's short and it catches the mistakes that are expensive
to find later.

## Per-country checks

**Titles / identity**
- [ ] `B1` = `Counntry Analysis: <Country>`
- [ ] `B3` = `(1) Country Snapshot — <Country>`
- [ ] `B54` = `(2) Country Snapshot — <Country>`
- [ ] `C100` (Table 3 banner) = `<Country> — Preliminary Reading`
- [ ] No leftover text from the country you duplicated from (search the tab for
      the source country's name).

**Table 1 (rows 5–52)**
- [ ] Every filled cell in **F** is a real URL.
- [ ] Cumulative publication counts are labelled "cumulative / not annual".
- [ ] Point-in-time figures show a year; dated ones are flagged in the note.
- [ ] Blank cells are intentional (not an accidental over-delete). Cross-check
      against the research file's "data gaps" list.

**Table 2 (rows 57–96)**
- [ ] Every **Sector** cell (col E) renders as a **chip** — i.e. it exactly
      matches one of the 14 allowed dropdown values. A plain-text sector that
      didn't "take" is the most common defect; screenshot the band and confirm
      the chip styling.
- [ ] Column **H** (General Contact) is blank on every row.
- [ ] Websites are real official URLs or blank — no invented domains.
- [ ] Actors sit in the correct band (a startup isn't in the Investors rows).

**Table 3 (rows 101–107)**
- [ ] All seven rows filled, 1–2 sentences each.
- [ ] Classification uses the shared vocabulary
      (nascent / nascent-to-emerging / emerging / early-growth / advanced-emerging).

## How to check efficiently

Scroll the tab in three screenshots — Table 1 band by band, Table 2 (watch the
sector chips), Table 3 — rather than cell by cell. The sector-chip check is the
one that genuinely needs eyes on the render; the rest you can read off the values.

## Gate integrity (if a cross-check was run)
- [ ] No row verdicted **FAIL** (or critical **UNVERIFIABLE**) was entered.
- [ ] Every **FLAG** row was either corrected-and-re-verified, or blanked and
      added to the "data gaps" list.
- [ ] The verdict report is committed alongside the research file.

## Close out

- [ ] Set the country's status to **Done** in the **Country Workplan** tab.
- [ ] If you kept a research file, commit it to `examples/` (or wherever the team
      stores research) so the sourcing is auditable.
