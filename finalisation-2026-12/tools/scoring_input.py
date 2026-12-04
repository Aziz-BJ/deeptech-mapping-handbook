"""Build per-country scorer input files from the sheet read-back plus verified quotes.

Usage: python3 -m tools.scoring_input EXPORT.xlsx OUT_DIR [slug ...]
"""
import json
import os
import sys

import openpyxl

from tools.rows import COUNTRIES
from tools.status import classify, read_country
from tools import scoring as S
from tools.dataset import DISPLAY

NEED = list(range(5, 53))   # whole Table 1: scorers may use cross-row evidence


def build(wb, updates_dir, only=None):
    out = {}
    for tab, slug, iso in COUNTRIES:
        if only and slug not in only:
            continue
        cells = read_country(wb[tab])
        upd = {}
        p = os.path.join(updates_dir, f"{slug}.json")
        if os.path.exists(p):
            upd = json.load(open(p, encoding="utf-8")).get("rows", {})
        names = {r: str(wb[tab].cell(r, 3).value or "").strip() for r in NEED}
        rows = {}
        for r in NEED:
            f, n, s = cells[r]
            e = upd.get(str(r), {})
            rows[str(r)] = {"indicator": names[r], "status": classify(f, n, s),
                            "finding": f, "note": n, "source": s,
                            "quote": e.get("quote", "") if e.get("finding", "") == f else ""}
        out[slug] = {"slug": slug, "country": DISPLAY.get(tab, tab), "iso3": iso, "rows": rows}
    return out


if __name__ == "__main__":
    wb = openpyxl.load_workbook(sys.argv[1], data_only=True)
    os.makedirs(sys.argv[2], exist_ok=True)
    data = build(wb, os.environ.get("DEEPTECH_UPDATES", "updates"), sys.argv[3:] or None)
    for slug, d in data.items():
        with open(os.path.join(sys.argv[2], f"{slug}.json"), "w", encoding="utf-8") as fh:
            json.dump(d, fh, ensure_ascii=False, indent=1)
    print(len(data), "scorer input files written")
