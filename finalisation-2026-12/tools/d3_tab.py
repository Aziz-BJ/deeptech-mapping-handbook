"""Build the 'Deliverable 3 – Country Clusters' tab content as paste blocks.

Inputs: the clustering result (tools.run_clustering output), research intensities from the
4-driver run (shown, not used for clustering), the names file that gives each cluster its
typology name and description, coverage per country, regions from the Workplan tab, and the
robustness rows. Output: a list of {"cell", "text", "html"} blocks for the paste loop.
"""
from decimal import ROUND_HALF_UP, Decimal
from html import escape

PILLAR_ORDER = ["R&D", "Talent", "Funding", "Startups", "Infrastructure", "Policy",
                "Market", "Support"]
DRIVER_LABEL = {"state": "State", "market": "Market", "donor": "Donor", "research": "Research"}
NONE = "None stands out (all three below the 54-country mean)"
BORDERLINE = 0.60


def r0(x):
    """Round half up to a whole number (Python's round() rounds half to even)."""
    return int(Decimal(str(x)).quantize(Decimal("1"), rounding=ROUND_HALF_UP))


def pct(p):
    return f"{r0(100 * p)}%"


def clean(x):
    s = str(x).replace("\t", " ").replace("\n", " ").strip()
    return "'" + s if s and s[0] in "=+-@" else s


def tsv(rows):
    return "\n".join("\t".join(clean(v) for v in r) for r in rows)


def regions_from_workplan(ws, countries):
    """{country display name: region} from the Workplan tab (cols C region, D country)."""
    out = {}
    for r in range(8, 70):
        reg, c = ws.cell(r, 3).value, ws.cell(r, 4).value
        if c and reg:
            out[str(c).strip()] = str(reg).strip()
    return {k: out.get(k, out.get(k.replace("’", "'"), "")) for k in countries}


def zscores(values):
    """{slug: x} -> {slug: z} across the countries (population SD)."""
    mu = sum(values.values()) / len(values)
    sd = (sum((x - mu) ** 2 for x in values.values()) / len(values)) ** 0.5
    return {s: (x - mu) / sd for s, x in values.items()}


def driver_z(res, research=None):
    """z-score of each driver's median intensity across the countries: {driver: {slug: z}}."""
    C = res["countries"]
    out = {d: zscores({s: C[s]["driver_intensity"][d][1] for s in C}) for d in res["drivers"]}
    if research:
        out["research"] = zscores({s: research[s]["research"][1] for s in C})
    return out


def mrange(res, slug):
    """Simulation 10th–90th percentile, widened to include the two alternative versions."""
    c = res["countries"][slug]
    alts = [v["maturity_median"][slug] for v in res.get("sensitivity", {}).values()]
    return min([c["maturity"][0]] + alts), max([c["maturity"][2]] + alts)


def main_driver(c, slug, z):
    """Most frequent top driver; NONE when even that driver is below the 54-country mean."""
    d, p = max(c["dominant_driver_prob"].items(), key=lambda kv: kv[1])
    if z[d][slug] < 0:
        return NONE, None
    return DRIVER_LABEL[d], p


def level(zv):
    return "High" if zv >= 0.5 else "Low" if zv <= -0.5 else "Average"


def ranks(C):
    """Competition ranking on the index as displayed (whole numbers): ties share a rank."""
    m = {s: r0(C[s]["maturity"][1]) for s in C}
    return {s: 1 + sum(1 for t in C if m[t] > m[s]) for s in C}


