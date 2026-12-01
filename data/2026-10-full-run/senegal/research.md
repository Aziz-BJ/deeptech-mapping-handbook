# Senegal tab — audit research (2026-10-23)

I read the tab through the gviz html export and saved it to /home/claude/audit/senegal_current.txt. gviz drops fully blank rows, so I mapped row numbers against the template layout:
- Table 1: rows 5–52, 48 indicators, no gaps.
- Table 2: rows 57–96. R62 is blank and R74 holds a stray "Link".
- Table 3: rows 101–107.

The Google Sheet was NOT edited.

Some checks could not be completed:
- **Shared budgets ran out.** The WebSearch budget was already used up when I made my first search. The WebFetch budget ran out midway through. I did the remaining checks by loading sites directly in my own browser tab.
- **Some sites would not load.** A few sites failed in the browser even though WebFetch had reached their robots.txt, which shows the domain exists. Affected: numerique.gouv.sn, mesri.gouv.sn, ugb.sn, univ-zig.sn and senum.sn. I mark these "UNVERIFIED (load failure)", not dead.
- **Prompt injections:** none found.

## Structural
- OK B1 — "Country Analysis: Senegal" names the country.
- ISSUE B3 — the "(1) Country Snapshot" title is missing or empty — set B3 = "(1) Country Snapshot — Senegal".
- ISSUE B54 — reads "Country Snapshot Template @", which is leftover template text from the wrong table — set B54 = "(2) Ecosystem Actor Map — Senegal @".
- ISSUE C100 — reads "Preliminary Reading" and does not name the country — set C100 = "Senegal — Preliminary Reading".
- OK — no leftover Ethiopia example data (Kubik, iCog, Renew Capital, iceaddis, AAU, ILRI, NINJA, ANDE) and no other country's data.
- OK — column H (General Contact) is blank on every Table 2 row. No emails.
- OK — all 39 filled Table 2 rows use one of the 14 allowed column E Sector values.
- ISSUE R74 — the only content on the row is stray text "Link" — clear it.
- ISSUE C67 — name typo "cole Supérieure Polytechnique (ESP)" — change to "École Supérieure Polytechnique (ESP)".
- ISSUE C66 — Université Virtuelle du Sénégal is now UN-CHK (Université numérique Cheikh Hamidou Kane). The old domain uvs.sn gives NXDOMAIN and www.unchk.sn loads with the title "Accueil - UN-CHK" — rename and change the website.
- ISSUE Table 1 F — many sources are bare homepages or pages that do not state the claim:
  - Bare homepages: data.worldbank.org, oecd.org, wipo.int, intracen.org, africanleadershipmagazine.co.uk, pasteur.sn, isra.sn, aims-senegal.org.
  - 16 rows cite startupblink.com/startup-ecosystem/senegal. That page states only "ranks #97 globally", "63 startups" and "total startup funding over $24M". It supports none of the 16 claims.
  - F18 servir.icrisat.org is a SERVIR West Africa (Bamako, Mali) page that never mentions Senegal.
  - F19 fonds-tti.com is dead (error page).
  - Unreachable: F12/16/21/24/30 (documents1.worldbank.org/…/963641556793151009/ returns a client error), F31/37 (the d4dhub PDF, client error) and F50 (the intracen news URL, client error).
- ISSUE Table 1 D/E — findings use the "Label: value" shorthand. About 25 rows are qualitative guesses ("Moderate", "Emerging", "High") with no figure. The R5 note "typical for the region" is wrong: 0.58% is ABOVE the Sub-Saharan Africa average of about 0.3–0.4%.
- ISSUE Table 1 R23 — "~$137M+" is a single Wave debt round, not total annual startup funding (see R23).
- ISSUE Table 1 R38 — "Startup Act: Yes (2025)". The law is Loi 2020-01 (2020); 2025 is when it was put into operation.
- ISSUE Table 2 dead or redirected websites:
  - Tolbi: tolbi.app gives NXDOMAIN and tolbi.com is a parked "/lander" page.
  - Oolu: oolusolar.com redirects to igniteaccess.com ("Ignite Energy Access"), which does not mention Oolu.
  - Afrikamart: afrikamart.sn gives NXDOMAIN. The live site is afrikamart.com.
  - Janngo: janngo.africa gives ERR_TOO_MANY_REDIRECTS.
  - Orange Fab: orangefab.sn gives an SSL protocol error.
  - UAM: uam.edu.sn gives NXDOMAIN.
  - Briter: briterbridges.com redirects to briter.co. The firm has been renamed, so this is not a hijack.
  - Teranga Capital: terangacapital.com redirects to terangacapitalpartners.com, which is the same organisation.
