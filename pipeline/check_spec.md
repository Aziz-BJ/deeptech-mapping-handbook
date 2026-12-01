# Source fetch-check instructions (fetcher role — NO verdicts)

You are a fetcher. For each assigned row in the research file, re-open the cited URL with WebFetch and report what the page actually contains. You do NOT judge whether a claim is supported — just report facts about the page.

For each row line (lines starting with `R<number> |`), take the source URL (Table 1: the 4th field; Table 2: the `SOURCE:` field, and ALSO the website field if different) and record:

```
R<row> | URL: <url>
  RESOLVES: yes | no (<error>) | redirected-to <url>
  PAGE IS: <one line: site/org name + page title, e.g. "Africa: The Big Deal — Uganda 2025 funding article">
  OFF-TOPIC/SPAM: no | YES (<what it shows, e.g. casino, parked domain, unrelated company>)
  CLAIM KEYS: <the specific numbers/names in the row's finding, e.g. "0.44%; 2023">
  PASSAGE: "<verbatim text from the page containing the claim keys, ≤40 words>"  — or NONE FOUND
  FETCH NOTE: <optional: JS-rendered, paywalled, PDF, blocked, etc.>
```

For a WEBSITE (Table 2) also report:
```
  WEBSITE: <url> | RESOLVES: yes/no | ORG ON PAGE: <name shown on the site> | COUNTRY SIGNAL: <any country mention>
```

Rules:
- Use the WebFetch prompt to ask for verbatim sentences containing the claim keys; copy text exactly, don't paraphrase.
- If WebFetch fails, retry once; then note it and move on. Do not use other sources to "fix" a row — just report.
- If the same URL serves many rows, fetch once and extract passages for all of them.
- Write all results to the output file named in your task. Return a 3-line summary (count checked, count unreachable, any spam/hijacked domains).
