# Tanzania — audit research (2026-10-23)

Read-only audit. Sheet not edited. Current tab text saved at /home/claude/audit/tanzania_current.txt.
Row-mapping caveat: the gviz text export collapses blank rows; rows were mapped to the template layout (Table 1 indicators 5–52 in template order; Table 2 actors assumed at the top of each band). Confirm cell positions before writing.
Search caveat: the shared WebSearch budget ran out mid-audit, so a few blank-fills (tech parks, HPC, angels, research-centre count) were not attempted.

### Structural
- ISSUE B1 — banner reads "x Counntry Analysis: Tanzania" (typo "Counntry"; stray "x" likely in A1) — fix typo if not template-wide.
- OK B3 — "(1) Country Snapshot — Tanzania".
- ISSUE B54 — "(2) Country Snapshot — Tanzania @" — stray "@" at end — remove.
- OK C100 — "Tanzania — Preliminary Reading".
- OK — No Ethiopia template leftovers (Kubik, iCog, Renew Capital, iceaddis, AAU, ILRI, NINJA, ANDE) found. (R101 mentions Mauritius only as a comparison.)
- OK — Column H blank on all rows.
- OK — All column E sector values are in the allowed list.
- ISSUE F8, F24, F42 — Wikipedia used as source — replace with COSTECH Act (tanzlii) / ministry site (see Table 1).
- ISSUE F5 — Statista page is paywalled (value masked) and the 2022 label does not match UIS (latest 2013) — replace.
- ISSUE F7 — scimagojr country page gives a cumulative count, not recent output — replace with annual WB/UIS series.
- ISSUE G94 — worldbank.org homepage, not project page — use projects.worldbank.org P160766.
- ISSUE G58, G63, G75, G76 — official websites blank though they resolve — add (see Table 2).
- OK — Table 3 rows 101–107 filled with prose.
- ISSUE depth — only 17/48 Table 1 rows and 15 actors filled; thinner than the reference style. This audit adds 18 Table 1 rows and 3 actors.

