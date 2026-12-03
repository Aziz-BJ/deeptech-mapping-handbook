# Research Finalisation (pre-clustering) Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Every in-scope Table 1 cell of all 54 country tabs ends VERIFIED, ABSENT, NO-SERIES or NOT-FOUND, and a clean `clustering-input.csv` is built from the sheet.

**Architecture:** Small Python tools (in `/home/claude/finalise/tools/`) define the scope, classify cell status, validate agent hand-offs, compose sheet paste blocks and build the dataset. Research runs on the handbook repo's MoE roles (research experts → independent cross-check → synthesis → entry → QA), first by indicator for numeric series (Phase 1), then by country for the remaining open rows (Phase 2). The sheet is read back by exporting it as .xlsx through the Google Drive connector.

**Tech Stack:** Python 3 + openpyxl + pytest; Agent tool (strong model only); WebSearch/WebFetch (World Bank and UIS APIs are blocked from the shell, so fetch through WebFetch); Claude in Chrome for sheet entry (synthetic paste); Google Drive connector for read-back; Projects tool for saving deliverables.

**Spec:** `claude/research-finalisation/spec-2026-12-01.md` (project) = `/home/claude/finalise/spec.md`.

---

## File structure

```
/home/claude/finalise/
  conftest.py                 empty; puts this folder on sys.path for pytest
  tools/__init__.py           empty
  tools/rows.py               scope, statuses, banned domains, 54-country list (tab, slug, ISO3)
  tools/status.py             classify a cell; per-country status; CLI progress table
  tools/updates.py            hand-off file format (updates/<slug>.json) + validation + merge
  tools/patch.py              compose paste blocks (only changed, contiguous rows); read-back check
  tools/dataset.py            build clustering-input.csv rows from the sheet + updates + context
  tools/coverage.py           coverage report (per indicator, per country)
  tests/test_*.py             one test file per tool
  protocol/search-protocol.md Phase 0 deliverable
  prompts/                    agent briefs (repo brief + addendum), one file per role
  updates/<slug>.json         per-country hand-off: rows to write + Table 3 corrections
  work/                       agent working files (research notes, internal verdicts; not deliverables)
  context.json                ISO3 → population, gdp_ppp_usd, fcs, sids
  progress.md                 wave log (also saved to the project)
```

Sheet read-back = `mcp__Google_Drive__download_file_content(fileId=1ZjOmeWyPT711nFa1mVokLlozcVDZvvJsXeIKkUckzAk, exportMimeType=application/vnd.openxmlformats-officedocument.spreadsheetml.sheet)`, then copy the saved file to `/home/claude/sheet/latest.xlsx`.

---

### Task 1: Scope constants and country list

**Files:** Create `tools/rows.py`, `tools/__init__.py`, `conftest.py`; Test `tests/test_rows.py`

- [ ] **Step 1: Write the failing test**

File: tests/test_rows.py
```python
from tools import rows


def test_scope_partitions_table1():
    assert len(rows.IN_SCOPE) == 40
    assert set(rows.IN_SCOPE).isdisjoint(rows.OUT_OF_SCOPE)
    assert set(rows.IN_SCOPE) | set(rows.OUT_OF_SCOPE) == set(range(5, 53))


def test_numeric_rows_are_in_scope():
    assert set(rows.NUMERIC) <= set(rows.IN_SCOPE)


def test_countries_unique():
    assert len(rows.COUNTRIES) == 54
    assert len({c[1] for c in rows.COUNTRIES}) == 54
    assert len({c[2] for c in rows.COUNTRIES}) == 54
    assert rows.by_slug("drc")[2] == "COD"
```

- [ ] **Step 2: Run it — expect FAIL** (`cd /home/claude/finalise && python3 -m pytest tests/test_rows.py -q` → ModuleNotFoundError)

- [ ] **Step 3: Implement**

File: conftest.py
```python
```

File: tools/__init__.py
```python
```

