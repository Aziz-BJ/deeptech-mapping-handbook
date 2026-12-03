from tools import rows


def test_scope_partitions_table1():
    assert len(rows.IN_SCOPE) == 40
    assert set(rows.IN_SCOPE).isdisjoint(rows.OUT_OF_SCOPE)
    assert set(rows.IN_SCOPE) | set(rows.OUT_OF_SCOPE) == set(range(5, 53))


def test_numeric_rows_are_in_scope():
    assert set(rows.NUMERIC) <= set(rows.IN_SCOPE)


def test_countries_unique():
    assert len(rows.COUNTRIES) == 54
    assert len({c[1] for c in rows.COUNTRIES}) == 54
    assert len({c[2] for c in rows.COUNTRIES}) == 54
    assert rows.by_slug("drc")[2] == "COD"
