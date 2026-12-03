"""Compose synthetic-paste blocks for Table 1 (D:F) and Table 3 (C)."""


def _cells(e):
    return (e.get("finding") or "", e.get("note") or "", e.get("source") or "")


def compose_patches(current, updates):
    """current: {row: (f, n, s)}; updates: {row: entry}. Returns [(start_row, tsv)]."""
    changed = {}
    for row, e in updates.items():
        row = int(row)
        new = _cells(e)
        if tuple(current.get(row, ("", "", ""))) != new:
            changed[row] = new
    patches, run = [], []
    for row in sorted(changed):
        if run and row != run[-1] + 1:
            patches.append(_emit(run, changed))
            run = []
        run.append(row)
    if run:
        patches.append(_emit(run, changed))
    return patches


def _emit(run, changed):
    return (run[0], "\n".join("\t".join(changed[r]) for r in run))


def t3_patches(t3, current_t3):
    """t3: {"106": text}; current_t3: {106: text}. One single-cell paste per change."""
    out = []
    for k, v in sorted(t3.items(), key=lambda kv: int(kv[0])):
        if (current_t3.get(int(k)) or "").strip() != v.strip():
            out.append((int(k), v))
    return out


def read_t3(ws):
    return {r: ("" if ws.cell(r, 3).value is None else str(ws.cell(r, 3).value))
            for r in range(101, 108)}
