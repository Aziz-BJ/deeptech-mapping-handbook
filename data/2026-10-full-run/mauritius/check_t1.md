# Table 1 source fetch-check (rows R5–R52) — 2026-10-23

Fetcher role: page facts only, no verdicts. Passages are WebFetch extractions (the fetch tool returns model-extracted text, not raw HTML), so they are verbatim as extracted but may be truncated where noted. Each row's 4th-field URL was fetched. Where a URL serves several rows, it was fetched once and the record is repeated for each row.

Extra fetch (not a 4th-field URL, listed for transparency): https://edbmauritius.org/newsroom/mauritius-where-innovation-meets-opportunities (quoted in R27's QUOTE field). Recorded under the extra section at the end.

---

R5 | URL: https://data.worldbank.org/indicator/GB.XPD.RSDV.GD.ZS?locations=MU
  RESOLVES: yes
  PAGE IS: World Bank Data, "Research and development expenditure (% of GDP) - Mauritius | Data"
  OFF-TOPIC/SPAM: no
  CLAIM KEYS: 0.26%; 0.24%; 2024; 2023
  PASSAGE: NONE FOUND
  FETCH NOTE: JS-rendered chart and data table did not load in the fetched content. Years 2023 and 2024 appear only as selector labels with no values. Page footer reads "© 2026 The World Bank Group." No last-updated date shown on the page. The source note on the page reads "date published: 2025-02" and "date accessed: 2025-03-26" for UNESCO data. The "lastupdated 2026-10-08" in the row QUOTE is not visible in the fetched content.

R6 | URL: https://arua.org/wp-content/uploads/Mauritius-Report.pdf
  RESOLVES: yes
  PAGE IS: ARUA/HSRC document, "Towards developing a Collaborative PhD Program across ARUA Member Universities: Experiences from the University of Mauritius" (dated November 2022)
  OFF-TOPIC/SPAM: no
  CLAIM KEYS: 10 public; 50 private; higher education institutions
  PASSAGE: "There are 10 public and 50 private higher education institutions (HEI) in Mauritius (HEC, 2019)."
  FETCH NOTE: PDF, text extracted by WebFetch.

R7 | URL: https://www.scimagojr.com/countryrank.php?region=Africa&year=2024
  RESOLVES: yes
  PAGE IS: SCImago Journal & Country Rank, "Country Rankings - Africa (2024)"
  OFF-TOPIC/SPAM: no
  CLAIM KEYS: 640 (Documents); 469 (Citable documents); 2442 (Citations); 160 (H index); 2024; 7,400 cumulative (not found)
  PASSAGE: Mauritius (rank 27) row, as extracted: Documents "640"; Citable documents "469"; Citations "2442"; H index "160"
  FETCH NOTE: Table row extracted as labelled fields, not as a sentence. Page year is 2024. The cumulative 7,400 figure is not in the extraction.

R8 | URL: https://www.mric.mu/
  RESOLVES: yes
  PAGE IS: MRIC (Mauritius Research and Innovation Council), "Mauritius Research and Innovation Council | MRIC"
  OFF-TOPIC/SPAM: no
  CLAIM KEYS: 1st of September 2019; apex body; advises the Government
  PASSAGE: "is a corporate body set up on the 1st of September 2019" ; "The Council acts as the apex body which advises the Government on matters concerning applied research"
  FETCH NOTE: Second sentence is the page's own wording. The row QUOTE reads "acts as the apex body which advises..." without the leading "The Council".

R9 | URL: https://data.worldbank.org/indicator/SP.POP.SCIE.RD.P6?locations=MU
  RESOLVES: no (server_error on first attempt; retry attempt refused by the fetch tool as a repeat of a failure 17s earlier)
  PAGE IS: NOT FETCHED
  OFF-TOPIC/SPAM: not assessed
  CLAIM KEYS: 689; 853; 2024; 2023
  PASSAGE: NONE FOUND
  FETCH NOTE: Two failed attempts. Not re-attempted after the tool's repeat-failure message.

