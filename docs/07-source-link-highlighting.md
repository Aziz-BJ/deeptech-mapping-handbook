# 07 — Source-link highlighting (optional polish)

Table 1 source URLs (column F) can be upgraded so that clicking one **scrolls to
and highlights the exact figure** on the source page, using the browser
**text-fragment** feature.

## How

Append `#:~:text=<url-encoded phrase>` to the URL.

```
https://…/supercomputer-toubkal/#:~:text=Toubkal
https://…/patents/#:~:text=644
https://…/morocco-trains-11-000-engineers-a-year#:~:text=engineers%20a%20year
```

Encoding rules:
- Spaces → `%20`.
- A **comma inside the phrase must be `%2C`** — a bare comma is the text-fragment
  range separator and will break the anchor.
- Matching is case-insensitive.

## Choose the anchor well

- Anchor on the **most distinctive verbatim token**: a number (`644`) or a proper
  noun (`Toubkal`) is far more reliable than a paraphrased sentence.
- Verify the exact on-page wording first **where you can**. Note that many of
  these sites don't return readable text to automated fetchers, so in practice
  you anchor on the number/name you're confident is printed verbatim.

## Where it works / doesn't

- **Works:** static HTML articles and pages.
- **Won't highlight (leave as a plain URL):** PDFs, and JS-rendered / dynamic
  pages — World Bank data portal, Statista, SCImago, StartupBlink, Tracxn, most
  dashboards. Roughly half of typical sources fall here.
- **Degrades gracefully:** if the phrase isn't found (page reworded, or it's a
  dynamic page), the link simply opens the page top. It never breaks.

## Verdict

Nice-to-have, meaningfully more effort per link, partial coverage. Do it for a
country's headline indicators if you want the polish; skip it if you're focused
on breadth. Not required for a country to count as "done."