### Table 1
R5 | 0.51% of GDP (2013, latest UIS) | Below 1% target; SSA avg ~0.3–0.4% | https://data.worldbank.org/indicator/GB.XPD.RSDV.GD.ZS?locations=TZ | QUOTE: "2013: 0.51456" (WB API GB.XPD.RSDV.GD.ZS; UIS API EXPGDP.TOT returns the same 2007/2010/2013 values only) | STATUS: corrected | WAS: 0.52% of GDP (2022) — statista.com/statistics/1345215 (value paywalled; UIS has no 2022 value)
R6 | 56 approved university institutions (Aug 2026) | All fields; 24 public, 32 private | https://tcu.go.tz/sites/default/files/public_notices/2026-07/LIST%20OF%20UNIVERSITY%20INSTITUTIONS%20IN%20TANZANIA%20AS%20OF%2011%20AUGUST_2026.pdf | QUOTE: "the number of approved university institutions operating in Tanzania is 56" / "24 are public-owned and 32 are private-owned university institutions" | STATUS: new (note: not STEM-only; lists in PDF sum to 61, stated total 56)
R7 | 1,453 S&T journal articles (2023) | Up from 1,203 (2022); ~40k cumulative | https://data.worldbank.org/indicator/IP.JRN.ARTC.SC?locations=TZ | QUOTE: "2023: 1452.53" / "2022: 1203.29" (WB API); second source SCImago "40098" total docs, H-index 262 | STATUS: updated-newer | WAS: ~40,098 cumulative Scopus documents; H-index 262; not annual
R8 | COSTECH (Act No. 7 of 1986) coordinates research | Statutory coordinator; no centre count found | https://tanzlii.org/akn/tz/act/1986/7 | QUOTE: "to monitor and co-ordinate the activities relating to scientific research and technology development" | STATUS: corrected (source) | WAS: source en.wikipedia.org/wiki/Tanzania_Commission_for_Science_and_Technology. Note: indicator asks for a number; still a gap.
R9 | ~19 researchers per million (2013) | Latest UIS value; GII 2025 shows n/a | https://data.worldbank.org/indicator/SP.POP.SCIE.RD.P6?locations=TZ | QUOTE: "2013:19.31703" (WB API; 2010: 36.24) | STATUS: new
R10 | — | — | — | QUOTE: — | STATUS: blank-keep
R11 | 132 patent applications; 0 resident (2024) | Non-resident filings; 55 grants | https://www.wipo.int/edocs/statistics-country-profile/en/tz.pdf | QUOTE: "Total applications … 132 ↑76% 94th" / "Resident applications 0" / "Patent Grants 55 ↑150%" (PDF text layout jumbled — verify visually before entry) | STATUS: new
R12 | University–industry R&D collaboration ranked 42nd (GII 2025) | Listed strength; score 44.8 | https://www.wipo.int/edocs/gii-ranking/2025/tz.pdf | QUOTE: University–industry R&D collaboration score 44.8, rank 42 | STATUS: new
R13 | 13.7% of graduates in science & engineering (2024) | GII 2025; rank 109/139 | https://www.wipo.int/edocs/gii-ranking/2025/tz.pdf | QUOTE: "Science and engineering graduates, % … 13.7" rank 109 | STATUS: new
R14 | — | — | — | STATUS: blank-keep
R15 | — | — | — | STATUS: blank-keep
R16 | — | — | — | STATUS: blank-keep
R17 | — | — | — | STATUS: blank-keep
R18 | — | — | — | STATUS: blank-keep
R19 | 16% of startups female-led (2024) | 62% male-led; 22% mixed teams | https://tsa.co.tz/storage/documents/w9Fsk1RQDCUKtfNiUXxOGijbCajKBHeuB8SNKwxx.pdf | QUOTE: "16.03% are female-led, 61.66% male-led, and 22.30% co-founded by mixed-gender teams." | STATUS: new
R20 | — | — | — | STATUS: blank-keep
R21 | — | — | — | STATUS: blank-keep
R22 | — | — | — | STATUS: blank-keep
R23 | US$12M raised in 2025 ($7M equity, $5M debt) | Partech 2025; H1 2026 rebound to $52M | https://www.ippmedia.co.tz/the-guardian/news/local-news/read/tech-solutions-sub-sector-raises-12m-across-2025-2026-01-29-113947 | QUOTE: "A TOTAL of $12m in equity and debt financing was secured by technology solutions firms" / "$7m in equity funding and an additional $5m in debt financing" (citing latest Partech report). Second source for current trend: The Citizen 5 Aug 2026 "attracting $52 million in startup funding between January and June this year" per Africa: The Big Deal (https://thecitizen.co.tz/tanzania/news/national/tanzania-startups-are-on-course-for-first-ever-100-million-funding-year-5547294) | STATUS: updated-newer | WAS: US$43M (Q3 2024); 3rd in Africa / Up from $25M (2023) — tanzaniainvest (Q3 quarter, not annual; $25M comparison ambiguous)
R24 | NFAST: statutory research grant/loan fund | Est. s.23 COSTECH Act; COSTECH-run | https://tanzlii.org/akn/tz/act/1986/7 | QUOTE: "There is hereby established a fund which shall be known as the National Fund for the Advancement of Science and Technology." (also casrai.org: "financing research and technology development by way of grant or loan") | STATUS: corrected (source) | WAS: source Wikipedia
R25 | — | — | — | STATUS: blank-keep
R26 | — | — | — | STATUS: blank-keep
R27 | 1,041 known active startups (2024) | +24% YoY; all sectors, not deep-tech | https://tsa.co.tz/storage/documents/w9Fsk1RQDCUKtfNiUXxOGijbCajKBHeuB8SNKwxx.pdf | QUOTE: "the number of mapped startups grew by 24% reaching 1,041" | STATUS: corrected | WAS: ~61 startups tracked (StartupBlink — that is StartupBlink's own listing, not ecosystem size)
R28 | — | — | — | STATUS: blank-keep (TSA report has no survival data)
R29 | ~74% of founders hold university degrees | >85% Tanzanian-university graduates | https://tsa.co.tz/storage/documents/w9Fsk1RQDCUKtfNiUXxOGijbCajKBHeuB8SNKwxx.pdf | QUOTE: "About 74% of founders held university degrees" / "Over 85% of startup founders were graduates of Tanzanian universities" | STATUS: new
R30 | SaaS (21%) and AgriTech (17%) lead; 70% pre-revenue | TSA 2024; early-stage, few deep-tech | https://tsa.co.tz/storage/documents/w9Fsk1RQDCUKtfNiUXxOGijbCajKBHeuB8SNKwxx.pdf | QUOTE: "Software as a Services (20.97%) and AgriTech (16.79%) emerging as the top sectors." / "70.3% of tracked Tanzanian startups were still pre-revenue" | STATUS: corrected | WAS: SaaS, AgriTech, e-commerce, HealthTech, FinTech (only first two stated as top)
R31 | — | — | — | STATUS: blank-keep
R32 | 31% of population uses internet (2024) | Up from 23% (2021) | https://data.worldbank.org/indicator/IT.NET.USER.ZS?locations=TZ | QUOTE: "2024: 31.16209984" / "2021: 22.87540054" | STATUS: new
R33 | Buni Hub (2011), DTBi, Kiota Hub, Seedspace | Dar es Salaam-centred hub cluster | https://digestafrica.com/tanzania-innovation-ecosystem | QUOTE: "In 2011, Buni HubKinu Co-Creation Hub and Mara Space where the only players in Dar es Salaam with actual physical spaces"; "DTBI was the first to be established as a business incubator in Tanzania" | STATUS: corrected | WAS: Buni Hub (COSTECH, est. 2011) / 350+ members; mini fab lab (page does not state members, fab lab or COSTECH)
R34 | — | — | — | STATUS: blank-keep
R35 | — | — | — | STATUS: blank-keep
R36 | — | — | — | STATUS: blank-keep
R37 | — | — | — | STATUS: blank-keep (World Bank Doing Business discontinued)
R38 | Draft National Startup Policy, not yet adopted (Mar 2026) | Initiated by Ministry of Comms & IT | https://dailynews.co.tz/startup-identity-crisis-ends-with-landmark-national-policy/ | QUOTE: "review and refine Tanzania's first-ever draft National Startup Policy"; "Currently, Tanzania does not have a legal definition of what constitutes a startup" (21 Mar 2026). Also Daily News 16 Feb 2026: "The draft Start-ups Policy 2026 has also been finalised and submitted for government approval." | STATUS: updated-newer | WAS: same finding, source thecitizen …5391624 (paywalled; body not readable, does not name the ministry)
R39 | Draft PE & VC Regulations 2024 | Fund managers licensed by CMSA | https://velmalaw.co.tz/news/draft-tanzania-private-equity-and-venture-capital-regulations-2024/ | QUOTE: "The draft Capital Markets and Securities (Private Equity and Venture Capital) Regulations 2024 will, if passed into law:" | STATUS: existing-ok (note tweak optional; alternative fill: Daily News 16 Feb 2026 "Preparations are underway for the ICT Start-ups Development Fund")
R40 | TISC network: 50+ institutions since 2015 | Facilitated 41 patent applications | https://allafrica.com/stories/202507290224.html | QUOTE: "the network has so far facilitated the filing of 41 patent applications" / "More than 50 institutions now participate in the network" | STATUS: new (article undated, ~Jul 2025)
R41 | Digital Economy Strategic Framework 2024–2034 | Six pillars incl. digital innovation culture | https://dig.watch/resource/the-tanzania-digital-economy-strategic-framework-2024-2034 | QUOTE: "The Tanzania Digital Economy Strategic Framework 2024–2034"; pillar "Digital innovation culture and enabling technologies" | STATUS: new
R42 | MoEST (via COSTECH) for STI; MCIT for digital | Split mandate across two ministries | https://www.mawasiliano.go.tz/ | QUOTE: "Ministry of Communication and Information Technology" (site meta); COSTECH parent per cgs.costech.or.tz title "THE MINISTRY OF EDUCATION, SCIENCE AND TECHNOLOGY (MoEST)" | STATUS: corrected | WAS: COSTECH; Ministry of Communications & ICT / Coordinate STI — source Wikipedia
R43 | — | — | — | STATUS: blank-keep
R44 | — | — | — | STATUS: blank-keep
R45 | — | — | — | STATUS: blank-keep
R46 | — | — | — | STATUS: blank-keep
R47 | — | — | — | STATUS: blank-keep
R48 | Tanzania Start-up Week (Dec 2025 edition) | Policy reform and investment-readiness focus | https://www.thecitizen.co.tz/tanzania/news/national/tanzania-start-up-week-opens-with-strong-calls-for-policy-reform-investment-readiness-and-innovation-leadership-5283188 | QUOTE: "Tanzania Start-up Week opens with strong calls for policy reform, investment readiness and innovation leadership" (1 Dec 2025) | STATUS: new
R49 | Sahara Accelerator (Sahara Ventures) | Equity-free; MVP and post-revenue startups | https://saharaventures.com/ | QUOTE: "An equity-free, venture-backed program fast-tracking Africa's most promising MVP and post-revenue startups" | STATUS: new
R50 | DTBi — COSTECH ICT business incubator | Tanzania's first business incubator | https://dailynews.co.tz/dtbi-commits-support-to-innovation-sector/ | QUOTE: "under the umbrella of The Tanzania Commission for Science and Technology (COSTECH)"; "an ICT-based Business Incubator" | STATUS: new
R51 | — | — | — | STATUS: blank-keep
R52 | Digital Tanzania Project ($150M, World Bank) | Approved May 2021 | https://documents1.worldbank.org/curated/en/099052724134551535/pdf/P1607661a4757c05a1920d1f6c62d40cb0e.pdf | QUOTE: "APPROVED ON MAY 27, 2021"; financing table "TOTAL 150.00 150.00" (US$ m) | STATUS: existing-ok