R10 | URL: https://www.uom.ac.mu/
  RESOLVES: yes
  PAGE IS: University of Mauritius site. Page title "University of Mauritius"; og:title metadata reads "hometest"
  OFF-TOPIC/SPAM: no (og:title placeholder noted)
  CLAIM KEYS: Centre for Biomedical & Biomaterials Research; CyberSecurity & Forensics Research Group; Centre for Information Technology & Systems (ICT); research centres/groups
  PASSAGE: "Centre for Biomedical & Biomaterials Research (CBBR)" ; "CyberSecurity & Forensics Research Group"
  FETCH NOTE: Exact phrase "ICT" not present. Related text: "Faculty of Information, Communication and Digital Technologies" and "Centre for Information Technology & Systems (CITS)". Phrase "research centre" not present. Also listed: "Centre for Research on Slavery and Indenture (CRSI)".

R11 | URL: https://wipo.int/edocs/statistics-country-profile/en/mu.pdf
  RESOLVES: yes
  PAGE IS: WIPO, "Intellectual property statistical country profile 2024 (Mauritius)"
  OFF-TOPIC/SPAM: no
  CLAIM KEYS: 14 (Total applications rank); 7 (Resident applications); 4 (Patent Grants); 2024; GII patents rank 116 (not found here)
  PASSAGE: "Total applications; global rank 14 ↓17.6% 124th" ; "Resident; share 7 ↑133.3% 50% United States of America 3 42.9%" ; "Patent Grants 4 →0% South Africa 2 28.6%"
  FETCH NOTE: PDF, text extracted by WebFetch. Also extracted: "Patent applications; global rank 330 ↑53.5% 65th" and "Resident applications 7 ↑133.3%". Values are labelled by the profile's own columns.

R12 | URL: https://www.mric.mu/national-sme-inubator-scheme
  RESOLVES: yes
  PAGE IS: MRIC, "National SME Incubator Scheme | MRIC"
  OFF-TOPIC/SPAM: no
  CLAIM KEYS: 462 project applications; 50 successful start-ups; 6 accredited incubators; December 2017; October 2024
  PASSAGE: "has been operational since December 2017, has received 462 project applications," ; "has produced 50 successful start-ups, has been working in collaboration with 6 accredited incubators" ; "and has 65 ongoing projects as of October 2024."
  FETCH NOTE: The "as of October 2024" date is attached to the 65 ongoing projects sentence in the extraction, not to the 462/50 figures. Spelling "inubator" is in the URL as published.

R13 | URL: https://www.wipo.int/edocs/gii-ranking/2025/mu.pdf
  RESOLVES: yes
  PAGE IS: WIPO, "Mauritius ranking in the Global Innovation Index 2025" (GII 2025 country profile)
  OFF-TOPIC/SPAM: no
  CLAIM KEYS: 19.24; 2024; rank 89 (not found in extraction); graduates
  PASSAGE: "was equal to 19.24 % of total graduates in" (extraction truncated before "2024")
  FETCH NOTE: PDF. Extraction truncated at the 125-character limit. Rank 89 not present in the extracted text.

R16 | URL: https://edbmauritius.org/ict
  RESOLVES: yes
  PAGE IS: EDB Mauritius, "ICT - EDB Mauritius"
  OFF-TOPIC/SPAM: no
  CLAIM KEYS: 33,000; 975 companies; 25,789 / 850 (2023 panel); professionals
  PASSAGE: "Today, the sector which comprises of some 975 companies, employs more than 33,000 people." ; statistics panel: "850" NUMBER OF COMPANIES (2023) ; "25789" NUMBER OF PROFESSIONALS (2023)
  FETCH NOTE: Panel also shows "0 %" GDP CONTRIBUTION (2024), which conflicts with the body text "GDP contribution of 5.6% in 2024". Panel figure is written "25789" without a comma.

R17 | URL: https://arua.org/wp-content/uploads/Mauritius-Report.pdf
  RESOLVES: yes
  PAGE IS: ARUA/HSRC document, "Towards developing a Collaborative PhD Program across ARUA Member Universities: Experiences from the University of Mauritius" (November 2022)
  OFF-TOPIC/SPAM: no
  CLAIM KEYS: 9 000 per year (row writes 9,000); sought tertiary education opportunities abroad
  PASSAGE: "However, a sizable number of students, an average of 9 000 per year, sought tertiary education opportunities abroad"
  FETCH NOTE: PDF. Extraction was trimmed at "abroad"; the source sentence continues with a citation.