File: tools/rows.py
```python
"""Scope, statuses and country list for the research-finalisation pass."""

IN_SCOPE = (5, 6, 7, 8, 9, 11, 12, 13, 14, 16, 18, 20, 21, 22, 23, 24, 25, 26,
            27, 30, 31, 32, 33, 34, 35, 36, 37, 38, 39, 40, 41, 44, 45, 46, 47,
            48, 49, 50, 51, 52)
OUT_OF_SCOPE = (10, 15, 17, 19, 28, 29, 42, 43)
NUMERIC = (5, 7, 9, 11, 13, 14, 23, 32, 35, 37)

STATUSES = ("VERIFIED", "ABSENT", "NO-SERIES", "NOT-FOUND")
DONE = ("VERIFIED", "ABSENT", "NO-SERIES", "NOT-FOUND")
NO_SERIES_PREFIX = "No data:"
NOT_FOUND_NOTE = "Not found after full source check (Dec 2026)"

BANNED_DOMAINS = (
    "wikipedia.org", "grokipedia", "au-startups.com", "africarrieres.com",
    "statsandmarketinsights.com", "tracxn.com", "lesafriques.com",
    # compromised or lapsed official sites (mapping skill list)
    "inrb.net", "itra.tg", "unilurio.ac.mz", "beoogolab.org", "snas.org.sd",
    "finances.gov.bi", "moherst.gov.gm", "cirmf.org", "jabu.app", "basigo.com",
    "catalystfund.org", "futureafrica.vc", "gaecgh.org", "wassha.com",
    "cvtradeinvest.com", "ecotsz.co.za", "investeswatini.org.sz",
    "jgmust-edu.org", "innosl.com", "smartpredict.ai", "keamedicals.com",
    "varriwa.com", "frim.org.mw", "udsn.cg", "ibapgbissau.org", "anader.ci",
    "iend.org", "comesa.int",
)

# (tab name as exported to .xlsx, slug used for files, ISO3)
COUNTRIES = (
    ("Morocco", "morocco", "MAR"), ("South Africa", "southafrica", "ZAF"),
    ("Egypt", "egypt", "EGY"), ("Kenya", "kenya", "KEN"),
    ("Nigeria", "nigeria", "NGA"), ("Senegal", "senegal", "SEN"),
    ("Côte d’Ivoire", "cotedivoire", "CIV"), ("Ghana", "ghana", "GHA"),
    ("Tunisia", "tunisia", "TUN"), ("Algeria", "algeria", "DZA"),
    ("Somalia", "somalia", "SOM"), ("Rwanda", "rwanda", "RWA"),
    ("Ethiopia", "ethiopia", "ETH"), ("Uganda", "uganda", "UGA"),
    ("Mauritius", "mauritius", "MUS"), ("Tanzania", "tanzania", "TZA"),
    ("Namibia", "namibia", "NAM"), ("Zambia", "zambia", "ZMB"),
    ("Zimbabwe", "zimbabwe", "ZWE"), ("Botswana", "botswana", "BWA"),
    ("Cameroon", "cameroon", "CMR"), ("Malawi", "malawi", "MWI"),
    ("Democratic Republic of the Cong", "drc", "COD"),
    ("Mozambique", "mozambique", "MOZ"), ("Madagascar", "madagascar", "MDG"),
    ("Benin", "benin", "BEN"), ("Togo", "togo", "TGO"),
    ("Burkina Faso", "burkinafaso", "BFA"), ("Mali", "mali", "MLI"),
    ("Niger", "niger", "NER"), ("Cabo Verde", "caboverde", "CPV"),
    ("Seychelles", "seychelles", "SYC"), ("Libya", "libya", "LBY"),
    ("Sudan", "sudan", "SDN"), ("Angola", "angola", "AGO"),
    ("Gabon", "gabon", "GAB"), ("Republic of the Congo", "congo", "COG"),
    ("Sierra Leone", "sierraleone", "SLE"), ("Liberia", "liberia", "LBR"),
    ("Gambia", "gambia", "GMB"), ("Guinea", "guinea", "GIN"),
    ("Mauritania", "mauritania", "MRT"), ("Burundi", "burundi", "BDI"),
    ("Djibouti", "djibouti", "DJI"), ("Comoros", "comoros", "COM"),
    ("Eritrea", "eritrea", "ERI"), ("South Sudan", "southsudan", "SSD"),
    ("Chad", "chad", "TCD"), ("Central African Republic", "car", "CAF"),
    ("Equatorial Guinea", "equatorialguinea", "GNQ"),
    ("São Tomé and Príncipe", "saotome", "STP"),
    ("Guinea-Bissau", "guineabissau", "GNB"), ("Eswatini", "eswatini", "SWZ"),
    ("Lesotho", "lesotho", "LSO"),
)


def by_slug(slug):
    for c in COUNTRIES:
        if c[1] == slug:
            return c
    raise KeyError(slug)
```

