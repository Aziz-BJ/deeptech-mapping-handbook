# Table 1 source fetch-check (rows R5–R52), fetcher role, no verdicts

Method: each URL from the 4th field was fetched with WebFetch. Passages are the text the fetch returned, copied as given. Long sentences were truncated by the fetch step and are marked with "…". Where a passage is a fragment or a meta description, the FETCH NOTE says so.

Coverage: 43 rows. R10 has no URL in its 4th field ("scimago ET"). 42 unique URLs were fetched. Two URLs failed after one retry each (R13, R42). No row URL repeats another row's URL.

---

R5 | URL: https://api.worldbank.org/v2/country/ETH/indicator/GB.XPD.RSDV.GD.ZS?format=json&mrnev=3
  RESOLVES: yes
  PAGE IS: World Bank API JSON, indicator "Research and development expenditure (% of GDP)" (GB.XPD.RSDV.GD.ZS); no page title or source name
  OFF-TOPIC/SPAM: no
  CLAIM KEYS: 0.27437 (2017); 0.60474 (2013)
  PASSAGE: "date":"2017","value":0.27437 … "date":"2013","value":0.60474
  FETCH NOTE: raw JSON, full load. A 2010 entry (0.24137) is also present.

R6 | URL: https://www.thereporterethiopia.com/40352/
  RESOLVES: yes
  PAGE IS: The Reporter Ethiopia, "Autonomizing Universities: Academic Freedom or Privatization?" (8 Jun 2024; modified 11 Jun 2024)
  OFF-TOPIC/SPAM: no
  CLAIM KEYS: "47 public universities"; "differentiated"; "research"; "applied"; "comprehensive"
  PASSAGE: "remedy the ills plaguing the country's 47 public universities"
  NOTE: "differentiated", "applied", "comprehensive": NONE FOUND. "research" also appears in "The former refers more to research, scientific work, and academic freedom."
  FETCH NOTE: article body loaded; page carries many ads and sponsored items.

R7 | URL: https://www.scimagojr.com/countryrank.php?year=2024&region=Africa
  RESOLVES: yes
  PAGE IS: SCImago Journal & Country Rank, "Country Rankings - Africa (2024)"
  OFF-TOPIC/SPAM: no
  CLAIM KEYS: 12,837 (2024 Documents); rank 6; 12,154 (citable); 93,482 (cumulative)
  PASSAGE: Table row, Ethiopia, 2024: Rank 6; Documents 12837; Citable documents 12154; Citations 67206 (table cells, not prose)
  NOTE: "93,482" / "93,482-like" value: NONE FOUND. The only other cumulative-type figure in the Ethiopia row is Citations 67206.
  FETCH NOTE: table loaded fully (ranks 1–58); ad-blocker notice only.

R9 | URL: https://api.worldbank.org/v2/country/ETH/indicator/SP.POP.SCIE.RD.P6?format=json&mrnev=3
  RESOLVES: yes
  PAGE IS: World Bank API JSON, indicator "Researchers in R&D (per million people)" (SP.POP.SCIE.RD.P6); no source named
  OFF-TOPIC/SPAM: no
  CLAIM KEYS: 89.03843 (2017); 43.9301 (2013)
  PASSAGE: "date":"2017","value":89.03843 … "date":"2013","value":43.9301
  FETCH NOTE: raw JSON; quoted fields only, full records exceed quote length.

R10 | URL: none (4th field is the text "scimago ET", not a URL)
  RESOLVES: no (no URL in row)
  PAGE IS: not fetched
  OFF-TOPIC/SPAM: not checked
  CLAIM KEYS: Medicine, agriculture, engineering (subject areas)
  PASSAGE: NONE FOUND (no URL to fetch)
  FETCH NOTE: the source field is a label, not a link.

R11 | URL: https://api.worldbank.org/v2/country/ETH/indicator/IP.PAT.RESD?format=json&mrnev=3
  RESOLVES: yes
  PAGE IS: World Bank API JSON, indicator "Patent applications, residents"; lastupdated 2026-10-08; no source named
  OFF-TOPIC/SPAM: no
  CLAIM KEYS: 66 (2024); 44 (2023); 16 (2022); "WIPO"
  PASSAGE: "date":"2024","value":66 … "date":"2023","value":44 … "date":"2022","value":16
  NOTE: "WIPO" not on the page.
  FETCH NOTE: raw JSON, full load; 3 records.

