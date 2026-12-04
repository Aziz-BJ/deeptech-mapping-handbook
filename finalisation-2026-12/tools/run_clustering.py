"""End-to-end: dataset + rubric + anchors -> scores with ranges -> clusters with stability.

Usage: python3 -m tools.run_clustering DATASET.csv RUBRIC_MERGED.json ANCHORS.json OUT.json
       [--draws 10000] [--k 6] [--drivers 3|4]
"""
import argparse
import csv
import json

import numpy as np

from tools import clusters as C
from tools import scoring as S
from tools import simulate as M

BRIEF_WEIGHTS = {"R&D": 20, "Funding": 30, "Talent": 50 / 6, "Startups": 50 / 6,
                 "Infrastructure": 50 / 6, "Policy": 50 / 6, "Market": 50 / 6,
                 "Support": 50 / 6}
VARIANT_ALL_PC = {23: ("log_pc", 1e6), 26: ("log_pc", 1e7), 27: ("log_pc", 1e6)}


def run(rows, rubric, anchors, n=10000, k=None, n_drivers=3, weights=None, variant=None,
        seed=7, k_range=range(3, 9), alt27=None):
    saved = dict(S.NUMERIC)
    if variant:
        S.NUMERIC.update(variant)
    try:
        cells, ctx = M.index_cells(rows)
        specs = M.build_specs(cells, ctx, rubric, anchors, alt27)
        scales = M.fit_scales(specs, ctx, anchors)
        slugs, rws, D = M.simulate(specs, ctx, scales, n=n, seed=seed)
    finally:
        S.NUMERIC.clear()
        S.NUMERIC.update(saved)
    P = M.pillars(D, rws)
    mat = M.maturity(P, weights)
    rng = np.random.default_rng(seed + 1)
    shares = M.funder_shares({s: rubric.get(s, {}).get("funders", {}) for s in slugs},
                             slugs, n, rng)
    use = ("state", "market", "donor") + (("research",) if n_drivers == 4 else ())
    inten, prof = M.drivers(D, rws, shares, use)
    # reference clustering on medians
    med_mat = np.median(mat, axis=0)
    med_prof = {d: np.median(v, axis=0) for d, v in prof.items()}
    Xref = C.features(med_mat, med_prof)
    sil = {kk: C.silhouette(Xref, C.ward(Xref, kk)) for kk in k_range}
    if k is None:
        k = max((kk for kk in sil if kk >= 4), key=lambda kk: sil[kk])
    ref = C.ward(Xref, k)
    draws = (C.features(mat[i], {d: v[i] for d, v in prof.items()}) for i in range(n))
    memb, co = C.stability(draws, k, ref)
    consensus = C.align(C.consensus(co, k), ref, k)
    # Each country goes to the cluster it falls in most often across the draws, so the
    # reported membership is always the largest of its probabilities.
    final = memb.argmax(axis=1)
    dom = np.stack([prof[d] for d in use], axis=2).argmax(axis=2)       # [n, c]
    out = {"k": k, "silhouette": sil, "drivers": list(use), "countries": {}}
    for ci, slug in enumerate(slugs):
        out["countries"][slug] = {
            "country": ctx[slug]["country"], "iso3": ctx[slug]["iso3"],
            "fcs": ctx[slug]["fcs"], "sids": ctx[slug]["sids"],
            "maturity": [round(float(x), 1) for x in np.percentile(mat[:, ci], [10, 50, 90])],
            "pillars": {p: [round(float(x), 1) for x in np.percentile(v[:, ci], [10, 50, 90])]
                        for p, v in P.items()},
            "driver_intensity": {d: [round(float(x), 1) for x in
                                     np.percentile(v[:, ci], [10, 50, 90])]
                                 for d, v in inten.items()},
            "driver_profile": {d: round(float(np.median(v[:, ci])), 2) for d, v in prof.items()},
            "dominant_driver_prob": {d: round(float((dom[:, ci] == j).mean()), 3)
                                     for j, d in enumerate(use)},
            "ref_cluster": int(ref[ci]), "consensus_cluster": int(consensus[ci]),
            "cluster": int(final[ci]),
            "membership": [round(float(x), 3) for x in memb[ci]],
        }
    out["rows_scores"] = {slug: {str(r): [round(float(x), 1) for x in
                                          np.percentile(D[:, ci, ri], [10, 50, 90])]
                                 for ri, r in enumerate(rws)}
                          for ci, slug in enumerate(slugs)}
    out["scales"] = {str(r): v for r, v in scales.items()}
    return out


def adjusted_rand(a, b):
    from sklearn.metrics import adjusted_rand_score
    return float(adjusted_rand_score(a, b))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("dataset"); ap.add_argument("rubric"); ap.add_argument("anchors")
    ap.add_argument("out"); ap.add_argument("--draws", type=int, default=10000)
    ap.add_argument("--k", type=int); ap.add_argument("--drivers", type=int, default=3)
    ap.add_argument("--alt27", help="JSON {slug: {alt: n}}: larger startup counts from other sources")
    a = ap.parse_args()
    rows = list(csv.DictReader(open(a.dataset, encoding="utf-8")))
    rubric = json.load(open(a.rubric, encoding="utf-8"))
    anchors = {int(r): v for r, v in json.load(open(a.anchors, encoding="utf-8")).items()}
    alt27 = None
    if a.alt27:
        alt27 = {s: v["alt"] for s, v in json.load(open(a.alt27, encoding="utf-8")).items()}
    res = run(rows, rubric, anchors, n=a.draws, k=a.k, n_drivers=a.drivers, alt27=alt27)
    base = [res["countries"][s]["cluster"] for s in sorted(res["countries"])]
    sens = {}
    for name, kw in (("brief_weights", {"weights": BRIEF_WEIGHTS}),
                     ("all_per_person", {"variant": VARIANT_ALL_PC})):
        alt = run(rows, rubric, anchors, n=a.draws, k=res["k"],
                  n_drivers=a.drivers, alt27=alt27, **kw)
        S = sorted(alt["countries"])
        lab = C.align(np.array([alt["countries"][s]["cluster"] for s in S]),
                      np.array(base), res["k"])
        from scipy.stats import spearmanr
        sens[name] = {"adjusted_rand_vs_base": round(adjusted_rand(base, list(lab)), 3),
                      "rank_correlation": round(float(spearmanr(
                          [res["countries"][s]["maturity"][1] for s in S],
                          [alt["countries"][s]["maturity"][1] for s in S]).correlation), 3),
                      "cluster": {s: int(l) for s, l in zip(S, lab)},
                      "maturity_median": {s: alt["countries"][s]["maturity"][1] for s in S}}
    res["sensitivity"] = sens
    json.dump(res, open(a.out, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print("k =", res["k"], "silhouette", res["silhouette"])


if __name__ == "__main__":
    main()