- [ ] **Step 4: Run — expect PASS**; **Step 5:** `git add -A && git commit -m "rows: scope and countries"`

---

### Task 2: Cell status classifier and progress table

**Files:** Create `tools/status.py`; Test `tests/test_status.py`

- [ ] **Step 1: Write the failing test**

File: tests/test_status.py
```python
from tools.status import classify, country_status
from tools.rows import NOT_FOUND_NOTE, IN_SCOPE


def test_classify_all_states():
    assert classify("0.18% of GDP (2019)", "", "https://x") == "VERIFIED"
    assert classify("None (2026)", "No Startup Act", "https://x") == "ABSENT"
    assert classify("", "No data: WB series empty for all years", "https://api") == "NO-SERIES"
    assert classify("", NOT_FOUND_NOTE, "") == "NOT-FOUND"
    assert classify("", "", "") == "OPEN"
    assert classify("Some value", "", "") == "UNSOURCED"
    assert classify("", "No data: missing url", "") == "OPEN"
    assert classify(None, None, None) == "OPEN"


def test_country_status_covers_scope_only():
    cells = {r: ("", "", "") for r in range(5, 53)}
    cells[5] = ("0.2% (2019)", "", "https://x")
    st = country_status(cells)
    assert set(st) == set(IN_SCOPE)
    assert st[5] == "VERIFIED" and st[6] == "OPEN"
```

- [ ] **Step 2: Run — expect FAIL**

- [ ] **Step 3: Implement**

File: tools/status.py
```python
"""Classify Table 1 cells into finalisation statuses and print progress."""
import re
import sys

from tools.rows import COUNTRIES, IN_SCOPE, NO_SERIES_PREFIX, NOT_FOUND_NOTE

NONE_RE = re.compile(r"(?i)^none\b")


def _s(v):
    return "" if v is None else str(v).strip()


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
```

- [ ] **Step 4: Run — expect PASS.** Then `python3 -m tools.status /home/claude/sheet/brief-2026-12-01.xlsx | tail -1` → expect `TOTAL OPEN 540`.
- [ ] **Step 5: Commit** `git commit -am "status classifier"`

---

### Task 3: Hand-off format and validation (`updates/<slug>.json`)

Every agent that changes the sheet hands over this file. Shape:
`{"slug": "malawi", "rows": {"5": {entry}}, "t3": {"106": "text"}}`, where entry =
`{"row", "status", "finding", "note", "source", "year", "value", "unit", "basis", "quote"}`.
`basis` is `phase1` or `phase2`; `quote` is the verbatim supporting text (kept for the research file, never pasted).

**Files:** Create `tools/updates.py`; Test `tests/test_updates.py`

- [ ] **Step 1: Write the failing test**

