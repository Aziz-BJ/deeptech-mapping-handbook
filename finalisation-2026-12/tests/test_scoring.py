import numpy as np

from tools import scoring as S
from tools import simulate as M
from tools import clusters as C


def cell(row, status="VERIFIED", value="", lo="", hi="", year="2024", finding="", note="",
         source="https://api.worldbank.org/x"):
    return {"row": str(row), "status": status, "value": value, "value_low": lo,
            "value_high": hi, "year": year, "finding": finding, "note": note, "source": source}


def test_raw_spec_official_recent_is_narrow():
    k, a, b, c = S.raw_spec(5, cell(5, value="0.5"))
    assert k == "tri" and b == 0.5 and 0.47 < a < 0.48 and 0.52 < c < 0.53


def test_raw_spec_old_value_widens():
    _, a, _, c = S.raw_spec(5, cell(5, value="0.5", year="2010"))
    assert c / 0.5 > 1.5


def test_lower_bound_phd_reaches_up():
    k, a, b, c = S.raw_spec(14, cell(14, value="82", note="Flagship only; one session"))
    assert a == 82 and c == 82 * 3 and a < b < c


def test_band_and_absent_funding():
    assert S.raw_spec(23, cell(23, lo="1000000", hi="10000000"))[0] == "ulog"
    assert S.raw_spec(23, cell(23, status="ABSENT", hi="100000")) == ("uni", 0.0, None, 100000.0)


def test_exits_not_found_is_zero_to_one():
    assert S.raw_spec(26, cell(26, status="NOT-FOUND")) == ("tri", 0.0, 0.0, 1.0)


def test_rubric_spec_agree_and_disagree():
    assert S.rubric_spec({"a": 2, "b": 2, "final": 2, "conf": "clear"}) == ("tri", 1.75, 2, 2.25)
    k, lo, mode, hi = S.rubric_spec({"a": 1, "b": 3, "final": 2, "conf": "thin"})
    assert (lo, mode, hi) == (0.75, 2, 3.25)


def test_count_spec_scope():
    k, lo, mode, hi = S.count_spec([{"n": 40, "scope": "all_HEIs"}, {"n": 40, "scope": "all_HEIs"}])
    assert lo == 20 and hi == 40


def _toy():
    rows = []
    for i, slug in enumerate(["aa", "bb", "cc", "dd", "ee", "ff"]):
        for r in S.ALL_ROWS:
            base = {"slug": slug, "country": slug.upper(), "iso3": slug.upper() + "X",
                    "population": str(1e6 * (i + 1)), "fcs": "False", "sids": "False",
                    "row": str(r), "status": "VERIFIED", "value": "", "value_low": "",
                    "value_high": "", "year": "2024", "finding": "", "note": "",
                    "source": "https://api.worldbank.org/x"}
            if r in S.NUMERIC:
                base["value"] = str((i + 1) * (10 if r not in (13, 32, 35, 37) else 1))
            rows.append(base)
    rubric = {s: {"scores": {str(r): {"a": i % 5, "b": i % 5, "final": i % 5, "conf": "clear"}
                             for r in S.RUBRIC},
                  "counts": {"6": [{"n": 3 + i, "scope": "universities"}],
                             "8": [{"n": 2 + i, "scope": "register"}]}}
              for i, s in enumerate(["aa", "bb", "cc", "dd", "ee", "ff"])}
    return rows, rubric


def test_simulation_shapes_and_ordering():
    rows, rubric = _toy()
    cells, ctx = M.index_cells(rows)
    specs = M.build_specs(cells, ctx, rubric)
    scales = M.fit_scales(specs, ctx)
    slugs, rws, D = M.simulate(specs, ctx, scales, n=200)
    assert D.shape == (200, 6, len(S.ALL_ROWS)) and not np.isnan(D).any()
    P = M.pillars(D, rws)
    mat = M.maturity(P)
    med = np.median(mat, axis=0)
    assert med[slugs.index("ee")] > med[slugs.index("aa")]


def test_drivers_profile_centred():
    rows, rubric = _toy()
    cells, ctx = M.index_cells(rows)
    specs = M.build_specs(cells, ctx, rubric)
    slugs, rws, D = M.simulate(specs, ctx, M.fit_scales(specs, ctx), n=50)
    inten, prof = M.drivers(D, rws, {})
    tot = sum(prof.values())
    assert np.allclose(tot, 0, atol=1e-5)


def test_clusters_stability_perfect_when_separated():
    rng = np.random.default_rng(0)
    X = np.vstack([rng.normal(0, .05, (5, 3)), rng.normal(3, .05, (5, 3))])
    ref = C.ward(X, 2)
    memb, co = C.stability([X + rng.normal(0, .01, X.shape) for _ in range(20)], 2, ref)
    assert memb.max(axis=1).min() == 1.0
    assert set(C.consensus(co, 2)) == {0, 1}


def test_treaty_level_counts_memberships():
    from tools.anchors import treaty_level
    assert treaty_level({"wipo": True, "paris": True, "pct": True, "madrid": True,
                         "oapi": True}) == 4
    assert treaty_level({"wipo": True, "paris": True, "pct": True, "madrid": False,
                         "oapi": False, "aripo": True, "harare": False}) == 2
    assert treaty_level({"wipo": False}) == 0


def test_anchor_kinds_build_specs():
    rows, rubric = _toy()
    cells, ctx = M.index_cells(rows)
    anchors = {40: {"kind": "level", "values": {"AAX": 3}},
               33: {"kind": "count", "values": {"AAX": 12}},
               16: {"kind": "pillar", "values": {"AAX": 30.0}}}
    sp = M.build_specs(cells, ctx, rubric, anchors)["aa"]
    assert sp[40][0] == "level" and sp[33][0] == "raw" and sp[16][0] == "anchor"


def test_alt27_widens_upper_end_only():
    rows, rubric = _toy()
    cells, ctx = M.index_cells(rows)
    base = M.build_specs(cells, ctx, rubric)["aa"][27][1]
    wide = M.build_specs(cells, ctx, rubric, alt27={"aa": 500})["aa"][27][1]
    assert wide[2] == base[2] and wide[3] == 500 and wide[1] == base[1]
