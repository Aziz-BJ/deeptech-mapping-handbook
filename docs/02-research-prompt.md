# 02 — Research prompt (run this before the sheet)

This is the exact brief that produced the good country research. Run it per
country (or a pair). If a person is doing the research, treat it as your own
checklist. If an agent is doing it, paste it as the task and have the agent
**write a markdown file** named `research_<country>.md`.

The three non-negotiables that drive quality: (1) every quantitative figure has
a **real source URL**, (2) **blank beats guess**, (3) label **cumulative vs
annual** and flag **dated** figures.

---

## Prompt template

> Research the DEEP TECH / science-and-technology innovation ecosystem of
> **<COUNTRY>** for a mapping spreadsheet. <ONE LINE OF CONTEXT — e.g. "small,
> upper-middle-income, sparsely populated" / "large, less-developed market" />.
> PRIORITIZE RELIABLE, RECENT, WELL-SOURCED facts over completeness. It is far
> better to leave a data point blank than to guess or include an unverified
> number. Never invent statistics, URLs, or organization names. Every
> quantitative figure must have a real source URL.
>
> Produce three sections.
>
> **TABLE 1 — Ecosystem snapshot indicators.** Provide a value ONLY where you
> find a reliable source; skip any you can't verify. Organized under:
> - Research & Development: R&D expenditure as % of GDP; number of STEM
>   universities; recent scientific publications (annual count if possible, else
>   cite SCImago cumulative and LABEL it cumulative); number of research centers;
>   researchers per million inhabitants; university research focus areas; number
>   of patents; research commercialization.
> - Talent & Human Capital: annual STEM graduates; annual PhD graduates;
>   engineers and scientists; DeepTech talent pool; brain drain; university
>   clubs/student innovation; gender balance; diaspora engagement.
> - Funding: business angel networks; DeepTech investors; total annual startup
>   funding (cite a year); grants availability; corporate funding/contracts.
> - Startups & Output: number of DeepTech startups/exits; notable startups;
>   sectors of activity.
> - Infrastructure: tech parks/labs; hubs; connectivity/internet penetration;
>   compute/HPC.
> - Regulation & Policy: startup act / innovation policy status; relevant
>   ministries/agencies; IP office; national strategy.
> - Market: key industries; domestic market size/demand drivers.
> - Ecosystem Support: accelerators; incubators; donor programs; ecosystem index
>   rankings (e.g. StartupBlink rank).
> For each: a short finding (<12 words), a short note (<10 words), and a source URL.
>
> **TABLE 2 — Actor map.** List real, verifiable organizations under these bands
> (a few solid entries each beats many weak ones):
> Government/Policy bodies · Universities (top STEM) · Research institutes ·
> Notable startups (with sector) · Investors / VC / angel networks · Incubators /
> accelerators / innovation hubs · Business support orgs · Development partners
> (World Bank, GIZ, EU, AfDB, UNDP…) · Ecosystem data source (e.g. StartupBlink).
> For each actor: name; type/category; primary sector; one-line description
> (<8 words); official website URL; one short note (e.g. a key stat). Leave the
> website blank if you can't verify the real official URL. DO NOT include contact
> emails.
>
> **TABLE 3 — Preliminary reading** (one to two sentences each): overall
> maturity; key strengths; main gaps; most promising areas; ecosystem model;
> preliminary classification (nascent / emerging / early-growth …); what to
> investigate next.
>
> Do web searches to verify. Write your final output as clean MARKDOWN to
> `research_<COUNTRY>.md` with clear table headings and every source URL inline.
> Append a short "data gaps (deliberately left blank)" list at the end. Keep it
> concise. Confirm the file path in your final message.

---

## Running it well

- **One or two countries per pass.** Pairs are fine; more dilutes the depth.
- **Prefer primary and reputable secondary sources.** Good repeat sources across
  countries: World Bank / UNESCO UIS (R&D %, researchers/million, internet
  penetration), SCImago (publications — usually **cumulative**), WIPO GII,
  StartupBlink (ecosystem rank + rough startup count), Partech/Briter/The Big
  Deal (funding), national ministry / IP-office / university sites (actors),
  TechCrunch/Disrupt Africa/regional outlets (deals). See the "Initial
  Resources" workbook tab for the curated starter list.
- **Cross-check the pipeline traps:** SCImago "Documents" are cumulative since
  1996, not annual — always label them. R&D % and researchers/million are often
  several years old — add the year and flag if dated.
- The **example** files in `examples/` are the standard to match. Note how they
  leave cells blank and explicitly say why.