R19 | URL: https://data.worldbank.org/indicator/SE.ENR.TERT.FM.ZS?locations=MU
  RESOLVES: no (server_error on first attempt; retry attempt refused by the fetch tool as a repeat of a failure 22s earlier)
  PAGE IS: NOT FETCHED
  OFF-TOPIC/SPAM: not assessed
  CLAIM KEYS: 1 (2025); 1.33 (2024); gender parity index
  PASSAGE: NONE FOUND
  FETCH NOTE: Two failed attempts. Not re-attempted after the tool's repeat-failure message.

R20 | URL: https://edbmauritius.org/newsroom/edb-board-approves-key-measures-to-accelerate-investment-exports-and-economic-transformation
  RESOLVES: yes
  PAGE IS: EDB Mauritius, "EDB Board Approves Key Measures to Accelerate Investment, Exports and Economic Transformation - EDB Mauritius" (published 7 August 2026; sign-off dated 6 August 2026)
  OFF-TOPIC/SPAM: no
  CLAIM KEYS: E-Diaspora Platform; 3,000; Mauritian Diaspora Scheme (not found); tax/duty incentives for returnees (not found)
  PASSAGE: "The EDB will also launch its E-Diaspora Platform, with the objective of connecting at least 3,000 …" (trimmed at the 125-character limit)
  FETCH NOTE: "3 000" and "Diaspora Scheme" not present. Taxation mentioned only as general reforms under the Finance Act 2026 and the Economic and Financial Measures Act 2026, with no returnee-specific incentive. The diaspora.edbmauritius.org URL cited in the row QUOTE is not a 4th-field URL and was not fetched.

R21 | URL: https://mo-angels.com/
  RESOLVES: yes
  PAGE IS: Mo Angels (mo-angels.com), "First Syndicated Angel Investment Group in Mauritius"
  OFF-TOPIC/SPAM: no
  CLAIM KEYS: purpose-driven community of investors; early-stage startups; Mauritius and Africa; first syndicated
  PASSAGE: "Mo Angels is a purpose-driven community of investors empowering early-stage startups across Mauritius and Africa."
  FETCH NOTE: Page tagline as extracted: "Mauritius' First Syndicated & Non-Profit Angel Group".

R22 | URL: https://tracxn.com/d/investor-lists/venture-capital-funds-in-mauritius/
  RESOLVES: no (robots_disallowed at the site; no page content retrieved)
  PAGE IS: NOT FETCHED
  OFF-TOPIC/SPAM: not assessed
  CLAIM KEYS: ~90; domiciled; Mauritius
  PASSAGE: NONE FOUND
  FETCH NOTE: Blocked by the site's robots rules. Nothing retrieved.

R23 | URL: https://techcabal.com/2024/04/27/mauritius-ecosystem-feature/
  RESOLVES: yes
  PAGE IS: TechCabal, "After conquering financial services, Mauritius wants to hack tech too" (URL dated 27 Apr 2024; page date not stated)
  OFF-TOPIC/SPAM: no
  CLAIM KEYS: $1.7 million / 1.7 million; Rwazi (not found); $12 million Series A (not found)
  PASSAGE: "Mauritius startups raised only $1.7 million in venture funding per the latest figures." (full sentence longer than the 125-character limit)
  FETCH NOTE: "Rwazi" does not appear on this page. Second $1.7 million mention in the extraction: "a business whose market is only 1.7 million at best." The row's Rwazi QUOTE cites followict.news (not a 4th-field URL; not fetched).

R24 | URL: https://www2.fundsforngos.org/research/call-for-applications-proof-of-concept-scheme-mauritius/amp/
  RESOLVES: yes
  PAGE IS: fundsforNGOs, "Call for Applications: Proof of Concept Scheme (Mauritius) - fundsforNGOs" (published 16 Feb 2026 per metadata; deadline 05-Mar-2026)
  OFF-TOPIC/SPAM: no
  CLAIM KEYS: MUR 2 million; per project; up to MUR; Proof of Concept; 9 MRIC schemes (not found); IPPS (not found); NSIS (not found)
  PASSAGE: "PCS offers funding of up to MUR 2 million per project for a maximum period of 24 months."
  FETCH NOTE: Page also shows "8 months ago", which conflicts with the metadata date. Page links to https://www.mric.mu/proof-of-concept-scheme for more information; page does not state a number of MRIC schemes or mention IPPS/NSIS. The row's scheme-list URL (mric.mu/innovation-and-commercialisation-schemes) is not a 4th-field URL and was not fetched.

