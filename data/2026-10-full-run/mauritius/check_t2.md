# Table 2 source/website fetch-check (rows R57–R96, fetcher role, no verdicts)

Passages are as returned by WebFetch (its extraction model). Some were cut to ~125 characters by the tool; these are marked "(excerpt)" or "(truncated)". "NONE FOUND" means the fetched extract did not contain the keyword; it does not prove absence on the live page.

R57 | URL: https://www.mric.mu/
  RESOLVES: yes
  PAGE IS: Mauritius Research and Innovation Council | MRIC, homepage
  OFF-TOPIC/SPAM: no
  CLAIM KEYS: "Mauritius Research and Innovation Council Act 2019"; "apex body"; "2019"
  PASSAGE: "The Mauritius Research and Innovation Council is a corporate body set up on the 1st of September 2019 through the proclamation" (meta description, truncated; continues "...Council Act 2019.")
  PASSAGE 2: "The Council acts as the apex body which advises the Government on matters concerning applied research" (excerpt)
  FETCH NOTE: none
  WEBSITE: https://www.mric.mu/ (same as SOURCE) | RESOLVES: yes | ORG ON PAGE: Mauritius Research and Innovation Council | COUNTRY SIGNAL: Mauritius (Ebene address, Rodrigues Branch)

R58 | URL: https://iqeq.com/mu/insights/national-budget-2026-27-mauritius-aspires-to-become-a-future-ready-economy/
  RESOLVES: yes
  PAGE IS: IQ-EQ Mauritius, "National Budget 2026-27: Mauritius aspires to become a future ready economy" (insight article)
  OFF-TOPIC/SPAM: no
  CLAIM KEYS: "accelerator scheme under the Economic Development Board (EDB)"; "Start-Up Act"
  PASSAGE: "including a dedicated Start-Up Act and an accelerator scheme under the Economic Development Board (EDB)."
  FETCH NOTE: sentence exceeds 125 chars; passage is the tool's verbatim extract
  WEBSITE: https://edbmauritius.org/ | RESOLVES: yes | ORG ON PAGE: EDB Mauritius (page title "EDB Mauritius - An apex statutory body to promote Mauritius") | COUNTRY SIGNAL: Mauritius (primary); also Kenya, Tanzania, Tunisia in event titles
  WEBSITE CLAIM KEYS: "Regulatory Sandbox" -> NONE FOUND; "investment promotion" -> FOUND
  WEBSITE PASSAGE: "As an investment promotion agency, we help you find the best solutions for setting up a business in Mauritius."

R59 | URL: https://www.mric.mu/gii-2025
  RESOLVES: yes
  PAGE IS: MRIC, "GII 2025 | MRIC"
  OFF-TOPIC/SPAM: no
  CLAIM KEYS: "Ministry of Tertiary Education, Science and Research"
  PASSAGE: "operating under the aegis of Ministry of Tertiary Education, Science and Research"
  FETCH NOTE: none
  WEBSITE: https://tertiaryeducation.govmu.org/ | RESOLVES: redirected-to https://maintenance.govmu.org/ (HTTP 302) | ORG ON PAGE: not named; page title "Site Web en Maintenance" (maintenance notice, not the ministry) | COUNTRY SIGNAL: none in text; govmu.org domain only
  WEBSITE CLAIM KEYS: "Ministry of Tertiary Education" -> NONE FOUND; "Science and Research" -> NONE FOUND
  WEBSITE PASSAGE: NONE FOUND (only "site Web en maintenance." as image alt text)

R60 | URL: https://mitci.govmu.org/
  RESOLVES: yes
  PAGE IS: Ministry of Information Technology, Communication and Innovation, homepage
  OFF-TOPIC/SPAM: no
  CLAIM KEYS: "Ministry of Information Technology, Communication and Innovation"; "National AI Strategy"; "Ramtohul"
  PASSAGE: "Ministry of Information Technology, Communication and Innovation" (page title and site heading)
  PASSAGE 2: "National AI Strategy and FAIR Guidelines" (section heading)
  PASSAGE 3: "The Minister" (navigation link); "Ramtohul" -> NONE FOUND on page
  FETCH NOTE: matches are headings and link labels, not body sentences
  WEBSITE: https://mitci.govmu.org/ (same as SOURCE) | RESOLVES: yes | ORG ON PAGE: Ministry of Information Technology, Communication and Innovation | COUNTRY SIGNAL: Mauritius ("Republic of Mauritius", "Government of Mauritius" in footer)