### Table 2
R57 | COSTECH | Government/Policy | Innovation Policy & Ecosystem Support | Commission for science & tech; runs NFAST & Buni | https://www.costech.or.tz/ | Est. by Act No. 7 of 1986 | SOURCE: https://tanzlii.org/akn/tz/act/1986/7 | QUOTE: "There is established a Commission which shall be known as the Tanzania Commission for Science and Technology." | STATUS: existing-ok (site is a JS app titled "COSTECH"; resolves)
R58 | Ministry of Communication and Information Technology | Government/Policy | Software & Digital Infrastructure | Developing first National Startup Policy | https://www.mawasiliano.go.tz/ | Leads startup policy drafting | SOURCE: https://www.mawasiliano.go.tz/ ; https://dailynews.co.tz/startup-identity-crisis-ends-with-landmark-national-policy/ | QUOTE: "Ministry of Communication and Information Technology"; ministry "initiated the development of a National Startup Policy" | STATUS: existing-fix-name,website (WAS name "Ministry of Communications & ICT", website blank)
R59–R62 | — | STATUS: blank-keep
R63 | University of Dar es Salaam (UDSM) | University | Science-Based Innovation | Oldest, largest public university | https://www.udsm.ac.tz/ | Est. 1961; 35,000+ students | SOURCE: https://www.udsm.ac.tz/ | QUOTE: "The University of Dar es Salaam is the oldest and biggest public university in Tanzania." / "It was established on 25th October, 1961." / "We have more than 35,000 students" | STATUS: existing-fix-website,notes (WAS notes "120+ professors; strong marine science" — unsourced)
R64 | Nelson Mandela African Institution of Science & Technology (NM-AIST) | University | Engineering & Applied Technology | Postgraduate SET institute (Master's/PhD) | https://nm-aist.ac.tz/ | Runs incubation programme | SOURCE: https://nm-aist.ac.tz/ | QUOTE: "Invitation to Apply for Admission into Master's and PhD Programmes"; "Open Call for Incubation Program at NM-AIST" | STATUS: existing-fix-notes (WAS "Pan-African SET network" — not stated on site; "research-intensive" not quotable)
R69 | Ifakara Health Institute (IHI) | Research institute | Biotech & Biomedical Research | Biomedical, clinical-trial and health-systems research | https://ihi.or.tz/ | 70 years in 2026; Bagamoyo, Ifakara, Dar | SOURCE: https://ihi.or.tz/ | QUOTE: "Ifakara Health Institute (IHI) is a leading health research organization in Africa" | STATUS: new
R70 | National Institute for Medical Research (NIMR) | Research institute | Biotech & Biomedical Research | Ministry of Health's national health research body | https://www.nimr.or.tz/ | Est. 1980; HQ Dodoma | SOURCE: https://www.nimr.or.tz/ | QUOTE: "the research hub of Tanzania's Ministry of Health"; "was established in 1980 with a core team of 13 scientists" | STATUS: new
R71 | Tanzania Agricultural Research Institute (TARI) | Research institute | Agriculture & Food Systems | National agricultural research and innovation hub | https://www.tari.go.tz/ | 20 research centres | SOURCE: https://www.tari.go.tz/ | QUOTE: "kitovu cha Taifa cha ubunifu wa kilimo, ubora wa utafiti" (national hub of agricultural innovation, research quality); centre lists 1–20 | STATUS: new
R72–R74 | — | STATUS: blank-keep
R75 | NALA | Startup | Software & Digital Infrastructure | Remittances to Africa; Rafiki B2B payments | https://www.nala.com/ | US$40M Series A (Jul 2024, Acrew) | SOURCE: https://techcrunch.com/2024/07/09/nala-series-a/ | QUOTE: "a remittance startup that is now widening its portfolio through a new B2B payments platform"; "$40 million equity" | STATUS: existing-fix-description,website,notes (WAS "first Tanzanian YC grad" — not supported; Citizen only says app was "nominated by Y-Combinator")
R76 | Ramani | Startup | Digital Transformation & Digital Economy | Trade finance & import clearing for distributors | https://www.ramani.io/ | US$32M Series A (2022); pivoted from supply-chain SaaS | SOURCE: https://techcabal.com/2022/11/23/ramani-raises-32-million-series-a-to-digitise-tanzanias-supply-chain/ ; https://www.ramani.io/ | QUOTE: "$32 million Series A equity and debt round"; site: "Ramani finances and clears your trade." | STATUS: existing-fix-description,sector,website (WAS "Cloud supply-chain + POS for micro-distributors"; sector Software & Digital Infrastructure)
R77 | WASSHA | Startup | Climate Tech & Low-Carbon Materials | Solar LED lantern/battery rental via local kiosks | (leave blank — see notes) | Japan-HQ; ops in TZ via WASSHA PLUS Ltd; ¥300M loan Aug 2025 | SOURCE: https://sogyotecho.jp/news/20250815wassha/ | QUOTE: operates in "タンザニア、ウガンダ、モザンビーク、コンゴ民主共和国、ナイジェリアの5か国で"; "約6600店舗のネットワーク" | STATUS: existing-fix-description,notes. wassha.com contains injected unrelated online-casino content (likely compromised) — do not add as website. Note: Japanese-founded, not a Tanzanian-founded startup.
R78–R80 | — | STATUS: blank-keep
R81 | Sahara Ventures | Investor/ecosystem builder | Innovation Policy & Ecosystem Support | Ecosystem builder + accelerator | https://saharaventures.com/ | Runs Sahara Accelerator | SOURCE: https://saharaventures.com/ | QUOTE: "delivered through consultancy, acceleration and investment" | STATUS: existing-ok
R82–R86 | — | STATUS: blank-keep
R87 | Buni Hub | Innovation hub | Innovation Policy & Ecosystem Support | COSTECH/TANZICT maker space for youth | (blank) | Started 2011; 400 TANZICT members (2016) | SOURCE: https://3dprint.com/118202/buni-hub-tanzanian-students/amp/ | QUOTE: "a maker lab of sorts that started in 2011"; TanzICT program "has 400 members, including majority students" | STATUS: existing-fix-description,notes (WAS "COSTECH-run hub; 350+ members, mini fab lab" — 350 not found). No 2025–26 evidence of operation found before search budget ran out — verify.
R88 | Dar Teknohama Business Incubator (DTBi) | Incubator | Software & Digital Infrastructure | COSTECH ICT business incubator | (blank; dtbi.or.tz blocked fetch) | First incubator in Tanzania | SOURCE: https://dailynews.co.tz/dtbi-commits-support-to-innovation-sector/ | QUOTE: "under the umbrella of The Tanzania Commission for Science and Technology (COSTECH)" | STATUS: existing-fix-description,notes (WAS "Not-for-profit…"; "COSTECH + World Bank infoDev" — infoDev link not found)
R89–R92 | — | STATUS: blank-keep
R93 | Tanzania Startup Association (TSA) | Business support | Innovation Policy & Ecosystem Support | Umbrella membership body for startups | https://tsa.co.tz/ | Publishes ecosystem status report | SOURCE: https://tsa.co.tz/ | QUOTE: "A membership-based umbrella organisation that brings together stakeholders of Tanzania's startup ecosystem" | STATUS: existing-ok
R94 | World Bank (Digital Tanzania Project) | Development partner | Innovation Policy & Ecosystem Support | US$150M connectivity & digital ecosystem | https://projects.worldbank.org/en/projects-operations/project-detail/P160766 | Approved May 2021 | SOURCE: WB restructuring paper (R52 URL) | QUOTE: "APPROVED ON MAY 27, 2021" | STATUS: existing-fix-website (WAS https://www.worldbank.org/)
R95 | — | STATUS: blank-keep
R96 | StartupBlink | Ecosystem index | Innovation Policy & Ecosystem Support | Startup ecosystem ranking & data | https://www.startupblink.com/startup-ecosystem/tanzania | TZ #120 global (2026); 61 listed | SOURCE: same | QUOTE: "Tanzania's startup ecosystem grew +17.8% in 2026, ranks #120 globally, with 61 startups" | STATUS: existing-fix-notes (WAS "TZ ~116th global (2025)")

### Table 3
R101 | Nascent-to-emerging. Larger absolute research output and population than Mauritius but thinner per-capita capacity and weaker enabling regulation. | STATUS: existing-ok
R102 | Funding rebounding: US$52M in H1 2026 (Africa: The Big Deal) after only ~US$12M in 2025 (Partech); 1,041 active startups mapped in 2024; scaled FinTech (NALA, Ramani); strong health/agri research base (Ifakara, NIMR, TARI); hubs (Buni, DTBi, Sahara); donor engagement (World Bank Digital Tanzania). | STATUS: rewritten
R103 | No adopted startup policy (draft still under review in 2026); R&D last measured at 0.51% of GDP (2013) with ~19 researchers per million and no recent R&D survey; tertiary enrolment ~4%; volatile, foreign-dependent funding; 70% of startups pre-revenue; deep-tech (vs digital services) still shallow. | STATUS: rewritten
R104 | FinTech/payments, AgriTech, CleanTech/off-grid energy, and digital SaaS. | STATUS: existing-ok (could add health/biomedical research translation)
R105 | Donor-supported, hub-and-cluster ('Silicon Dar') model with government (COSTECH) coordination. | STATUS: existing-ok
R106 | Emerging (early-stage, funding momentum but weak institutional/regulatory scaffolding). | STATUS: existing-ok
R107 | Adoption timeline of the National Startup Policy and ICT Start-ups Development Fund; a fresh R&D survey (GERD, researchers); STEM/PhD graduate counts; how much funding is genuine deep-tech; local vs foreign investor share. | STATUS: rewritten

### Data gaps
- R&D % GDP and researchers per million: UIS latest is 2013; no newer official value found (GII 2025 lists n/a).
- Number of research centres (R8): no official count of R&D institutions found.
- Annual STEM graduate counts, PhD graduates, engineers/scientists, brain drain, diaspora: no source found.
- University research focus areas, research commercialisation, corporate funding, angel networks, deep-tech investors, exits, survival rate: not sourced.
- Tech parks, HPC/AI compute, industrial base, key industries, corporate innovation, PPPs, mentorship: not attempted after search budget ran out.
- Patent figure (R11): WIPO profile text layout is jumbled; confirm 132/0/55 visually.
- Full-year 2025 Africa: The Big Deal figure for Tanzania not found (Partech used).