R25 | URL: https://www.compass.mu/
  RESOLVES: yes
  PAGE IS: Compass Venture Capital, "Compass Venture Capital | Pan-African Tech Investing"
  OFF-TOPIC/SPAM: no
  CLAIM KEYS: corporate venture arm; ER Group; Moka; 15–40% stakes (not found)
  PASSAGE: "Compass is the corporate venture arm of ER Group" ; "the dedicated venture capital vehicle of ER Group" ; "Moka, Mauritius"
  FETCH NOTE: Stake range "15" / "40%" not found.

R27 | URL: https://startupblink.com/startup-ecosystem/mauritius
  RESOLVES: yes
  PAGE IS: StartupBlink, "Mauritius Startup Ecosystem - Rankings, Startups, and Insights" (meta-description cites 2026; footer "© StartupBlink 2017-2026")
  OFF-TOPIC/SPAM: no
  CLAIM KEYS: #85 (ranks globally); 28 startups; 2026; 85th (not found as wording)
  PASSAGE: "Mauritius's startup ecosystem grew N/A% in 2026, ranks #85 globally, with 28 startups and total startup funding over $0." (from the meta-description; the apostrophe is entity-encoded on the page)
  FETCH NOTE: Growth figure shows "N/A%" and funding shows "$0" in the same sentence. Page has no "85th" wording. The row's "EDB: more than 100 technology start ups" claim is from a separate EDB page (see extra fetch below).

R28 | URL: https://techcabal.com/2024/04/27/mauritius-ecosystem-feature/
  RESOLVES: yes
  PAGE IS: TechCabal, "After conquering financial services, Mauritius wants to hack tech too" (same page as R23)
  OFF-TOPIC/SPAM: no
  CLAIM KEYS: maximum of 3 years; running out of funding
  PASSAGE: "We need to break the cycle of promising companies only lasting for a maximum of 3 years due to running out of funding."
  FETCH NOTE: Page date not stated on the page.

R30 | URL: https://www.startupblink.com/top-startups/mauritius
  RESOLVES: yes
  PAGE IS: StartupBlink, "Top Startups in Mauritius | StartupBlink"
  OFF-TOPIC/SPAM: no
  CLAIM KEYS: Finclusion Group; Kamoa App; Software & Data › Artificial Intelligence; Fintech
  PASSAGE: Category labels as extracted: Finclusion Group "Software & Data›Artificial Intelligence" ; Kamoa App "Software & Data›Artificial Intelligence"
  FETCH NOTE: Separator is "›" with no surrounding spaces on the page. Other labels present: CoinAfrique "Software & Data›Apps"; A1Payments "Software & Data›Apps"; Unicorn Forex Broker "Fintech›Cryptocurrency" (Explore Port Louis section).

R31 | URL: https://landscopemauritius.com/our-properties-business-parks/ebene-cybercity/
  RESOLVES: yes
  PAGE IS: Landscope Mauritius, "Ebene Cybercity - Landscope Mauritius Ltd." (og:title; HTML title "Landscope Mauritius Salesforce")
  OFF-TOPIC/SPAM: no
  CLAIM KEYS: 500,000 m2; premier business hub; 64 ha (not found)
  PASSAGE: "Ebene Cybercity stands as Mauritius’ premier business hub — a vibrant ecosystem designed for modern work and enterprise." ; "...offering more than 500,000m2 of office space, retail, business hotel, government institutions,"
  FETCH NOTE: "64" and any hectare figure not found.

R32 | URL: https://datareportal.com/reports/digital-2026-mauritius
  RESOLVES: yes
  PAGE IS: DataReportal, "Digital 2026: Mauritius — DataReportal – Global Digital Insights"
  OFF-TOPIC/SPAM: no
  CLAIM KEYS: 79.5 percent; 1.01 million internet users; end of 2025; October 2025
  PASSAGE: "This means that Mauritius's internet penetration rate stood at 79.5 percent of the total population at the end of the year."
  FETCH NOTE: Page wording is "internet penetration rate". The row QUOTE "online penetration stood at 79.5 percent" is not the page's wording, though the extraction also shows "online penetration…" truncated (the sentence that opens "There were 1.01 million individuals using the internet in Mauritius at the end of 2025, when online penetration…"). Extraction uses a curly apostrophe in "Mauritius's".