R12 | URL: https://allafrica.com/stories/202511180040.html
  RESOLVES: yes
  PAGE IS: allAfrica (ENA), "Africa: Ethiopian AI Institute Becoming Africa's Most Visible, Influential Institute, PM Abiy Says" (17 Nov 2025)
  OFF-TOPIC/SPAM: no
  CLAIM KEYS: patented; breast cancer; coffee; EAII
  PASSAGE: "the development of an internationally patented breast cancer detection technology" … "the AII's patented technology for diagnosing crop diseases, particularly in coffee, was also highlighted."
  NOTE: "EAII": NONE FOUND. The article uses "AII" and "Ethiopian Artificial Intelligence Institute".
  FETCH NOTE: article body loaded fully.

R13 | URL: https://www.tandfonline.com/doi/full/10.1080/2331186X.2024.2302623
  RESOLVES: no (client_error)
  PAGE IS: not retrieved
  OFF-TOPIC/SPAM: not checked
  CLAIM KEYS: ~141,700 graduates; ~32% engineering/technology
  PASSAGE: NONE FOUND
  FETCH NOTE: fetched twice (first attempt and one retry); both returned client_error. No content retrieved.

R14 | URL: https://www.insidehighered.com/blogs/world-view/meager-output-ethiopian-phds
  RESOLVES: yes
  PAGE IS: Inside Higher Ed, "The Meager Output of Ethiopian Ph.D.s" by Wondwosen Tamrat (21 Apr 2018)
  OFF-TOPIC/SPAM: no
  CLAIM KEYS: more than 500 PhDs per year; 21 in 2010/11
  PASSAGE: "Local universities now award more than 500 PhDs every year up from a low of 21 in 2010/11."
  NOTE: meta description has a variant: "Ethiopian universities now award more than 500 Ph.D.s every year, up from a low of 21 in 2010-11".
  FETCH NOTE: article text retrieved; paywall prompt present ("Register to continue reading", $119/year offer).

R16 | URL: https://allafrica.com/stories/202512120041.html
  RESOLVES: yes
  PAGE IS: allAfrica (ENA), "Ethiopia: Over 900,000 Citizens Trained in Oromia Region Under Ethio-Coders Initiative" (11 Dec 2025)
  OFF-TOPIC/SPAM: no (state news agency, reads as promotional)
  CLAIM KEYS: five million citizens; 900,000+ trained; Oromia; Ethio-Coders
  PASSAGE: "aims to provide vital online coding and digital skills training to five million citizens nationwide." … "over 900,000 citizens in the region have completed training"
  FETCH NOTE: article body loaded fully; passages are excerpts of longer sentences.

R17 | URL: https://addisfortune.news/ethiopias-looming-medical-exodus
  RESOLVES: yes
  PAGE IS: Addis Fortune, "ETHIOPIA'S LOOMING MEDICAL EXODUS" (17 Jun 2023)
  OFF-TOPIC/SPAM: no
  CLAIM KEYS: top five in Africa for doctor emigration; pay gap
  PASSAGE: "with the country ranking among the top five in Africa for doctor emigration"
  NOTE: "pay": NONE FOUND in the fetched text.
  FETCH NOTE: PARTIAL. Only the summary loaded ("You can read the full story here" link). The full article text is not in the fetched content.

R18 | URL: https://a2sv.org/
  RESOLVES: yes
  PAGE IS: A2SV Foundation, "A2SV - Africa to Silicon Valley - A2SV"
  OFF-TOPIC/SPAM: no (donation-heavy nonprofit page)
  CLAIM KEYS: 120+ global tech offers; "trains Africa's brightest software engineers"; AAU; AASTU; ASTU
  PASSAGE: "A2SV trains Africa's brightest software engineers and connects them with opportunities at top global tech companies." … "A2SV alumni have earned 120+ global tech offers…"
  NOTE: "A2SV partners with top African Universities like Addis Ababa University and University of Ghana" (names AAU only). AASTU and ASTU appear only as list labels. "AAU" as an abbreviation: NONE FOUND.
  FETCH NOTE: mostly rendered; some JS components (carousel, numbered list) only partly captured.

