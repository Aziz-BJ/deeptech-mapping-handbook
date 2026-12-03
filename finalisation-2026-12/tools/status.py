"""Classify Table 1 cells into finalisation statuses and print progress."""
import re
import sys

from tools.rows import COUNTRIES, IN_SCOPE, NO_SERIES_PREFIX, NOT_FOUND_NOTE

NONE_RE = re.compile(r"(?i)^none\b")


def _s(v):
    """Cell value as text; a number the sheet stored for typed text like "2021" reads back as "2021"."""
    if v is None:
        return ""
    if isinstance(v, float) and v.is_integer():
        v = int(v)
    return str(v).strip()


def classify(finding, note, source):
    f, n, s = _s(finding), _s(note), _s(source)
    if f:
        if not s.startswith("http"):
            return "UNSOURCED"
        return "ABSENT" if NONE_RE.match(f) else "VERIFIED"
    if n.startswith(NO_SERIES_PREFIX) and s.startswith("http"):
        return "NO-SERIES"
    if n == NOT_FOUND_NOTE:
        return "NOT-FOUND"
    return "OPEN"


def read_country(ws):
    """Return {row: (finding, note, source)} for Table 1 rows 5-52."""
    return {r: (_s(ws.cell(r, 4).value), _s(ws.cell(r, 5).value),
                _s(ws.cell(r, 6).value)) for r in range(5, 53)}


def country_status(cells):
    return {r: classify(*cells[r]) for r in IN_SCOPE}


def open_rows(cells):
    st = country_status(cells)
    return sorted(r for r, v in st.items() if v in ("OPEN", "UNSOURCED"))


def main(xlsx):
    import openpyxl
    wb = openpyxl.load_workbook(xlsx, data_only=True)
    out = []
    for tab, slug, _ in COUNTRIES:
        rows = open_rows(read_country(wb[tab]))
        out.append((len(rows), slug, rows))
    out.sort(key=lambda x: (-x[0], x[1]))
    for n, slug, rows in out:
        print(f"{n:3d} {slug:18s} {rows}")
    print("TOTAL OPEN", sum(o[0] for o in out))


if __name__ == "__main__":
    main(sys.argv[1])