R33 | URL: https://www.afrilabs.com/hub_country/mauritius/
  RESOLVES: yes
  PAGE IS: AfriLabs, "Mauritius Archives - AfriLabs"
  OFF-TOPIC/SPAM: no
  CLAIM KEYS: Turbine Incubator Limited; Empretec Mauritius; La Plage Factory; Mauritius Business Network; count (not stated)
  PASSAGE: Listed hubs: "Turbine Incubator Limited" ; "Empretec Mauritius" ; "La Plage Factory" ; "Mauritius Business Network"
  FETCH NOTE: Page does not state a count; four hubs listed.

R34 | URL: https://allafrica.com/stories/202512180141.html
  RESOLVES: yes
  PAGE IS: L'Express (Port Louis) via allAfrica, "Mauritius: Energy, Not Connectivity, Will Decide Mauritius' AI Future" (byline 17 Dec 2025; page metadata 18 Dec 2025)
  OFF-TOPIC/SPAM: no
  CLAIM KEYS: AI corridor; GPU architecture; Mauritius Telecom; GPU clusters; no national HPC (not checked)
  PASSAGE: "Mauritius Telecom's bold new vision of an AI corridor with GPU architecture within its data centres"
  FETCH NOTE: Second passage: "When coupled with Mauritius Telecom's new strategic vision which commits to deploy GPU clusters and establish an" / "AI & Computer Corridor". Passages are WebFetch extractions and were trimmed at 125 characters.

R35 | URL: https://data.worldbank.org/indicator/NV.IND.MANF.ZS?locations=MU
  RESOLVES: no (server_error on first attempt; retry attempt refused by the fetch tool as a repeat of a failure 15s earlier)
  PAGE IS: NOT FETCHED
  OFF-TOPIC/SPAM: not assessed
  CLAIM KEYS: 11.2 (2025); manufacturing % of GDP
  PASSAGE: NONE FOUND
  FETCH NOTE: Two failed attempts. The row's second QUOTE (EDB "contributes 12,8% (2024)") is from edbmauritius.org/manufacturing, which is the 4th field of R43. See R43.

R36 | URL: https://www.wipo.int/edocs/gii-ranking/2025/mu.pdf
  RESOLVES: yes
  PAGE IS: WIPO, "Mauritius ranking in the Global Innovation Index 2025"
  OFF-TOPIC/SPAM: no
  CLAIM KEYS: 53rd; 139 (not shown in extraction); 1st; 32 economies; Sub-Saharan Africa; 55th (2024) and 82nd (2019) not found
  PASSAGE: "Mauritius ranks 53rd among the" ; "Mauritius ranks 1st among the 32" (line break between "1st" and "among" in source) ; "Sub-Saharan Africa"
  FETCH NOTE: PDF; extraction truncated at the 125-character limit, so "139 economies" and "SubSaharan" wording are not confirmed in the extracted text.

R37 | URL: https://afrique.le360.ma/economie/climat-des-affaires-voici-les-pays-africains-les-mieux-classes-selon-business-ready-de-la-banque_OW63O7PNTNAXJGFJWISFFSAAJ4/
  RESOLVES: yes
  PAGE IS: Le360 (French), "Climat des affaires: voici les pays africains les mieux classés selon Business Ready de la Banque mondiale" (dated 07/10/2024 at 16h37)
  OFF-TOPIC/SPAM: no
  CLAIM KEYS: 63,67 (63.67/100); B-READY; deuxième quintile (2nd quintile); Maurice; 13th; DB2020 first (not found on this page)
  PASSAGE: "Il devance Maurice (avec un score de 63,67/100), le Maroc (62,67/100), le Botswana (61/100)," ; "Deux autres pays africains figurent dans le deuxième quintile: Maurice et Maroc,"
  FETCH NOTE: Page is in French. Quotes are in the original French. "13th" and "DB2020" are not on this page (they are on state.gov, which is R40's URL and not this row's 4th field).

R38 | URL: https://iqeq.com/mu/insights/national-budget-2026-27-mauritius-aspires-to-become-a-future-ready-economy/
  RESOLVES: yes
  PAGE IS: IQ-EQ, "National Budget 2026-27: Mauritius aspires to become a future ready economy" (published 20 Jun 2026)
  OFF-TOPIC/SPAM: no
  CLAIM KEYS: Start-Up Act; accelerator scheme under the Economic Development Board (EDB); Sandbox (not found); 2016 (not found); Innovation Box (not found)
  PASSAGE: "including a dedicated Start-Up Act and an accelerator scheme under the Economic Development Board (EDB)." (full sentence longer than the 125-character limit)
  FETCH NOTE: "Sandbox" does not appear on this page. The Innovation Box and proclamation-date quotes in the row are from other URLs (not 4th-field) and were not fetched.

