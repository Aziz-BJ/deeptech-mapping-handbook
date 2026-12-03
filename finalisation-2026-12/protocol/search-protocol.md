# Search protocol — research finalisation (Dec 2026)

Fixes, for each of the 40 in-scope Table 1 rows, where to look, which year to
use, and what must be checked before a cell may be closed as NOT-FOUND. It makes
"not found" mean the same thing in all 54 countries. Spec:
`spec-2026-12-01.md`. Statuses and sheet formats: spec §3.

## Shared rules (apply to every row)

1. **Statuses.** VERIFIED (value + URL), ABSENT (`None (<year>)` + URL of a page
   that *states* absence), NO-SERIES (designated series empty for every year;
   note `No data: <series> empty for all years`, source = series URL),
   NOT-FOUND (every "minimum check" below done, nothing verifiable; note
   `Not found after full source check (Dec 2026)`, no source).
2. **Language.** For francophone, lusophone, arabophone and hispanophone
   countries, at least one search per row is run in French / Portuguese /
   Arabic / Spanish.
3. **Same-name traps.** Niger ≠ Nigeria; Sudan ≠ South Sudan; Guinea ≠
   Guinea-Bissau ≠ Equatorial Guinea; Republic of the Congo ≠ DRC; NARI exists in
   Eritrea, The Gambia and Papua New Guinea. Confirm the country on the page.
4. **Banned sources:** Wikipedia/Grokipedia, au-startups.com, africarrieres.com,
   statsandmarketinsights.com, Tracxn list pages, lesafriques.com, machine-made
   "top 10" pages, and every compromised domain in `tools/rows.py`.
5. **Dates.** Every point-in-time value carries its year. Values before 2016 are
   kept only if nothing newer exists, with note `latest available`. Values
   before 2006 are not usable (amended 1 Dec 2026): if nothing newer exists the
   cell is NO-SERIES with note `No data: latest <series> value <year>; none since`
   and the series URL as source.
6. **Cumulative ≠ annual.** Never put a lifetime total in a Finding that asks for
   an annual figure; it may go in the Note.
7. **Breaks in series** (amended 1 Dec 2026). R9: a year-on-year jump of more
   than 50% while R5 changes by less than 10% → use the earlier year and note the
   break. Every other numeric row: a latest value more than double or less than
   half the previous data point is used only if a following year or a second
   source (GII, UIS) confirms it; otherwise use the previous data point and note
   it. The test compares the latest value with the previous usable data point
   (2006 or later), however many years apart; with no usable previous point,
   the latest value stands. Counts below 50 (patents, publications) are exempt:
   small numbers swing naturally, so the latest printed value is used with the
   change noted. UIS is not an independent second source for World
   Bank R5/R9 (the WB series are UIS data); confirmation can come from GII or from
   the country's own earlier usable years sitting at the same level (Botswana R5:
   0.56% (2013) stands; 0.53% in 2005 supports it).
   (Egypt R9 1,120 (2024) vs 845 (2023) is +32.5%, so 2024 stands.)
8. **Existing values.** A filled cell is replaced only if the new value follows
   this protocol better (newer year, designated source, correct unit). Otherwise
   it stays.
9. **Length.** Finding ≤ 12 words, Note ≤ 12 words (hard limit 16).
10. **Phase hand-over.** A Phase 1 row that the international source cannot fill
    stays OPEN (not NO-SERIES) when this protocol lists national checks for it;
    those run in Phase 2.

World Bank API pattern (WebFetch, one call at a time; the shell is blocked):
`https://api.worldbank.org/v2/country/<ISO3>/indicator/<CODE>?format=json&mrv=15`
(several countries: `<ISO3>;<ISO3>;…`, add `&per_page=1000`).
WIPO GII 2025 profile: `https://www.wipo.int/edocs/gii-ranking/2025/<iso2>.pdf`
(a missing PDF means "profile not found", not "unranked").

---

## Research & Development

### R5 R&D expenditure (% GDP)
- Phase: 1
- Primary: World Bank `GB.XPD.RSDV.GD.ZS` (UIS data).
- Year rule: latest non-null; if before 2016, also check UIS and the GII 2025 profile for a newer value.
- NO-SERIES when: WB empty for all years and GII 2025 shows n/a or no profile.
- Finding: `0.18% of GDP (2019)`; Note: comparison or `latest available`.

### R6 Number of STEM universities
- Phase: 2
- Primary: national higher-education regulator or ministry list of accredited universities.
- Minimum checks: (1) regulator/ministry list; (2) UNESCO/IAU World Higher Education Database (WHED); (3) THE or QS Africa ranking country list; (4) national statistics yearbook.
- Count universities with engineering, science, health or agriculture faculties; say what was counted.
- Finding: `12 universities with STEM faculties (2025)`.

