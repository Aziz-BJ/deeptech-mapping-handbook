# Working with this repo

> This repo is already live at **`Aziz-BJ/deeptech-mapping-handbook`** (Private).
> The original "how to create and push it" instructions are no longer needed —
> what follows is how to work with it now.

## Get a local copy

```bash
git clone https://github.com/Aziz-BJ/deeptech-mapping-handbook.git
cd deeptech-mapping-handbook
```

(Private repo — you need to be added as a collaborator first: **Settings →
Collaborators → Add people**.)

## Make a change

```bash
git checkout -b update-<what>
# edit files
git add .
git commit -m "Describe the change"
git push -u origin update-<what>
```

Then open a pull request on GitHub. Small doc fixes can go straight to `main` if
your team prefers; anything that changes the **method** (docs/) or the
**cross-check gate** (moe/) is worth a review.

You can also edit any file directly in the GitHub web UI (pencil icon) — fine for
typos and progress-log updates.

## Keep these in sync when you change the method

If you add a feature or change the process, update the files that *describe* it,
not just the file that implements it:

- `README.md` — repo structure + the "two ways to run this" section
- `CHECKLIST.md` — if you add or remove a required step
- `CONTRIBUTING.md` — the progress log and definition of done
- `docs/01-methodology.md` — if the phase order changes
- `moe/00-architecture.md` — if you add, remove or re-scope an expert

## Before making the repo public

- The workbook Google Sheet ID appears in `README.md`. Remove or redact it, or
  keep the repo private.
- `examples/` and `moe/demo/` contain only public, sourced facts and no personal
  data — safe to include.
- Confirm no contact emails anywhere (`grep -ri "@" --include="*.md" .`).
