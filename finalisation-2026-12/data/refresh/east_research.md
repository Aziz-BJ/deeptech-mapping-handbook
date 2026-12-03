# Refresh pass — EAST group research (3 Dec 2026)

Status: COMPLETE (16/16 items decided; 15 UPDATE, 1 KEEP; 1 T3 follow-on)

Items: 16 (Kenya 31; Sudan 48, 25, 45, 30, 38; Somalia 6, 49; Ethiopia 44, 6; Djibouti 46; Uganda 6, 34; Rwanda 30, 6; Burundi 52).
WebSearch used: 10 / 10 (S1 GEW Sudan; S2 Konza; S3 Uganda NCHE; S4 Uganda ITU; S5 Rwanda StartupBlink; S6 Rwanda HEC; S7 Burundi PAFEN (FR); S8 Djibouti DPFZA; S9 Ethiotel; S10 VC4A Sudan).

## Note on fetching
WebFetch refuses any URL that did not come from a WebSearch result in this session ("PROVENANCE_REQUIRED"; blocked: genglobal GEW article on first try, https://www.orangecorners.com/country/sudan/). So every page I fetched was first surfaced by one of my searches. Where I could not re-fetch a page, I rely on the verbatim quote that a Phase 2 cross-checker recorded after re-fetching it. Each such case is marked "(checker re-fetch, date)".

## Kenya R31 — UPDATE
- Current: "Konza Technopolis: 5,000+ acres, 65 km SE of Nairobi" | "Phase 1 c. 400 acres; national data centre" | konza.go.ke [link removed: compromised domain] (compromised: betting spam, banned).
- Search S2 (EN) for the same facts on another domain. The hits were konza.go.ke pages (banned), Wikipedia/wikiwand (banned), IASP news (undated, no size), The Star (2024), The Standard, and Citizen Digital (2026).
- Evidence: Citizen Digital, "Konza after dark: The 24-hour economic push", "October 29, 2026 08:17 (EAT)" (updated 3 Dec 2026), Citizen Reporter. https://citizen.digital/article/konza-after-dark-the-24-hour-economic-push-n393052
  - "The 5,000-acre development has approximately 40 kilometres of internal roads"
  - "includes an operational, Tier III Uptime-certified National Data Centre"
  - "The Kenya Advanced Institute of Science and Technology has also been completed and operationalised"
  - "The Open University of Kenya and Riara University are among the institutions operating from Konza"
  - Spam check: none (site navigation and sister products only).
- Dropped: "65 km SE of Nairobi" and "Phase 1 c. 400 acres". They are not on the new page and rested on the compromised source.
- IASP news "National Data Centre at Konza Technopolis nears completion" (https://www.iasp.ws/activities/news/national-data-centre-at-konza-technopolis-nears-completion) is undated, gives no size and is older ("nears completion"), so it is not used. The adjacent KSA EO Innovation Lab lead was not needed.
- Proposed entry: see east_proposed.json (kenya 31).

## Sudan R48 — UPDATE
- Current: "GEW Sudan 2022 (Khartoum), 20+ startups exhibited" | "Pre-war; no recent large event found" | genglobal GEW Sudan 2022.
- Search S1 (EN). Evidence: GEN, "Entrepreneurship in Sudan: Challenges, Opportunities, and Resilience", 19 Nov 2025 (Khansa Alhag, GEN Ambassador for Sudan). https://www.genglobal.org/sudan/news/entrepreneurship-sudan-challenges-opportunities-and-resilience
  - "249Startups is launching Global Entrepreneurship Week – Sudan with the Sudan Business Exhibition in Port Sudan."
  - Theme "Entrepreneurship in Sudan: Challenge and Resilience." No counts and no exact event dates. No spam.
- I also read GEN's "Global Entrepreneurship Week Sudan: A Legacy of Hope…" (https://www.genglobal.org/global-entrepreneurship-week/news/global-entrepreneurship-week-sudan-legacy-hope-still-sustains). It is undated, with no 2025 or 2026 counts, so it is not used.
- The current note "no recent large event found" no longer holds. The 2022 fact moves to the note.
- Proposed entry: see east_proposed.json (sudan 48).

## Uganda R6 — UPDATE (flag: page date inferred)
- Current: "~60 universities (12 public, 40 private)" | "Ministry of Education count; not STEM-only" | pulse.ug (2024). The parts add up to 52, not ~60.
- Search S3 (EN). The NCHE homepage https://www.unche.or.ug/ shows JavaScript counters only ("Registered Institutions 0"; latest news 28 Oct 2026). The NCHE SHE 2020/21 and 2018/19 reports are older.
- Evidence: Daily Monitor, "NCHE reviewing 700 university programmes", https://www.monitor.co.ug/uganda/news/education/nche-reviewing-700-university-programmes-5562924
  - "Currently, NCHE has accredited 60 universities, some of which are public, private and those holding provisional licences" (the sentence goes on with other categories; the fetch tool cut it).
  - Date: the page text prints no date or byline. The context is 2026: the reforms apply "in the 2027/2028 academic year" and "before the 2027/2028 intake". The Monitor article id 5562924 sits just below id 5653172 (dated 30 Oct 2026 in Uganda R46), which is consistent with mid or late 2026. Year 2026 is therefore inferred, not printed. The cross-checker should rule on it.
  - No spam.
- Why update: it gives NCHE's (regulator's) own total and removes the 12+40≠60 inconsistency. It gives no public/private split, so none is entered.
- Proposed entry: see east_proposed.json (uganda 6).

## Uganda R34 — UPDATE
- Current: "Makerere ACE bioinformatics HPC cluster (2019)" | "Small, research-only; no national AI compute found" | news.mak.ac.ug 2019.
- Search S4 (EN). Evidence: ITU, "Uganda national AI landscape assessment" (© ITU 2025; figures "Project research, 2024"; sample of 13 MDAs and 3 private organisations, pp. 9 and 12). https://www.itu.int/dms_pub/itu-d/opb/uga/D-UGA-NAAILA-2025-PDF-E.pdf
  - p.17: "Approximately 52 per cent of the institutions are currently using standard servers"; "19 per cent using high performance computing clusters, 14 per cent graphics processing units"
  - p.18: "There is noticeable acquisition of GPUs and high performance computing (HPC) in the private sector" "which are specialized for parallel computing and can support AI development."; "This finding reveals that there is insufficient hardware to support the development"
  - p.19: "For now, 87.5 per cent of the AI computational need is being met by using the cloud infrastructure."
  - p.20: "Few applications from MDAs are deployed at the Uganda National Data Centre at NITA-U."; "While the National Data Centre at NITA U may serve general IT needs, its infrastructure and resources" "might be insufficient for AI development and deployment due to factors such as lack of specialized hardware,"
  - p.21: "the government would need to make" "targeted investments in high performance computing (HPC) infrastructure."
- Why update (rule 8): newer dated evidence (2025 against 2019). It comes from an intergovernmental source that characterises national AI compute directly (ruling 1). The ITU text contradicts the note's "no national AI compute found" only in part: the private sector is acquiring GPUs and HPC, and a national data centre exists but may be insufficient for AI. The Makerere cluster moves to the note.
- Fallback (minimal change): keep the finding and source, and change only the note to "Small, research-only; ITU: private sector acquiring GPUs/HPC (2025)".
- Proposed entry: see east_proposed.json (uganda 34).

## Rwanda R30 — UPDATE (source swap only; value kept)
- Current: "StartupBlink 2026: #100 globally" | "Anchors Zipline (since 2016), Ampersand; most early-stage" | https://www.startupblink.com/startup-ecosystem/rwanda. Phase 2 saw "positioned itself as 95th worldwide" on that page (2 Dec 2026).
- Search S5 (EN). Evidence: StartupBlink, "75 Top startups in Rwanda for November 2026", https://www.startupblink.com/top-startups/rwanda
  - "Rwanda startup ecosystem ranks #100 globally and #4 in Eastern Africa."
  - The table header reads "2026 National Rank". The page also says "We rank Ampersand, SmartAfrica and Africa Improved Foods in Rwanda along with 72 other startups."
- Edition check: StartupBlink's own November 2026 page prints #100 under a 2026 header. The "95th" line on the ecosystem page is not tied to a year and is most likely narrative left over from an earlier edition. #100 (2026) stands.
- Decision: keep the value. Swap the source to the page that prints the rank with a 2026 label, so the cell's URL no longer shows a conflicting number. "#4 in Eastern Africa" is added to the finding. If the cross-checker prefers no source change, this becomes a KEEP.
- T3 R101 ("StartupBlink 2026 rank #100") stays as it is.
- Proposed entry: see east_proposed.json (rwanda 30).

## Rwanda R6 — UPDATE
- Current: "UR, CMU-Africa, AIMS, ALU, Rwanda Polytechnic" | "40+ higher-learning institutions nationally" | NCST newsletter no. 25 (Mar 2026).
- Search S6 (EN). Evidence:
  - HEC Rwanda slides, "African Conference Education Systems: Transformation Dynamics", "Morocco, Rabat – 12th November 2025", slide 11 "Landscape of Higher Education Institutions in Rwanda": "39 Higher Education Institutions"; "4 Public"; "35 Private"; "34 General Education"; "5 Polytechnic". https://africa2025.csefrs.ma/wp-content/uploads/2025/12/0-kadozi-African-Conference-HEC-Rwanda-PPT.pdf (the regulator's own presentation, hosted by the conference; ruling 5 mirror logic).
  - Cross-check, the HEC accredited-institutions page (© 2026) https://www.hec.gov.rw/accredited-institutions lists 4 public institutions (University of Rwanda; Institute of Legal Practice And Development; Rwanda Polytechnic; African Biomanufacturing Institute). Private institutions are given only as a PDF link.
  - Older HEC list, "Heads of Higher Learning Institutions Operating in Rwanda" (file name 2025, undated text) https://www.hec.gov.rw/fileadmin/user_upload/HEC/Accreditation/Heads_of_HLIs_operating_in_Rwanda_2025.pdf: 3 public + 33 private = 36 (counted). The list includes CMU-Africa (B13), AIMS (B18) and ALU (B19). It predates the fourth public institution, so it is not used for the count.
- Why update (rule 8): the current finding is a list of names, not a count. HEC is the protocol's primary source (the national higher-education regulator), and its dated count (Nov 2025) is consistent with "40+". The names move to the note. The count is all HLIs, not STEM-checked, and the note says so.
- Proposed entry: see east_proposed.json (rwanda 6).

## Burundi R52 — UPDATE (+ T3 R105)
- Current: "WB Digital Foundations Project, US$50M (2022)" | "Broadband + digital public services; active" | WB API P176396.
- Search S7 (FR). Evidence:
  - WeAreTech Africa, "Transformation numérique : la Banque mondiale évalue les progrès du PAFEN au Burundi", "vendredi, 27 mars 2026" (Samira Njoya). https://www.wearetech.africa/fr/fils/actualites/tech/transformation-numerique-la-banque-mondiale-evalue-les-progres-du-pafen-au-burundi
    - "Lancé en 2024 et financé à hauteur de 92 millions de dollars par l'institution financière"; "affiche un taux d'engagement budgétaire de 61 % à mi‑parcours"; "accélérer sa mise en œuvre à l'horizon 2028". No spam.
  - World Bank Project Paper PAD5527, "Proposed Additional Grant in the Amount of SDR 32 Million (US$42 Million Equivalent) to the Republic of Burundi for the Digital Foundations Project", 6 Dec 2023, P180987 (parent P176396). https://ewsdata.rightsindevelopment.org/files/documents/87/WB-P180987.pdf (a faithful copy of the WB document; ruling 5)
    - "The PAFEN is financed through an IDA grant in the amount of US$50 million equivalent."; "which was approved on June 22, 2022"; "The AF is a proposed US$42 million equivalent IDA grant."; AF approval 04-Jan-2024 (basic-information table). PDO: "To increase broadband internet access, especially to underserved communities," "improve government's capacity to manage resources more effectively and deliver public services digitally."
    - 50 + 42 = 92 (computed), which matches the press figure. The paper's tables show a US$103M total (US$61M original), which includes more than the IDA grant. I enter only the IDA total that two outlets print.
  - Digital Business Africa, "Burundi : Bilan à mi-parcours du Projet d'Appui aux Fondations de l'Economie numérique", 29 mai 2026, https://www.digitalbusiness.africa/burundi-bilan-a-mi-parcours-du-projet-dappui-aux-fondations-de-leconomie-numerique/ (also at ?p=119979): "Il a été financé par la Banque mondiale à hauteur de 92 millions USD."; "affiche un taux d'engagement de 61 % de son budget global." **It is not cited, because the article credits "source: finances.gov.bi" (a banned/compromised domain).** WeAreTech is used instead.
  - The WB project page (projects.worldbank.org P176396) loads with JavaScript and returned no data.
- Why update (rule 8): newer dated evidence. The 2024 additional grant raised the IDA total to US$92M, so US$50M is outdated.
- T3 R105: "the World Bank (US$50M Digital Foundations)" becomes "the World Bank (US$92M Digital Foundations)" (east_t3.json).
- Proposed entry: see east_proposed.json (burundi 52).

## Djibouti R46 — UPDATE
- Current: "Low; private sector little engaged in AI" | "Trésor note" | DG Trésor note (undated, c. 2025). "Low" is an invented label.
- Search S8 (EN). Evidence: Dawan Africa, "Djibouti Unveils AI Tools to Modernize Ports and Logistics", "DJIBOUTI, Sept. 2, 2026". https://www.dawan.africa/news/djibouti-unveils-ai-tools-to-modernize-ports-and-logistics
  - DPFZA said "it presented several AI applications at Djibouti's first national forum on artificial intelligence"
  - "DPCS Foresight, a predictive business intelligence platform that uses supply-chain data"; "the system was designed to reduce container re-handling and dwell times"
  - "Another application showcased was DPCR Vision AI, developed by Djibouti Ports Corridor Road"; "The system, launched in 2024, uses cameras to capture road images"
  - Spam check: no casino or betting. There are two unlabeled "Ad" links (keymessage.so, e-sarif.com), which are adverts, not spam (Zambia precedent). Flag for the cross-checker.
- Note fact kept from the current cell: DG Trésor "peu d'engagement du secteur privé" / "Le secteur privé contribue timidement au développement de l'IA à Djibouti" (quoted in Phase 2 djibouti_B; not re-fetched by me).
- Why update (rule 8): it removes the invented label, and the new evidence is newer and dated (Sep 2026). The port and logistics sector, the country's main industry, is adopting AI, which is on-target for R46 (sector adoption).
- Proposed entry: see east_proposed.json (djibouti 46).

## Ethiopia R44 — UPDATE
- Current: "Ethio Telecom 90.1M customers; telebirr 60.6M" | "Telco-led digital finance (FY2025/26)" | techafricanews 23 Jul 2026. These are subscriber counts, not corporate innovation, so the cell is off-target under ruling 1.
- Search S9 (EN). Evidence: Ethio Telecom, "Ethio telecom Honors Ethiotel Innovation Program Contest Winners with Over 5.6 Million Birr in Cash and In-Kind Prizes", "September 9, 2024". https://www.ethiotelecom.et/ethio-telecom-honors-ethiotel-innovation-program-contest-winners-with-over-5-6-million-birr-in-cash-and-in-kind-prizes/
  - "organized four phases of innovation contests for innovators in cloud-based digital solutions and mobile finance sectors"
  - "allocated over 5.6 million birr in cash and in-kind prizes for the winners of the Ethiotel Innovation Program Contest"
  - "Out of 439 applicants for this creative competition, 44 qualified contestants were selected"
  - "Aiotech Solutions, Wecare, and Gizuf Digital emerged as winners with their innovative ideas"
  - "Beyond the awards, Ethio telecom will partner with the winner, investing in their business to help them scale up"; "will provide facilities to incubate, train, and empower startups and tech entrepreneurs". No spam.
  - Launch date: Shega, 7 Feb 2023, "officially launched its Ethiotel Innovation Program" (checker re-fetch in Phase 2, ethiopia_verdicts R25). Search S9 also returned the shega.co URL.
- Why update (rule 8 and ruling 1): a corporate-run startup innovation programme with counted applicants and prizes answers R44 as defined. The current cell does not. The verified subscriber facts move to the note.
- Proposed entry: see east_proposed.json (ethiopia 44).

## Ethiopia R6 — KEEP (not re-fetched)
- Current: "47 public universities (2024)" | "Public only; private HEIs excluded" | https://www.thereporterethiopia.com/40352/
- The researcher's 46 public universities comes from the MoE fact sheets for 2022/23 (https://www.moe.gov.et/fact-sheets, Phase 2 ethiopia_A). It is the older year. A rise of one institution between 2022/23 and 2024 is plausible and is not a conflict. Rule 8: the 2024 value is newer, so it stands.
- Limit: I could not re-open the Reporter page (no search budget left to surface it, and direct fetches are blocked). The cross-checker may want a one-line check that the page prints "47".

## Sudan R30 — UPDATE
- Current: "Nascent; no identifiable deeptech startups" | "Best-known VC-backed startup is fintech (Elevate)" | TechCrunch 6 Jun 2024.
- Search S10 (EN). Evidence:
  - VC4A, Deep Solve profile, https://vc4a.com/ventures/deep-solve/?lang=fr : "Deep Solve"; "Diagnose Faster, Treat Better with Precision ai & Sudan Lab ai."; "Khartoum, Soudan"; sectors "Intelligence artificielle", "HealthTech"; "We are scaling a SaaS model across emerging markets". Stage and funding are behind a login ("Se connecter pour afficher les détails"). The profile is undated (© 2026 footer).
  - VC4A, Quhafa profile, https://vc4a.com/ventures/quhafa/?lang=en : "Quhafa"; "Port Sudan hybrid solar & wind Power System"; "Port Sudan, Sudan"; "Renewable energy". Stage behind a login. The image path "2026/04" points to a 2026 profile.
  - Context from Phase 2 (checker re-fetch, 2 Dec 2026): StartupList "tracks 10 Sudan startups, which have raised $12.1M across 5 rounds". All 10 are payments, e-commerce or software firms. Big Deal 2025: no Sudan deal ≥US$100k (R23).
- Why update (rule 8, factual fix): "no identifiable deeptech startups" is contradicted by an AI healthtech venture and a hybrid-power venture listed in 2026. The invented label "Nascent" is also dropped. What still holds is that no deeptech funding round is disclosed (StartupList, Big Deal). The Elevate fact stays in the note.
- Proposed entry: see east_proposed.json (sudan 30).

## Sudan R25 — UPDATE (reword)
- Current: "Corporates partner Orange Corners (CTC, Haggar, Bank of Khartoum)" | "Sponsorship, not R&D contracts" | https://www.orangecorners.com/country/sudan/
- My direct fetch was blocked (provenance). Evidence (checker re-fetch, Phase 2 sudan_verdicts R44 and issue list, 2 Dec 2026):
  - The body text says only: "Implemented by 249Startups in collaboration with leading private sector companies."
  - Bank of Khartoum and CTC appear as logo alt text only. Haggar Group, Elnefeidi and UCB Sudan appear only as link URLs or image file names.
  - The only body-text partner list is Orange Corners, 22.01.2019 (pre-war): "Haggar Group, Elnefeidi Group and Salih Abdelrahman Yagoub group".
- Change: the finding now carries only the body-text fact. The logo names and the dated 2019 name move to the note. The source is unchanged.
- Proposed entry: see east_proposed.json (sudan 25).

## Sudan R45 — UPDATE (reword)
- Current: "Orange Corners: Dutch gov + Sudanese corporates via 249Startups" | "Private sector sponsors CTC, Haggar, Bank of Khartoum" | same page.
- Same evidence as R25. The "Dutch gov" element was not flagged and is kept as it stands (I did not re-verify it, because the page is blocked for me). The note's partner names are relabelled as logos, with the 2019 list dated.
- Proposed entry: see east_proposed.json (sudan 45).

## Sudan R38 — UPDATE (NOT-FOUND to VERIFIED, ruling 18 consistency)
- Current: NOT-FOUND.
- Comparators (work/current_values_post.json):
  - Guinea R38 VERIFIED: "Legal framework does not meet digital industries' needs; startup law recommended (2020)" (WB DE4A)
  - Guinea-Bissau R38 VERIFIED: "WB: decrees need critical updates to enable digital entrepreneurship (2022)"
  - Lesotho R38 VERIFIED: "NDTS: regulatory environment not agile, does not sufficiently enable digital ecosystem (2024)"
  - Chad R38 ABSENT "None (2023)", because its DE4A states "the lack of a framework tailored to startups"
- Evidence (checker re-fetch of the DE4A thedocs copy, chars 150k–250k, Phase 2 sudan_verdicts R38). World Bank DE4A Sudan (June 2022 file; situation to mid-Oct 2021, pre-war):
  - p.78 "gaps in the regulatory framework hamper the emergence and growth of digital businesses"
  - "there is no specific tax regulatory framework in the country that captures" [start-ups' activities]; "taxation policies do not cater to the start-up ecosystem"
  - p.19 "absence of national policies or enabling environment targeting digital businesses are key challenges"
- Ruling: p.78 is a statement about the quality of the regulatory framework for digital businesses. That is the same kind of statement as the Guinea, Guinea-Bissau and Lesotho cells, so it is VERIFIED. It is not ABSENT, because no page says Sudan has no startup or MSME legal framework (ruling 18 needs that statement, and the Phase 2 checker ruled the same). The nearest absence sentence covers tax only. The four minimum checks were completed in Phase 2 (no Startup Act or bill found), and the note says so.
- Alternative for the cross-checker: ABSENT `None (2022)`, note "DE4A (pre-war): no digital-business policies or startup tax framework", only if p.19 is read as equivalent to Chad's sentence.
- Proposed entry: see east_proposed.json (sudan 38).

## Somalia R6 — UPDATE
- Current: "SNU is the only public HEI; c. 50 HEIs (2013)" | "HIPS 2013 count; sector mostly private" | https://snu.edu.so/
- Evidence (checker re-fetch, Phase 2 somalia_verdicts, 2 Dec 2026). MoECHE, Education Sector Strategic Plan 2022-2026, p.30, https://planipolis.iiep.unesco.org/sites/default/files/ressources/somalia_essp-2022-2026.pdf
  - "University education is currently offered in 118 institutions in Somalia, according to the integrated EMIS"; "only 41 were officially recognised by the National Commission of Higher Education (NCHE) in 2021".
- Why update (rule 8): the source is a ministry document (the protocol's primary source type) with newer data (2021 against 2013). "SNU is the only public HEI" is not on the ESSP page I can quote, so it is dropped. The 2013 count stays in the note for context. The count is all institutions, not STEM-checked.
- Proposed entry: see east_proposed.json (somalia 6).

## Somalia R49 — UPDATE
- Current: "SIMAD iLab; Innovate Ventures (Hargeisa)" | "Innovate offered up to $30k per team (2018)" | connectingafrica.com 2018.
- Evidence (checker re-fetch, Phase 2 somalia_verdicts R51). VC4A, Innovate Ventures "Innovate Accelerator Program – 2022" (dated May 31, 2022), https://vc4a.com/innovate-ventures/2022-innovate-accelerator-program/
  - "Equity funding for 3 startups of up to USD 20,000"; "Based in Somaliland or Somalia."; "The program will take place in Hargeisa."; "12 startups will advance to the main program"; Innovate "has invested almost $200,000 in its graduates".
- Why update (rule 8): newer dated evidence (2022 against 2018) for the same accelerator. The finding is unchanged. The note and source move to the 2022 call.
- Proposed entry: see east_proposed.json (somalia 49).

## Summary
| Country | Row | Decision | Basis |
|---|---|---|---|
| kenya | 31 | UPDATE | Citizen Digital (29 Oct 2026) replaces compromised konza.go.ke |
| sudan | 48 | UPDATE | GEW Sudan 2025 opened in Port Sudan (GEN, 19 Nov 2025) |
| sudan | 25 | UPDATE (reword) | Body text names no partners; logos and the 2019 list go to the note |
| sudan | 45 | UPDATE (reword) | Same as R25 |
| sudan | 30 | UPDATE | VC4A lists AI healthtech Deep Solve and hybrid-power Quhafa; "no identifiable deeptech" was wrong |
| sudan | 38 | UPDATE | NOT-FOUND becomes VERIFIED on DE4A p.78 quality statement (Guinea, Guinea-Bissau, Lesotho consistency) |
| somalia | 6 | UPDATE | ESSP 2022-26: 118 institutions, 41 NCHE-recognised (2021) |
| somalia | 49 | UPDATE | Innovate 2022 call: equity up to US$20,000 for 3 startups |
| ethiopia | 44 | UPDATE | Ethiotel Innovation Program (Ethio Telecom, 9 Sep 2024) replaces off-target subscriber counts |
| ethiopia | 6 | KEEP | 47 (2024) is newer than MoE 46 (2022/23); not re-fetched |
| djibouti | 46 | UPDATE | "Low" removed; DPFZA port AI tools (Dawan, 2 Sep 2026) |
| uganda | 6 | UPDATE | 60 NCHE-accredited universities (Monitor, 2026, undated page) |
| uganda | 34 | UPDATE | ITU NAAILA 2025: private GPU/HPC buying, insufficient hardware |
| rwanda | 30 | UPDATE (source swap) | #100 confirmed on StartupBlink's November 2026 page |
| rwanda | 6 | UPDATE | HEC: 39 HEIs (4 public, 35 private), Nov 2025 |
| burundi | 52 | UPDATE (+T3 105) | PAFEN US$92M, 61% committed (WeAreTech, 27 Mar 2026) |

## Issues for the cross-checker
1. Provenance block: direct fetches of URLs not surfaced by my searches were refused. Sudan R25, R45, R38 and Somalia R6, R49 rest on Phase 2 checkers' recorded re-fetch quotes (2 Dec 2026), not on my own fetch. Ethiopia R6 KEEP is unverified by me.
2. Uganda R6: the Monitor page prints no date. 2026 is inferred from "2027/2028 academic year" context and the article id. Accept, or keep the old cell with the 52-vs-60 note fixed.
3. Uganda R34: I headline the ITU landscape statement. The fallback is a note-only change.
4. Sudan R38: VERIFIED (quality statement) against the Chad-style ABSENT `None (2022)` alternative.
5. Sudan R45: "Dutch gov" is carried over without re-verification.
6. Burundi R52: digitalbusiness.africa's PAFEN article credits "source: finances.gov.bi" (banned). Not cited; WeAreTech used. WB PAD5527 tables show a US$103M total (US$61M original), above the IDA US$92M. Only the IDA figure is entered.
7. Djibouti R46: the Dawan page carries two "Ad" links (keymessage.so, e-sarif.com). These are adverts, not betting spam.
8. Rwanda R30: if a source swap alone is not judged a rule-8 improvement, treat it as KEEP.
