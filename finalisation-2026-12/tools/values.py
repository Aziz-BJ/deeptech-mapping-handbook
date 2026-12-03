"""Parse numeric values from Table 1 finding text for numeric rows.

Used for cells that were already correct in the sheet (no updates entry, so no
stored value). Each numeric row has one expected unit; the first matching
number in the finding is taken. Big Deal funding bands give a low/high range.
"""
import re

NUM = r"(\d{1,3}(?:,\d{3})+|\d+(?:\.\d+)?)"
SCALE = {"k": 1e3, "K": 1e3, "M": 1e6, "m": 1e6, "B": 1e9, "bn": 1e9}

# row -> (regex with the value in group 1, standard unit)
PATTERNS = {
    5: (re.compile(NUM + r"\s*%\s*of\s+GDP"), "% of GDP"),
    7: (re.compile(NUM + r"[^\d]{0,50}?articles", re.I), "scientific and technical journal articles"),
    9: (re.compile(NUM + r"\s+(?:researchers|per million|\(FTE\))", re.I), "researchers per million"),
    11: (re.compile(NUM + r"\s+(?:resident\s+)?patent", re.I), "resident patent applications"),
    13: (re.compile(NUM + r"\s*%"), "% of tertiary graduates in STEM"),
    14: (re.compile(NUM + r"\s+(?:research\s+|doctoral\s+|PhD\s+)?(?:PhD|doctora|doctoral)", re.I), "PhD graduates"),
    32: (re.compile(NUM + r"\s*%"), "% of population using the internet"),
    35: (re.compile(r"[Mm]anufacturing[^%]{0,30}?" + NUM + r"\s*%\s*of\s+GDP"), "manufacturing value added, % of GDP"),
    37: (re.compile(r"(-?\d+(?:\.\d+)?)"), "WGI regulatory quality estimate"),
}

MONEY = re.compile(r"US\$\s*" + NUM + r"\s*(k|K|M|m|B|bn)?")
BAND = re.compile(r"US\$\s*" + NUM + r"\s*(k|K|M|m|B|bn)?\s*[–-]\s*(?:US\$\s*)?" + NUM + r"\s*(k|K|M|m|B|bn)?")


def _num(s):
    return float(s.replace(",", ""))


def _money(n, suffix):
    return _num(n) * SCALE.get(suffix or "", 1)


def parse(row, finding, status="VERIFIED"):
    """Return dict(value, low, high, unit) or None if no value can be read.

    ABSENT on a numeric row means zero, except R23 ("None above US$100k"),
    which is the band 0 to the stated threshold.
    """
    f = finding or ""
    if status == "ABSENT":
        if row == 23:
            m = MONEY.search(f)
            hi = _money(m.group(1), m.group(2)) if m else None
            return {"value": None, "low": 0.0, "high": hi, "unit": "USD (band)"}
        unit = PATTERNS[row][1] if row in PATTERNS else ""
        return {"value": 0.0, "low": 0.0, "high": 0.0, "unit": unit}
    if status != "VERIFIED":
        return None
    if row == 23:
        b = BAND.search(f)
        if b:
            hi_s = b.group(4) or b.group(2)
            lo, hi = _money(b.group(1), b.group(2) or hi_s), _money(b.group(3), hi_s)
            return {"value": None, "low": lo, "high": hi, "unit": "USD (band)"}
        m = MONEY.search(f)
        if m:
            v = _money(m.group(1), m.group(2))
            return {"value": v, "low": v, "high": v, "unit": "USD"}
        return None
    pat = PATTERNS.get(row)
    if not pat:
        return None
    m = pat[0].search(f)
    if not m:
        return None
    v = _num(m.group(1).lstrip("-")) * (-1 if m.group(1).startswith("-") else 1)
    return {"value": v, "low": v, "high": v, "unit": pat[1]}
