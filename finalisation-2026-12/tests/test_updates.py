from tools.updates import validate_entry, validate_t3, merge, new_file
from tools.rows import NOT_FOUND_NOTE


def ok(**kw):
    e = {"row": 5, "status": "VERIFIED", "finding": "0.18% of GDP (2019)",
         "note": "Below SSA avg", "source": "https://api.worldbank.org/x",
         "year": 2019, "value": 0.18, "unit": "% GDP", "basis": "phase1",
         "quote": "2019: 0.17752"}
    e.update(kw)
    return e


def test_valid_entries_pass():
    assert validate_entry(ok()) == []
    assert validate_entry(ok(row=38, status="ABSENT", finding="None (2026)",
                             year=None, value=None, unit=None)) == []
    assert validate_entry(ok(status="NO-SERIES", finding="",
                             note="No data: WB series empty for all years",
                             year=None, value=None)) == []
    assert validate_entry(ok(row=21, status="NOT-FOUND", finding="", source="",
                             note=NOT_FOUND_NOTE, year=None, value=None,
                             quote="")) == []


def test_rule_violations_caught():
    assert validate_entry(ok(row=10))                     # out of scope
    assert validate_entry(ok(year=None))                  # numeric needs year
    assert validate_entry(ok(source="https://en.wikipedia.org/wiki/X"))
    assert validate_entry(ok(finding="-0.6 (2023)"))      # formula lead
    assert validate_entry(ok(note="a\tb"))                # tab inside
    assert validate_entry(ok(status="ABSENT"))            # ABSENT needs 'None'
    assert validate_entry(ok(finding="None (2026)"))      # 'None' must be ABSENT
    assert validate_entry(ok(status="NOT-FOUND"))         # finding must be blank
    assert validate_entry(ok(finding=" ".join(["w"] * 20)))  # too long


def test_t3_and_merge():
    assert validate_t3({"106": "Nascent."}) == []
    assert validate_t3({"99": "x"})
    data = new_file("malawi")
    merge(data, ok())
    merge(data, ok(finding="0.20% of GDP (2021)", year=2021))
    assert data["rows"]["5"]["year"] == 2021
