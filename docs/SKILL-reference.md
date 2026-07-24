---
name: deeptech-ecosystem-mapping
description: >-
  Map a country's DeepTech ecosystem into the "DeepTech Ecosystem Mapping
  Project – Intern Brief" Google Sheet. Use when asked to add, build, or fill a
  country tab — Table 1 (country snapshot / KPIs), Table 2 (ecosystem actor
  map), Table 3 (country mini-analysis) — for African or other countries.
  Triggers: "fill the <country> tab", "map <country>'s deeptech ecosystem",
  "add <country> to the mapping sheet", "do the same for <country>", "duplicate
  the template for <country>". Covers duplicating the template tab, positioning
  it with the other countries, researching actors and indicators, the exact
  row-by-row table structure, picking Sector/Focus Area dropdown values, adding
  source links, and the browser data-entry mechanics.
---

# DeepTech Ecosystem Mapping

Fill country tabs in the shared Google Sheet "DeepTech Ecosystem Mapping Project
– Intern Brief" with a consistent, well-sourced ecosystem map. Each country tab
is a duplicate of the template and holds three stacked tables. This skill gives
the exact structure (every row), the data rules, and the reliable way to enter
data through the browser.

Sheet id: `1ZjOmeWyPT711nFa1mVokLlozcVDZvvJsXeIKkUckzAk`
(`https://docs.google.com/spreadsheets/d/<id>/edit`). The example country baked
into the template is **Ethiopia** — it is illustrative sample data, not a real
tab, and every duplicated country must overwrite it entirely.

## When to use
- The user wants a new or existing country tab filled (e.g. "do Rwanda next").
- The user references the mapping sheet / intern brief / country template.

## Prerequisites
- The **Claude for Chrome** extension must be connected and signed into the same
  Google account that can edit the sheet. Drive the sheet through the Chrome MCP
  (`mcp__claude-in-chrome__*`); Safari/desktop screenshots are read-only.
  - If the browser session dropped, `list_connected_browsers` then
    `select_browser` with the local deviceId re-attaches without re-pairing.
- Confirm with the user before **creating new tabs** (it modifies a shared file).
  Never delete tabs or data.

## Workbook tab inventory (left → right)
Non-country tabs bracket the country block; keep the countries grouped together
and always add new ones at the **end** of that block:

1. I. General presentation
2. II. Initial Resources
3. (1) Criteria & Indicators Framework  *(= Deliverable 1)*
4. (3) Country Template To Duplicate  *(the source template; do not edit)*
5. (2) Country Workplan Sheet  *(= Deliverable 2)*
6. Interns Work
7. **Country tabs** — currently: South Africa, Egypt, Kenya, Nigeria, Senegal,
   Côte d'Ivoire, Ghana, Tunisia, Algeria, Somalia, Rwanda
8. Deliverable 3 – Country Clusters
9. Deliverable 4 – Recommendations
10. Deliverable 5 – Final Report & Infographics
11. Deliverable 6 – Donor Mapping (Optional)
12. [Country Template]  *(bracketed spare/hidden template at the far right)*

**Countries covered so far (11):** South Africa, Egypt, Kenya, Nigeria, Senegal,
Côte d'Ivoire, Ghana, Tunisia, Algeria, Somalia, Rwanda. Ethiopia exists only as
the template example. Reasonable next candidates (highest deeptech relevance
first): Morocco, Ethiopia (as a real tab), Uganda, Mauritius, Tanzania, Namibia,
Cameroon, Zimbabwe, DRC, Botswana.

## Sheet structure (per country tab) — exact rows
Column A is a narrow spacer. Content lives in B–I. Row numbers are stable across
every country tab because each is a duplicate of the template.

### Titles / headers to overwrite (they still say the example country)
- **B1** — banner "Counntry Analysis: <country>" (note the original typo
  "Counntry"; keep or fix consistently — existing tabs keep it). Overflows right.
- **B3** — "(1) Country Snapshot Template — Example: <country>" (Table 1 title).
- **B54** — "(2) Country Snapshot Template — Example: <country>" (Table 2 title).
- **B98** — "(3) Country Mini Analysis Following the Mapping" (Table 3 title;
  usually needs no country edit).
