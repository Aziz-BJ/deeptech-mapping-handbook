"""Turn finalised Table 1 cells into 0–100 scores with uncertainty, as Monte Carlo draws.

Every cell becomes a distribution: numeric cells on their raw value (then transformed
and scaled), rubric cells on their 0–4 level, anchor cells on the anchor index, and
missing cells by fixed rules. See finalisation scoring guide for the reasoning.
"""
import math
import re

import numpy as np

# Pillars = the eight Deliverable 1 categories. R20 and R52 are driver-only.
PILLARS = {
    "R&D": [5, 6, 7, 8, 9, 11, 12],
    "Talent": [13, 14, 16, 18],
    "Funding": [21, 22, 23, 24, 25],
    "Startups": [26, 27, 30],
    "Infrastructure": [31, 32, 33, 34, 35, 36],
    "Policy": [37, 38, 39, 40, 41],
    "Market": [44, 45, 46],
    "Support": [47, 48, 49, 50, 51],
}
DRIVER_ONLY = [20, 52]
SCORED = [r for rows in PILLARS.values() for r in rows]
ALL_ROWS = SCORED + DRIVER_ONLY

# Numeric rows: transform. log_pc = log of value per `per` people (intensity);
# log_abs = log of absolute value (critical mass); pct/linear = as is.
NUMERIC = {
    5: ("log", None), 7: ("log_pc", 1e6), 9: ("log", None), 11: ("log_pc", 1e6),
    13: ("linear", None), 14: ("log_pc", 1e6), 23: ("log_abs", None),
    26: ("log_abs", None), 27: ("log_abs", None), 32: ("linear", None),
    35: ("linear", None), 37: ("linear", None),
}
COUNT_ROWS = {6: 1e7, 8: 1e7}            # counts extracted by scorers, per 10M people
ANCHORED = {}                            # row -> anchor key; filled from config
RUBRIC = [12, 16, 18, 20, 21, 22, 24, 25, 30, 31, 33, 34, 36, 38, 39, 40, 41,
          44, 45, 46, 47, 48, 49, 50, 51, 52]
# R16, R34 (GAIRI pillars) and R40 (treaty memberships) are anchored for all 54; the
# rubric levels remain only as a fallback if an anchor value is missing.
# Rows where "not found after the full search" is weak evidence of a low level.
NF_LOW = {21, 22, 25, 38, 47, 51}
IMPUTE_SPREAD = 30.0                     # ± score points around the pillar estimate
REF_YEAR = 2025                          # most series end in 2024; "old" = before 2022

LOWER_BOUND = re.compile(r"flagship only|lower bound|partial|examples only|at least|"
                         r"\bover\b|\+", re.I)
ESTIMATE = re.compile(r"(^|\s)(~|c\.|about|approx)", re.I)
OFFICIAL = re.compile(r"api\.worldbank\.org|api\.uis\.unesco\.org|wipo\.int|data\.worldbank",
                      re.I)


def _f(x):
    try:
        return None if x in (None, "") else float(x)
    except (TypeError, ValueError):
        return None


def raw_spec(row, cell):
    """Distribution of the raw value for a numeric cell: (kind, a, b, c) or None.

    kind 'tri' = triangular(a, mode b, c); 'ulog' = log-uniform on [a, c];
    'uni' = uniform on [a, c]; 'fixed' = a.
    """
    status = cell["status"]
    v, lo, hi = _f(cell.get("value")), _f(cell.get("value_low")), _f(cell.get("value_high"))
    text = f"{cell.get('finding', '')} {cell.get('note', '')}"
    if status == "ABSENT":
        if row == 23 and hi:                       # "None above US$100k"
            return ("uni", 0.0, None, hi)
        return ("fixed", 0.0, None, None)
    if status != "VERIFIED":
        if row == 26:                              # exits: not found -> 0 to 1 exit
            return ("tri", 0.0, 0.0, 1.0)
        return None
    if v is None and lo is not None and hi is not None and hi > lo:
        return ("ulog", max(lo, 1.0), None, hi)    # funding band
    if v is None:
        return None                                # handled as partial absence
    if row == 37:                                  # WGI estimate, typical s.e. ~0.2
        return ("tri", v - 0.2, v, v + 0.2)
    rel = 0.05 if OFFICIAL.search(cell.get("source", "") or "") else 0.15
    if ESTIMATE.search(text):
        rel = max(rel, 0.15)
    year = _f(cell.get("year"))
    age_f = 1.0
    if year and year < REF_YEAR - 3:
        age_f = min(1.8, 1 + 0.06 * (REF_YEAR - 3 - year))
    a, c = v / ((1 + rel) * age_f), v * (1 + rel) * age_f
    if row in (14, 27, 26) and LOWER_BOUND.search(text):
        k = 3.0 if row == 14 else 2.0
        return ("tri", v, v * (1 + (k - 1) / 3), v * k)
    if row in (13, 32, 35):                        # shares: absolute widening, capped
        return ("tri", max(0.0, a), v, min(100.0, c))
    return ("tri", a, v, c)


