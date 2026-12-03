"""Build a projected workbook: the live export with every pending update applied.

Used to produce a provisional clustering-input.csv before sheet entry is possible.
The final dataset is still built from the post-entry read-back (plan Task 11).
"""
import glob
import json
import os
import sys

from tools.rows import COUNTRIES


def apply_updates(wb, updates_dir, countries=COUNTRIES):
    """Write finding/note/source (D:F) and Table 3 text (C) from updates/<slug>.json.

    Returns (cells_written, t3_written).
    """
    cells = t3 = 0
    for tab, slug, _ in countries:
        path = os.path.join(updates_dir, f"{slug}.json")
        if not os.path.exists(path):
            continue
        with open(path, encoding="utf-8") as fh:
            data = json.load(fh)
        ws = wb[tab]
        for row, e in data.get("rows", {}).items():
            r = int(row)
            for col, key in ((4, "finding"), (5, "note"), (6, "source")):
                ws.cell(r, col).value = e.get(key) or None
            cells += 1
        for row, text in data.get("t3", {}).items():
            ws.cell(int(row), 3).value = text
            t3 += 1
    return cells, t3


if __name__ == "__main__":
    import openpyxl
    src, updates_dir, out = sys.argv[1:4]
    wb = openpyxl.load_workbook(src)
    c, t = apply_updates(wb, updates_dir)
    wb.save(out)
    print(c, "Table 1 cells and", t, "Table 3 lines applied ->", out)