- **C100** — Table 3 reading header "<country> — Preliminary Reading".
- The example **country flag** next to B1 is a **floating image**, not cell
  text. Click it (handles appear) and press Delete to remove it.

### Table 1 — Country Snapshot (header row 4; data rows 5–52)
Columns: `B Category | C Indicator / KPI | D Data / Finding | E Notes /
Interpretation | F Sources`. Fill **D, E, F**; leave B (merged red band) and C
(indicator name) alone. Bands and their exact indicators:

**Research & Development (5–12)**
5 R&D expenditure as % of GDP · 6 Number of STEM universities · 7 Recent
scientific publications · 8 Number of research centers · 9 Researchers per
million inhabitants · 10 University research focus areas · 11 Number of patents ·
12 Research commercialization

**Talent & Human Capital (13–20)**
13 Annual STEM graduates · 14 Annual PhD graduates · 15 Engineers and scientists ·
16 DeepTech talent pool · 17 Brain drain · 18 University clubs / student
innovation · 19 Gender balance · 20 Diaspora engagement

**Funding (21–25)**
21 Business angel networks · 22 DeepTech investors · 23 Total annual startup
funding · 24 Grants availability · 25 Corporate funding / contracts

**Startups & Innovation Output (26–30)**
26 Number of DeepTech exits · 27 Percentage / number of active DeepTech startups ·
28 Survival rate · 29 Founder background · 30 Size and maturity of DeepTech
(sector / ventures)

**Infrastructure & Technology (31–36)**
31 Tech parks / labs · 32 Technology adoption · 33 Hubs · 34 HPC / AI compute
availability · 35 Manufacturers / industrial base · 36 DeepTech adoption /
openness to innovation

**Regulation & Policy (37–42)**
37 Ease of doing business · 38 Startup Act / startup regulation · 39 Government
support programs · 40 IP protection · 41 National strategy · 42 Ministry in charge

**Market & Industry (43–46)**
43 Key industries · 44 Corporate innovation · 45 Public-private partnerships ·
46 Industry demand for DeepTech

**Ecosystem Support (47–52)**
47 DeepTech programs · 48 Events · 49 Accelerator programs · 50 Incubators / hubs ·
51 Mentorship / expert networks · 52 Donor / development support