- ISSUE Table 3 — filled, but it repeats unsupported claims ("strong diaspora engagement", "high brain drain", "limited access to advanced computing"). Rewritten below.
- ISSUE depth — Table 1 is terser than the Tunisia reference: no data years and no caveats.
- OK — no hijacked or spam domains. The redirects above go to legitimate successor or same-organisation sites, except Oolu, whose redirect target does not name it.

## Table 1
R5 | 0.58% of GDP gross R&D spend (2015, latest available) | Above SSA ~0.3–0.4%; far below world ~2.6% | https://api.worldbank.org/v2/country/SEN/indicator/GB.XPD.RSDV.GD.ZS?format=json | QUOTE: "2015: 0.5772" (WB). Second source, WIPO GII 2025 sn.pdf: GERD % GDP "0.6, rank 62", data year 2015, flagged outdated | STATUS: corrected | WAS: "R&D exp: 0.58% GDP" with note "typical for the region" (wrong; no year)
R6 | Flagship UCAD: 6 faculties, 7 doctoral schools; plus AIMS Senegal | No national STEM-university count published | https://www.ucad.sn/ | QUOTE: "1 UNIVERSITÉ, 6 FACULTÉS, 8 ECOLES ET INSTITUTS AYANT RANG DE FACULTÉS, 20 INSTITUTS D'UNIVERSITÉS, 11 INSTITUTS DE FACULTÉ ET 7 ECOLES DOCTORALES" | STATUS: corrected | WAS: "STEM uni: UCAD, AIMS" (source aims-senegal.org homepage)
R7 | 490 scientific and technical journal articles (2023) | Up from 327 in 2016; per-GDP rank 98 | https://api.worldbank.org/v2/country/SEN/indicator/IP.JRN.ARTC.SC?format=json | QUOTE: "2023: 489.62" (WB/NSF). GII 2025: articles/bn PPP$ GDP "6.1, rank 98" | STATUS: corrected | WAS: "Sci pubs: ~1,000/yr" (about 2x too high; the GII PDF does not state it)
R8 | | | | QUOTE: — | STATUS: blank-now | WAS: "Res centers: ~20+" (pasteur.sn is a "Coming Soon" holding page; no count)
R9 | 572 FTE researchers per million people (2015, latest) | GII 2025 rank 70; data 10 years old | https://api.worldbank.org/v2/country/SEN/indicator/SP.POP.SCIE.RD.P6?format=json | QUOTE: "2015 (572.42133)". GII 2025: "572.4, rank 70", data year 2015 | STATUS: corrected (year added) | WAS: "Res/million: 572" with no year
R10 | UCAD doctoral schools: water, life/health/environment, physics-chem-engineering, maths-CS | Proxy for research focus; not output-weighted | https://www.ucad.sn/ | QUOTE: "Ecole doctorale Eau, Qualité et Usages de l'Eau … Sciences de la Vie, de la Santé et de l'Environnement … Physique, Chimie, Sciences de la Terre, de l'Univers et de l'Ingénieur … Mathématique et Informatique" | STATUS: corrected | WAS: "Focus: Agri, Health" (isra.sn homepage does not state it)
R11 | 21 patent applications by origin (2023), down ~38% y/y | Filings, not grants; GII rank 96 | https://www.wipo.int/edocs/gii-ranking/2025/sn.pdf | QUOTE: Patents by origin "0.2, rank 96"; "21 patents in 2023, down about 38%" (as extracted from the PDF) | STATUS: corrected | WAS: "Patents: Low"
R12 | University–industry R&D collaboration 32.1, rank 76/139 (GII 2025) | Survey-based; UCAD has an IP/valorisation office | https://www.wipo.int/edocs/gii-ranking/2025/sn.pdf | QUOTE: "University-industry R&D collaboration: 32.1, rank 76". UCAD: "Service de la Propriété intellectuelle et de la valorisation des résultats de la recherche" | STATUS: corrected | WAS: "Commercialization: Early" (WB doc unreachable)
R13 | | | | QUOTE: — (GII 2025 lists "Graduates in science and engineering" as Missing) | STATUS: blank-now | WAS: "STEM grads: Moderate" (OECD indicator page has no Senegal value)
R14 | | | | QUOTE: — | STATUS: blank-now | WAS: "PhD grads: Emerging" (the AIMS site lists master's programmes only, no PhD)
R15 | | | | QUOTE: — | STATUS: blank-now | WAS: "Eng & sci: Emerging" (data.worldbank.org homepage)
R16 | | | | QUOTE: — | STATUS: blank-now | WAS: "DT talent: Small" (WB doc unreachable)
R17 | | | | QUOTE: — | STATUS: blank-now | WAS: "Brain Drain: High" (oecd.org homepage)
R18 | | | | QUOTE: — | STATUS: blank-now | WAS: "Clubs: Active" (servir.icrisat.org is a Mali-hosted SERVIR page with no Senegal mention)
R19 | 2% of employed women hold advanced degrees (2022), GII rank 109 | Proxy only; no STEM gender split available | https://www.wipo.int/edocs/gii-ranking/2025/sn.pdf | QUOTE: "Females employed with advanced degrees (%): 2, rank 109", data year 2022 | STATUS: corrected | WAS: "Gender: Low % Women" (fonds-tti.com dead)
R20 | Diaspora formally included in Startup Act ecosystem (Nov 2025) | Inclusion only; engagement level unmeasured | https://techafricanews.com/2025/11/25/senegal-activates-startup-act-with-official-launch-of-national-startup-ecosystem/ | QUOTE: "and members of the diaspora" | STATUS: corrected | WAS: "Diaspora: High" (the page does not say "high")
R21 | | | | QUOTE: — | STATUS: blank-now | WAS: "Angels: Limited" (WB doc unreachable)
R22 | Partech Africa HQ in Dakar; 14 equity investors active (2025, -66%) | Generalist VCs; no DeepTech-dedicated fund found | https://cdn-website.partechpartners.com/africa-reports/2025-africa-tech-venture-capital-report | QUOTE: "Senegal (-66%, 14 investors)"; press release: "Headquartered in Dakar, Senegal, Partech Africa" | STATUS: corrected | WAS: "Investors: Partech, Orange Ventures" (StartupBlink page does not state it)
R23 | US$223M raised in 2025 (12 deals): $84M equity + $139M debt | Partech 2025; debt-heavy, mostly Wave | https://cdn-website.partechpartners.com/africa-reports/2025-africa-tech-venture-capital-report | QUOTE: "Senegal (US$223M, +449% YoY; 12 deals, -25% YoY)"; "Senegal: US$84M (+137% YoY), 10 deals"; "US$139M (+2,625% YoY)" debt | STATUS: updated-newer | WAS: "Total fund: ~$137M+" (techmoonshot: "Senegal's Wave … raised $137 million in debt financing in June", a single round)
R24 | | | | QUOTE: — | STATUS: blank-now | WAS: "Grants: Moderate (Donors/Gov)" (WB doc unreachable)
R25 | | | | QUOTE: — | STATUS: blank-now | WAS: "Corp funding: Emerging" (StartupBlink does not state it)
R26 | | | | QUOTE: — | STATUS: blank-now | WAS: "Exits: Very few" (StartupBlink does not state it)
R27 | | | | QUOTE: — | STATUS: blank-now | WAS: "% active DT: Low" (StartupBlink does not state it; it lists only "63 startups", with no DeepTech split)
R28 | | | | QUOTE: — | STATUS: blank-now | WAS: "Survival: Low"
R29 | | | | QUOTE: — | STATUS: blank-now | WAS: "Founders bg: Ex-corporate, Diaspora"
R30 | One unicorn (Wave); unicorn valuation/GDP ranked 10th (GII 2025) | Maturity concentrated in fintech, not DeepTech | https://www.wipo.int/edocs/gii-ranking/2025/sn.pdf | QUOTE: strengths "Unicorn valuation (% GDP): rank 10"; techmoonshot: "Senegal's Wave, Francophone Africa's first unicorn" | STATUS: corrected | WAS: "Maturity: Early-stage" (WB doc unreachable)
R31 | | | | QUOTE: — (d4dhub PDF unreachable; PTN not re-sourced) | STATUS: blank-now | WAS: "Parks: Diamniadio (PTN)" — restore if a reachable official PTN source is found
R32 | ICT use score 60.4, GII rank 103; Wave: 29M monthly users (8 markets) | Mobile money widespread; overall ICT use lags | https://www.wipo.int/edocs/gii-ranking/2025/sn.pdf | QUOTE: "ICT use: 60.4, rank 103"; techmoonshot: "Wave serves over 29 million monthly active users across eight West African markets" | STATUS: corrected | WAS: "Adoption: High (FinTech)"
R33 | Jokkolabs (2010) and CTIC Dakar (2011) anchor the hub scene | Both still active (sites live Oct 2026) | https://www.jokkolabs.net/ | QUOTE: "Fondé en 2010, Jokkolabs est l'un des premiers espaces d'innovation en Afrique"; wearetech: "CTIC Dakar is a Senegalese incubator created in 2011" | STATUS: corrected (source made specific) | WAS: source intracen.org homepage
R34 | | | | QUOTE: — | STATUS: blank-now | WAS: "HPC/AI: Very limited" (GII PDF does not state it)
R35 | High-tech manufacturing 22.1% of manufacturing (2019), GII rank 56 | Old data; industrial base small | https://www.wipo.int/edocs/gii-ranking/2025/sn.pdf | QUOTE: "High-tech manufacturing (%): 22.1, rank 56", data year 2019 | STATUS: corrected | WAS: "Manufacturers: Limited" (data.worldbank.org homepage)
R36 | GII 2025: ranked 89th of 139 economies | Mid-table for lower-middle-income peers | https://www.wipo.int/edocs/gii-ranking/2025/sn.pdf | QUOTE: "Senegal overall GII 2025 rank: 89th (of 139 economies)" | STATUS: corrected | WAS: "Adoption: Early stages"
R37 | | | | QUOTE: — (Doing Business discontinued; d4dhub PDF unreachable) | STATUS: blank-now | WAS: "Ease of Bus: Improving"
R38 | Startup Act law 2020-01 (2020); put into operation Nov 2025 | Labelling of startups/support orgs now live | https://enpact.org/news-archive/policies-of-senegals-startup-ecosystem/ | QUOTE: "Création et promotion de la startup -loi 2020-01"; techafricanews: "has officially launched the Startup Ecosystem, the national mechanism that brings Senegal's Startup Act into full operation" | STATUS: corrected | WAS: "Startup Act: Yes (2025)"
R39 | DER/FJ: 30bn FCFA (~$50M) fund for youth and women (est. 2017) | Mostly micro/SME credit, not DeepTech | https://enpact.org/news-archive/policies-of-senegals-startup-ecosystem/ | QUOTE: "The DER/FJ is a fund of 30 billion FCFA ($50 million USD)"; der.sn: "Créée par décret n° 2017-2123 du 15 novembre 2017" | STATUS: corrected (source) | WAS: source StartupBlink
R40 | | | | QUOTE: — | STATUS: blank-now | WAS: "IP protection: Moderate (OAPI)" (wipo.int homepage). OAPI membership is true, but no page was fetched to source it
R41 | "New Technological Deal" is the current national digital strategy | Replaces Sénégal Numérique 2025 | https://techafricanews.com/2025/11/25/senegal-activates-startup-act-with-official-launch-of-national-startup-ecosystem/ | QUOTE: "The initiative is part of the New Technological Deal championed by the President of the Republic." | STATUS: corrected | WAS: "Nat strategy: Digital Senegal 2025"
R42 | Ministry of Communication, Telecommunications and Digital Economy | Leads Startup Act roll-out | https://techafricanews.com/2025/11/25/senegal-activates-startup-act-with-official-launch-of-national-startup-ecosystem/ | QUOTE: "The Ministry of Communication, Telecommunications and Digital Economy" | STATUS: existing-ok
R43 | | | | QUOTE: — | STATUS: blank-now | WAS: "Ind diversity: Agri, Telecoms" (data.worldbank.org homepage)
R44 | Sonatel (Orange) co-backs CTIC Dakar with World Bank/infoDev | Telco is the main corporate innovation actor | https://www.wearetech.africa/en/fils-uk/tech-stars/ctic-dakar-a-catalyst-for-technological-and-entrepreneurial-innovation-in-senegal | QUOTE: "Supported by Sonatel, World Bank Group, and Info Dev, among others" | STATUS: corrected | WAS: "Corp innov: High (Telecoms)" (StartupBlink)
R45 | CTIC Dakar is a public-private partnership led by FICTIS | PPP model for incubation | https://www.wearetech.africa/en/fils-uk/tech-stars/ctic-dakar-a-catalyst-for-technological-and-entrepreneurial-innovation-in-senegal | QUOTE: "It is the result of a public-private partnership led by FICTIS, the network of ICT incubators operating in Senegal" | STATUS: existing-ok (finding sharpened)
R46 | | | | QUOTE: — | STATUS: blank-now | WAS: "Demand: Emerging (Health, Agri)"
R47 | AIMS Senegal runs the African Master's in Machine Intelligence (AMMI) | Only AI-specific programme found; no DeepTech accelerator | https://aims-senegal.org/ | QUOTE: "African Master's in Machine Intelligence" | STATUS: corrected | WAS: "DT progs: Limited" (StartupBlink)
R48 | SIPEN 2026, Dakar (17–18 Dec): largest regional digital/fintech fair | OPTIC-run, under UEMOA | https://optic.sn/ | QUOTE: "SIPEN Édition 2026 La plus grande vitrine du numérique, de l'innovation financière et des opportunités d'affaires en Afrique de l'Ouest, sous l'égide de l'UEMOA. 17 & 18 décembre 2026" | STATUS: corrected | WAS: "Events: Forum Invest" (africanleadershipmagazine.co.uk homepage)
R49 | CONCREE accelerator active for 12 years | Orange Fab site down (SSL error) | https://concree.com/ | QUOTE: "Catalyseur de Réussite Entrepreneuriale en Afrique Nous existons depuis 12 ans" | STATUS: corrected | WAS: "Accelerators: Enpact, Orange Fab" (the enpact page names neither)
R50 | CTIC Dakar: 200+ firms supported, 3,500+ project leads trained | Self-reported totals | https://www.cticdakar.com/ | QUOTE: "Chefs de projets formés et soutenus + 3500 … Entreprises Accompagnées + 200" | STATUS: corrected | WAS: "Incubators: Jokkolabs, CTIC" (intracen URL unreachable)
R51 | Startup Act gives labelled startups mentorship and free training | Generalist; no DeepTech mentor pool found | https://enpact.org/news-archive/policies-of-senegals-startup-ecosystem/ | QUOTE: "access to mentorship, free training, and other growth measures" | STATUS: corrected | WAS: "Mentorship: Growing" (StartupBlink)
R52 | World Bank/infoDev, AFD back entrepreneurship and incubation | AFD lists entrepreneurship as a Senegal priority | https://www.afd.fr/fr/pays-regions/senegal | QUOTE: "Soutenir l'entrepreneuriat et le secteur productif"; wearetech: "Supported by Sonatel, World Bank Group, and Info Dev" | STATUS: corrected | WAS: "Donors: High (WB, GIZ)" (StartupBlink; GIZ unsourced)

## Table 2
R57 | Ministry of Communication, Telecommunications and Digital Economy (MCTN) | National government ministry | Digital Transformation & Digital Economy | (unchanged) | https://numerique.gouv.sn/ | Leads New Technological Deal and Startup Act roll-out | SOURCE: https://techafricanews.com/2025/11/25/senegal-activates-startup-act-with-official-launch-of-national-startup-ecosystem/ | QUOTE: "The Ministry of Communication, Telecommunications and Digital Economy" | STATUS: existing-fix-notes (website UNVERIFIED: browser DNS failure, WebFetch reached robots.txt)
R58 | Sénégal Numérique SA (ex-ADIE) | State digital agency | Software & Digital Infrastructure | (unchanged) | https://www.senum.sn/ | (unchanged) | SOURCE: — | QUOTE: — | STATUS: existing-ok (UNVERIFIED: site returned error page; WebFetch robots-blocked)
R59 | Délégation générale à l'Entrepreneuriat Rapide des Femmes et des Jeunes (DER/FJ) | Public entrepreneurship financing agency | Innovation Policy & Ecosystem Support | Created 2017 to finance and train youth- and women-led businesses through nano-credit, sector financing and training across all 46 departments. | https://www.der.sn/ | 30bn FCFA (~$50M) fund; micro/SME focus | SOURCE: https://www.der.sn/ | QUOTE: "Créée par décret n° 2017-2123 du 15 novembre 2017, la Délégation générale à l'Entreprenariat Rapide des Femmes et des Jeunes (DER/FJ) a pour mission l'impulsion et la promotion de l'entreprenariat des femmes et des jeunes" | STATUS: existing-fix-notes (WAS name "Délégation à l'Entrepreneuriat Rapide"; note "Invested in 400+ startups/SMEs" is unsourced)
R60 | Startup Act Sénégal (Loi 2020-01) | National strategy / law | Innovation Policy & Ecosystem Support | (unchanged) | https://numerique.gouv.sn/ | Put into operation Nov 2025 (startup labelling live) | SOURCE: https://enpact.org/news-archive/policies-of-senegals-startup-ecosystem/ | QUOTE: "Création et promotion de la startup -loi 2020-01" | STATUS: existing-fix-notes
R61 | MESRI | National government ministry | Science-Based Innovation | (unchanged) | https://www.mesri.gouv.sn/ | (unchanged) | SOURCE: — | QUOTE: — | STATUS: existing-ok (UNVERIFIED: browser NXDOMAIN, WebFetch robots-blocked; recheck the URL)
R62 | | | | | | | | | STATUS: blank-keep
R63 | Université Cheikh Anta Diop (UCAD) | Public research university | Science-Based Innovation | (unchanged) | https://www.ucad.sn/ | ~89,800 students (2024); 7 doctoral schools | SOURCE: https://www.ucad.sn/ | QUOTE: "UCAD en chiffres (en 2024) … 89768 Etudiants" | STATUS: existing-fix-notes
R64 | Université Gaston Berger (UGB) | Public research university | AI & Machine Learning | (unchanged) | https://www.ugb.sn/ | (unchanged) | SOURCE: — | QUOTE: — | STATUS: existing-ok (UNVERIFIED: browser ERR_CONNECTION_REFUSED, WebFetch robots-blocked; AI/data claim not checked)
R65 | Université Amadou Mahtar Mbow (UAM) | Public research university | Engineering & Applied Technology | (unchanged) | | (unchanged) | SOURCE: — | QUOTE: — | STATUS: existing-fix-website (uam.edu.sn gives NXDOMAIN; uam.sn did not load; clear the website until a working one is found)
R66 | Université numérique Cheikh Hamidou Kane (UN-CHK, ex-UVS) | Public digital university | Software & Digital Infrastructure | (unchanged) | https://www.unchk.sn/ | Renamed from UVS | SOURCE: https://www.unchk.sn/ | QUOTE: page title "Accueil - UN-CHK" | STATUS: existing-fix-name+website (uvs.sn gives NXDOMAIN)
R67 | École Supérieure Polytechnique (ESP) | Public engineering school (UCAD) | Engineering & Applied Technology | (unchanged) | https://esp.sn/ | (unchanged) | SOURCE: https://esp.sn/ | QUOTE: page title "Accueil - Ecole Supérieure Polytechnique" | STATUS: existing-fix-name (typo "cole")
R68 | Université Assane Seck de Ziguinchor (UASZ) | Public research university | Science-Based Innovation | (unchanged) | https://www.univ-zig.sn/ | (unchanged) | SOURCE: — | QUOTE: — | STATUS: existing-ok (UNVERIFIED: browser navigation failed, WebFetch robots-blocked)
R69 | Institut Pasteur de Dakar (IPD) | Biomedical research institute | Biotech & Biomedical Research | (unchanged) | https://www.pasteur.sn/ | (unchanged) | SOURCE: https://www.pasteur.sn/ | QUOTE: page "IPD - Coming Soon" (holding page that still lists IPD's medical-lab hours) | STATUS: existing-ok (org operating; site is a holding page; vaccine claims not re-quoted this session)
R70 | Institut Sénégalais de Recherches Agricoles (ISRA) | National agricultural research institute | Agriculture & Food Systems | (unchanged) | https://www.isra.sn/ | (unchanged) | SOURCE: https://www.isra.sn/ | QUOTE: title "Institut Sénégalais de Recherches Agricoles" | STATUS: existing-ok
R71 | Institut Fondamental d'Afrique Noire (IFAN) | University research institute | Science-Based Innovation | (unchanged) | https://ifan.ucad.sn/ | (unchanged) | SOURCE: https://ifan.ucad.sn/ | QUOTE: title "Institut Fondamental d'Afrique Noire (IFAN) – Cheikh Anta DIOP"; departments incl. "Biologie marine … Botanique" | STATUS: existing-ok
R72 | Institut de Technologie Alimentaire (ITA) | National research institute | Agriculture & Food Systems | (unchanged) | https://www.ita.sn/ | (unchanged) | SOURCE: — | QUOTE: — | STATUS: existing-ok (UNVERIFIED: page could not be read)
R73 | CERER | University research centre | Climate Tech & Low-Carbon Materials | (unchanged) | https://cerer.ucad.sn/ | (unchanged) | SOURCE: — | QUOTE: — | STATUS: existing-ok (UNVERIFIED: navigation failed)
R74 | (stray "Link") | | | | | | | | STATUS: blank-now
R75 | Wave | Mobile-money / fintech startup | Software & Digital Infrastructure | Mobile money with free deposits/withdrawals and 1% transfers; 29M+ monthly users in 8 West African markets (HQ Dakar). | https://www.wave.com/ | Francophone Africa's first unicorn; raised $137M debt (Jun 2025) | SOURCE: https://techmoonshot.com/2025/12/26/largest-african-startup-funding-rounds-in-2025-and-the-insights/ | QUOTE: "Senegal's Wave, Francophone Africa's first unicorn, raised $137 million in debt financing in June"; wave.com: "Send money to anyone for only 1%" | STATUS: existing-fix-description
R76 | Tolbi | AI agritech startup | AI & Machine Learning | (unchanged) | | Website dead; operating status unverified | SOURCE: — | QUOTE: — | STATUS: existing-fix-website (tolbi.app gives NXDOMAIN; tolbi.com is a parked "/lander"). If no evidence of operation turns up, replace with another startup
R77 | PayDunya | Fintech (payments) startup | Software & Digital Infrastructure | Dakar payments company offering online payment APIs to businesses; 7 countries, 1,000+ business clients. | https://paydunya.com/ | ~50,000 transactions/day (self-reported) | SOURCE: https://paydunya.com/ | QUOTE: "7 Pays de présence + 1 000 Clients entreprises + 50 000 Transactions par jour" | STATUS: existing-fix-description
R78 | Oolu | Off-grid solar / cleantech startup | Climate Tech & Low-Carbon Materials | (unchanged) | | oolusolar.com now redirects to Ignite Energy Access | SOURCE: https://igniteaccess.com/ | QUOTE: page "Home - Ignite Energy Access" (no Oolu mention) | STATUS: existing-fix-website (clear the redirect; confirm whether Oolu was absorbed into Ignite, and replace the row if it no longer trades as Oolu)
R79 | Afrikamart | Agritech / B2B agri-sourcing startup | Agriculture & Food Systems | Structures and finances agricultural value chains, acting as commercial and financial partner between African producers and industrial buyers. | https://www.afrikamart.com/ | Pivoted from farm-to-retail to agribusiness sourcing/export | SOURCE: https://www.afrikamart.com/ | QUOTE: "Afrikamart is the strategic, commercial, and financial partner of African producers and industrial buyers. We structure and finance agricultural value c[hains]" | STATUS: existing-fix-website+description (afrikamart.sn gives NXDOMAIN)
R80 | InTouch | Fintech (payments aggregator) | Software & Digital Infrastructure | Dakar-founded pan-African fintech that aggregates digital payments for merchants in 27 African countries. | https://www.intouchgroup.net/ | (unchanged) | SOURCE: https://www.intouchgroup.net/ | QUOTE: "Simplifiez et sécurisez vos transactions dans 27 pays africains avec InTouch, la fintech panafricaine" | STATUS: existing-fix-description
R81 | Partech Africa | Venture capital firm | Software & Digital Infrastructure | (unchanged) | https://partechpartners.com/ | Africa team HQ in Dakar; publishes the annual Africa Tech VC report | SOURCE: https://partechpartners.com/news/2025-partech-africa-tech-vc-report-african-tech-funding-rebounds-to-us41b-driven-by-record-debt-activity-and-disciplined-equity-growth | QUOTE: "Headquartered in Dakar, Senegal, Partech Africa is a leading VC fund dedicated to technology startups in Africa." | STATUS: existing-fix-notes (WAS "Largest Africa-focused VC fund", unsourced)
R82 | Teranga Capital | Impact investor (SMEs) | Software & Digital Infrastructure | (unchanged) | https://terangacapitalpartners.com/ | (unchanged) | SOURCE: https://terangacapitalpartners.com/ | QUOTE: "NOTRE VISION Accompagner les entreprises locales vers une croissance durable" | STATUS: existing-fix-website
R83 | WIC Capital | Venture capital fund | Software & Digital Infrastructure | (unchanged) | https://www.wic-capital.net/ | (unchanged) | SOURCE: — | QUOTE: — | STATUS: existing-ok (UNVERIFIED: navigation failed)
R84 | Janngo Capital | Venture capital firm | Software & Digital Infrastructure | (unchanged) | | (unchanged) | SOURCE: — | QUOTE: — | STATUS: existing-fix-website (janngo.africa gives ERR_TOO_MANY_REDIRECTS; find the working URL)
R85 | Brightmore Capital | Private equity / VC (SMEs) | Software & Digital Infrastructure | Dakar-based impact investor taking PE/VC stakes in high-potential SMEs in Francophone West Africa, with investment-readiness programmes. | https://brightmorecapital.com/ | SME-focused, not early-stage startup VC | SOURCE: https://brightmorecapital.com/ | QUOTE: "Private equity and venture capital … Investing In High-Potential SMEs In Francophone West Africa" | STATUS: existing-fix-description
R86 | FONSIS | Sovereign investment fund | Innovation Policy & Ecosystem Support | Senegal's sovereign strategic-investment fund, investing in water & energy, agribusiness, health & pharma, and infrastructure. | https://www.fonsis.org/ | (unchanged) | SOURCE: https://www.fonsis.org/fr/ | QUOTE: "FONDS SOUVERAIN D'INVESTISSEMENTS STRATÉGIQUES DU SENEGAL EAU & ENERGIE AGROBUSINESS SANTE & PHARMA INFRASTRUCUTRES & TRANSPORTS" | STATUS: existing-fix-description
R87 | CTIC Dakar | Tech incubator / accelerator | Software & Digital Infrastructure | (unchanged) | https://www.cticdakar.com/ | 200+ companies supported; PPP since 2011 | SOURCE: https://www.cticdakar.com/ | QUOTE: "Premier accompagnateur de startups d'Afrique subsaharienne … Entreprises Accompagnées + 200" | STATUS: existing-fix-notes
R88 | Jokkolabs | Innovation hub network | Software & Digital Infrastructure | Open-innovation hub network founded in Dakar in 2010, now operating in Africa and France. | https://www.jokkolabs.net/ | (unchanged) | SOURCE: https://www.jokkolabs.net/ | QUOTE: "Fondé en 2010, Jokkolabs est l'un des premiers espaces d'innovation en Afrique" | STATUS: existing-fix-website (bare jokkolabs.net gives NXDOMAIN; the www host works)
R89 | CONCREE | Startup accelerator | Software & Digital Infrastructure | (unchanged) | https://concree.com/ | Active 12 years | SOURCE: https://concree.com/ | QUOTE: "Catalyseur de Réussite Entrepreneuriale en Afrique Nous existons depuis 12 ans" | STATUS: existing-ok
R90 | Orange Fab Senegal | Corporate accelerator | Software & Digital Infrastructure | (unchanged) | | (unchanged) | SOURCE: — | QUOTE: — | STATUS: existing-fix-website (orangefab.sn gives ERR_SSL_VERSION_OR_CIPHER_MISMATCH; the Orange Digital Centers page gave a certificate error). Programme status unverified
R91 | Impact Hub Dakar | Innovation hub / co-working | Software & Digital Infrastructure | (unchanged) | https://dakar.impacthub.net/ | (unchanged) | SOURCE: https://dakar.impacthub.net/ | QUOTE: title "Impact Hub Dakar - Coworking space and startup support, Senegal" | STATUS: existing-ok
R92 | Parc des Technologies Numériques (PTN), Diamniadio | Technology park (government) | Software & Digital Infrastructure | (unchanged) | https://numerique.gouv.sn/ | (unchanged) | SOURCE: — | QUOTE: — | STATUS: existing-ok (UNVERIFIED: ministry site would not load in the browser)
R93 | OPTIC | ICT industry association | Innovation Policy & Ecosystem Support | (unchanged) | https://optic.sn/ | Organises SIPEN (Dec 2026) | SOURCE: https://optic.sn/ | QUOTE: "SIPEN Édition 2026 La plus grande vitrine du numérique … 17 & 18 décembre 2026" | STATUS: existing-fix-notes
R94 | Agence Française de Développement (AFD) | Bilateral development agency | Innovation Policy & Ecosystem Support | (unchanged) | https://www.afd.fr/fr/pays-regions/senegal | (unchanged) | SOURCE: https://www.afd.fr/fr/pays-regions/senegal | QUOTE: "Soutenir l'entrepreneuriat et le secteur productif" | STATUS: existing-fix-website (made Senegal-specific)
R95 | AfriLabs | Innovation hub network | Innovation Policy & Ecosystem Support | Pan-African network of 500+ innovation hubs in 53 countries, including Senegalese members. | https://www.afrilabs.com/ | (unchanged) | SOURCE: https://www.afrilabs.com/ | QUOTE: "uniting 500+ innovation hubs across 53 African cou[ntries]" | STATUS: existing-fix-description
R96 | Briter (formerly Briter Bridges) | Market intelligence / data platform | Innovation Policy & Ecosystem Support | (unchanged) | https://www.briter.co/ | (unchanged) | SOURCE: https://www.briter.co/ | QUOTE: title "Briter (formerly Briter Bridges): Intelligence for emerging markets" | STATUS: existing-fix-name+website

## Table 3
R101 | Nascent DeepTech ecosystem inside a fast-growing, fintech-led startup scene. Senegal spends 0.58% of GDP on R&D (2015), above the Sub-Saharan average, and ranks 89th of 139 in GII 2025. Activity is dominated by digital/fintech ventures (Wave), with little venture-backed R&D-intensive tech. | STATUS: rewritten
R102 | Comparatively high R&D intensity and researcher density for the region (572 per million, 2015). Strong anchor institutions (UCAD, IPD, ISRA, AIMS with its machine-intelligence master's). A Startup Act (Loi 2020-01) now in operation. 2025 funding of US$223M (Partech) was one of the largest outside Africa's top four. | STATUS: rewritten
R103 | R&D and researcher data are 10 years old. Patenting is low (21 filings in 2023). University–industry collaboration is weak (GII rank 76). Funding is concentrated and debt-heavy: $139M of the $223M was debt, and equity investor numbers fell 66%. There is no dedicated DeepTech fund or accelerator. Several ecosystem websites are dead or have moved. | STATUS: rewritten
R104 | (unchanged) | STATUS: existing-ok
R105 | Government- and donor-supported ecosystem: DER/FJ, the Startup Act, FONSIS, World Bank/infoDev and AFD. The private side is led by Partech (Dakar HQ), SME impact funds (Teranga, Brightmore) and a telco (Sonatel) backing incubation. | STATUS: rewritten
R106 | (unchanged) | STATUS: existing-ok
R107 | (unchanged; add: confirm the status of Oolu, Tolbi and Orange Fab Senegal, and get post-2015 R&D survey data) | STATUS: existing-ok

## Data gaps
- No source found for:
  - number of research centres
  - STEM graduates (GII lists it as missing)
  - PhD graduates
  - engineers/scientists headcount
  - DeepTech talent pool
  - brain drain
  - student clubs
  - angel networks
  - grants
  - corporate funding
  - exits
  - DeepTech startup share
  - survival rate
  - founder background
  - HPC/AI compute
  - ease of doing business
  - IP protection (OAPI is true but was not sourced)
  - key industries
  - industry demand
- PTN Diamniadio (R31) needs a reachable official source.
- R&D % GDP and researchers per million are only available to 2015. There is no newer UIS or World Bank observation.
- Several Table 2 sites could not be verified because the browser could not reach them and WebFetch is robots-blocked: numerique.gouv.sn, senum.sn, mesri.gouv.sn, ugb.sn, univ-zig.sn, ita.sn, cerer.ucad.sn, wic-capital.net. Re-check them before data entry.
- The WebSearch budget was used up before my first search, so I could not search for replacements for dead actors (Tolbi, Oolu, Orange Fab) or find new URLs (UAM, Janngo).
