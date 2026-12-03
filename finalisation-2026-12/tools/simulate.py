"""Monte Carlo over cell distributions -> pillar scores, maturity, driver profiles.

Inputs: clustering-input.csv rows, rubric results (two scorers + adjudicated level per
cell, extracted counts, funder tags) and optional anchor indices. Output: arrays of draws.
"""
import numpy as np

from tools import scoring as S

DRIVERS = {
    "state": {"rows": [5, 38, 39, 41], "funder": "state"},
    "market": {"rows": [21, 22, 23, 25, 26, 27, 44], "funder": "private"},
    "donor": {"rows": [20, 52], "funder": "donor"},
    "research": {"rows": [7, 9, 11, 12, 14], "funder": "university"},
}
FUNDER_ROWS = ["24", "31", "33", "47", "49", "50"]
FUNDER_KEYS = ["state", "private", "donor", "university"]


def index_cells(rows):
    """{slug: {row: cell}} plus country context {slug: {...}} from dataset rows."""
    cells, ctx = {}, {}
    for r in rows:
        cells.setdefault(r["slug"], {})[int(r["row"])] = r
        ctx.setdefault(r["slug"], {"country": r["country"], "iso3": r["iso3"],
                                   "population": float(r["population"] or 0) or None,
                                   "fcs": r.get("fcs"), "sids": r.get("sids")})
    return cells, ctx


def build_specs(cells, ctx, rubric, anchors=None, alt27=None):
    """Per-cell spec: ('raw', spec) | ('level', spec) | ('score', spec) | ('impute', None).

    alt27: {slug: larger verified startup count from another source}; widens the upper end
    of R27's range (tracker coverage gaps), without moving its central value.
    """
    anchors = anchors or {}
    alt27 = alt27 or {}
    specs = {}
    for slug, rowmap in cells.items():
        out = {}
        rb = (rubric or {}).get(slug, {})
        for row in S.ALL_ROWS:
            cell = rowmap.get(row, {"status": "NOT-FOUND"})
            st = cell["status"]
            if row in anchors:
                a = anchors[row]["values"].get(ctx[slug]["iso3"])
                kind = anchors[row].get("kind", "pillar")
                if a is not None and kind == "pillar":       # index pillar score
                    out[row] = ("anchor", ("tri", a - 4.0, a, a + 4.0))
                    continue
                if a is not None and kind == "level":        # rule-based 0–4 level
                    out[row] = ("level", ("tri", max(0.0, a - 0.25), a, min(4.0, a + 0.25)))
                    continue
                if a is not None and kind == "count":        # one-source count
                    out[row] = ("raw", ("tri", a * 0.9, a, a * 1.1 + 0.5))
                    continue
            if row in S.NUMERIC:
                rs = S.raw_spec(row, cell)
                if rs is not None and row == 27 and alt27.get(slug) and rs[0] == "tri":
                    rs = ("tri", rs[1], rs[2], max(rs[3], float(alt27[slug])))
                if rs is not None:
                    out[row] = ("raw", rs)
                elif st == "VERIFIED":                 # value withheld (ruling 21)
                    out[row] = ("score", ("tri", 0.0, 10.0, 30.0))
                elif row in S.NF_LOW and st == "NOT-FOUND":
                    out[row] = ("score", ("tri", 0.0, 10.0, 25.0))
                else:
                    out[row] = ("impute", None)
                continue
            if row in S.COUNT_ROWS:
                if st == "ABSENT":
                    out[row] = ("raw", ("fixed", 0.0, None, None))
                    continue
                cs = S.count_spec(rb.get("counts", {}).get(str(row), []))
                out[row] = ("raw", cs) if cs else ("impute", None)
                continue
            # rubric rows
            if st == "ABSENT":
                out[row] = ("level", ("fixed", 0.0, None, None))
            elif st == "VERIFIED":
                ls = S.rubric_spec(rb.get("scores", {}).get(str(row)))
                out[row] = ("level", ls) if ls else ("impute", None)
            elif row in S.NF_LOW:
                out[row] = ("score", ("tri", 0.0, 10.0, 25.0))
            else:
                out[row] = ("impute", None)
        specs[slug] = out
    return specs


def central_raw(spec):
    kind, a, b, c = spec
    if kind == "fixed":
        return a
    if kind == "ulog":
        return float(np.sqrt(a * c))
    if kind == "uni":
        return (a + c) / 2
    return b


