from tools.patch import compose_patches, t3_patches
from tools.rows import NOT_FOUND_NOTE


def test_only_changed_rows_in_contiguous_runs():
    current = {r: ("", "", "") for r in range(5, 53)}
    current[7] = ("378 articles (2023)", "Annual", "https://a")
    upd = {
        5: {"finding": "0.18% of GDP (2019)", "note": "n", "source": "https://w"},
        6: {"finding": "6 public universities", "note": "", "source": "https://m"},
        7: {"finding": "378 articles (2023)", "note": "Annual", "source": "https://a"},
        21: {"finding": "", "note": NOT_FOUND_NOTE, "source": ""},
    }
    p = compose_patches(current, upd)
    assert p == [
        (5, "0.18% of GDP (2019)\tn\thttps://w\n6 public universities\t\thttps://m"),
        (21, f"\t{NOT_FOUND_NOTE}\t"),
    ]


def test_readback_clean_when_sheet_matches():
    upd = {5: {"finding": "x", "note": "", "source": "https://w"}}
    after = {5: ("x", "", "https://w")}
    assert compose_patches(after, upd) == []


def test_t3():
    assert t3_patches({"106": "Nascent."}, {106: "Old"}) == [(106, "Nascent.")]
    assert t3_patches({"106": "Same"}, {106: "Same"}) == []