R61 | URL: https://www.wipo.int/en/web/country-profiles/contact?code=MU
  RESOLVES: yes
  PAGE IS: WIPO country profiles, "Contact Information Mauritius"
  OFF-TOPIC/SPAM: no
  CLAIM KEYS: "Industrial Property Office of Mauritius (IPOM)"; "Ministry of Foreign Affairs, Regional Integration and International Trade"
  PASSAGE: "Industrial Property Office of Mauritius (IPOM) Ministry of Foreign Affairs, Regional Integration and International Trade" (table cell)
  FETCH NOTE: none
  WEBSITE: https://foreign.govmu.org/Pages/Industrial%20Property%20Office/Industrial-Property-Office.aspx | RESOLVES: yes | ORG ON PAGE: Ministry of Foreign Affairs, Regional Integration and International Trade (SharePoint host); page title "Industrial Property Office of Mauritius (IPOM)" | COUNTRY SIGNAL: Mauritius; also Hague System (international)
  WEBSITE CLAIM KEYS: "patents, utility models, designs, marks" -> FOUND as service links (patents, utility models, industrial designs, trademarks, geographical indications); "IP Act 2019" -> NONE FOUND
  WEBSITE PASSAGE: "Industrial Property Office of Mauritius (IPOM)" (page heading)

R62 | URL: https://www.icta.mu/
  RESOLVES: yes
  PAGE IS: ICTA Website, "ICTA Website – National Regulator for the ICT sector in Mauritius" (ICT Authority)
  OFF-TOPIC/SPAM: no
  CLAIM KEYS: "National Regulator"; "converged ICT regulator"
  PASSAGE: "ICTA Website – National Regulator for the ICT sector in Mauritius"
  PASSAGE 2: "As a converged ICT regulatory body, the ICT Authority has embarked on the process of consolidating regulation..." (excerpt)
  FETCH NOTE: none
  WEBSITE: https://www.icta.mu/ (same as SOURCE) | RESOLVES: yes | ORG ON PAGE: ICT Authority | COUNTRY SIGNAL: Mauritius (Port Louis address, +230)

R63 | URL: https://www.uom.ac.mu/
  RESOLVES: yes
  PAGE IS: University of Mauritius, homepage (og:title reads "hometest")
  OFF-TOPIC/SPAM: no
  CLAIM KEYS: "University of Mauritius"; "CBBR"; "Largest national university" (not searched); "SCImago" (not on page extract)
  PASSAGE: "Centre for Biomedical & Biomaterials Research (CBBR)" (Centres/Offices list)
  PASSAGE 2: "University of Mauritius | Reduit 80837, Mauritius" (footer)
  FETCH NOTE: site has quality issues (og:title "hometest", duplicated nav, "Content will be available soon")
  WEBSITE: https://www.uom.ac.mu/ (same as SOURCE) | RESOLVES: yes | ORG ON PAGE: University of Mauritius | COUNTRY SIGNAL: Mauritius (Reduit address; Mauritius-Africa Scholarship)

R64 | URL: https://www.utm.ac.mu/
  RESOLVES: yes
  PAGE IS: UTM, "UTM – The leading tech university in Mauritius & Southern Africa"
  OFF-TOPIC/SPAM: no (placeholder "test …" under one programme; typo "Acreditation")
  CLAIM KEYS: "University of Technology, Mauritius"; "leading tech university"; "cybersecurity, CS, robotics" (not searched in this fetch); "Public" (not searched)
  PASSAGE: "UTM – The leading tech university in Mauritius & Southern Africa" (page title)
  PASSAGE 2: "The University of Technology, Mauritius is delighted and proud to announce that we have been awarded…" (excerpt)
  FETCH NOTE: programme pages not in extract; cybersecurity/robotics not checked
  WEBSITE: https://www.utm.ac.mu/ (same as SOURCE) | RESOLVES: yes | ORG ON PAGE: University of Technology, Mauritius | COUNTRY SIGNAL: Mauritius; Rodrigues Island mentioned

