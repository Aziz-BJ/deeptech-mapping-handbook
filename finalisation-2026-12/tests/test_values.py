from tools.values import parse


def v(row, text, status="VERIFIED"):
    r = parse(row, text, status)
    return None if r is None else (r["value"], r["low"], r["high"])


def test_rd_share():
    assert v(5, "1.02% of GDP on R&D (2024)") == (1.02, 1.02, 1.02)


def test_articles_with_thousands():
    assert v(7, "9,725 scientific & technical journal articles (2023)")[0] == 9725


def test_researchers_variants():
    assert v(9, "~89 researchers per million (2017)")[0] == 89
    assert v(9, "224.8 per million (2022)")[0] == 224.8


def test_patents_first_number_only():
    assert v(11, "343 resident patent applications (2024); 310 in 2023")[0] == 343


def test_phd_variants():
    assert v(14, "Over 2,000 doctoral theses defended per year (2019)")[0] == 2000
    assert v(14, "232 research PhDs (doctorat unique) awarded in 2023")[0] == 232
    assert v(14, "~4 PhDs awarded per year by Agostinho Neto University (2021–2025 average)")[0] == 4


def test_phd_partial_absence_has_no_value():
    assert v(14, "No STEM doctoral provision; doctorates only in humanities, social studies (2017)") is None


def test_funding_exact_and_band():
    assert v(23, "~US$22M raised (2025)") == (22e6, 22e6, 22e6)
    assert v(23, "US$1M–10M raised in 2025 (Big Deal band)") == (None, 1e6, 10e6)
    assert v(23, "US$0.1M–1M raised in 2025 (Big Deal band)") == (None, 0.1e6, 1e6)


def test_absent_rows():
    assert v(23, "None above US$100k (2025)", "ABSENT") == (None, 0.0, 100000.0)
    assert v(14, "None (2019)", "ABSENT") == (0.0, 0.0, 0.0)


def test_manufacturing_takes_mva_not_hightech():
    assert v(35, "Manufacturing 14.5% of GDP (2025); high-tech 3.8% of manufactured exports (2024)")[0] == 14.5


def test_regulatory_quality_negative():
    assert v(37, "WGI regulatory quality score -1.31 (2025)")[0] == -1.31


def test_not_found_has_no_value():
    assert v(14, "", "NOT-FOUND") is None
