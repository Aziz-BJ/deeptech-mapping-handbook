"""Compare numbers of clusters (k) and driver sets by how stable the clusters are.

For each k: silhouette of the median-score clustering, and from Monte Carlo draws the mean
probability that a country lands in its own (most frequent) cluster, plus the share of
countries whose top membership probability is at least 0.7.

Usage: python3 -m tools.k_scan DATASET.csv RUBRIC_MERGED.json ANCHORS.json ALT27.json OUT.json
       [--draws 10000] [--kmin 3] [--kmax 7]
"""
import argparse
import csv
import json

from tools.run_clustering import run


def scan(rows, rubric, anchors, alt27, ks, n, drivers=(3, 4)):
    out = {}
    for nd in drivers:
        for k in ks:
            r = run(rows, rubric, anchors, n=n, k=k, n_drivers=nd, alt27=alt27)
            top = [max(c["membership"]) for c in r["countries"].values()]
            own = [c["membership"][c["cluster"]] for c in r["countries"].values()]
            sizes = {}
            for c in r["countries"].values():
                sizes[c["cluster"]] = sizes.get(c["cluster"], 0) + 1
            out[f"d{nd}_k{k}"] = {
                "drivers": nd, "k": k,
                "silhouette": round(r["silhouette"][k], 3),
                "mean_own_membership": round(sum(own) / len(own), 3),
                "share_top_ge_0.7": round(sum(t >= 0.7 for t in top) / len(top), 3),
                "cluster_sizes": sorted(sizes.values(), reverse=True),
            }
            print(out[f"d{nd}_k{k}"])
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("dataset"); ap.add_argument("rubric"); ap.add_argument("anchors")
    ap.add_argument("alt27"); ap.add_argument("out")
    ap.add_argument("--draws", type=int, default=10000)
    ap.add_argument("--kmin", type=int, default=3); ap.add_argument("--kmax", type=int, default=7)
    a = ap.parse_args()
    rows = list(csv.DictReader(open(a.dataset, encoding="utf-8")))
    rubric = json.load(open(a.rubric, encoding="utf-8"))
    anchors = {int(r): v for r, v in json.load(open(a.anchors, encoding="utf-8")).items()}
    alt27 = {s: v["alt"] for s, v in json.load(open(a.alt27, encoding="utf-8")).items()}
    res = scan(rows, rubric, anchors, alt27, range(a.kmin, a.kmax + 1), a.draws)
    json.dump(res, open(a.out, "w", encoding="utf-8"), indent=1)


if __name__ == "__main__":
    main()