R19 | URL: https://jsi.com/women-in-tech-in-ethiopia-we-need-to-know-more
  RESOLVES: yes
  PAGE IS: "Women in Tech in Ethiopia: We need to know more" (20 May 2021); the page does not name the publishing organization (references USAID Digital Health Activity)
  OFF-TOPIC/SPAM: no
  CLAIM KEYS: 22 percent; 15 public universities; STEM
  PASSAGE: "enrollment in science, tech, engineering, and math (STEM) fields at 15 public universities in Ethiopia is only 22 percent."
  NOTE: "only 36 percent of students pursuing bachelor's degrees in STEM were women." Female founder share: not on this page.
  FETCH NOTE: full load.

R20 | URL: https://shega.co/news/ethiopian-embassy-links-diaspora-to-fund-local-startups-via-bantaba
  RESOLVES: yes
  PAGE IS: Shega, "Bantaba, Ethiopian Embassy Announce Partnership to Mobilize Global Capital into Ethiopian Startups" (9 May 2024; modified 10 May 2024)
  OFF-TOPIC/SPAM: no
  CLAIM KEYS: Embassy of Ethiopia (Sweden); Bantaba; Nordic; mobilizing funding
  PASSAGE (meta description): "The Embassy of Ethiopia in Sweden, in partnership with Bantaba, a platform connecting African startups with the diaspora," … "is mobilizing funding for local startups from the Ethiopian community in the Nordic region."
  FETCH NOTE: ARTICLE BODY DID NOT LOAD. Only metadata, navigation, headline and description were retrieved, so this passage is the summary only.

R21 | URL: https://addisfortune.news/ethiopia-gets-local-angel-investors
  RESOLVES: yes
  PAGE IS: Addis Fortune, "Ethiopia Gets Local Angel Investors" (27 Sep 2020)
  OFF-TOPIC/SPAM: no (sponsored banners and unrelated sidebar teasers, typical of the site)
  CLAIM KEYS: Angels Network; first local angel group; high-risk ventures; Kazana; Precise Consult
  PASSAGE: "Addis Abeba Angels Network, the first local angel investors group, has entered the scene to invest in high-risk ventures" … "Addis Alemayehou, chairperson of Kazana Group; and Henok Assefa, founder of Precise Consult."
  NOTE: the page spells it "Addis Abeba Angels Network". Article date is 2020.
  FETCH NOTE: article body loaded; COVID widget and some sidebar items did not load.

R22 | URL: https://www.undp.org/node/498916
  RESOLVES: yes
  PAGE IS: UNDP, "Partner on board to manage a $100M fund facility for Ethiopian startups and SMEs" (22 Nov 2024)
  OFF-TOPIC/SPAM: no
  CLAIM KEYS: Kuramo Capital Management; Enterprise Financing Facility; Addis Alemayehu; Hilina Resom; Kazana Fund; Renew Capital
  PASSAGE: "Kuramo has onboarded Addis Alemayehu and Hilina Resom from Kazana Fund, as local general partners in the fund." … "The Innovative Finance Lab has announced the selection of Kuramo Capital Management as the fund manager"
  NOTE: "Renew Capital": NONE FOUND.
  FETCH NOTE: full load.

R23 | URL: https://newsletter.shega.co/p/issue-119-hidden-figures
  RESOLVES: yes
  PAGE IS: Shega Weekly, "Issue 119: Hidden Figures" (29 Jan 2024)
  OFF-TOPIC/SPAM: no
  CLAIM KEYS: US$3M in 2023; "$25–35M"; (from STATUS note) "$302 million" enterprise valuation; "$95M"
  PASSAGE: "According to The Big Deal, Ethiopian startups raised $3 million last year." … "the sum raised could potentially reach $25 to $35 million, states Tech Safari."
  NOTE: "enterprise valuation" and "302": NONE FOUND. "$95M" and "Roha $42M" were not queried in this fetch.
  FETCH NOTE: newsletter body loaded. The linked sources (Big Deal, Tech Safari) did not load, so these are the newsletter's summary of them.