### Table 2 — Actor Map (title row 54; header row 56; data rows 57–96)
Columns: `B Actor Type | C Name | D Category | E Sector / Focus Area (dropdown) |
F Description | G Website | H General Contact (email) | I Notes`. Fill C–G and I;
leave B (band label) alone and leave **H blank** (see rules). Actor-type bands
and their rows (with the template's Ethiopia examples for shape):

- **Government / Policy Actor → 57–62** (e.g. Ministry of Innovation and
  Technology; Digital Ethiopia 2025)
- **Universities → 63–68** (e.g. Addis Ababa University; ASTU)
- **Research Institutes → 69–74** (e.g. ILRI; Armauer Hansen Research Institute)
- **Startups → 75–80** (e.g. Kubik — climate-tech/materials; iCog Labs — AI)
- **Investors → 81–86** (e.g. Renew Capital — VC; Addis Ababa Angels Network)
- **Incubator / Infrastructure / Accelerator → 87–92** (e.g. iceaddis;
  Innobiz-K; ICT Park Addis Ababa)
- **Business Support Organization → 93** (e.g. Addis Ababa Chamber of Commerce
  Business Innovation Center)
- **Development Partner → 94** (e.g. JICA / Project NINJA)
- **Development Partner / Ecosystem → 95** (e.g. BIC Ethiopia / BIC Africa)
- **Ecosystem Data Source → 96** (e.g. ANDE Ethiopia ecosystem mapping)

Each band usually has 1–6 slots; fill the ones you have real actors for and
**clear the unused example rows** (do not leave Ethiopia data behind).

#### Sector / Focus Area — allowed dropdown values (column E)
Type the exact text; it commits to the dropdown. Use ONLY these:
AI & Machine Learning · IoT & Big Data · Robotics & Automation · Software &
Digital Infrastructure · Digital Transformation & Digital Economy · Innovation
Policy & Ecosystem Support · Science-Based Innovation · Engineering & Applied
Technology · Agriculture & Food Systems · Biotech & Biomedical Research ·
HealthTech & Diagnostics · Circular Economy · Climate Tech & Low-Carbon
Materials · Hardware & Industrial Technology.

### Table 3 — Country Mini-Analysis (title row 98; header row 100; rows 101–107)
Header row 100: `B Analysis Area | C:E (merged) "<country> — Preliminary
Reading"`. Column B holds fixed analysis areas; write the reading as prose in the
merged **C:E** cell of each row (numbers optional, qualitative is expected):

101 Overall DeepTech maturity · 102 Key strengths · 103 Main gaps · 104 Most
promising DeepTech (areas) · 105 Ecosystem model · 106 Preliminary
classification · 107 What to investigate next

## Workflow
1. **Locate or create the tab.** Use the all-sheets menu (≡ bottom-left) to list
   tabs in true order. If the country tab exists, open it and check whether it
   still holds the Ethiopia example. If it doesn't exist, right-click
   "(3) Country Template To Duplicate" → **Duplicate**, then double-click the new
   tab and rename it to the country (Cmd+A, type, Return). Duplicating preserves
   the Sector dropdowns and formatting — never rebuild by hand.
   - Country tabs can render blank for ~1–2 s on first open; wait before
     concluding a tab is empty.
2. **Position the new tab at the end of the country block.** A duplicate lands
   right after the template — the wrong place. Move it past the non-country tabs
   ("(2) Country Workplan Sheet", "Interns Work") and all existing countries so
   it sits **after the last country**, before the Deliverables. Right-click the
   tab → **Move right** repeatedly (see the positioning notes below). Confirm the
   final order in the ≡ all-sheets menu.
3. **Fix the titles and flag.** Overwrite B1, B3, B54, C100; delete the floating
   flag image.
4. **Research** the ecosystem (WebSearch + official sites). Per actor type gather
   real organisations with: name, short category, best-fit Sector value, a
   one-line description, an official URL, and a short note. Verify shaky URLs.
5. **Fill Table 1, Table 2, Table 3** using the exact rows above.
6. **Verify** dropdowns, links, intended blanks, and that no Ethiopia data
   remains; confirm the template tab is untouched.

## Data-entry mechanics (canvas-rendered Google Sheets)
The grid is a canvas, so treat it like pixels + keyboard, not DOM:

- **Select the start cell via the Name box** (top-left). Clicking it does NOT
  auto-select its contents, so a typed ref gets *appended* (`C9`+`C57`→`C9C57`).
  Always **triple-click the Name box first** (or Cmd+A) to clear, then type the
  ref + Enter.
- **Enter a row as discrete steps:** type C, `Tab`, type D, `Tab`, … then
  `Enter` — Enter returns to the start column on the next row. Batch a whole
  band in one `browser_batch` of type/Tab/Enter actions, then screenshot.
- **Do NOT** rely on one `type` call with embedded `\t`/`\n` (only the first cell
  takes) or on clipboard paste (unreliable here; can inject stray content).
- **Beware autocomplete.** Sheets auto-completes a cell from other values in the
  same column; typing a value that is a *prefix* of an existing one silently
  extends it ("Very few" → "Very few formal centres"; "Startup" → "Startup
  (acquired)"). To force exact text, type it then press **Delete** (drops the
  highlighted suffix) before Tab/Enter — or pick a non-prefix wording.
- **Blank cells must be cleared, not skipped.** Tabbing past a cell leaves the
  Ethiopia value. For the General Contact column (always blank) and any
  intentionally-empty cell or unused band row, press **Delete** during the run,
  or range-select + Delete. The type→Tab→…→Delete→Tab→…→Enter pattern still
  returns to the start column.
- **Scrolling:** the mouse wheel often does NOT scroll this canvas. Click a grid
  cell first, then use **PageDown / PageUp** (or the Name box) to move the
  viewport. Each screenshot shows ~16–18 rows.
- **Window resizes change all coordinates.** The tab strip sits near the bottom
  (~y=787–811 depending on window height); re-screenshot to re-locate after any
  resize before clicking tabs or menu items.

## Tab positioning (right-click → Move right) — the reliable way
Moving a tab across the whole strip is ~11 single "Move right" steps and is the
most error-prone part. Rules that make it work:

- Put the **right-click and the "Move right" click in the SAME `browser_batch`**.
  If split across batches the menu closes and the second click hits the grid.
- The context menu opens **above** the tab; "Move right" is roughly at
  `(tab_x + 10, tab_y − 74)`. When the tab is near the right edge the menu opens
  leftward — right-click first, screenshot to read the menu, then click.
- After each move the tab stays active and the strip auto-scrolls, so the tab's
  x shifts; **re-read its position from each screenshot** rather than reusing the
  old x. Do not assume — a stale x lands on a *neighbouring* tab and silently
  moves the wrong sheet.
- If a move appears not to apply, or a link-edit popup ("Replace URL with its
  title?") appears from a stray grid click, press **Escape** and retry from a
  fresh right-click.
- Verify final order in the ≡ all-sheets menu (authoritative), not just the
  scrolling strip.

## Data-quality rules
- **Accuracy over completeness.** Prefer data from ~the last 12 months, but a
  slightly older figure that's still broadly accurate beats a blank. If a value
  is missing, unverifiable, or likely stale-and-wrong, **leave the cell blank** —
  never invent or guess a statistic.
- **Table 1 leans qualitative.** Hard indicators (R&D % of GDP, researchers per
  million, publication/patent counts) lag 2–3 years at source, so many numeric
  cells are best left blank or expressed qualitatively ("strong / emerging /
  limited"). Fill what's current: recent funding, new policies/startup acts,
  fresh ecosystem-report reads.
- **Sources / Website columns = the link you actually used.** Prefer the
  organisation's official site; otherwise a reputable report/article.
- **General Contact (email).** Two conventions exist in this workbook: the
  Criteria Framework says "use only publicly available emails; if none is found
  write **'To verify'** or **'Use contact form'** — never invent an email." The
  existing country tabs instead **left the cell blank**. Either is acceptable;
  the hard rule is **never fabricate an address**. Match whatever the rest of the
  sheet is doing at the time.
- Match the existing tabs' tone: concise, neutral, roughly one line per cell.
  (Keep notes at consistent depth across countries — don't let later tabs drift
  terser than earlier ones unless the user asks for brevity.)

## Actor-selection checklist (Table 2)
Aim for a representative spread per band:
- **Government/Policy:** lead digital/ICT ministry, science/innovation agency or
  fund, tech-transfer or standards body, the national startup act / digital
  strategy, research-funding ministry.
- **Universities:** flagship national university + top science/engineering +
  strong private/ICT university + a couple of regional/research universities.
- **Research Institutes:** national R&D council, biomedical institute, ag/food
  research body, space/nuclear/electronics institute as relevant.
- **Startups:** genuine deep-tech first (AI, hardware, space, biotech, climate,
  agritech with real tech); include 1–2 flagship scale-ups for context.
- **Investors:** local + pan-African VCs active in the country; note any
  deeptech/climate/gender focus.
- **Incubators/Infrastructure:** flagship hub/accelerator, a hardware makerspace,
  a science/tech park, university incubators, a climate-tech incubator.
- **Business Support / Development Partner / Ecosystem / Data Source:** an
  industry association; a development bank/foundation/DFI; a hub network or
  ecosystem builder; a startup-data/research provider.

## Verification step
Before finishing a tab: spot-check that Sector cells show valid dropdown chips,
Website cells contain working-looking links, no row still holds Ethiopia example
data, intentionally-blank cells are blank (not guesses), the four title cells
(B1/B3/B54/C100) name the right country, the flag image is gone, and the tab sits
at the end of the country block in the ≡ menu.

---

# Project context & methodology (from the non-country tabs)

This is the "why" behind the country tabs, transcribed from the workbook's own
instruction tabs. Read it once so the tabs you fill match the project's intent.

## The project (tab "I. General presentation")
Goal: "develop a comprehensive understanding of how DeepTech ecosystems are
structured and evolve across African countries." Five objectives:
1. **Assess the level of DeepTech advancement** across countries (e.g. South
   Africa = highly advanced; Egypt = advanced, government-driven; Nigeria =
   strong startup scene but limited DeepTech specialization).
2. **Build a DeepTech Readiness Index** (optional but encouraged) — a weighted
   index answering "how ready is this country to produce and scale DeepTech?"
   Example weights floated: Research ~20%, Funding ~30%, etc.
3. **Map the ecosystem** — the per-country CRM of actors (Table 2). *Core work.*
4. **Identify clusters/typologies** — e.g. Cluster 1 Government-driven (Egypt,
   South Africa), Cluster 2 Market-driven (Nigeria, Kenya), Cluster 3 Emerging
   (limited research + funding). Clusters may also be by region, maturity, or
   dominant industry.
5. **Develop insights, trajectories & recommendations** — gaps, opportunities,
   how to strengthen research-to-market links, funding, and startup growth.

**Methodology / timeline (6 deliverables, ~12–14 weeks total):**
- Step 1 Research & theory → **Deliverable 1: Criteria & Indicators Framework** (2 wk)
- Step 2 Data collection & mapping → **Deliverable 2: Country CRM Database** (6 wk)
- Step 3 Clustering → **Deliverable 3: Country Clusters** (1 wk)
- Step 4 Recommendations → **Deliverable 4: Recommendations** (1 wk)
- Step 5 Final output → **Deliverable 5: Final Report & Infographics** (1 wk)
- **Deliverable 6: Donor Mapping** (optional, 2 wk)

The four Deliverable tabs (3–6) are **currently empty** output placeholders.

## Scope & assignments (tab "(2) Country Workplan Sheet")
A master tracker of **all African countries by region** with columns:
`# | Region | Country | Priority Level | Depth | Assigned To | Week | Status`,
each a dropdown. Values seen: Priority = High / Medium / Low; Depth = Deep dive /
Standard / Light scan; Assigned To = **Aziz** or **Aicha** (the two interns);
Status = Not started / Done (and In progress).

Cadence stated: **~6 countries/week total (3 per intern), ~30 countries in ~10
weeks**; countries with little DeepTech activity can be done faster. Per country
the expected output is exactly the three tables plus priority champions and a
short maturity/strengths/gaps/classification analysis.

**Caveat:** the tracker's Status column lags reality — e.g. Rwanda still shows
"Not started" and Somalia is blank although both tabs are fully built; Morocco
and Ethiopia show "Done/Aziz" although no Morocco tab exists and Ethiopia is only
the template example. Trust the actual tabs / the ≡ menu over this tracker.

## Indicator definitions & data types (tab "(1) Criteria & Indicators Framework")
This tab is the canonical definition source for every Table 1 indicator, as
`Category | Indicator/KPI | Data Type | Definition / What to Collect | Purpose`.
The **Data Type** tells you whether to expect a number or prose:
- **Numerical:** R&D % of GDP; STEM universities; scientific publications;
  research centers; researchers per million; patents; STEM graduates; PhD
  graduates; total annual startup funding; DeepTech exits.
- **Numerical/Mixed or Numerical/Qualitative:** engineers & scientists; gender
  balance; business angel networks; % active DeepTech startups; survival rate;
  tech parks/labs; hubs; accelerators; incubators; ease of doing business.
- **Qualitative or Qualitative/Mixed (expect prose):** university research focus;
  research commercialization; DeepTech talent pool; brain drain; university
  clubs; diaspora engagement; DeepTech investors; grants; corporate funding;
  founder background; size/maturity; technology adoption; HPC/AI compute;
  manufacturers/industrial base; DeepTech openness; Startup Act; government
  programs; IP protection; national strategy; ministry in charge; key
  industries; corporate innovation; PPPs; industry demand; DeepTech programs;
  events; mentorship networks; donor/development support.
So most Table 1 cells are legitimately qualitative — a short phrase is the
expected answer, not a forced number.

## CRM (Table 2) column guide — from the framework's "CRM Structure & Guidelines"
The framework defines Table 2 columns with instructions and examples. The
country template implements the first set; the last few are guidance the
template folds into its Notes column:
- **Actor Type** — broad role (Startup, University, Research Institute, Investor,
  Government/Policy Actor, Accelerator, Incubator, Hub, Development Partner,
  Business Support…). Don't overcomplicate.
- **Name** — exact official name, not an informal short form.
- **Category** — specific classification (public university, climate-tech
  startup, VC fund, angel network, public ministry, research institute…).
- **Sector / Focus Area** — the dropdown; if an actor spans several, pick the
  most relevant **1–3**.
- **Description** — 1–2 concrete sentences on what they actually do; avoid vague
  "important actor" filler. (Example: "Kubik is an Ethiopian climate-tech startup
  turning plastic waste into low-carbon building materials.")
- **Website** — the actor's own site first, else an official profile/program
  page/reliable institutional page.
- **General Contact Email** — publicly available only; "To verify" / "Use contact
  form" if none; never invent.
- **Representative / LinkedIn** — a real person (founder, CEO, program manager,
  investment/research/innovation lead, partnerships), LinkedIn where possible.
- **Priority / Champion Status** — flag the top ~5–6 per category (Top Startup /
  University / Research / Investor / Ecosystem / Policy Champion), else
  "Important but Not Priority".
- **Source** — the link used to verify the actor.
- **Notes / To Verify** — flag missing info, uncertainty, or follow-ups.

**DeepTech relevance level** (use to decide who's worth including):
- *Direct* — works on science-based innovation / advanced tech / R&D /
  commercialization / DeepTech startups (AI lab, biotech centre, advanced-
  materials startup…).
- *Indirect / enabling* — supports conditions for DeepTech (VC, angel network,
  accelerator, innovation ministry, tech hub, corporate innovation program).
- *General ecosystem* — helps understand the broader startup scene but weak
  DeepTech link (general coworking, entrepreneurship association, generic event).

**What to look for by actor type** (the framework's own checklist, aligned to the
Table 2 bands): Government/Policy → ministries, agencies, startup acts, national
AI/innovation/digital strategies, IP offices, science & tech funds. Universities
→ strong STEM/engineering/CS/agri/health/biotech/climate/energy programs.
Research Institutes → scientific/biomedical/agri/climate/energy/industrial/
engineering centres. Startups → AI, biotech, healthtech, agritech, climate,
circular economy, advanced materials, robotics, hardware, energy, industrial
tech. Investors → VCs, angels, PE, family offices, corporate VCs, grant/public/
donor funds. Incubators/Infra → incubators, accelerators, hubs, tech/science
parks, labs, fab labs, makerspaces, coworking, compute infrastructure. Business
Support → chambers of commerce, BDCs, entrepreneurship/sector associations,
export agencies. Development Partners → donors, DFIs, foundations, embassies,
development banks, cooperation agencies. Ecosystem Data Sources → StartupBlink,
Crunchbase, WIPO, World Bank, SCImago, Briter Bridges, ANDE, national statistics
offices, official sites.

## Curated starter sources (tab "II. Initial Resources")
Start research here before general web search:
- **Pan-African (start first):** Briter Bridges DeepTech Mapping Study x BRAIN;
  "Evaluating the African DeepTech Ecosystem" (Briter, 200+ startups); Africa
  Investment Report (Briter); State of Tech in Africa; AfriLabs Ecosystem Report;
  Briter Reports Library.
- **Startups & investors:** Crunchbase; Partech Africa Report; The Big Deal.
- **Policy & government:** national ministry/strategy sources (the tab's own
  policy section is still a placeholder).

## Working scratchpad (tab "Interns Work")
A collapsible, per-country working area holding **condensed** snapshot data (the
eight Table 1 categories as terse `key: value` bullets, e.g. "R&D exp: 0.62%
GDP"). It's the raw draft that feeds the formatted country tabs — not itself a
deliverable.

## Optional polish — jump-to-text source links
Source URLs (Table 1 column F) can be upgraded so a click scrolls to and
highlights the exact figure on the page, using the browser **text-fragment**
syntax: append `#:~:text=<url-encoded phrase>` to the URL.
- Example: `https://…/supercomputer-toubkal/#:~:text=Toubkal`; a comma inside the
  phrase must be encoded `%2C` (it's the range separator), spaces as `%20`.
- Anchor on the most distinctive verbatim token — a number ("644") or proper
  noun ("Toubkal") is far more reliable than a paraphrased sentence.
- Degrades gracefully: if the phrase isn't found (page reworded) the link just
  opens the page top — it never breaks.
- **Won't highlight** on PDFs or JS-rendered/dynamic pages (World Bank data
  portal, Statista, SCImago, StartupBlink, Tracxn) — skip those, leave plain.
- Verify the exact on-page wording first where possible; several of these sites
  don't return readable text to WebFetch, so anchor on numbers/names you're sure
  are printed verbatim.