def count_spec(cnt):
    """Distribution for an extracted count (R6, R8) from two scorers' extractions."""
    ns = [x["n"] for x in cnt if x and x.get("n") is not None]
    if not ns:
        return None
    n_lo, n_hi = min(ns), max(ns)
    n = sorted(ns)[len(ns) // 2]
    scope = {x.get("scope") for x in cnt if x}
    lb = any(x.get("lower_bound") for x in cnt if x)
    lo, hi = n_lo, n_hi
    if "all_HEIs" in scope:
        lo = n_lo * 0.5
    if "public_only" in scope:
        hi = n_hi * 2.0
    if "examples" in scope:
        hi = max(hi, n_hi * 3.0)
    if lb:
        hi = max(hi, n_hi * 2.5)
    if "register" in scope:
        lo, hi = min(lo, n_lo * 0.8), max(hi, n_hi * 1.2)
    if hi <= lo:
        lo, hi = n * 0.85, n * 1.15
    return ("tri", lo, min(max(n, lo), hi), hi)


def rubric_spec(entry):
    """Level distribution (0–4) from two scorers and an adjudicated final level."""
    if not entry or entry.get("final") is None:
        return None
    a, b, f = entry.get("a"), entry.get("b"), entry["final"]
    vals = [x for x in (a, b, f) if x is not None]
    lo, hi = min(vals), max(vals)
    slack = 0.25 if entry.get("conf") == "clear" else 0.5
    if entry.get("old"):
        slack += 0.25
    if lo == hi:
        lo, hi = f - slack, f + slack
    else:
        lo, hi = lo - (slack - 0.25), hi + (slack - 0.25)
    lo, hi = max(0.0, lo), min(4.0, hi)
    return ("tri", lo, min(max(f, lo), hi), hi)


def draw(spec, n, rng):
    kind, a, b, c = spec
    if kind == "fixed":
        return np.full(n, a, dtype=np.float64)
    if kind == "uni":
        return rng.uniform(a, c, n)
    if kind == "ulog":
        return np.exp(rng.uniform(math.log(a), math.log(c), n))
    if c - a <= 1e-12:
        return np.full(n, b, dtype=np.float64)
    return rng.triangular(a, b, c, n)


ANCHOR_TRANSFORM = {33: ("log_abs", None)}   # AfriLabs member-hub counts (absolute)


def transform(row, x, pop):
    """Raw value -> transformed value (before scaling to 0–100)."""
    kind, per = NUMERIC.get(row) or ANCHOR_TRANSFORM.get(row) or ("log_pc", COUNT_ROWS.get(row))
    if kind == "linear":
        return x
    if kind == "log":
        return np.log10(np.maximum(x, 0) + 0.01)
    if kind == "log_abs":
        off = 1e4 if row == 23 else 1.0
        return np.log10(np.maximum(x, 0) + off)
    return np.log10(np.maximum(x, 0) / pop * per + 0.01)


def fit_scale(values):
    """Fixed 0–100 scale from the 5th–95th percentile of central transformed values."""
    v = np.asarray([x for x in values if x is not None and np.isfinite(x)])
    lo, hi = np.percentile(v, 5), np.percentile(v, 95)
    if hi - lo < 1e-9:
        hi = lo + 1.0
    return float(lo), float(hi)


def to_score(t, scale):
    lo, hi = scale
    return np.clip(100.0 * (t - lo) / (hi - lo), 0.0, 100.0)