R24 | URL: https://www.mondaq.com/corporate-and-company-law/1728380/ethiopias-new-startup-proclamation-no-13962025
  RESOLVES: yes
  PAGE IS: Mondaq (contributed by Mekdes & Associates), "Ethiopia's New Startup Proclamation No. 1396/2025" (7 Jan 2026)
  OFF-TOPIC/SPAM: no
  CLAIM KEYS: Startup Grant Program; Fund of Funds; implementation directives pending
  PASSAGE: "The Proclamation establishes the Startup Grant Program, a program designed to provide early-stage funding…" … "the various directives and guidelines to be issued by the MInT and the Ethiopian Investment Board…"
  NOTE: "The effectiveness of this framework, however, will ultimately depend on the speed and quality of its implementation." Also "Ethiopia recently enacted the Startup Proclamation No. 1396/2025".
  FETCH NOTE: full load.

R26 | URL: https://weetracker.com/2026/07/09/better-auth-acquired-vercel-ethiopian-startup
  RESOLVES: yes
  PAGE IS: WeeTracker, "Ethiopian Startup Better Auth Acquired by Vercel After USD 5 M Seed Round" (9 Jul 2026)
  OFF-TOPIC/SPAM: no (news article; newsletter pop-ups and template leftovers)
  CLAIM KEYS: Better Auth; Vercel; acquired; founded in 2024; Bereket Engida
  PASSAGE: "Better Auth, an open-source authentication platform founded in 2024 by Ethiopian entrepreneur Bereket Engida" (sentence continues with the Vercel acquisition)
  NOTE: the row's quoted wording "has been acquired by US cloud platform Vercel" was not returned verbatim. The page text says the sentence continues with the acquisition "for an undisclosed amount". Also: "Better Auth has grown to 4.7 million weekly npm downloads and more than 850 open-source contributors."
  FETCH NOTE: full load.

R27 | URL: https://www.startupblink.com/startup-ecosystem/ethiopia
  RESOLVES: yes
  PAGE IS: StartupBlink, "Ethiopia Startup Ecosystem - Rankings, Startups, and Insights"
  OFF-TOPIC/SPAM: no (the description says total startup funding "over $0", which looks like a data error)
  CLAIM KEYS: #117 global rank; 95 startups; "97%" / "Addis"
  PASSAGE (meta description): "Ethiopia's startup ecosystem grew +4.4% in 2026, ranks #117 globally, with 95 startups and total startup funding over $0."
  NOTE: "97%", "97 percent", "Addis": NONE FOUND.
  FETCH NOTE: ONLY META DESCRIPTION RETRIEVED. Body (rankings, startup list, insights) is missing; likely JS-rendered.

R30 | URL: https://thefintechtimes.com/ethiopias-fintech-and-financial-inclusion-ecosystem-in-2026/
  RESOLVES: yes
  PAGE IS: The Fintech Times, "Ethiopia's Fintech and Financial Inclusion Ecosystem in 2026" (1 Apr 2026; byline 30 Mar 2026)
  OFF-TOPIC/SPAM: no
  CLAIM KEYS: pre-seed / seed stage; fintech; e-mobility; agritech; healthtech
  PASSAGE: "In 2026, Ethiopia's fintech landscape sits at an inflection point." … "The result is not yet a fully mature fintech ecosystem but, nonetheless, is aiming towards a structural transition."
  NOTE: "pre-seed", "seed", "e-mobility", "agritech", "healthtech", "stage": NONE FOUND.
  FETCH NOTE: full load.

R31 | URL: https://ethiopianitpark.et/
  RESOLVES: yes (canonical and og:url point to ethiopianitpark.com; no redirect indicated)
  PAGE IS: Ethiopian IT Park, "Ethiopian IT Park | East Africa's Hub for Technology & Innovation"
  OFF-TOPIC/SPAM: no
  CLAIM KEYS: "East Africa's leading technology and innovation hub"; Raxio; Tier III; 200 ha
  PASSAGE (meta description): "Ethiopian IT Park (ICT Park) is East Africa's leading technology and innovation hub."
  NOTE: "Raxio", "Tier III", "200", "hectare", "ha": NONE FOUND.
  FETCH NOTE: ONLY METADATA RETRIEVED. No body text; completeness unconfirmed.

R32 | URL: https://datareportal.com/reports/digital-2026-ethiopia
  RESOLVES: yes
  PAGE IS: DataReportal, "Digital 2026: Ethiopia" (Kepios; 8 Nov 2025)
  OFF-TOPIC/SPAM: no
  CLAIM KEYS: 29.5 million internet users; 21.7 percent; 93.2 million mobile connections
  PASSAGE: "29.5 million individuals using the internet in Ethiopia at the end of 2025" … "online penetration stood at 21.7 percent" … "A total of 93.2 million cellular mobile connections were active in Ethiopia in late 2025"
  FETCH NOTE: article text loaded; the embedded full Digital 2026 slide report did not load.

