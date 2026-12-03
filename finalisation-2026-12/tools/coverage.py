"""Coverage of finalised data: share of VERIFIED + ABSENT cells, with status counts."""
from collections import Counter, defaultdict

GOOD = ("VERIFIED", "ABSENT")
STATUSES = ("VERIFIED", "ABSENT", "NO-SERIES", "NOT-FOUND", "OPEN", "UNSOURCED")


def _pct(statuses):
    return int(100 * sum(1 for s in statuses if s in GOOD) / len(statuses))


def coverage(rows):
    by_ind, by_c, vals = defaultdict(list), defaultdict(list), defaultdict(int)
    for r in rows:
        key = (int(r["row"]), r["indicator"])
        by_ind[key].append(r["status"])
        by_c[r["country"]].append(r["status"])
        if str(r.get("value_low", "")) != "":
            vals[key] += 1
    return {
        "indicator": {k: _pct(v) for k, v in by_ind.items()},
        "indicator_counts": {k: Counter(v) for k, v in by_ind.items()},
        "indicator_values": dict(vals),
        "country": {k: _pct(v) for k, v in by_c.items()},
        "open": sum(1 for r in rows if r["status"] in ("OPEN", "UNSOURCED")),
        "status_counts": {s: sum(1 for r in rows if r["status"] == s) for s in STATUSES},
    }


def to_markdown(cov, preface=""):
    lines = ["# Coverage report", ""]
    if preface:
        lines += [preface, ""]
    lines += [f"Open cells remaining: {cov['open']}", "",
              "| Status | Cells |", "|---|---|"]
    lines += [f"| {k} | {v} |" for k, v in cov["status_counts"].items()]
    lines += ["", "## By indicator", "",
              "% = share of the 54 countries with a VERIFIED or ABSENT cell. "
              "Numeric values = cells with a usable number or range for scoring.", "",
              "| Row | Indicator | VERIFIED | ABSENT | NO-SERIES | NOT-FOUND | % | Numeric values |",
              "|---|---|---|---|---|---|---|---|"]
    for (r, name), p in sorted(cov["indicator"].items()):
        c = cov["indicator_counts"][(r, name)]
        nv = cov["indicator_values"].get((r, name), "")
        lines.append(f"| {r} | {name} | {c['VERIFIED']} | {c['ABSENT']} | "
                     f"{c['NO-SERIES']} | {c['NOT-FOUND']} | {p} | {nv} |")
    lines += ["", "## By country", "", "| Country | % |", "|---|---|"]
    lines += [f"| {c} | {p} |" for c, p in sorted(cov["country"].items(),
                                                   key=lambda kv: (kv[1], kv[0]))]
    return "\n".join(lines) + "\n"
