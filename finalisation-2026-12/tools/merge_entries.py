"""Merge verifier entry lists (work/phase1/*_entries.json) into updates/<slug>.json."""
import glob
import json
import os
import sys

from tools import updates as U


def merge_all(entry_files, updates_dir):
    counts = {}
    for path in entry_files:
        with open(path, encoding="utf-8") as fh:
            entries = json.load(fh)
        for e in entries:
            slug = e["slug"]
            target = os.path.join(updates_dir, f"{slug}.json")
            data = U.load(target) if os.path.exists(target) else U.new_file(slug)
            entry = {k: v for k, v in e.items() if k != "slug"}
            U.merge(data, entry)
            U.save(target, data)
            counts[slug] = counts.get(slug, 0) + 1
    return counts


if __name__ == "__main__":
    files = sorted(glob.glob(sys.argv[1]))
    c = merge_all(files, sys.argv[2])
    print(len(files), "files;", sum(c.values()), "entries merged into", len(c), "countries")