R33 | URL: https://www.iceaddis.com/
  RESOLVES: yes
  PAGE IS: iceaddis, "Home • iceaddis"
  OFF-TOPIC/SPAM: no
  CLAIM KEYS: since 2011; co-creation; Addis Ababa
  PASSAGE: "since 2011" … "We are co-creation space which facilitates technological innovations, creative projects, and startups support."
  NOTE: "#1 co-working & startup space in Addis Ababa". xHub, Orbit, blueMoon are not on this page.
  FETCH NOTE: loaded; meta description truncated.

R34 | URL: https://www.datacenterdynamics.com/en/news/raxio-launches-data-center-in-addis-ababa-ethiopia
  RESOLVES: yes
  PAGE IS: Data Centre Dynamics, "Raxio launches data center in Addis Ababa, Ethiopia" (22 Nov 2023)
  OFF-TOPIC/SPAM: no
  CLAIM KEYS: Tier III; ET1; 3MW; Raxio; AI UniPod HPC (2026)
  PASSAGE: "Raxio broke ground on the Tier III certified ET1 facility in March 2021," … "Launched this week, the facility offers capacity for 800 racks, delivering up to 3MW of IT power."
  NOTE: "AI UniPod" and "high-performance computing": NOT on this page (the UNDP quote in the row is from the UNDP page, row R47).
  FETCH NOTE: full load.

R35 | URL: https://allafrica.com/stories/202412310179.html
  RESOLVES: yes
  PAGE IS: The Ethiopian Herald via allAfrica, article dated 31 Dec 2024 (author Haile Demeke; headline not in fetched content)
  OFF-TOPIC/SPAM: no
  CLAIM KEYS: 13 industrial parks; over 90% of 177 sheds; 100,000+ jobs
  PASSAGE: "over 90 percent of the 177 manufacturing sheds across the 13 industrial parks" … "The initiative has already generated over 100,000 jobs, with ongoing efforts to create even more."
  FETCH NOTE: full load.

R36 | URL: https://allafrica.com/stories/202511170108.html
  RESOLVES: yes
  PAGE IS: ENA via allAfrica, "Ethiopia: Artificial Intelligence Institute Expanding Roles Across Health, Agriculture and Services - PM Abiy" (17 Nov 2025)
  OFF-TOPIC/SPAM: no
  CLAIM KEYS: cloud computing; large-scale data centers; data mining; robotics; drones; Mesob; 100+ e-services
  PASSAGE: "developing capabilities in cloud computing, large scale data centers, data mining, robotics and immersive technologies"
  NOTE: "drones", "Mesob", "100", "e-services": NONE FOUND.
  FETCH NOTE: full load.

R37 | URL: https://www.worldbank.org/en/businessready/about-us/covered-economies
  RESOLVES: yes
  PAGE IS: World Bank B-READY, "Geographical coverage"
  OFF-TOPIC/SPAM: no
  CLAIM KEYS: Ethiopia; B-READY 2026; Low income
  PASSAGE: "Ethiopia | Sub-Saharan Africa | Low income" (listed under "## B-READY 2026 – Covering 62 economies in addition to")
  NOTE: no scores on this page. Some body links point to a raw IP address (18.234.9.165) instead of worldbank.org.
  FETCH NOTE: full load (four economy tables, 2024–2027).

R38 | URL: https://www.genglobal.org/atlas/startup-proclamation
  RESOLVES: yes
  PAGE IS: Global Entrepreneurship Network, "The Startup Proclamation" (GEN Atlas)
  OFF-TOPIC/SPAM: no
  CLAIM KEYS: Proclamation No. 1396/2025; enacted July 2025; HoPR approved 17 Jul 2025; directives pending
  PASSAGE: "Ethiopia's House of People's Representatives unanimously approved the Startup Proclamation on July 17, 2025," … "Directive finalization remains underway as of November 2025, representing critical next step"
  NOTE: "1396": NONE FOUND on this page. The page says "The Proclamation received Council of Ministers endorsement in June 2025". The row's quote "Ethiopia recently enacted the Startup Proclamation No. 1396/2025" is from the Mondaq page (R24), not this URL.
  FETCH NOTE: full load.

