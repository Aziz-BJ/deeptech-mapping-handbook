"""Merge two independent scorers' outputs; list cells needing adjudication; apply rulings.

merged[slug] = {"scores": {row: {"a","b","final","conf","old","reason_a","reason_b"}},
                "counts": {"6": [A, B], "8": [A, B]}, "funders": {row: [tags A + tags B]},
                "funder_weight": 0.5}
"""
import glob
import json
import os


def _norm(m):
    """Row keys as bare numbers ("12"), whichever style a scorer used ("R12" or "12")."""
    return {str(k).lstrip("Rr"): v for k, v in (m or {}).items()}


def load_dir(d):
    out = {}
    for p in glob.glob(os.path.join(d, "*.json")):
        x = json.load(open(p, encoding="utf-8"))
        for k in ("scores", "counts", "funders"):
            x[k] = _norm(x.get(k))
        out[x["slug"]] = x
    return out


def merge(A, B):
    merged, todo = {}, []
    for slug in sorted(set(A) | set(B)):
        a, b = A.get(slug, {}), B.get(slug, {})
        sc = {}
        for row in sorted(set(a.get("scores", {})) | set(b.get("scores", {})), key=int):
            ea, eb = a.get("scores", {}).get(row, {}), b.get("scores", {}).get(row, {})
            la, lb = ea.get("level"), eb.get("level")
            e = {"a": la, "b": lb,
                 "conf": "clear" if ea.get("conf") == eb.get("conf") == "clear" else "thin",
                 "old": bool(ea.get("old") or eb.get("old")),
                 "reason_a": ea.get("reason", ""), "reason_b": eb.get("reason", "")}
            if la is None and lb is None:
                e["final"] = None
            elif la is not None and lb is not None and la == lb:
                e["final"] = la
            elif la is None or lb is None:
                e["final"] = la if lb is None else lb
                todo.append((slug, row, "one scorer null"))
            else:
                e["final"] = None
                todo.append((slug, row, f"A={la} B={lb}"))
            sc[row] = e
        counts = {r: [a.get("counts", {}).get(r), b.get("counts", {}).get(r)] for r in ("6", "8")}
        funders = {}
        for r in set(a.get("funders", {})) | set(b.get("funders", {})):
            funders[r] = list(a.get("funders", {}).get(r, [])) + list(b.get("funders", {}).get(r, []))
        merged[slug] = {"scores": sc, "counts": counts, "funders": funders}
    return merged, todo


def apply_adjudication(merged, rulings):
    """rulings: {slug: {row: level}}; returns list of cells still without a final level."""
    for slug, rows in rulings.items():
        for row, lvl in rows.items():
            merged[slug]["scores"][str(row)]["final"] = lvl
    return [(s, r) for s, m in merged.items() for r, e in m["scores"].items()
            if e["final"] is None and (e["a"] is not None or e["b"] is not None)]


def apply_rulings(merged, rulings):
    """rulings: {slug: {row: {"level": 0-4|None, "reason": str}}} from the adjudicators.

    A ruling sets the final level, including null (the row is then filled by imputation).
    The scorers' levels stay as they are, so a cell's range still spans A, B and the ruling.
    Returns the cells that disagree but have no ruling.
    """
    for slug, rows in rulings.items():
        for row, rl in rows.items():
            e = merged[slug]["scores"][str(row).lstrip("Rr")]
            e["final"] = rl["level"]
            e["ruling"] = rl.get("reason", "")
            e["adjudicated"] = True
    return [(s, r) for s, m in merged.items() for r, e in m["scores"].items()
            if not e.get("adjudicated") and e["a"] != e["b"]]


def agreement(merged):
    ex = w1 = n = 0
    for m in merged.values():
        for e in m["scores"].values():
            if e["a"] is None or e["b"] is None:
                continue
            n += 1
            ex += e["a"] == e["b"]
            w1 += abs(e["a"] - e["b"]) <= 1
    return {"pairs": n, "exact": ex / n if n else None, "within1": w1 / n if n else None}