def cluster_order(res):
    C, k = res["countries"], res["k"]
    by = {i: sorted((s for s in C if C[s]["cluster"] == i), key=lambda s: -C[s]["maturity"][1])
          for i in range(k)}
    order = sorted(range(k), key=lambda i: -sorted(C[s]["maturity"][1] for s in by[i])
                   [len(by[i]) // 2])
    return by, order


def build(res, research, names, coverage, regions, built_on, robust):
    """res: run output; names: {cluster id: {"name", "description"}} (ids as strings)."""
    C = res["countries"]
    by_cl, order = cluster_order(res)
    label = {i: f"C{j + 1}" for j, i in enumerate(order)}
    rank = ranks(C)
    z = driver_z(res, research)
    blocks = [
        {"cell": "B1", "text": "Deliverable 3 – Country Clusters"},
        {"cell": "B2", "text": (
            f"54 African countries grouped by DeepTech maturity and by what drives their "
            f"ecosystem. Built {built_on} from the Table 1 evidence in the country tabs.")},
        {"cell": "B4", "text": tsv([
            ["How to read this tab"],
            ["Maturity index (0–100): equal-weight average of 8 pillars (R&D, Talent, Funding, "
             "Startups, Infrastructure, Policy, Market, Support), each built from that pillar's "
             "Table 1 indicators. It compares countries with each other; it is not an absolute "
             "grade. Countries with the same index share a rank."],
            ["Range: the 10th–90th percentile of the index across 10,000 simulations that vary "
             "every uncertain input (scorer disagreement, thin or old evidence, missing data), "
             "widened to include the country's index under the two alternative versions in "
             "section (3). It does not cover bias from countries being unevenly documented "
             "online."],
            ["Membership: share of simulations in which the country falls in its cluster (each "
             "country is placed in the cluster it falls in most often). Below 60% = borderline; "
             "the second cluster is shown when it reaches 20%."],
            ["Main driver: which of State, Market or Donor support stands out most in the "
             "country compared with the other countries; the probability is the share of "
             "simulations in which it came first. If even the strongest is below the "
             "54-country mean, none stands out."],
            ["State / Market / Donor / Research driver: High or Low = at least half a standard "
             "deviation above or below the mean of the 54 countries. Research is shown for "
             "information; it was tested as a fourth driver and not used to form the clusters "
             "(see section 3)."],
        ])},
    ]
    # (1) cluster summary
    head1 = ["Cluster", "Typology", "What defines it", "Countries", "Number",
             "Maturity (lowest–highest)", "Most common main driver"]
    rows1 = []
    for i in order:
        ss = by_cl[i]
        meds = [C[s]["maturity"][1] for s in ss]
        drv = {}
        for s in ss:
            md = main_driver(C[s], s, z)[0]
            drv[md] = drv.get(md, 0) + 1
        top = max(drv.items(), key=lambda kv: kv[1])
        rows1.append([label[i], names[str(i)]["name"], names[str(i)]["description"],
                      ", ".join(C[s]["country"] for s in ss), len(ss),
                      f"{r0(min(meds))}–{r0(max(meds))}", f"{top[0]} ({top[1]} of {len(ss)})"])
    r0_ = 12
    blocks.append({"cell": f"B{r0_ - 1}", "text": "(1) Cluster summary"})
    blocks.append({"cell": f"B{r0_}", "text": tsv([head1] + rows1)})
    # (2) country table
    r2 = r0_ + len(rows1) + 3
    head2 = (["Country", "Region", "Cluster", "Typology", "Membership", "Borderline",
              "Second cluster", "Maturity index", "Range", "Rank of 54", "Main driver",
              "Driver probability", "State driver", "Market driver", "Donor driver",
              "Research driver", "Evidence coverage"]
             + [f"{p} pillar" for p in PILLAR_ORDER])
    rows2 = []
    for i in order:
        for s in by_cl[i]:
            c = C[s]
            m = c["membership"]
            own = m[c["cluster"]]
            sec = sorted(((p, label[x]) for x, p in enumerate(m) if x != c["cluster"]),
                         reverse=True)[0]
            d, dp = main_driver(c, s, z)
            lo, hi = mrange(res, s)
            rows2.append([c["country"], regions.get(c["country"], ""), label[i],
                          names[str(i)]["name"], pct(own),
                          "Yes" if r0(100 * own) < 100 * BORDERLINE else "",
                          f"{sec[1]} ({pct(sec[0])})" if sec[0] >= 0.2 else "",
                          r0(c["maturity"][1]), f"{r0(lo)}–{r0(hi)}", rank[s], d,
                          "" if dp is None else pct(dp)] +
                         [level(z[x][s]) for x in ("state", "market", "donor", "research")] +
                         [f"{coverage[c['country']]}%"] +
                         [r0(c["pillars"][p][1]) for p in PILLAR_ORDER])
    blocks.append({"cell": f"B{r2 - 1}", "text": "(2) Country classification"})
    blocks.append({"cell": f"B{r2}", "text": tsv([head2] + rows2)})
    r3 = r2 + len(rows2) + 3
    blocks.append({"cell": f"B{r3 - 1}", "text": "(3) How robust the clusters are"})
    blocks.append({"cell": f"B{r3}", "text": tsv(robust)})
    return blocks, r3 + len(robust) + 1


def to_html(block, kind):
    """HTML twin of a TSV block so the paste keeps bold headers and titles.

    kind: 'title' | 'subtitle' | 'section' | 'notes' (first line bold) | 'table' (header row)."""
    rows = [r.split("\t") for r in block["text"].split("\n")]
    head = "font-weight:bold;background-color:#e8eaed"
    out = []
    for i, r in enumerate(rows):
        st = {"title": "font-weight:bold;font-size:16pt", "subtitle": "font-style:italic",
              "section": "font-weight:bold;font-size:12pt",
              "notes": "font-weight:bold" if i == 0 else ""}.get(kind, head if i == 0 else "")
        out.append("<tr>" + "".join(f'<td style="{st}">{escape(v)}</td>' for v in r) + "</tr>")
    return "<table>" + "".join(out) + "</table>"


KINDS = {"B1": "title", "B2": "subtitle", "B4": "notes"}


def with_html(blocks):
    for b in blocks:
        kind = KINDS.get(b["cell"]) or ("table" if "\t" in b["text"] else "section")
        b["html"] = to_html(b, kind)
    return blocks
