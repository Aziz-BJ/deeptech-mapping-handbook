"""Build clustering-input.csv from the sheet read-back, updates files and context."""
import csv
import json
import os
import re
import sys

from tools.rows import COUNTRIES, IN_SCOPE, NUMERIC
from tools.status import classify, read_country
from tools.values import parse

YEAR = re.compile(r"\b(19[89]\d|20[0-2]\d)\b")
COLUMNS = ["country", "slug", "iso3", "row", "indicator", "status", "finding",
           "note", "source", "year", "value", "value_low", "value_high",
           "value_source", "unit", "population",
           "gdp_ppp_usd", "fcs", "sids"]


def _blank(v):
    return "" if v is None else v


def _value(row, finding, status, entry):
    """Stored value from the updates entry, else parsed from the finding text."""
    if entry.get("value") is not None:
        v = entry["value"]
        return v, v, v, entry.get("unit"), "updates"
    p = parse(row, finding, status) if row in NUMERIC else None
    if p:
        return p["value"], p["low"], p["high"], entry.get("unit") or p["unit"], "parsed"
    return None, None, None, entry.get("unit"), ""


# xlsx exports cut sheet names at 31 characters; report the country's full name.
DISPLAY = {"Democratic Republic of the Cong": "Democratic Republic of the Congo"}


def build(wb, updates_dir, context, countries=COUNTRIES):
    first = wb[countries[0][0]]
    names = {r: str(first.cell(r, 3).value or "").strip() for r in IN_SCOPE}
    out = []
    for tab, slug, iso3 in countries:
        cells = read_country(wb[tab])
        path = os.path.join(updates_dir, f"{slug}.json")
        upd = {}
        if os.path.exists(path):
            with open(path, encoding="utf-8") as fh:
                upd = {int(k): v for k, v in json.load(fh)["rows"].items()}
        ctx = context.get(iso3, {})
        for r in IN_SCOPE:
            f, n, s = cells[r]
            e = upd.get(r, {})
            yrs = [int(y) for y in YEAR.findall(f)]
            status = classify(f, n, s)
            val, low, high, unit, vsrc = _value(r, f, status, e)
            out.append({
                "country": DISPLAY.get(tab, tab), "slug": slug, "iso3": iso3, "row": r,
                "indicator": names[r], "status": status,
                "finding": f, "note": n, "source": s,
                "year": _blank(e.get("year")) or (max(yrs) if yrs else ""),
                "value": _blank(val), "value_low": _blank(low),
                "value_high": _blank(high), "value_source": vsrc,
                "unit": _blank(unit),
                "population": _blank(ctx.get("population")),
                "gdp_ppp_usd": _blank(ctx.get("gdp_ppp_usd")),
                "fcs": _blank(ctx.get("fcs")), "sids": _blank(ctx.get("sids")),
            })
    return out


def write_csv(rows, path):
    with open(path, "w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, fieldnames=COLUMNS)
        w.writeheader()
        w.writerows(rows)


if __name__ == "__main__":
    import openpyxl
    xlsx, updates_dir, context_path, out_csv = sys.argv[1:5]
    with open(context_path, encoding="utf-8") as fh:
        context = json.load(fh)
    rows = build(openpyxl.load_workbook(xlsx, data_only=True), updates_dir, context)
    write_csv(rows, out_csv)
    print(len(rows), "rows written to", out_csv)
