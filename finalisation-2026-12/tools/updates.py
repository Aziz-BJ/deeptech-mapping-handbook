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