R39 | URL: https://capitalethiopia.com/2025/07/20/new-startup-proclamation-enacted-to-accelerate-innovation-job-creation/
  RESOLVES: yes
  PAGE IS: Capital Newspaper, "New Startup proclamation enacted to accelerate innovation, job creation" (20 Jul 2025; author Eyasu Zekarias)
  OFF-TOPIC/SPAM: no
  CLAIM KEYS: 80% loan guarantees; income tax and VAT exemptions
  PASSAGE: "Both categories benefit from tax incentives, including exemptions from income tax and value-added tax" … "collateral incentives such as guarantees covering up to 80% of borrowed capital"
  NOTE: "5M Coders" was not queried in this fetch.
  FETCH NOTE: article body loaded fully.

R40 | URL: https://eipa.gov.et/
  RESOLVES: yes
  PAGE IS: EIPA - Ethiopian Intellectual Property Authority
  OFF-TOPIC/SPAM: no
  CLAIM KEYS: established 2003; legal protection; Innovation Fund (startup IP registration)
  PASSAGE: "EIPA was established in 2003 to provide legal protection for Intellectual property rights."
  NOTE: "Innovation Fund": NONE FOUND. The page mentions a "Technology and Innovation Support Center".
  FETCH NOTE: main content loaded; meta descriptions truncated.

R41 | URL: https://www.nampa.org/text/22797048
  RESOLVES: yes
  PAGE IS: NAMPA (Xinhua), "Ethiopia launches five-year strategy to advance economic digitization" (dateline Nov. 30, 2025)
  OFF-TOPIC/SPAM: no (unrelated Namibian photo captions in sidebar)
  CLAIM KEYS: Digital Ethiopia 2030; launched; "30 November"; Digital Ethiopia 2025; AI policy
  PASSAGE: "The Ethiopian government has launched the Digital Ethiopia 2030 Strategy"
  NOTE: "30 November": not found as written (dateline reads "Nov. 30"). "Digital Ethiopia 2025", "AI", "Artificial Intelligence": NONE FOUND. The National AI Policy (Jun 2024) claim is from the digitalpolicyalert URL in the row, which is not the 4th-field URL and was not fetched.
  FETCH NOTE: PARTIAL. Text cuts off mid-sentence ("the Office of the Ethiopian......") followed by "Restricted content".

R42 | URL: http://www.mint.gov.et/
  RESOLVES: no (robots_disallowed)
  PAGE IS: not retrieved
  OFF-TOPIC/SPAM: not checked
  CLAIM KEYS: Ministry of Innovation and Technology; Startup Proclamation; NINJA with JICA
  PASSAGE: NONE FOUND
  FETCH NOTE: fetched twice (first attempt and one retry); both returned robots_disallowed. No content retrieved.

R43 | URL: https://www.just-style.com/news/ethiopia-inaugurates-two-new-industrial-parks/
  RESOLVES: yes
  PAGE IS: Just Style, "Ethiopia inaugurates two new industrial parks" (14 Dec 2017)
  OFF-TOPIC/SPAM: no
  CLAIM KEYS: textiles; garments; agro-processing; specialisations
  PASSAGE: "with similar specialities – textiles, garments and agro-processing – to five"
  NOTE: the first paragraph uses "textile" (singular). Page metadata shows a 2021 modification date.
  FETCH NOTE: article body loaded fully.

R44 | URL: https://techafricanews.com/2026/07/23/ethio-telecom-reports-record-revenue-growth-tops-90-million-customers/
  RESOLVES: yes
  PAGE IS: TechAfrica News, "Ethio Telecom Reports Record Revenue Growth, Tops 90 Million Customers" (23 Jul 2026)
  OFF-TOPIC/SPAM: no
  CLAIM KEYS: 90.1M customers (90.12 million); telebirr 60.6M; M-Pesa 5.2M
  PASSAGE: "The state-owned operator also expanded its customer base to 90.12 million, surpassing its annual target" … "The platform reached 60.6 million customers, processed 2.61 billion transactions worth ETB 4.19 trillion"
  NOTE: "M-Pesa": NONE FOUND on this URL (the row cites Business Daily Africa for M-Pesa). The row's quote "Total customers reached 90.12 million" is not returned verbatim; the returned wording is above. "2025/26" fiscal year appears on the page.
  FETCH NOTE: full load.