File: tests/test_updates.py
```python
from tools.updates import validate_entry, validate_t3, merge, new_file
from tools.rows import NOT_FOUND_NOTE


def ok(**kw):
    e = {"row": 5, "status": "VERIFIED", "finding": "0.18% of GDP (2019)",
         "note": "Below SSA avg", "source": "https://api.worldbank.org/x",
         "year": 2019, "value": 0.18, "unit": "% GDP", "basis": "phase1",
         "quote": "2019: 0.17752"}
    e.update(kw)
    return e


def test_valid_entries_pass():
    assert validate_entry(ok()) == []
    assert validate_entry(ok(row=38, status="ABSENT", finding="None (2026)",
                             year=None, value=None, unit=None)) == []
    assert validate_entry(ok(status="NO-SERIES", finding="",
                             note="No data: WB series empty for all years",
                             year=None, value=None)) == []
    assert validate_entry(ok(row=21, status="NOT-FOUND", finding="", source="",
                             note=NOT_FOUND_NOTE, year=None, value=None,
                             quote="")) == []


def test_rule_violations_caught():
    assert validate_entry(ok(row=10))                     # out of scope
    assert validate_entry(ok(year=None))                  # numeric needs year
    assert validate_entry(ok(source="https://en.wikipedia.org/wiki/X"))
    assert validate_entry(ok(finding="-0.6 (2023)"))      # formula lead
    assert validate_entry(ok(note="a\tb"))                # tab inside
    assert validate_entry(ok(status="ABSENT"))            # ABSENT needs 'None'
    assert validate_entry(ok(finding="None (2026)"))      # 'None' must be ABSENT
    assert validate_entry(ok(status="NOT-FOUND"))         # finding must be blank
    assert validate_entry(ok(finding=" ".join(["w"] * 20)))  # too long


def test_t3_and_merge():
    assert validate_t3({"106": "Nascent."}) == []
    assert validate_t3({"99": "x"})
    data = new_file("malawi")
    merge(data, ok())
    merge(data, ok(finding="0.20% of GDP (2021)", year=2021))
    assert data["rows"]["5"]["year"] == 2021
```

- [ ] **Step 2: Run — expect FAIL**

- [ ] **Step 3: Implement**

File: tools/updates.py
```python
"""Hand-off file between agents and sheet entry: updates/<slug>.json."""
import json
import re

from tools.rows import (BANNED_DOMAINS, IN_SCOPE, NOT_FOUND_NOTE, NO_SERIES_PREFIX,
                        NUMERIC, STATUSES)

NONE_RE = re.compile(r"(?i)^none\b")
BAD_LEAD = ("=", "+", "-", "@")
MAX_WORDS = 16


def _text_errors(label, v):
    errs = []
    if "\t" in v or "\n" in v:
        errs.append(f"{label}: contains tab or newline")
    if v[:1] in BAD_LEAD:
        errs.append(f"{label}: starts with {v[:1]!r}")
    return errs


def validate_entry(e):
    errs = []
    row, st = e.get("row"), e.get("status")
    f, n, s = (e.get(k) or "" for k in ("finding", "note", "source"))
    if row not in IN_SCOPE:
        errs.append(f"row {row} not in scope")
    if st not in STATUSES:
        errs.append(f"bad status {st!r}")
    for label, v in (("finding", f), ("note", n), ("source", s)):
        errs += _text_errors(label, v)
    for label, v in (("finding", f), ("note", n)):
        if len(v.split()) > MAX_WORDS:
            errs.append(f"{label}: over {MAX_WORDS} words")
    if s and any(d in s.lower() for d in BANNED_DOMAINS):
        errs.append(f"banned or compromised source: {s}")
    if st == "VERIFIED":
        if not f:
            errs.append("VERIFIED needs a finding")
        if not s.startswith("http"):
            errs.append("VERIFIED needs a source URL")
        if NONE_RE.match(f):
            errs.append("finding starting 'None' must have status ABSENT")
        if row in NUMERIC and not isinstance(e.get("year"), int):
            errs.append("numeric row needs an integer year")
    elif st == "ABSENT":
        if not NONE_RE.match(f):
            errs.append("ABSENT finding must start with 'None'")
        if not s.startswith("http"):
            errs.append("ABSENT needs the URL that states absence")
    elif st == "NO-SERIES":
        if f:
            errs.append("NO-SERIES finding must be blank")
        if not n.startswith(NO_SERIES_PREFIX):
            errs.append(f"NO-SERIES note must start {NO_SERIES_PREFIX!r}")
        if not s.startswith("http"):
            errs.append("NO-SERIES needs the series URL")
    elif st == "NOT-FOUND":
        if f or s:
            errs.append("NOT-FOUND finding and source must be blank")
        if n != NOT_FOUND_NOTE:
            errs.append("NOT-FOUND note must be the standard text")
    return errs


def validate_t3(t3):
    errs = []
    for k, v in t3.items():
        if int(k) not in range(101, 108):
            errs.append(f"t3 row {k} outside 101-107")
        errs += _text_errors(f"t3 {k}", v)
    return errs


def new_file(slug):
    return {"slug": slug, "rows": {}, "t3": {}}


def merge(data, entry):
    errs = validate_entry(entry)
    if errs:
        raise ValueError(f"{data['slug']} row {entry.get('row')}: {errs}")
    data["rows"][str(entry["row"])] = entry
    return data


def load(path):
    with open(path, encoding="utf-8") as fh:
        return json.load(fh)


def save(path, data):
    bad = [(k, validate_entry(e)) for k, e in data["rows"].items()]
    bad = [b for b in bad if b[1]] + ([("t3", validate_t3(data["t3"]))]
                                       if validate_t3(data["t3"]) else [])
    if bad:
        raise ValueError(f"{data['slug']}: {bad}")
    with open(path, "w", encoding="utf-8") as fh:
        json.dump(data, fh, ensure_ascii=False, indent=1)


def rows_as_int(data):
    return {int(k): v for k, v in data["rows"].items()}
```