R39 | URL: https://www.ecofinagency.com/news-digital/2206-56680-mauritius-unveils-ai-and-tech-hub-strategy-to-move-up-the-digital-value-chain
  RESOLVES: yes
  PAGE IS: Ecofin Agency, "Mauritius Unveils AI and Tech Hub Strategy to Move Up the Digital Value Chain" (Monday 22 June 2026, 13:48)
  OFF-TOPIC/SPAM: no
  CLAIM KEYS: 500,000 Mauritian rupees; innovation grants; 10-year tax holiday; 25 million rupees; "500 000" (not found); "AI City" (not found)
  PASSAGE: "Startups will benefit from a 10-year tax holiday and access to financing mechanisms, including innovation grants" ; "innovation grants of up to 500,000 Mauritian rupees" ; "The government has allocated 25 million Mauritian rupees (about $523,000) to develop a national AI learning platform"
  FETCH NOTE: Page does not mention the Budget 2026-27 by name in the extraction. The first two passages are fragments of the same sentence, trimmed for length.

R40 | URL: https://www.state.gov/reports/2021-investment-climate-statements/mauritius
  RESOLVES: yes
  PAGE IS: U.S. State Department, "2021 Investment Climate Statements: Mauritius"
  OFF-TOPIC/SPAM: no
  CLAIM KEYS: Industrial Property Act (exact phrase not found; page says "Industrial Property Bill", passed July 2019); "consolidates all industrial property"; "enforcement is relatively weak"; 2019
  PASSAGE: "The act consolidates all industrial property-related issues in one statute." ; "While IP legislation in Mauritius is consistent with international norms, enforcement is relatively weak"
  FETCH NOTE: The first passage is the page's wording "consolidates all industrial property-related issues in one statute" (the extraction's sentence opens with "The act"). The row's DB2020 claim (13th worldwide, first in Africa) appears on this page as: "the World Bank's 2020 Doing Business report ranked Mauritius first among African economies, and 13th worldwide" (the extraction is trimmed).

R41 | URL: https://edbmauritius.org/mauritius-digital-transformation-2025-2029-a-bridge-to-the-future
  RESOLVES: yes
  PAGE IS: EDB Mauritius, "Mauritius Digital Transformation 2025–2029: A Bridge to the Future" (published 10 Sep 2025)
  OFF-TOPIC/SPAM: no
  CLAIM KEYS: A Blueprint for Mauritius – A Bridge to the Future; 2025–2029; AI Unit; National AI Strategy; "National Artificial Intelligence" (not found)
  PASSAGE: "Developing a National AI Strategy with an AI Unit, ethical AI policies, and widespread AI integration in public services."
  FETCH NOTE: Title wording on the page: "A Blueprint for Mauritius – A Bridge to the Future" (trimmed in extraction). Extraction also shows "On 21 August 2025, Dr. Avinash Ramtohul, Minister of Information Technology, Communication, and Innovation,". The row's UNDP quote is from undp.org (not this 4th-field URL).

R42 | URL: https://www.cia.gov/resources/world-leaders/foreign-governments/mauritius
  RESOLVES: yes
  PAGE IS: CIA World Leaders, "Mauritius - World Leaders"
  OFF-TOPIC/SPAM: no
  CLAIM KEYS: Min. of Tertiary Education, Science, & Research; Min. of Information Technology, Communication, & Innovation; Kaviraj Sharma Sukon; Avinash Ramtohul, Dr.
  PASSAGE: "Min. of Tertiary Education, Science, & Research" ; "Min. of Information Technology, Communication, & Innovation" ; "Kaviraj Sharma SUKON" ; "Avinash RAMTOHUL*, Dr.*"
  FETCH NOTE: Page abbreviates "Ministry" as "Min." and uses "Dr." as a title; names are in capitals as extracted.