def fit_scales(specs, ctx, anchors=None):
    scales = {}
    for row in S.ALL_ROWS:
        vals = []
        for slug, out in specs.items():
            kind, sp = out[row]
            if kind == "raw":
                vals.append(float(S.transform(row, np.array([central_raw(sp)]),
                                              ctx[slug]["population"])[0]))
            elif kind == "anchor":
                vals.append(sp[2])
        if vals:
            scales[row] = S.fit_scale(vals)
    return scales


def simulate(specs, ctx, scales, n=10000, seed=7, funders=None):
    """Return slugs, rows, draws array [n, countries, rows] of 0–100 scores."""
    rng = np.random.default_rng(seed)
    slugs = sorted(specs)
    rows = S.ALL_ROWS
    D = np.full((n, len(slugs), len(rows)), np.nan, dtype=np.float32)
    for ci, slug in enumerate(slugs):
        pop = ctx[slug]["population"]
        for ri, row in enumerate(rows):
            kind, sp = specs[slug][row]
            if kind == "raw":
                D[:, ci, ri] = S.to_score(S.transform(row, S.draw(sp, n, rng), pop), scales[row])
            elif kind == "anchor":
                D[:, ci, ri] = S.to_score(S.draw(sp, n, rng), scales[row])
            elif kind == "level":
                D[:, ci, ri] = 25.0 * S.draw(sp, n, rng)
            elif kind == "score":
                D[:, ci, ri] = np.clip(S.draw(sp, n, rng), 0, 100)
    # imputation from the same pillar (or the country's other pillars), per draw
    pillar_of = {r: p for p, rs in S.PILLARS.items() for r in rs}
    for ci, slug in enumerate(slugs):
        for ri, row in enumerate(rows):
            if specs[slug][row][0] != "impute":
                continue
            peers = [rows.index(r) for r in S.PILLARS.get(pillar_of.get(row), [])
                     if r != row and specs[slug][r][0] != "impute"]
            if not peers:
                peers = [rows.index(r) for r in S.SCORED
                         if r != row and specs[slug][r][0] != "impute"]
            mode = np.nanmean(D[:, ci, peers], axis=1)
            u = rng.triangular(-1.0, 0.0, 1.0, n) * S.IMPUTE_SPREAD
            D[:, ci, ri] = np.clip(mode + u, 0, 100)
    return slugs, rows, D


def pillars(D, rows):
    idx = {p: [rows.index(r) for r in rs] for p, rs in S.PILLARS.items()}
    return {p: D[:, :, ix].mean(axis=2) for p, ix in idx.items()}


def maturity(P, weights=None):
    names = list(S.PILLARS)
    w = np.array([1.0 if weights is None else weights[p] for p in names])
    w = w / w.sum()
    return sum(P[p] * wi for p, wi in zip(names, w))


def funder_shares(funders, slugs, n, rng, weight=0.5):
    """Dirichlet draws of who funds/runs named support items: {key: [n, countries]}.

    Tags come from two scorers, so each tag carries `weight` (0.5) to avoid double counting.
    """
    out = {k: np.full((n, len(slugs)), np.nan) for k in FUNDER_KEYS}
    for ci, slug in enumerate(slugs):
        tags = [t for r in FUNDER_ROWS for t in (funders or {}).get(slug, {}).get(r, [])]
        if not tags:
            continue
        cnt = np.ones(len(FUNDER_KEYS))
        for t in tags:
            if t == "mixed":
                cnt[:3] += weight / 3
            elif t in FUNDER_KEYS:
                cnt[FUNDER_KEYS.index(t)] += weight
        sh = rng.dirichlet(cnt, n)
        for k, key in enumerate(FUNDER_KEYS):
            out[key][:, ci] = sh[:, k]
    return out


def drivers(D, rows, shares, use=("state", "market", "donor", "research")):
    """Driver intensities and relative profile (z-score across countries, centred per country)."""
    inten = {}
    for d in use:
        cols = [D[:, :, rows.index(r)] for r in DRIVERS[d]["rows"]]
        sh = shares.get(DRIVERS[d]["funder"]) if shares else None
        if sh is not None:
            cols.append(np.where(np.isnan(sh), np.nan, 100.0 * sh))
        inten[d] = np.nanmean(np.stack(cols, axis=2), axis=2)
    Z = {}
    for d, v in inten.items():
        mu = v.mean(axis=1, keepdims=True)
        sd = v.std(axis=1, keepdims=True) + 1e-9
        Z[d] = (v - mu) / sd
    zbar = sum(Z.values()) / len(Z)
    profile = {d: Z[d] - zbar for d in Z}
    return inten, profile


def summarise(x, q=(10, 50, 90)):
    """x: [n, countries] -> array [countries, len(q)] of percentiles."""
    return np.percentile(x, q, axis=0).T