- [ ] **Step 4: Run — expect PASS**; **Step 5: Commit** `git commit -am "updates hand-off format"`

---

### Task 4: Paste-block composer and read-back check

Only rows that differ from the live sheet are pasted, in contiguous runs, so untouched cells (and any rich links in them) are never rewritten. Read-back passes when `compose_patches(after, updates) == []`.

**Files:** Create `tools/patch.py`; Test `tests/test_patch.py`

- [ ] **Step 1: Write the failing test**

File: tests/test_patch.py
```python
from tools.patch import compose_patches, t3_patches
from tools.rows import NOT_FOUND_NOTE


def test_only_changed_rows_in_contiguous_runs():
    current = {r: ("", "", "") for r in range(5, 53)}
    current[7] = ("378 articles (2023)", "Annual", "https://a")
    upd = {
        5: {"finding": "0.18% of GDP (2019)", "note": "n", "source": "https://w"},
        6: {"finding": "6 public universities", "note": "", "source": "https://m"},
        7: {"finding": "378 articles (2023)", "note": "Annual", "source": "https://a"},
        21: {"finding": "", "note": NOT_FOUND_NOTE, "source": ""},
    }
    p = compose_patches(current, upd)
    assert p == [
        (5, "0.18% of GDP (2019)\tn\thttps://w\n6 public universities\t\thttps://m"),
        (21, f"\t{NOT_FOUND_NOTE}\t"),
    ]


def test_readback_clean_when_sheet_matches():
    upd = {5: {"finding": "x", "note": "", "source": "https://w"}}
    after = {5: ("x", "", "https://w")}
    assert compose_patches(after, upd) == []


def test_t3():
    assert t3_patches({"106": "Nascent."}, {106: "Old"}) == [(106, "Nascent.")]
    assert t3_patches({"106": "Same"}, {106: "Same"}) == []
```

- [ ] **Step 2: Run — expect FAIL**

- [ ] **Step 3: Implement**

File: tools/patch.py
```python
"""Compose synthetic-paste blocks for Table 1 (D:F) and Table 3 (C)."""


def _cells(e):
    return (e.get("finding") or "", e.get("note") or "", e.get("source") or "")


def compose_patches(current, updates):
    """current: {row: (f, n, s)}; updates: {row: entry}. Returns [(start_row, tsv)]."""
    changed = {}
    for row, e in updates.items():
        row = int(row)
        new = _cells(e)
        if tuple(current.get(row, ("", "", ""))) != new:
            changed[row] = new
    patches, run = [], []
    for row in sorted(changed):
        if run and row != run[-1] + 1:
            patches.append(_emit(run, changed))
            run = []
        run.append(row)
    if run:
        patches.append(_emit(run, changed))
    return patches


def _emit(run, changed):
    return (run[0], "\n".join("\t".join(changed[r]) for r in run))


def t3_patches(t3, current_t3):
    """t3: {"106": text}; current_t3: {106: text}. One single-cell paste per change."""
    out = []
    for k, v in sorted(t3.items(), key=lambda kv: int(kv[0])):
        if (current_t3.get(int(k)) or "").strip() != v.strip():
            out.append((int(k), v))
    return out


def read_t3(ws):
    return {r: ("" if ws.cell(r, 3).value is None else str(ws.cell(r, 3).value))
            for r in range(101, 108)}
```

