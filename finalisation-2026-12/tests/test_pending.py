from tools.pending import apply_updates, work_list
from tools.rows import NOT_FOUND_NOTE


def test_apply_and_work_list():
    cells = {r: ("", "", "") for r in range(5, 53)}
    cells[23] = ("$67M cumulative", "", "https://x")
    upd = {5: {"finding": "0.2% (2019)", "note": "", "source": "https://w"},
           6: {"finding": "", "note": NOT_FOUND_NOTE, "source": ""}}
    virt = apply_updates(cells, upd)
    assert virt[5] == ("0.2% (2019)", "", "https://w") and cells[5] == ("", "", "")
    wl = work_list(virt, rework=[23])
    assert 5 not in wl and 6 not in wl
    assert 23 in wl and 7 in wl and wl == sorted(wl)


def test_rework_row_dropped_once_updated(tmp_path):
    import json
    from tools.pending import main
    cur = {"x": {"iso3": "XXX", "tab": "X", "rows": {str(r): ["v", "", "https://s"] for r in range(5, 53)}}}
    (tmp_path / "cur.json").write_text(json.dumps(cur))
    (tmp_path / "upd").mkdir(); (tmp_path / "rw").mkdir()
    (tmp_path / "rw" / "g_rework.json").write_text(json.dumps({"x": [23, 14]}))
    (tmp_path / "upd" / "x.json").write_text(json.dumps({"slug": "x", "t3": {}, "rows": {"23": {"row": 23, "finding": "None above US$100k (2025)", "note": "", "source": "https://b"}}}))
    out = tmp_path / "wl.json"
    main(str(tmp_path / "cur.json"), str(tmp_path / "upd"), str(tmp_path / "rw"), str(out))
    assert json.loads(out.read_text())["x"] == [14]