R65 | URL: https://www.udm.ac.mu/
  RESOLVES: yes
  PAGE IS: Université des Mascareignes, "Home - Universite des Mascareignes"
  OFF-TOPIC/SPAM: no
  CLAIM KEYS: "2012"; "youngest public University"; "engineering, ICT, sustainability" (not searched)
  PASSAGE: "Université des Mascareignes (UdM) was set up in 2012 and is the youngest public University in Mauritius,"
  FETCH NOTE: engineering/ICT/sustainability not in extract
  WEBSITE: none listed in row (SOURCE = website)

R69 | URL: https://moi.govmu.org/
  RESOLVES: yes
  PAGE IS: Mauritius Oceanography Institute, "Mauritius Oceanography Institute - Home"
  OFF-TOPIC/SPAM: no
  CLAIM KEYS: "January 2000"; "MOI Act"; "national ocean science research institute" (not searched)
  PASSAGE: "The Mauritius Oceanography Institute (MOI), was established in January 2000 by the proclamation of the MOI Act." (meta description)
  FETCH NOTE: none
  WEBSITE: https://moi.govmu.org/ (same as SOURCE) | RESOLVES: yes | ORG ON PAGE: Mauritius Oceanography Institute | COUNTRY SIGNAL: Mauritius (Port Louis, Rodrigues, Albion, Tamarin Bay)