- [ ] **Step 4: Run — expect PASS**; **Step 5: Commit** `git commit -am "paste composer"`

---

### Task 5: Dataset builder and coverage report

**Files:** Create `tools/dataset.py`, `tools/coverage.py`; Test `tests/test_dataset.py`

- [ ] **Step 1: Write the failing test**

File: tests/test_dataset.py
```python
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
```

- [ ] **Step 2: Run — expect FAIL**

- [ ] **Step 3: Implement**

File: tools/dataset.py
```python
"""Build clustering-input.csv from the sheet read-back, updates files and context."""
import csv
import json
import os
import re
import sys

from tools.rows import COUNTRIES, IN_SCOPE
from tools.status import classify, read_country

YEAR = re.compile(r"\b(19[89]\d|20[0-2]\d)\b")
COLUMNS = ["country", "slug", "iso3", "row", "indicator", "status", "finding",
           "note", "source", "year", "value", "unit", "population",
           "gdp_ppp_usd", "fcs", "sids"]


def _blank(v):
    return "" if v is None else v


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
            out.append({
                "country": tab, "slug": slug, "iso3": iso3, "row": r,
                "indicator": names[r], "status": classify(f, n, s),
                "finding": f, "note": n, "source": s,
                "year": _blank(e.get("year")) or (max(yrs) if yrs else ""),
                "value": _blank(e.get("value")), "unit": _blank(e.get("unit")),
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
```

File: tools/coverage.py
```python
"""Coverage of finalised data: share of VERIFIED + ABSENT cells."""
from collections import defaultdict

GOOD = ("VERIFIED", "ABSENT")


def _pct(statuses):
    return int(100 * sum(1 for s in statuses if s in GOOD) / len(statuses))


def coverage(rows):
    by_ind, by_c = defaultdict(list), defaultdict(list)
    for r in rows:
        by_ind[(r["row"], r["indicator"])].append(r["status"])
        by_c[r["country"]].append(r["status"])
    return {
        "indicator": {k: _pct(v) for k, v in by_ind.items()},
        "country": {k: _pct(v) for k, v in by_c.items()},
        "open": sum(1 for r in rows if r["status"] in ("OPEN", "UNSOURCED")),
        "status_counts": {s: sum(1 for r in rows if r["status"] == s)
                          for s in ("VERIFIED", "ABSENT", "NO-SERIES",
                                    "NOT-FOUND", "OPEN", "UNSOURCED")},
    }


def to_markdown(cov):
    lines = ["# Coverage report", "",
             f"Open cells remaining: {cov['open']}", "",
             "| Status | Cells |", "|---|---|"]
    lines += [f"| {k} | {v} |" for k, v in cov["status_counts"].items()]
    lines += ["", "## By indicator (% verified or confirmed absent)", "",
              "| Row | Indicator | % |", "|---|---|---|"]
    lines += [f"| {r} | {name} | {p} |"
              for (r, name), p in sorted(cov["indicator"].items())]
    lines += ["", "## By country", "", "| Country | % |", "|---|---|"]
    lines += [f"| {c} | {p} |" for c, p in sorted(cov["country"].items(),
                                                   key=lambda kv: kv[1])]
    return "\n".join(lines) + "\n"
```

- [ ] **Step 4: Run — expect PASS** (`python3 -m pytest -q` → all tests pass); **Step 5: Commit** `git commit -am "dataset and coverage"`

---

### Task 6: Phase 0 — search protocol

**Files:** Create `protocol/search-protocol.md`; save to project as `claude/research-finalisation/search-protocol.md`.

- [ ] **Step 1:** Write one section per in-scope row (all 40), each with exactly these fields:
  `Row · Indicator · Phase (1 or 2) · Primary source(s) · Reference-year rule · Minimum checks before NOT-FOUND · ABSENT evidence that counts · Finding format`.
