# October 2026 full run — per-country data

One folder per country (slug). Contents vary by how the country was handled:

| File | What it is |
|---|---|
| `research.md` | Research-agent output: every row with value, note, source URL and verbatim quote. The independent verifier then trimmed, corrected or blanked values before entry. |
| `gaps.md` | Indicators left blank and actor websites left blank, with the reason. |
| `pre-audit-snapshot.txt` | The tab as it stood before the audit (audited countries only). |
| `entry.md`, `check_t1.md`, `check_t2.md` | Uganda, Ethiopia, Mauritius only (built with the earlier v2 gate on 23 Oct). |

- `GAPS-ALL.md` — every country's gaps in one file (some sections condensed; the per-country `gaps.md` is the fuller version where both exist).
- `SUMMARY.md` — completion summary (what was done, conventions, tracker state, open items).

**The Google Sheet is the source of truth for final values.** The paste-ready TSVs
from the run were not kept in this repo.

Not included here: Tunisia (researched in a separate session), and the full
research files for Burundi, Guinea, Lesotho, São Tomé and Príncipe, Sierra Leone
and South Sudan (their gaps are here; the research files are kept in the
project workspace).