R45 | URL: https://allafrica.com/stories/202602170117.html
  RESOLVES: yes
  PAGE IS: ENA via allAfrica, "Africa: Newly Launched AI UniPod Set to Transform Ethiopia Into Africa's Tech Hub" (17 Feb 2026)
  OFF-TOPIC/SPAM: no
  CLAIM KEYS: AI UniPod; Ethiopian Artificial Intelligence Institute; Addis Ababa University; UNDP; Timbuktoo; NBE–UNDP Innovative Finance Lab
  PASSAGE: "Ethiopian Artificial Intelligence Institute has officially launched the Artificial Intelligence University Innovation Pod" … "Addis Ababa University, and the United Nations Development Programme (UNDP) through its Timbuktoo Initiative"
  NOTE: "Innovative Finance Lab" and "National Bank": NONE FOUND. The row's quote "The AI UniPod is a collaborative effort established by the Ethiopian Artificial Intelligence Institute" was not returned verbatim.
  FETCH NOTE: full load.

R46 | URL: https://www.gsma.com/newsroom/press-release/ethiopias-digital-economy-to-contribute-etb-1-3-trillion-to-gdp-by-2028-unlocking-jobs-and-growth-through-telecom-and-policy-reforms/
  RESOLVES: yes
  PAGE IS: GSMA press release, "Ethiopia's Digital Economy to Contribute ETB 1.3 trillion to GDP by 2028, Unlocking Jobs and Growth through Telecom and Policy Reforms" (24 Oct 2024)
  OFF-TOPIC/SPAM: no
  CLAIM KEYS: ETB 1.3 trillion; 2028; 24 Oct 2024; ~120M population (not queried)
  PASSAGE: "24th October 2024, Addis Ababa: Ethiopia's digital economy could add over ETB 1.3 trillion to GDP by 2028, according to the GSMA's new report,"
  NOTE: "120" population: not queried. Page footer shows a 2026 copyright, so the cached copy was captured after publication.
  FETCH NOTE: full load.

R47 | URL: https://www.undp.org/ethiopia/press-releases/ethiopia-launches-ai-unipod
  RESOLVES: yes
  PAGE IS: UNDP Ethiopia, "Ethiopia Launches an AI UniPod" (16 Feb 2026)
  OFF-TOPIC/SPAM: no
  CLAIM KEYS: located within EAII HQ; robotics; HPC; timbuktoo; manufacturing hub
  PASSAGE: "Located within the Ethiopian Artificial Intelligence Institute's headquarters in Addis Ababa," … "The facility includes advanced laboratories, robotics equipment, high-performance computing systems,"
  NOTE: "manufacturing" and "central point": NONE FOUND on this page. "This is the core ethos of our timbuktoo initiative." appears. The timbuktoo hub quote in the row is from techcabal.com, which is not the 4th-field URL and was not fetched.
  FETCH NOTE: full load.

R48 | URL: https://www.fanamc.com/english/amp/startup-ethiopia-exhibition-showcases-aspiration-and-innovation-of-participants-pm-abiy/
  RESOLVES: yes
  PAGE IS: Fana Media Corporation (FBC English), "Startup Ethiopia Exhibition showcases aspiration and innovation of participants: PM Abiy" (11 Apr 2024)
  OFF-TOPIC/SPAM: no (sidebar "Related Posts" are unrelated; not article text)
  CLAIM KEYS: "Addis Ababa, April 11, 2024 (FBC)"; Startup Ethiopia Exhibition; Science Museum
  PASSAGE: "Addis Ababa, April 11, 2024 (FBC) – Prime Minister Abiy Ahmed (PhD) has visited the ongoing" … "Startup Ethiopia Exhibition at the Science Museum in Addis Ababa."
  NOTE: "annual" (national expo) not checked; the page does not describe the expo as annual in the passages returned.
  FETCH NOTE: article body loaded; meta description truncated.