R43 | URL: https://edbmauritius.org/manufacturing
  RESOLVES: yes
  PAGE IS: EDB Mauritius, "Manufacturing - EDB Mauritius"
  OFF-TOPIC/SPAM: no
  CLAIM KEYS: 12,8% (2024); 12.8% GDP; ICT 5.6% GDP (not on this page; it is on edbmauritius.org/ict, R16/R46); financial services and tourism (not checked)
  PASSAGE: "Today, the manufacturing industry contributes 12,8% (2024) to our GDP" (truncated at 125 characters; the full sentence also states 1,500 product lines to 115 countries and nearly 60,000 people)
  FETCH NOTE: Second extracted passage: "...in the manufacturing industry, the Light Engineering cluster exported to the tune of MUR 17 Bn in 2023." Light Engineering cluster employs about 13,500 people (about 22% of manufacturing jobs), per the extraction.

R44 | URL: https://www.wipo.int/edocs/gii-ranking/2025/mu.pdf
  RESOLVES: yes
  PAGE IS: WIPO, "Mauritius ranking in the Global Innovation Index 2025"
  OFF-TOPIC/SPAM: no
  CLAIM KEYS: 5.1.5 GERD financed by business, %; 5.1.4 GERD performed by business, % GDP; rank 81 (not in passage); rank 77 (not in passage)
  PASSAGE: "5.1.5 GERD financed by business, %" ; "5.1.4 GERD performed by business, % GDP"
  FETCH NOTE: Extracted indicator labels appear without the numeric rank prefixes "81." and "77." that the row QUOTE shows; those ranks are not in the extracted text. Also extracted: "4.2.4 VC investors, deal count/bn PPP$ GDP" and "6.2.4 High-tech manufacturing, %" and "6.1.1 Patents by origin" (used for R36-adjacent claims, not for the row).

R45 | URL: https://allafrica.com/stories/202512180141.html
  RESOLVES: yes
  PAGE IS: L'Express via allAfrica, "Mauritius: Energy, Not Connectivity, Will Decide Mauritius' AI Future" (same page as R34)
  OFF-TOPIC/SPAM: no
  CLAIM KEYS: PPP initiatives to set up an AI Tech Park; sovereign cloud platform
  PASSAGE: "PPP initiatives to set up an AI Tech Park" ; "secure sovereign cloud platform"
  FETCH NOTE: Same article as R34. Passages are WebFetch extractions.

R46 | URL: https://edbmauritius.org/ict
  RESOLVES: yes
  PAGE IS: EDB Mauritius, "ICT - EDB Mauritius" (same page as R16)
  OFF-TOPIC/SPAM: no
  CLAIM KEYS: GDP contribution of 5.6% in 2024; major pillar
  PASSAGE: "It is considered as a major pillar of the economy with a GDP contribution of 5.6% in 2024."
  FETCH NOTE: Statistics panel on the same page shows "0 %" for GDP contribution (2024). See R16.

R47 | URL: https://spaceinafrica.com/2026/02/03/mauritius-set-to-launch-its-second-satellite/
  RESOLVES: yes
  PAGE IS: Space in Africa, "Mauritius Set to Launch Its Second Satellite" (February 3, 2026)
  OFF-TOPIC/SPAM: no
  CLAIM KEYS: joint India-Mauritius satellite project; ISRO; 2021 nano-satellite mission; existing ground station; AIT phase; MIR-SAT1 (not named); MRIC-led (not stated in extraction)
  PASSAGE: "We are collaborating with the Indian Space Research Organisation (ISRO) on a joint India-Mauritius satellite project" ; "We will utilise our existing ground station from the 2021 nano-satellite mission" ; "The satellite has now progressed to the Assembly, Integration and Testing (AIT) phase, with launch anticipated soon."
  FETCH NOTE: First two passages were trimmed at 125 characters. Also extracted: "The ground station has been operationally supporting ISRO missions since 2022".

R48 | URL: https://news.mric.mu/metx
  RESOLVES: yes
  PAGE IS: MRIC news, "Mauritius Emerging Tech Exhibition (METX)" (event held 9–12 May 2024; no publication date on the page)
  OFF-TOPIC/SPAM: no
  CLAIM KEYS: METX 2024; showcased cutting-edge emerging technologies such as AR, VR, robotics; National Innovation Challenge; Naveo; MRIC funds; VivaTech 2026 (not on this page)
  PASSAGE: "showcased cutting-edge emerging technologies such as AR, VR, robotics, and beyond" ; "finalists of the 3rd edition of the National Innovation Challenge" ; "He was also a guest of the company Naveo, one of the beneficiaries of MRIC funds"
  FETCH NOTE: Extraction shortened to 125 characters. "augmented reality" and "MRIC-funded" phrases not found. The row's VivaTech quote is on edbmauritius.org (not this 4th-field URL; not fetched).