### R7 Recent scientific publications
- Phase: 1
- Primary: World Bank `IP.JRN.ARTC.SC` (S&E journal articles, annual).
- Year rule: one common year for all 54 = the latest year with values for ≥ 48 countries; latest year allowed for the rest, noted.
- Fallback: SCImago Country Rank, documents for that single year (not cumulative).
- Finding: `~378 S&E journal articles (2023)`.

### R8 Number of research centres
- Phase: 2
- Primary: national research council / ministry of research directory.
- Minimum checks: (1) research council or ministry directory; (2) ASTI (agricultural research agencies) country page; (3) national statistics or STI policy document; (4) one search for "research institutes in <country>" in the national language.
- Finding: `14 public research institutes (2024)`; if only a partial list exists, say so in the note.

### R9 Researchers per million inhabitants
- Phase: 1
- Primary: World Bank `SP.POP.SCIE.RD.P6`.
- Year rule: latest non-null; before 2016 → check UIS and GII 2025.
- NO-SERIES when: WB empty for all years and GII n/a.
- Finding: `25 researchers per million (2019)`.

### R11 Number of patents
- Phase: 1
- Primary: World Bank `IP.PAT.RESD` (resident applications).
- Secondary: WIPO IP statistics country profile; GII 2025 patents per bn PPP$ GDP.
- OAPI members (Benin, Burkina Faso, Cameroon, CAR, Chad, Comoros, Congo, Côte d'Ivoire, Equatorial Guinea, Gabon, Guinea, Guinea-Bissau, Mali, Mauritania, Niger, Senegal, Togo) file regionally (amended 1 Dec 2026): use the WIPO country profile's resident applications filed via OAPI, latest year, for all 17 — note `WIPO profile; residents file via OAPI`. NO-SERIES (`No data: no resident filings reported; regional OAPI filing`) only if the WIPO profile has no value either.
- Finding: `3 resident patent applications (2016)`.

### R12 Research commercialisation
- Phase: 2
- Minimum checks: (1) technology-transfer office pages of the top 3 universities; (2) national research council / innovation agency reports; (3) GII 2025 "university–industry R&D collaboration" value; (4) press search for university spin-offs.
- Finding: short qualitative statement with one fact, e.g. `Weak; 2 university TTOs, few spin-offs (2025)`.

---

## Talent & Human Capital

### R13 Annual STEM graduates
- Phase: 1, then 2 for gaps
- Primary (amended 1 Dec 2026 — UIS publishes no graduate counts): UIS share of tertiary graduates in STEM, indicator `FOSGP.5T8.F500600700`, latest year, for every country; GII 2025 S&E graduates share only where UIS has no value. A national count, where one exists, goes in the note.
- Phase 2 checks (only where no share exists): national higher-education statistics yearbook; ministry of higher education annual report.
- Finding: `STEM 23.8% of tertiary graduates (2024)`.

### R14 Annual PhD graduates
- Phase: 1, then 2 for gaps
- Primary: UIS doctoral (ISCED 8) graduates. Phase 2 checks: national HE statistics; flagship university annual report.
- Finding: `~150 PhD graduates (2021)`.

### R16 DeepTech talent pool
- Phase: 2
- Minimum checks: (1) national AI or digital strategy talent section; (2) Oxford Insights Government AI Readiness Index (human capital / data-representativeness pillar) or UNESCO RAM report; (3) AI community presence: IndabaX chapter, Zindi, Data Science Africa; (4) World Bank Digital Economy for Africa (DE4A) country diagnostic skills section.
- Finding: qualitative with one anchor fact.

### R18 University clubs / student innovation groups
- Phase: 2
- Minimum checks: (1) IndabaX chapter; (2) Google Developer Groups on Campus listing; (3) IEEE student branch locator; (4) FIRST Global / robotics competition team; (5) Enactus country page.
- Finding: e.g. `IEEE student branches at 3 universities; IndabaX chapter (2025)`.

### R20 Diaspora engagement (driver signal)
- Phase: 2
- Minimum checks: (1) national diaspora policy or agency; (2) IOM country page; (3) World Bank remittances `BX.TRF.PWKR.DT.GD.ZS` (put the % in the note); (4) diaspora investor/mentor programme search.
- Finding: e.g. `Diaspora Directorate; Diaspora Policy 2017`.

---

## Funding

### R21 Business angel networks
- Phase: 2
- Minimum checks: (1) African Business Angel Network (ABAN) member list; (2) VC4A / AfricArena / Briter mentions; (3) StartupBlink country page; (4) national tech press; (5) national-language search.
- ABSENT only if a source states there is no angel network.

### R22 DeepTech investors
- Phase: 2
- Minimum checks: (1) Partech 2025 and Africa: The Big Deal investor lists for the country's deals; (2) DFI portfolios with tech deals in the country (BII, Proparco, IFC, Norfund); (3) AVCA; (4) StartupBlink / Briter country page.
- Finding: up to 3 investor names + type.

### R23 Total annual startup funding
- Phase: 1, then 2 for gaps
- Primary: Africa: The Big Deal 2025 country total (deals ≥ US$100k). Fallback: Partech Africa 2025 report country total. Record which tracker in the note.
- Phase 2 checks: Briter 2025 country data; AfricArena; national tech press "startups raised in 2025".
- Year: 2025; 2024 allowed only if no 2025 figure exists (note it).
- ABSENT only if a tracker page states the country had zero deals that year (`None (2025)`). A country simply missing from a tracker's list is NOT-FOUND.
- Finding: `~US$28M raised in 2025 (23 deals)`.
- Closed centrally (amended 1 Dec 2026, lead ruling 14): for countries with no printed Big Deal figure, the Big Deal 2025 country map was read by colour band (independently re-checked). "No deal activity above $100k" on the map is ABSENT `None above US$100k (2025)`; a colour band gives a range value (e.g. US$1M–10M) with the band in the note.

### R24 Grants availability
- Phase: 2
- Minimum checks: (1) national research/innovation fund calls; (2) donor challenge funds (UNDP, GIZ, EU, Mastercard Foundation); (3) Science Granting Councils Initiative participation; (4) AAS / Grand Challenges Africa grantees.

### R25 Corporate funding / contracts
- Phase: 2
- Minimum checks: (1) telco/bank innovation funds and programmes (Orange, MTN, Safaricom, Airtel, Ecobank); (2) corporate R&D contracts with universities; (3) GII "university–industry collaboration"; (4) press search.

---

## Startups & Innovation Output

### R26 Number of DeepTech exits
- Phase: 2
- Minimum checks: (1) Briter / The Big Deal / Partech exit lists; (2) AVCA exits; (3) TechCabal and Disrupt Africa acquisition coverage; (4) StartupBlink.
- ABSENT only if a page states no exits recorded for the country.

### R27 Active (deep)tech startups
- Phase: 2
- Minimum checks: (1) StartupBlink country page count; (2) StartupList Africa country page count (a count, not funding); (3) national startup-label registry; (4) Briter.
- Finding: `~20 tracked startups (StartupList, 2026)`.

### R30 Size and maturity of DeepTech ventures
- Phase: 2
- Minimum checks: (1) StartupBlink rank; (2) largest 2024–2025 rounds and their stage; (3) The Big Deal / Partech country notes; (4) TechCabal coverage.
- Finding: stage statement, e.g. `Mostly pre-seed; one Series A (2024)`.

---

## Infrastructure & Technology

### R31 Tech parks / labs
- Phase: 2
- Minimum checks: (1) national tech-park authority; (2) IASP member list; (3) fablabs.io lab list; (4) flagship university lab pages.

### R32 Technology adoption
- Phase: 1
- Primary: World Bank `IT.NET.USER.ZS`. Finding: `Internet users 19.0% of population (2024)`.

### R33 Hubs
- Phase: 2
- Minimum checks: (1) AfriLabs member directory (count for the country); (2) StartupBlink; (3) national hub network or ministry list; (4) press.
- Finding: `8 AfriLabs member hubs (2025)`.

### R34 HPC / AI compute availability
- Phase: 2
- Minimum checks: (1) national research & education network (NREN) HPC page; (2) national/government data centre announcements; (3) cloud-region or major data-centre operator pages; (4) UbuntuNet/WACREN/ASREN HPC listings.
- ABSENT only if a source states no HPC facility exists.

### R35 Manufacturers / industrial base
- Phase: 1
- Primary: World Bank `NV.IND.MANF.ZS`. Finding: `Manufacturing 11.0% of GDP (2024)`.
- Fallback when the World Bank's latest value is before 2016 (amended 1 Dec 2026): UN SDG Global Database series `NV_IND_MANF` (UNIDO, SDG 9.2.1), `https://unstats.un.org/sdgapi/v1/sdg/Series/Data?seriesCode=NV_IND_MANF&areaCode=<M49>&pageSize=500`. Note must say `UNIDO SDG 9.2.1, constant 2020 US$`; flat multi-year values → add `likely modelled`.

### R36 DeepTech adoption / openness to innovation
- Phase: 2
- Minimum checks: (1) Oxford Insights Government AI Readiness Index 2025 score; (2) UN E-Government Development Index (EGDI) 2024 value; (3) regulatory sandboxes (fintech, drones, health); (4) DE4A diagnostic.
- Finding: one anchor fact, e.g. `EGDI 0.39 (2024); drone corridor since 2017`.

---

## Regulation & Policy

### R37 Ease of doing business
- Phase: 1
- Primary (uniform proxy): World Bank Worldwide Governance Indicators, Regulatory Quality estimate, via
  `https://api.worldbank.org/v2/country/<ISO3>/indicator/GOV_WGI_RQ.EST?source=3&format=json&mrv=5`
  (the old code `RQ.EST` is archived and returns error 175). B-READY pillar series:
  `IC.BRE.P1.RF`, `IC.BRE.P2.PS`, `IC.BRE.P3.OE` (no official overall score).
- Finding: `WGI regulatory quality score -0.62 (2023)` — label first, so the cell never starts with a minus sign.
- Note: B-READY score if the country is covered; otherwise `WGI proxy; no B-READY coverage`.

### R38 Startup Act / startup regulation
- Phase: 2
- Minimum checks: (1) official gazette or ministry page; (2) a 2025–2026 overview of African Startup Acts (law firm, Briter, AfriLabs, Policy Hub); (3) national press for "startup bill"; (4) national-language search.
- ABSENT: only with a page stating no Startup Act exists. "Draft bill" is a VERIFIED value.

### R39 Government support programmes
- Phase: 2
- Minimum checks: (1) innovation/digital ministry programme pages; (2) national innovation agency; (3) World Bank/AfDB-financed government programmes; (4) press.

### R40 IP protection
- Phase: 2
- Minimum checks: (1) WIPO country profile (treaties: PCT, Madrid; ARIPO/OAPI membership); (2) national IP office site; (3) GII 2025 IP-related sub-indicators; (4) national IP policy/strategy.
- Finding: e.g. `ARIPO and PCT member; IP Policy 2025`.

### R41 National strategy
- Phase: 2
- Minimum checks: (1) ministry pages for digital/AI/STI strategy; (2) OECD.AI policy observatory or UNESCO country page; (3) AU / Smart Africa strategy tracker; (4) press.

---

## Market & Industry

### R44 Corporate innovation
- Phase: 2
- Minimum checks: (1) corporate accelerators/innovation centres (Orange Digital Center, MTN, Ecobank, Safaricom); (2) corporate venture arms active in the country; (3) GII "university–industry R&D collaboration"; (4) press.

### R45 Public-private partnerships
- Phase: 2
- Minimum checks: (1) World Bank / AfDB projects with private co-financing in digital or innovation; (2) tech-park or data-centre PPPs; (3) university–industry consortia; (4) national PPP unit project list.

### R46 Industry demand for DeepTech
- Phase: 2
- Minimum checks: (1) DE4A diagnostic or World Bank digital-economy report; (2) GSMA country report on digital adoption by sector; (3) sector-specific adoption evidence (mining automation, agri-sensing, health diagnostics); (4) press.

---

## Ecosystem Support

### R47 DeepTech programmes
- Phase: 2
- Minimum checks: (1) UNDP timbuktoo / AI UniPod in the country; (2) national AI or space agency programmes; (3) donor-funded science-venture programmes (e.g. Africa Prize, Grand Challenges); (4) hub programmes with a deep-tech track.

### R48 Events
- Phase: 2
- Minimum checks: (1) national tech/innovation week or fair; (2) IndabaX; (3) GITEX / AfricArena / Startup Grind local editions; (4) press for 2025–2026 events.

### R49 Accelerator programmes
- Phase: 2
- Minimum checks: (1) Orange Corners, Seedstars, Google for Startups, Catalytic/other pan-African accelerators active in the country; (2) VC4A programme list; (3) national accelerator; (4) Briter.

### R50 Incubators / hubs
- Phase: 2
- Minimum checks: (1) AfriLabs directory; (2) university incubators; (3) Orange Digital Center / ministry incubators; (4) press.

### R51 Mentorship / expert networks
- Phase: 2
- Minimum checks: (1) Startup Grind chapter; (2) Endeavor affiliate; (3) hub mentor programmes (Orange Corners, MEST, CcHub-type); (4) diaspora mentor networks.

### R52 Donor / development support (driver signal)
- Phase: 2
- Minimum checks: (1) UNDP country office innovation programmes; (2) World Bank projects portal (digital, skills, innovation); (3) AfDB, EU, GIZ, Enabel, AFD, USAID-successor programmes; (4) Mastercard Foundation / Gates.

---

## Context fields (dataset only, not pasted into the sheet)

- Population: World Bank `SP.POP.TOTL`, latest year.
- GDP PPP (current international $): World Bank `NY.GDP.MKTP.PP.CD`, latest year.
- `fcs`: true if on the World Bank FY2026 list of Fragile and Conflict-Affected Situations (cite the list URL).
- `sids`: true if on the UN-OHRLLS list of Small Island Developing States (African members: Cabo Verde, Comoros, Guinea-Bissau, Mauritius, São Tomé and Príncipe, Seychelles — confirm against the list).