- [ ] **Step 2:** Phase 1 rows and their fixed primary sources:
  - R5 `GB.XPD.RSDV.GD.ZS`, R7 `IP.JRN.ARTC.SC`, R9 `SP.POP.SCIE.RD.P6`, R11 `IP.PAT.RESD`, R32 `IT.NET.USER.ZS`, R35 `NV.IND.MANF.ZS` — World Bank API via WebFetch, URL `https://api.worldbank.org/v2/country/<ISO3>/indicator/<code>?format=json&mrv=15`. Latest non-null value; R7 uses one common year (latest year with values for ≥ 48 countries). Values before 2016 are kept only if nothing newer exists in UIS or the GII 2025 profile, and labelled `latest available`.
  - R13, R14 — UNESCO UIS (STEM graduates / doctoral graduates, counts) via WebFetch; fallback WIPO GII 2025 country profile (S&E graduates share, labelled as a share).
  - R23 — annual 2025 startup funding: Africa: The Big Deal 2025 country totals; fallback Partech Africa 2025 report; a cumulative total never fills the Finding.
  - R37 — World Bank Worldwide Governance Indicators, Regulatory Quality estimate (latest release), finding format `Regulatory quality <score> (<year>), WGI proxy`; B-READY score added to the note where it exists.
  - Context fields: `SP.POP.TOTL`, `NY.GDP.MKTP.PP.CD`, World Bank FY26 list of fragile and conflict-affected situations, UN-OHRLLS SIDS list.
- [ ] **Step 3:** Phase 2 rows: for each, list ≥ 4 named source types to check (e.g. R21 angels: ABAN member directory, AfriLabs/VC4A, StartupBlink country page, national tech press + one French/Portuguese/Arabic-language search for non-anglophone countries).
- [ ] **Step 4:** Add the shared rules block: same-name traps; OAPI/ARIPO patent note (OAPI member with empty national series → NO-SERIES with note `regional OAPI filing`); jump >50% year-on-year with flat R&D spend → keep prior year and note it (Egypt R9 precedent).
- [ ] **Step 5: Check** every in-scope row has a section: `python3 -c "import re;from tools.rows import IN_SCOPE;t=open('protocol/search-protocol.md').read();print([r for r in IN_SCOPE if f'### R{r} ' not in t])"` → `[]`. Save to project.

---

### Task 7: Agent briefs

**Files:** Create `prompts/phase1-research.md`, `prompts/phase1-verify.md`, `prompts/phase2-research-A.md`, `prompts/phase2-research-B.md`, `prompts/phase2-crosscheck.md`, `prompts/phase2-synthesis.md`.

- [ ] **Step 1:** Phase 2 briefs = the repo file verbatim (`moe/agents/research-expert-rnd-talent-infra.md`, `research-expert-funding-policy-actors.md`, `crosscheck-verification-expert.md`, `synthesis-expert.md`) followed by this addendum:
  - Work only on the open rows listed for the country; do not touch other rows or Table 2.
  - Follow `protocol/search-protocol.md` for each row; record every source checked.
  - Output per row: status (VERIFIED / ABSENT / NO-SERIES / NOT-FOUND), finding, note, source, year, value, unit, verbatim quote.
  - Respect the banned/compromised domain list in `tools/rows.py`; no Wikipedia; blanks beat guesses.
  - WebSearch cap 25 per researcher; save the file progressively.
  - Cross-check: different agent from the researchers; re-fetch every URL; PASS/FLAG/FAIL/UNVERIFIABLE; FLAG → correct to what the page says or downgrade to NOT-FOUND; FAIL → NOT-FOUND; second-source load-bearing figures. Verdicts are written to `work/` only (no verdict log is a deliverable).
  - Synthesis writes `updates/<slug>.json` with `tools.updates` (it must call `save`, which validates), plus `t3` lines only where a Table 3 line contradicts a new value.
- [ ] **Step 2:** Phase 1 research brief: one indicator group, all 54 ISO3 codes; fetch the API per country (one WebFetch at a time), quoting the raw `year: value` pair; write `work/phase1/<group>_research.md` as a table `ISO3 | row | value | year | URL | quote`. Phase 1 verify brief: different agent, re-fetches every URL, checks value, year, unit, and the R7 common-year rule; writes entries into `updates/<slug>.json` via `tools.updates.merge` + `save` with `basis: "phase1"`.
- [ ] **Step 3:** All agents launched without a model override (strong model, per standing rule).

---

