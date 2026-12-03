from tools.status import classify, country_status
from tools.rows import NOT_FOUND_NOTE, IN_SCOPE


def test_classify_all_states():
    assert classify("0.18% of GDP (2019)", "", "https://x") == "VERIFIED"
    assert classify("None (2026)", "No Startup Act", "https://x") == "ABSENT"
    assert classify("", "No data: WB series empty for all years", "https://api") == "NO-SERIES"
    assert classify("", NOT_FOUND_NOTE, "") == "NOT-FOUND"
    assert classify("", "", "") == "OPEN"
    assert classify("Some value", "", "") == "UNSOURCED"
    assert classify("", "No data: missing url", "") == "OPEN"
    assert classify(None, None, None) == "OPEN"


def test_country_status_covers_scope_only():
    cells = {r: ("", "", "") for r in range(5, 53)}
    cells[5] = ("0.2% (2019)", "", "https://x")
    st = country_status(cells)
    assert set(st) == set(IN_SCOPE)
    assert st[5] == "VERIFIED" and st[6] == "OPEN"


def test_integral_float_cell_reads_as_int_text():
    from tools.status import _s
    assert _s(2021.0) == "2021"
    assert _s(0.27) == "0.27"
    assert _s(None) == ""
