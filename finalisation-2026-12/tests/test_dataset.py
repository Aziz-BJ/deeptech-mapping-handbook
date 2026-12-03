import json

import openpyxl

from tools.dataset import build, COLUMNS
from tools.coverage import coverage, to_markdown


def make_wb():
    wb = openpyxl.Workbook()
    for tab in ("Aland", "Bland"):
        ws = wb.create_sheet(tab)
        for r in range(5, 53):
            ws.cell(r, 3, f"Indicator {r}")
    wb["Aland"].cell(5, 4, "0.2% of GDP (2019)")
    wb["Aland"].cell(5, 6, "https://w")
    return wb


def test_build_and_coverage(tmp_path):
    (tmp_path / "aland.json").write_text(json.dumps({"slug": "aland", "t3": {},
        "rows": {"5": {"row": 5, "year": 2019, "value": 0.2, "unit": "% GDP"}}}))
    countries = (("Aland", "aland", "ALA"), ("Bland", "bland", "BLA"))
    rows = build(make_wb(), str(tmp_path), {"ALA": {"population": 10}}, countries)
    assert len(rows) == 80 and set(rows[0]) == set(COLUMNS)
    a5 = [r for r in rows if r["slug"] == "aland" and r["row"] == 5][0]
    assert a5["status"] == "VERIFIED" and a5["value"] == 0.2 and a5["population"] == 10
    cov = coverage(rows)
    assert cov["open"] == 79
    assert cov["country"]["Aland"] == 2  # 1 of 40 rows done -> 2.5% rounds to 2
    assert "| Indicator 5 |" in to_markdown(cov)
