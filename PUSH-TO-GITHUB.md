# Publishing this to GitHub

This folder is a ready-to-commit repo. From a terminal, inside this folder:

```bash
git init
git add .
git commit -m "DeepTech mapping contributor handbook"

# then create an empty repo on github.com (no README/license) and:
git branch -M main
git remote add origin https://github.com/<you>/deeptech-mapping-handbook.git
git push -u origin main
```

Or with the GitHub CLI (`gh`), which creates the remote for you:

```bash
gh repo create deeptech-mapping-handbook --private --source=. --remote=origin --push
```

## Before you make it public
- The workbook Google Sheet ID appears in `README.md`. If the sheet is private,
  remove or redact it, or keep the repo **private**.
- The `examples/` research files contain only public, sourced facts and no
  personal data — safe to include.
- Double-check no contact emails are anywhere in the repo.