R49 | URL: https://www.jica.go.jp/english/activities/issues/private_sec/project_ninja/news/2023/1516994_47860.html
  RESOLVES: yes
  PAGE IS: JICA, "Event Report 'Ethiopia NINJA Acceleration Program Graduation'" (article dated 30 Aug 2023; event held 15 Aug 2023)
  OFF-TOPIC/SPAM: no
  CLAIM KEYS: six startups as finalists; MInT; BCG 15-year master plan
  PASSAGE: "the six startups that were selected as finalists" … "the Ministry of Innovation and Technology of Ethiopia (MInT)"
  NOTE: "BCG" and "master plan": NONE FOUND. The BCG claim in the row is from ethiopianbusinessreview.net, which is not the 4th-field URL.
  FETCH NOTE: full load; meta description empty; closing paragraph duplicated.

R50 | URL: https://xhubaddis.com/
  RESOLVES: yes
  PAGE IS: xHub Addis, page title "Xhubaddis – My WordPress Blog" (default WordPress tagline still in title)
  OFF-TOPIC/SPAM: no
  CLAIM KEYS: incubation and acceleration hub; trained, mentored, coached; blueMoon (4-month, equity-backed program); Mastercard Fdn; Orbit
  PASSAGE: "xHub Addis is an incubation and acceleration hub where enthusiastic entrepreneurs are trained, mentored, and coached."
  NOTE: "Mastercard", "Young Africa Works", "blueMoon", "Orbit": NONE FOUND. The page says "xHub takes great care in considering which startups make it through." and "After the incubation is complete, you become a part of the xHub alumni network."
  FETCH NOTE: PARTIAL RENDER. Quick-facts counters show 0, events carousel empty, one testimonial repeated three times, event dates refer to 2022.

R51 | URL: https://allafrica.com/stories/202105270564.html
  RESOLVES: yes
  PAGE IS: AllAfrica (sponsored content from a Mastercard Foundation partner), "First 137 Business Mentors and 20 Startups to Graduate under the Young Africa Works in Ethiopia Program" (27 May 2021)
  OFF-TOPIC/SPAM: no (sponsored, promotional tone)
  CLAIM KEYS: 137 business mentors; Mastercard Foundation; Jobs Creation Commission; xHub/CALS
  PASSAGE: "Ethiopia's first cohort of 137 business mentors for startups and SMEs" … "a partnership with the Mastercard Foundation and Jobs Creation Commission"
  NOTE: "CALS/xHub's mission is to provide a robust support system for entrepreneurs." Row's "certified" wording: not in the passages returned.
  FETCH NOTE: full load.

R52 | URL: https://documents1.worldbank.org/curated/en/099040725181024798/text/P179040-0974c13c-8f5c-4ea7-9349-c3d90fcda631.txt
  RESOLVES: yes
  PAGE IS: The World Bank, "Implementation Status & Results Report: Ethiopia Digital ID for Inclusion and Services Project (P179040)" (ISR, dated 07 Apr 2025; archived ISR03691)
  OFF-TOPIC/SPAM: no
  CLAIM KEYS: P179040; IDA $350M (300.00 + 50.00); 93M Fayda IDs by 2028; UNDP; Mastercard Fdn
  PASSAGE: "Ethiopia Digital ID for Inclusion and Services Project (P179040)" … "Number of people in Ethiopia who have received a Fayda ID" target 93,000,000.00 (Dec/2028)
  NOTE: table rows: "IDA-74630 Effective 300.00 302.70 0.00 33.64 268.86 11.12%"; "IDA-E2720 Effective 50.00 50.54 0.00 3.89 46.65 7.70%". "93 million" as written: NONE FOUND. "Fayda ID registration reached over 13 million people" (Section 4.1). UNDP and Mastercard Fdn: not queried.
  FETCH NOTE: full load; Section 7.1 chart shows no data and Section 9 is blank.

---

## Summary

- Rows checked: 43 (R5–R52, Table 1). 42 unique URLs fetched; R10 has no URL.
- Unreachable: 2 (R13, tandfonline client_error; R42, mint.gov.et robots_disallowed). Each was tried twice.
- Spam or hijacked domains: none observed.
- Partial or metadata-only fetches: R17, R20 (body not loaded), R27 and R31 (metadata only), R41 (cut off), R50 (partial render).
- Row quotes not returned verbatim by the fetch (page text differs): R26, R44, R45. For R38, the "1396/2025" quote in the row is from a different URL (Mondaq).
