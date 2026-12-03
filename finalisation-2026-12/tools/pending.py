"""Virtual sheet state: current cells + verified pending updates, and Phase 2 work lists."""
import glob
import json
import os
import sys

from tools.status import open_rows


def apply_updates(cells, updates):
    out = dict(cells)
    for row, e in updates.items():
        out[int(row)] = (e.get("finding") or "", e.get("note") or "", e.get("source") or "")
    return out


def work_list(cells, rework=()):
    return sorted(set(open_rows(cells)) | {int(r) for r in rework})


def load_rework(folder):
    merged = {}
    for p in sorted(glob.glob(os.path.join(folder, "*_rework.json"))):
        with open(p, encoding="utf-8") as fh:
            for slug, rows in json.load(fh).items():
                merged.setdefault(slug, set()).update(int(r) for r in rows)
    return merged


def main(current_json, updates_dir, rework_dir, out_json):
    with open(current_json, encoding="utf-8") as fh:
        current = json.load(fh)
    rework = load_rework(rework_dir)
    result = {}
    for slug, info in current.items():
        cells = {r: ("", "", "") for r in range(5, 53)}
        cells.update({int(k): tuple(v) for k, v in info["rows"].items()})
        path = os.path.join(updates_dir, f"{slug}.json")
        upd = {}
        if os.path.exists(path):
            with open(path, encoding="utf-8") as fh:
                upd = json.load(fh)["rows"]
        virt = apply_updates(cells, upd)
        done = {int(r) for r in upd}
        result[slug] = work_list(virt, set(rework.get(slug, ())) - done)
    with open(out_json, "w", encoding="utf-8") as fh:
        json.dump(result, fh, indent=0)
    order = sorted(result.items(), key=lambda kv: (-len(kv[1]), kv[0]))
    for slug, rows in order:
        print(f"{len(rows):3d} {slug:18s} {rows}")
    print("TOTAL", sum(len(v) for v in result.values()))


if __name__ == "__main__":
    main(*sys.argv[1:5])