R70 | URL: https://msiri.mu/
  RESOLVES: yes
  PAGE IS: MSIRI (Mauritius Sugarcane Industry Research Institute), "Home"
  OFF-TOPIC/SPAM: no (site notes it is being updated; crop report from 2019 still listed)
  CLAIM KEYS: "Conduct research on canes"; "MCIA"; "research unit of MCIA" (claim about MCIA's own site; not fetched)
  PASSAGE: "Conduct research on canes to enhance the cost effectiveness and competitiveness of the cane industry"
  PASSAGE 2: "MAURITIUS SUGARCANE INDUSTRY RESEARCH INSTITUTE (MSIRI)" (organisation heading)
  FETCH NOTE: MCIA-side listing of MSIRI as "Research" unit not verified (only MSIRI site fetched)
  WEBSITE: https://msiri.mu/ (same as SOURCE) | RESOLVES: yes | ORG ON PAGE: MSIRI | COUNTRY SIGNAL: Mauritius (name; Minister of Agro Industry and Food Security; MCIA)

R71 | URL: https://www.uom.ac.mu/
  RESOLVES: yes
  PAGE IS: University of Mauritius, homepage (same page as R63)
  OFF-TOPIC/SPAM: no
  CLAIM KEYS: "Centre for Biomedical & Biomaterials Research (CBBR)"; "PhDs in biomaterials and nanomedicine" (not in extract)
  PASSAGE: "Centre for Biomedical & Biomaterials Research (CBBR)" (Centres/Offices list)
  FETCH NOTE: PhD claim not checked
  WEBSITE: https://www.uom.ac.mu/ (same as SOURCE) | RESOLVES: yes | ORG ON PAGE: University of Mauritius | COUNTRY SIGNAL: Mauritius (Reduit)

R72 | URL: https://www.mric.mu/nationalinnovationchallenge
  RESOLVES: yes
  PAGE IS: MRIC, "National Innovation Challenge | MRIC"
  OFF-TOPIC/SPAM: no
  CLAIM KEYS: "Black Soldier Fly"; "FAREI"; "Dr Lalini Unmole"; "2nd"
  PASSAGE: "2nd Prize: Black Soldier Fly by the FAREI, directed by Dr Lalini Unmole." (Jury Awards heading)
  PASSAGE 2: "- Black soldier fly" (list item, Episode 4)
  FETCH NOTE: row quote wording "Black Soldier Fly (FAREI, under Dr Lalini Unmole)" is not verbatim; page wording is "2nd Prize: Black Soldier Fly by the FAREI, directed by Dr Lalini Unmole."
  WEBSITE: none listed in row (row note: "website not verified; leave blank"). Not fetched; the earlier note's farei.govmu.org was not in the row.

R75 | URL: https://www.wearetech.africa/fr/fils/tech-stars/derick-kazimoto-appuie-les-preteurs-avec-un-modele-de-solvabilite-fonde-sur-la-donnee
  RESOLVES: yes
  PAGE IS: We Are Tech Africa, "Derick Kazimoto appuie les prêteurs avec un modèle de solvabilité fondé sur la donnée - We are Tech" (profile of Black Swan co-founder)
  OFF-TOPIC/SPAM: no
  CLAIM KEYS: "une fintech enregistrée à Maurice"; "alternatives" (alternative data); "Fondée en 2022"; "MEST Africa Challenge"; "Ebene" (NOT on this page); "Les modèles d'IA"
  PASSAGE: "une fintech enregistrée à Maurice qui développe des outils d'analyse de données alternatives" (excerpt)
  PASSAGE 2: "Fondée en 2022, Black Swan concentre son activité sur l'économie informelle en Afrique subsaharienne." (excerpt)
  PASSAGE 3: "En novembre 2025, Black Swan a remporté la septième édition du MEST Africa Challenge" (excerpt)
  PASSAGE 4: "Les modèles d'IA prennent notamment en compte les transactions mobile money" (excerpt)
  FETCH NOTE: article text is partly excerpted by the tool; "Ebene" not present on this page
  WEBSITE: https://bsa.ai/ | RESOLVES: yes | ORG ON PAGE: BSAi Global Limited (footer); page title "Black Swan — Credit should work for everyone" | COUNTRY SIGNAL: Mauritius (registered address, Ebene Cybercity; tool reports the footer address as "Level 6, Tower 1, NeXTeracom Complex, Ebene Cybercity, Mauritius" as a paraphrase, not a verbatim quote); Tanzania (Dar es Salaam office); Africa
  WEBSITE CLAIM KEYS: "alternative data" -> NONE FOUND (page says "live transaction and mobile money data" and "real income" data); "Ebene" -> FOUND in address
  WEBSITE PASSAGE: "We help financial service providers see real incomes, formal or informal, so more people can get credit they can afford." (verbatim, from tool output)

R76 | URL: https://followict.news/ht79
  RESOLVES: yes
  PAGE IS: FollowICT, "Startup Pulse: Africa's Innovation Ecosystem Makes Strides" (published 18 July 2025)
  OFF-TOPIC/SPAM: no (ad banners, mostly banks and real estate; one malformed banner link; no casino or parked-domain signs)
  CLAIM KEYS: "Founded in 2018"; "headquartered in Mauritius"; "$12 million in Series A funding"; "Jul 2025" (article date 18 July 2025)
  PASSAGE: "Founded in 2018 and headquartered in Mauritius, Rwazi developed a mobile and web application that enables local consumers" (excerpt)
  PASSAGE 2: "Rwazi, an African-founded AI market intelligence platform with global reach, has secured $12 million in Series A funding" (excerpt)
  FETCH NOTE: sentences cut by the tool to ~120 chars
  WEBSITE: https://rwazi.com/ | RESOLVES: yes | ORG ON PAGE: Rwazi; page title "Decision AI & Decision Intelligence Company | Rwazi" | COUNTRY SIGNAL: "190+ countries", "14 markets"; no Mauritius or headquarters mention on page
  WEBSITE CLAIM KEYS: "Decision AI" -> FOUND; "headquartered" / "Mauritius" -> NONE FOUND
  WEBSITE PASSAGE: "Rwazi is the Decision AI company built on zero-party data from 5M+ contributors across 190+ countries."

R77 | URL: https://news.mric.mu/metx
  RESOLVES: yes
  PAGE IS: MRIC news, "Mauritius Emerging Tech Exhibition (METX)" (organisation not named as author; MRIC-related event report)
  OFF-TOPIC/SPAM: no
  CLAIM KEYS: "Naveo"; "MRIC-funded"; "launched a product"; "METX"; "showcased ... robotics"
  PASSAGE: "He was also a guest of the company Naveo, one of the beneficiaries of MRIC funds which launched its product" (truncated)
  PASSAGE 2: "The METX showcased cutting-edge emerging technologies such as AR, VR, robotics, and beyond" (excerpt)
  FETCH NOTE: row quote "Naveo: a company that launched a product after completing an MRIC-funded project" is NOT found verbatim; the closest page text is the truncated sentence above. "MRIC-funded" not found as a phrase.
  WEBSITE: https://www.naveo.mu/ | RESOLVES: yes | ORG ON PAGE: Naveo; page title "Home - Naveo" | COUNTRY SIGNAL: Mauritius; "Anse Courtois Road, Pailles, Mauritius"; Africa ("leading digital transformation provider in Africa")
  WEBSITE PASSAGE: "Naveo's IoT innovations bridge people, assets, and data, driving efficiency and cost savings," (meta description)

R78 | URL: https://vc4a.com/ventures/digital-data-solution-ltd/
  RESOLVES: yes
  PAGE IS: VC4A, "Digital Data Solution Ltd – VC4A" (venture profile)
  OFF-TOPIC/SPAM: no (promotional; some sections need sign-in; metrics self-reported)
  CLAIM KEYS: "first AI-augmented telemedicine platform in Mauritius"; "TIBOK"; "Grand Baie"; "€0.5–1M seed"
  PASSAGE: "Digital Data Solution Ltd (Mauritius) operates TIBOK, the first AI-augmented telemedicine platform in Mauritius" (sentence truncated by tool)
  PASSAGE 2: "Raising €500k–1M seed at €3.5M pre-money to dominate Mauritius in 2026 and scale francophone Africa." (verbatim, full sentence)
  PASSAGE 3: "Grand Baie, Mauritius" (location field)
  FETCH NOTE: row has no website; not fetched. Earlier note's tibok.mu was not in the row.
  WEBSITE: none listed in row (row note: "website not verified; leave blank")

R81 | URL: https://mo-angels.com/
  RESOLVES: yes
  PAGE IS: Mo Angels, "First Syndicated Angel Investment Group in Mauritius"
  OFF-TOPIC/SPAM: no
  CLAIM KEYS: "First Syndicated" / "Mauritius' First Syndicated & Non-Profit Angel Group"; "Africa"; "AESIS 2024" (not searched)
  PASSAGE: "Mauritius' First Syndicated & Non-Profit Angel Group"
  PASSAGE 2: "We invest primarily in Mauritius, Indian Ocean Islands, and Africa."
  FETCH NOTE: "Hosted AESIS 2024" not checked
  WEBSITE: https://mo-angels.com/ (same as SOURCE) | RESOLVES: yes | ORG ON PAGE: Mo Angels | COUNTRY SIGNAL: Mauritius, Indian Ocean Islands, Africa

R82 | URL: https://www.launchafrica.vc/
  RESOLVES: yes
  PAGE IS: Launch Africa, homepage
  OFF-TOPIC/SPAM: no
  CLAIM KEYS: "Pan-African VC"; "Seed and pre-Series A"; "Trianon 72261, Mauritius"; "~$36M Fund I" (NOT found; "Fund I" appears only as a nav label "Seed Fund I Portfolio")
  PASSAGE: "Launch Africa is a leading Pan-African VC fund solving the significant funding gap in the Seed and pre-Series A" (truncated)
  PASSAGE 2: "c/o Apex Fund & Corporate Services, 6th Floor, Two Tribeca, Tribeca Central, Trianon 72261, Mauritius."
  FETCH NOTE: $36M figure not found in extract
  WEBSITE: https://www.launchafrica.vc/ (same as SOURCE) | RESOLVES: yes | ORG ON PAGE: Launch Africa | COUNTRY SIGNAL: Mauritius (office address); "22 countries"

R83 | URL: https://www.compass.mu/
  RESOLVES: yes
  PAGE IS: Compass Venture Capital, "Compass Venture Capital | Pan-African Tech Investing"
  OFF-TOPIC/SPAM: no
  CLAIM KEYS: "dedicated venture capital vehicle of ER Group"; "corporate venture arm of ER Group"; "Moka"; "minority stakes 15–40%" (NOT found; "minority" and "stake" absent)
  PASSAGE: "Compass is ER Corporate Ventures Limited, the dedicated venture capital vehicle of ER Group" (excerpt)
  PASSAGE 2: "Compass is the corporate venture arm of ER Group" (excerpt)
  PASSAGE 3: "Rooted in ER Group, a leading Mauritian conglomerate"
  FETCH NOTE: sentences excerpted by tool
  WEBSITE: https://www.compass.mu/ (same as SOURCE) | RESOLVES: yes | ORG ON PAGE: Compass Venture Capital (legal entity ER Corporate Ventures Limited) | COUNTRY SIGNAL: Mauritius (HQ, ER House, Vivéa Business Park, Moka)

R84 | URL: https://www.dbm.mu/
  RESOLVES: yes
  PAGE IS: Development Bank of Mauritius, homepage
  OFF-TOPIC/SPAM: no
  CLAIM KEYS: "Techno Loan Scheme"; "DBM Boost Loan Scheme"; "Debt" (loans shown)
  PASSAGE: "Techno Loan Scheme" (menu/link label)
  PASSAGE 2: "DBM Boost Loan Scheme" (menu/link label)
  PASSAGE 3: "The Development Bank of Mauritius Ltd (DBM) supports the start-up and growth of entrepreneurs since more than 80 years."
  FETCH NOTE: scheme names appear as labels, not sentences
  WEBSITE: https://www.dbm.mu/ (same as SOURCE) | RESOLVES: yes | ORG ON PAGE: Development Bank of Mauritius Ltd | COUNTRY SIGNAL: Mauritius; Rodrigues (rainwater harvesting loan)

R87 | URL: https://turbine.mu/
  RESOLVES: yes
  PAGE IS: Turbine Incubator, "Home - Turbine Incubator"
  OFF-TOPIC/SPAM: no (typos only)
  CLAIM KEYS: "Seed Capital invest up to 5M Rupees"; "Acceleration Programme"; "AfriLabs"; "MRIC accreditation" (NOT found on page)
  PASSAGE: "Seed Capital invest up to 5M Rupees into start-ups participating at Turbine's Acceleration Programme."
  PASSAGE 2: "We're part of AfriLabs, an African network consisting of more than 300 innovation centers across 50 countries."
  PASSAGE 3: "We work closely with the MRIC (Mauritius Research and Innovation Council)" (truncated)
  FETCH NOTE: no sentence with "accredit" on page extract
  WEBSITE: https://turbine.mu/ (same as SOURCE) | RESOLVES: yes | ORG ON PAGE: Turbine Incubator (site metadata "La turbine") | COUNTRY SIGNAL: Mauritius

R88 | URL: https://mauritiusfintech.org/
  RESOLVES: yes
  PAGE IS: Mauritius Africa FinTech Hub, "Welcome | Mauritius Africa Fintech Hub"
  OFF-TOPIC/SPAM: no
  CLAIM KEYS: "© 2026 Mauritius Africa FinTech Hub"; "Pan-African" (NOT found); "FinTech focus" (found)
  PASSAGE: "© 2026 Mauritius Africa FinTech Hub. All rights reserved."
  PASSAGE 2: "MAFH exists to pave the way for international FinTech companies and financial service providers to access the African market." (excerpt)
  FETCH NOTE: "Pan-African" not found; some scraped sections repeat
  WEBSITE: https://mauritiusfintech.org/ (same as SOURCE) | RESOLVES: yes | ORG ON PAGE: Mauritius Africa FinTech Hub (MAFH) | COUNTRY SIGNAL: Mauritius (Floreal address; "Why Mauritius?"); Africa as region

R89 | URL: https://laplage.io/
  RESOLVES: yes
  PAGE IS: La Plage Factory, "La Plage Factory | Home"
  OFF-TOPIC/SPAM: no (one character-encoding glitch in a testimonial)
  CLAIM KEYS: "impact-driven African tech startups"; "MRIC-accredited since 2018" (NOT found); "AfriLabs"; "Port-Louis"
  PASSAGE: "La Plage Factory focuses on propelling impact-driven African tech startups,"
  PASSAGE 2: "a public-private partnership with Accredited Business Incubators." (excerpt)
  PASSAGE 3: "Located in the very heart of the old Port-Louis," (excerpt)
  FETCH NOTE: MRIC accreditation not found on laplage.io; "Training Afrilabs..." found
  WEBSITE: https://laplage.io/ (same as SOURCE) | RESOLVES: yes | ORG ON PAGE: La Plage Factory | COUNTRY SIGNAL: Mauritius (Port-Louis); Africa; Europe (continents)

R90 | URL: https://landscopemauritius.com/our-properties-business-parks/ebene-cybercity/
  RESOLVES: yes
  PAGE IS: Landscope Mauritius, "Ebene Cybercity - Landscope Mauritius Ltd." (title tag reads "Landscope Mauritius Salesforce")
  OFF-TOPIC/SPAM: no ("Spring Sale" popup is template text)
  CLAIM KEYS: "500,000m2" / "more than 500,000m2 of office space"; "premier business hub"
  PASSAGE: "offering more than 500,000m2 of office space, retail, business hotel, government institutions" (truncated)
  PASSAGE 2: "Ebene Cybercity stands as Mauritius’ premier business hub — a vibrant ecosystem designed for modern work and enterprise."
  FETCH NOTE: none
  WEBSITE: same as SOURCE | RESOLVES: yes | ORG ON PAGE: Landscope Mauritius Ltd. | COUNTRY SIGNAL: Mauritius

R93 | URL: https://www.mcci.org/
  RESOLVES: yes
  PAGE IS: Mauritius Chamber of Commerce and Industry, "Mauritius Chamber of Commerce and Industry – MCCI – Business, Economy, Trade, Tax, Mediation, Arbitration"
  OFF-TOPIC/SPAM: no
  CLAIM KEYS: "serves and promotes the interest of the business community"
  PASSAGE: "The Mauritius Chamber of Commerce and Industry serves and promotes the interest of the business community." (meta description, verbatim)
  PASSAGE 2: "The Mauritius Chamber of Commerce and Industry" (footer line)
  FETCH NOTE: none
  WEBSITE: https://www.mcci.org/ (same as SOURCE) | RESOLVES: yes | ORG ON PAGE: Mauritius Chamber of Commerce and Industry | COUNTRY SIGNAL: Mauritius (Port Louis)
  ALT IN WEBSITE FIELD: https://www.smemu.com/ | RESOLVES: yes | ORG ON PAGE: SME Mauritius Ltd ("SME Mauritius"; page title "SME Mauritius Ltd | Empowering Entrepreneurship & Supporting SME Growth Nationwide") | COUNTRY SIGNAL: Mauritius (Port Louis, Flacq); also "Korea Africa Foundation" partner name
  ALT PASSAGE: "SME Mauritius, a government-owned private entity established in 2017, fosters an inclusive ecosystem" (truncated)

R94 | URL: https://www.undp.org/node/526436
  RESOLVES: yes
  PAGE IS: UNDP, "Supporting Digital Transformation in Mauritius | United Nations Development Programme" (dated 29 May 2025)
  OFF-TOPIC/SPAM: no
  CLAIM KEYS: "supported by UNDP"; "Digital Transformation Blueprint"; "2025-2029"; "National AI Strategy" (NOT found on this page)
  PASSAGE: "The recently launched Digital Transformation Blueprint for Mauritius (2025-2029), supported by UNDP, sets out a clear roadmap"
  PASSAGE 2: "Building on these results, the UNDP will provide support to help develop an Implementable Roadmap for the Strategy." (verbatim per tool)
  FETCH NOTE: this page is the May 2025 workshop article; the row's "National AI Strategy" support is not on this page. The 13 Mar 2026 UNDP AI-strategy article is a different URL and was not fetched.
  WEBSITE: https://www.undp.org/mauritius-seychelles | RESOLVES: yes | ORG ON PAGE: UNDP Mauritius & Seychelles ("Mauritius & Seychelles | United Nations Development Programme") | COUNTRY SIGNAL: Mauritius (incl. Rodrigues), Seychelles, Singapore (UNDP Global Centre)
  WEBSITE CLAIM KEYS: "AILA" -> NONE FOUND; "Artificial Intelligence" -> FOUND only as a women-in-tech programme title
  WEBSITE PASSAGE: "Gendered Voices - Women in Innovative Technologies: Web Applications, e-Commerce and Artificial Intelligence" (page title/heading)

R95 | URL: https://www.afdb.org/en/countries/southern-africa/mauritius
  RESOLVES: yes
  PAGE IS: African Development Bank Group, "Republic of Mauritius" (country page)
  OFF-TOPIC/SPAM: no
  CLAIM KEYS: "Enhancing economic resilience through improved business environment and high-value production"; "Country Strategy" (2022-2027); "CSP" (NOT found as label)
  PASSAGE: "Priority area 1 - Enhancing economic resilience through improved business environment and high-value production."
  PASSAGE 2: "Mauritus-Country Strategy Paper 2022-2027" (page text, sic)
  FETCH NOTE: "CSP" acronym not found; page spells "Mauritus" in one link
  WEBSITE: same as SOURCE | RESOLVES: yes | ORG ON PAGE: African Development Bank Group | COUNTRY SIGNAL: Mauritius (Port-Louis); other countries only in navigation

R96 | URL: https://www.ecofinagency.com/news-digital/2005-55753-africa-s-startup-ecosystems-struggle-to-keep-pace-in-global-2026-rankings
  RESOLVES: yes
  PAGE IS: Ecofin Agency, "Africa's Startup Ecosystems Struggle to Keep Pace in Global 2026 Rankings - Ecofin Agency"
  OFF-TOPIC/SPAM: no (cookie notice; unrelated sidebar news)
  CLAIM KEYS: "Mauritius (85th)"; "returned to the global Top 100 after dropping out last year"; "Thirteen African countries"; "7th of 13" (NOT found); "59th" (NOT found)
  PASSAGE: "Mauritius (85th)" (ranked country list)
  PASSAGE 2: "Mauritius returned to the global Top 100 after dropping out last year."
  PASSAGE 3: "Thirteen African countries made StartupBlink's 2026 global Top 100 startup ecosystem ranking"
  FETCH NOTE: "7th in Africa" and "59th/2nd Africa in 2024" not on this page extract
  WEBSITE: https://www.startupblink.com/startup-ecosystem/mauritius | RESOLVES: yes | ORG ON PAGE: StartupBlink, "Mauritius Startup Ecosystem - Rankings, Startups, and Insights" | COUNTRY SIGNAL: Mauritius (only country named)
  WEBSITE CLAIM KEYS: "#85" / "28 startups" -> FOUND
  WEBSITE PASSAGE: "Mauritius's startup ecosystem grew N/A% in 2026, ranks #85 globally, with 28 startups and total startup funding over $0." (verbatim per tool; page shows "N/A%" growth and "$0" funding, which look like unfilled placeholders)

---
Fetch count: 38 unique URLs fetched (including redirect target maintenance.govmu.org and alt smemu.com). Rows R57-R96: 29 rows.