### Task 8: Phase 1 — numeric harmonisation

Groups (one research agent each, run in parallel; then one verifier each, run in parallel):
1. R5, R9 (+ UIS check for newer values)  2. R7, R11  3. R32, R35 + population + GDP PPP
4. R13, R14 (UIS / GII)  5. R23 (2025 annual funding)  6. R37 (WGI) + FCS + SIDS lists → `context.json`

- [ ] **Step 1:** Dispatch the 6 research agents (background). Budget: ≤ 25 WebSearch each; WebFetch one at a time per agent.
- [ ] **Step 2:** On completion, dispatch the 6 verifiers (each a fresh agent, different from its group's researcher).
- [ ] **Step 3:** `python3 -c "import glob;from tools.updates import load,save;[save(p,load(p)) for p in glob.glob('updates/*.json')]"` → no error (all entries valid).
- [ ] **Step 4:** Entry (Task 10 procedure) for all 54 countries' Phase 1 rows.
- [ ] **Step 5:** Read back; `python3 -m tools.status /home/claude/sheet/latest.xlsx` → no numeric row OPEN; log in `progress.md`.

---

### Task 9: Phase 2 — country waves

- [ ] **Step 1:** `python3 -m tools.status /home/claude/sheet/latest.xlsx` → wave order (most open rows first). Waves of 6 countries.
- [ ] **Step 2 (per wave):** for each country dispatch Research A and B in parallel with its open rows split by band (A: rows 5–9, 11–14, 16, 18, 20, 31–36; B: 21–27, 30, 37–41, 44–52).
- [ ] **Step 3:** Dispatch one cross-check agent per country over A+B output.
- [ ] **Step 4:** Dispatch synthesis per country → `updates/<slug>.json` (validated by `save`).
- [ ] **Step 5:** Entry + read-back (Task 10). Append the country's finalisation rows (row, status, finding, URL, quote) as a `## Finalisation pass (Dec 2026)` section to `claude/research/<slug>.md` in the project.
- [ ] **Step 6:** Update `progress.md` (local and project): wave, countries, rows closed by status, any holds. Schedule the next wave (self-wakeup via `send_later`, 1 min) if the turn's search budget is spent.

---

### Task 10: Entry and read-back procedure (one browser agent at a time)

- [ ] **Step 1:** Fresh export of the sheet → `/home/claude/sheet/latest.xlsx`.
- [ ] **Step 2:** For each country: `compose_patches(read_country(wb[tab]), rows_as_int(load(f"updates/{slug}.json")))` and `t3_patches(data["t3"], read_t3(wb[tab]))`.
- [ ] **Step 3:** In Claude in Chrome: open the sheet; for each patch, Name box → `'<tab>'!D<start>` (Table 3: `'<tab>'!C<row>`), wait 2 s after switching tabs, then run the synthetic-paste snippet from the mapping skill with the patch text.
- [ ] **Step 4:** Fresh export again; for every country `compose_patches(after, updates) == []` and `t3_patches(...) == []`. Any non-empty result → re-paste those rows and re-check.
- [ ] **Step 5:** QA per repo `docs/08` for touched rows: Notes and URLs present, A1 untouched, no Table 2 changes. Tracker rows stay Done.

---

### Task 11: Phase 3 — dataset and coverage

- [ ] **Step 1:** Fresh export → `python3 -m tools.dataset /home/claude/sheet/latest.xlsx updates context.json clustering-input.csv` → `2160 rows written`.
- [ ] **Step 2:** `python3 -c "import csv;from tools.coverage import coverage,to_markdown;r=list(csv.DictReader(open('clustering-input.csv')));open('coverage-report.md','w').write(to_markdown(coverage(r)))"`; confirm `Open cells remaining: 0`.
- [ ] **Step 3:** Save `clustering-input.csv` and `coverage-report.md` to the project folder `claude/research-finalisation/`; update `progress.md` to "complete".

### Task 12: Exit check and hand-off

- [ ] Spec §7 criteria 1–5 each confirmed with the command output above.
- [ ] Tell Aziz the pass is complete, give the coverage headline, then resume the clustering design (scoring guide → error ranges → simulation → clusters) using `clustering-input.csv`.
