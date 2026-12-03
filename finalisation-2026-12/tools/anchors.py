"""Build the anchors config used by tools.run_clustering from verified one-source files.

R16 DeepTech talent pool  <- GAIRI 2025 Development & Diffusion (human capital, sector maturity)
R34 HPC / AI compute      <- GAIRI 2025 AI Infrastructure (compute and enabling infrastructure)
R40 IP protection         <- treaty level = number of memberships among Paris Convention, PCT,
                             Madrid System, regional office (OAPI, or ARIPO with Harare Protocol);
                             0 if not a WIPO member. Measures the legal framework, not enforcement.
R33 Hubs                  <- AfriLabs member hubs (absolute count, log scale)
R36 stays on the rubric: no pillar is defined as openness to innovation.
"""
import json
import os
import sys

MAP = {16: "Development & Diffusion", 34: "AI Infrastructure"}


def build(gairi, corrections=None):
    corrections = corrections or {}
    out = {}
    for row, pillar in MAP.items():
        vals = {}
        for iso, c in gairi["countries"].items():
            v = corrections.get(iso, {}).get(pillar, c["pillars"].get(pillar))
            if v is not None:
                vals[iso] = float(v)
        out[str(row)] = {"name": f"GAIRI 2025 {pillar}", "kind": "pillar",
                         "source": gairi["index"].get("url", ""), "values": vals}
    return out


def treaty_level(c):
    if c.get("wipo") is False:
        return 0
    parts = [c.get("paris"), c.get("pct"), c.get("madrid"),
             bool(c.get("oapi") or (c.get("aripo") and c.get("harare")))]
    if any(p is None for p in parts[:3]):
        return None
    return int(sum(bool(p) for p in parts))


def add_treaties(out, treaties):
    vals = {iso: treaty_level(c) for iso, c in treaties["countries"].items()}
    out["40"] = {"name": "IP treaty memberships (Paris, PCT, Madrid, regional office)",
                 "kind": "level", "values": {k: v for k, v in vals.items() if v is not None}}
    return out


def add_afrilabs(out, afl):
    out["33"] = {"name": "AfriLabs member hubs", "kind": "count",
                 "values": {iso: c["n"] for iso, c in afl["countries"].items()
                            if c.get("n") is not None}}
    return out


if __name__ == "__main__":
    # python3 -m tools.anchors OUT.json  (reads work/anchors/*.json that exist)
    A = "work/anchors/"
    g = json.load(open(A + "gairi2025.json", encoding="utf-8"))
    corr = json.load(open(A + "gairi2025_corrections.json")) if os.path.exists(
        A + "gairi2025_corrections.json") else {}
    res = build(g, corr)
    if os.path.exists(A + "ip_treaties.json"):
        add_treaties(res, json.load(open(A + "ip_treaties.json", encoding="utf-8")))
    if os.path.exists(A + "afrilabs.json"):
        add_afrilabs(res, json.load(open(A + "afrilabs.json", encoding="utf-8")))
    json.dump(res, open(sys.argv[1], "w", encoding="utf-8"), indent=1)
    print({k: len(v["values"]) for k, v in res.items()})