R49 | URL: https://turbine.mu/
  RESOLVES: yes
  PAGE IS: La Turbine / Turbine Incubator, "Home - Turbine Incubator"
  OFF-TOPIC/SPAM: no
  CLAIM KEYS: Seed Capital; up to 5M Rupees; 150+ startups (not on this page); 2016 (not on this page); MRIC
  PASSAGE: "Seed Capital invest up to 5M Rupees into start-ups participating at Turbine’s Acceleration Programme."
  FETCH NOTE: "accelerated more than 150 startups since its inception in 2016" appears on the TechCabal page (R23/R28), not on turbine.mu. Also extracted from turbine.mu: "We work closely with the MRIC (Mauritius Research and Innovation Council)" (trimmed).

R50 | URL: https://www.mric.mu/national-sme-inubator-scheme
  RESOLVES: yes
  PAGE IS: MRIC, "National SME Incubator Scheme | MRIC" (same page as R12)
  OFF-TOPIC/SPAM: no
  CLAIM KEYS: 6 accredited incubators; La Plage Factory (not on this page)
  PASSAGE: "has been working in collaboration with 6 accredited incubators"
  FETCH NOTE: Same passage as R12. Extraction also shows: "The NSIS ensures a structured training/ mentoring approach to start-ups, provided by the NSIS Accredited Incubators." The La Plage 2018 accreditation quote is from wearetech.africa (not a 4th-field URL; not fetched).

R51 | URL: https://laplage.io/
  RESOLVES: yes
  PAGE IS: La Plage Factory, "La Plage Factory | Home"
  OFF-TOPIC/SPAM: no
  CLAIM KEYS: mentorship; business development support; access to funding; MRIC (not found); 2018 (not found)
  PASSAGE: "...by providing mentorship, business development support, and access to funding." (leading ellipsis in extraction)
  FETCH NOTE: Also extracted: "La Plage Factory focuses on propelling impact-driven African tech startups" and "Quality mentorship: Each of our startups is paired with a dedicated and experienced mentor..." MRIC and 2018 not on this page.

R52 | URL: https://www.undp.org/node/526436
  RESOLVES: yes
  PAGE IS: UNDP, "Supporting Digital Transformation in Mauritius" (29 May 2025; workshop held 28 May 2025)
  OFF-TOPIC/SPAM: no
  CLAIM KEYS: supported by UNDP; Digital Transformation Blueprint; 2025-2029; AfDB (not found); CSP 2022-27 (not found)
  PASSAGE: "The recently launched Digital Transformation Blueprint for Mauritius (2025-2029), supported by UNDP,"
  FETCH NOTE: Page uses a hyphen "2025-2029"; the row QUOTE uses an en dash. Page metadata lists "Africa" only as a region tag. The AfDB priority quote is from afdb.org (not a 4th-field URL; not fetched).

---

## Extra fetch (not a 4th-field URL)

Fetched only because R27's QUOTE cites it. Recorded here so the caller can decide whether to use it.

URL: https://edbmauritius.org/newsroom/mauritius-where-innovation-meets-opportunities
  RESOLVES: yes
  PAGE IS: EDB Mauritius, "Mauritius: Where Innovation meets Opportunities" (18 Feb 2025)
  OFF-TOPIC/SPAM: no
  CLAIM KEYS: more than 100 technology start ups; 100+ (not found)
  PASSAGE: "Today, the country has more than 100 technology start ups" (trimmed at 125 characters)
  FETCH NOTE: The phrase "100+" does not appear. Hyphenated "start-ups" also appears elsewhere on the page.

---

## Summary

Rows checked: 43 of 43 (R5–R52). Distinct URLs fetched: 39 (plus 1 extra EDB page).
Unreachable or not fetched: 4 rows — R9, R19, R35 (World Bank API pages, server_error after retry) and R22 (tracxn.com, robots-disallowed). R5 resolved but its 2024/2023 values are not in the fetched content (JS-rendered).
Spam or hijacked domains: none observed. Placeholder og:title "hometest" on uom.ac.mu; StartupBlink meta shows "N/A%" and "$0" for 2026.
