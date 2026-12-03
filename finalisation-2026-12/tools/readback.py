"""Read-back check: which updates are not yet in the sheet, per country.

Usage: python3 -m tools.readback EXPORT.xlsx [slug ...]
Updates are read from ./updates, or from the directory in $DEEPTECH_UPDATES.
"""
import os
import sys
import openpyxl
from tools.rows import COUNTRIES
from tools.status import read_country
from tools.patch import compose_patches, t3_patches, read_t3
from tools.updates import load, rows_as_int


def remaining(path, only=None, updates_dir=None):
    updates_dir = updates_dir or os.environ.get("DEEPTECH_UPDATES", "updates")
    wb = openpyxl.load_workbook(path, data_only=True)
    out = {}
    for tab, slug, _ in COUNTRIES:
        if only and slug not in only:
            continue
        d = load(os.path.join(updates_dir, f"{slug}.json"))
        p = compose_patches(read_country(wb[tab]), rows_as_int(d))
        t = t3_patches(d.get("t3", {}), read_t3(wb[tab]))
        if p or t:
            out[slug] = {"t1_rows": [s for s, _ in p], "t3": [r for r, _ in t]}
    return out


if __name__ == "__main__":
    r = remaining(sys.argv[1], sys.argv[2:] or None)
    print(len(r), "countries with pending changes")
    for k, v in r.items():
        print(k, v)
