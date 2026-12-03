# Refresh pass — CENTRAL group (Cameroon, Gabon, Congo, DRC, Angola)

Status: COMPLETE

Researcher: refresh-pass research expert, 3 Dec 2026. Brief: prompts/refresh-research.md.
WebSearch used: 10 of 10. Decisions: 6 UPDATE (Cameroon R12, R47; Congo R47; DRC R30, R20; Angola R30), 7 KEEP (Gabon R33, R50, R25, R48, T3 R106; Angola R34, R8), 2 consequential T3 proposals (Cameroon R106, DRC R101).

## 1. Cameroon R12 — Research commercialisation — UPDATE

Current: `Moderate univ–industry collaboration (GII rank 63)` | `Survey score 36.3; GII 2025` | https://www.wipo.int/edocs/gii-ranking/2025/cm.pdf

Evidence (fetched 3 Dec 2026): WIPO GII 2025 Cameroon profile, https://www.wipo.int/edocs/gii-ranking/2025/cm.pdf
- Header: "Cameroon ranking in the Global Innovation Index 2025"; "Cameroon ranks 116th among the 139 economies featured in the GII 2025."
- "5.2.2 University–industry R&D collaboration† 36.3 63"
- "5.2.1 Public research–industry co-publications, % 0.7 111"

Decision: UPDATE. The label "Moderate" is not printed by GII (invented label). The sourced content (36.3, rank 63) is kept and the finding now states the indicator as GII names it. The survey marker (†) keeps "Survey" in the note. The co-publication indicator (same page, same pillar) is added to the note as a second commercialisation fact.
Side note for cross-checker: a GII 2026 profile exists (https://www.wipo.int/edocs/gii-ranking/2026/cm.pdf, surfaced by search, not fetched). The protocol designates GII 2025 for R12, so 2025 is kept for consistency across the 54 countries.

Proposed entry:
```json
{"slug": "cameroon", "row": 12, "status": "VERIFIED", "finding": "University–industry R&D collaboration 36.3, rank 63 of 139 (GII 2025)", "note": "Survey indicator; research–industry co-publications 0.7%, rank 111", "source": "https://www.wipo.int/edocs/gii-ranking/2025/cm.pdf", "year": 2025, "value": 36.3, "unit": "GII 2025 indicator 5.2.2 score (0–100)", "quote": "WIPO GII 2025 Cameroon profile (fetched 3 Dec 2026): 'Cameroon ranking in the Global Innovation Index 2025'; 'Cameroon ranks 116th among the 139 economies featured in the GII 2025.'; '5.2.2 University–industry R&D collaboration† 36.3 63'; '5.2.1 Public research–industry co-publications, % 0.7 111'. The previous label 'Moderate' is not printed by GII and is removed.", "basis": "refresh"}
```

## 2. Cameroon R47 — DeepTech programmes — UPDATE (NOT-FOUND → VERIFIED, ruling 19)

Current: NOT-FOUND (closed before ruling 19).

Evidence (all fetched 3 Dec 2026):
- UNDP timbuktoo ManuTech Hub Cohort One booklet, https://www.undp.org/sites/g/files/zskgke326/files/2025-05/undp_timbuktoo_cohort_1_booklet_version_2_004.pdf — "engine for advanced manufacturing and industrial technology"; location header "Addis Ababa Ethiopia". Three entries with country "Cameroon":
  - EquipSense (founded "2023"): "offer plug-and-play IoT sensors with machine-learning analytics"; "At the current growth stage".
  - Yama Sustainable Agriculture (founded "2019"): "automating organic-fertiliser production with solar energy and AI-driven nutrient mixing"; "commercial deployments under way".
  - ETS EAZYTECH AFRICA (founded "2021"): "fight energy poverty with modular, battery-free solar-and-briquette"; "The firm's MVP is already in the market."
- UNDP Ethiopia, "timbuktoo ManuTech Hub - Meet the first cohort", https://www.undp.org/ethiopia/publications/timbuktoo-manutech-hub-meet-first-cohort — "May 27, 2025"; "The inaugural timbuktoo ManuTech call drew 639 applications from across Africa"; "the final 40 standout startups that make up the ManuTech Hub's first cohort"; links the booklet PDF above.
- UNDP Ethiopia, "Moving on to the Acceleration Cohort", https://www.undp.org/ethiopia/blog/moving-acceleration-cohort — "March 5, 2026"; "startups from 7 countries (Cameroon, DR Congo, Ethiopia, Kenya, Nigeria, Tanzania and Uganda)"; 20 selected of 67 that pitched. No Cameroonian startup is named, so the note says only that Cameroon is in the cohort.

Decision: UPDATE. Ruling 19 (pan-African programme counts when a national venture is selected; Burundi precedent, same booklet). Three Cameroonian advanced-tech ventures (IoT/ML sensors, AI-driven fertiliser automation, solar) were selected, and Cameroon is named in the 2026 acceleration cohort. The NOT-FOUND checks recorded in Phase 2 (no Cameroon UniPod; general programmes only) go in the quote as the national picture.

Proposed entry:
```json
{"slug": "cameroon", "row": 47, "status": "VERIFIED", "finding": "Pan-African UNDP timbuktoo ManuTech Hub (Addis) selected 3 Cameroonian startups (2025)", "note": "Cohort One, May 2025; EquipSense, Yama; in Mar 2026 acceleration cohort", "source": "https://www.undp.org/sites/g/files/zskgke326/files/2025-05/undp_timbuktoo_cohort_1_booklet_version_2_004.pdf", "year": 2025, "value": null, "unit": "deep-tech programme (qualitative; pan-African, hosted in Ethiopia)", "quote": "timbuktoo ManuTech Hub Cohort One booklet (linked from UNDP Ethiopia 'timbuktoo ManuTech Hub - Meet the first cohort', 'May 27, 2025'; fetched 3 Dec 2026): 'engine for advanced manufacturing and industrial technology'; 'Addis Ababa Ethiopia'; country 'Cameroon': EquipSense ('2023') 'offer plug-and-play IoT sensors with machine-learning analytics', 'At the current growth stage'; Yama Sustainable Agriculture ('2019') 'automating organic-fertiliser production with solar energy and AI-driven nutrient mixing', 'commercial deployments under way'; ETS EAZYTECH AFRICA ('2021') 'fight energy poverty with modular, battery-free solar-and-briquette', 'The firm's MVP is already in the market.' First-cohort page: 'The inaugural timbuktoo ManuTech call drew 639 applications from across Africa'; 'the final 40 standout startups that make up the ManuTech Hub's first cohort'. UNDP Ethiopia 'Moving on to the Acceleration Cohort' ('March 5, 2026', https://www.undp.org/ethiopia/blog/moving-acceleration-cohort): 'startups from 7 countries (Cameroon, DR Congo, Ethiopia, Kenya, Nigeria, Tanzania and Uganda)' (Cameroonian names not given). Ruling 19 (Burundi precedent, same booklet). Phase 2 found no in-country deep-tech programme (no Cameroon UniPod; general programmes only).", "basis": "refresh"}
```

Consequence for Table 3 (not on the item list; flagged in the Phase 2 Cameroon research section): Cameroon T3 R106 reads "without a dedicated deep-tech pipeline". A minimal T3 proposal is in central_t3.json (adds "national" and the ManuTech selection), for the cross-checker to accept or drop.

## 3–7. Gabon R33, R50, R25, R48 and T3 R106 — SING SA status — KEEP (all five)

Current cells naming SING:
- R33 `3 AfriLabs member hubs: Ogooué Labs, SING, Akewa` | `AfriLabs Gabon directory` | https://www.afrilabs.com/hub_country/gabon/
- R50 `Akewa: first accelerator, social innovation focus` | `Also Ogooué Labs, SING (AfriLabs)` | https://www.afrilabs.com/hub/akewa-acelerateur/
- R25 `Telco challenges: Moov Africa Start-up Challenge` | `20m FCFA envelope; 6-week support with SING (2022)` | gabonmediatime 2022
- R48 `Vivatech Gabon 2026 side event (18–19 June 2026)` | `Libreville; AG Partners with SING SA` | fr.allafrica.com 202606120209
- T3 R106: "... A merger of SING with the Centre gabonais de l'innovation was reported to be under study (Aug 2026, not officially confirmed) ..."

Evidence (fetched 3 Dec 2026):
- Gabonreview, "SING SA : derrière le limogeage du DG, des manquements liés à sa gestion dévoilés par un audit ?", Dimitri Mimongo, 27 Aug 2026, https://www.gabonreview.com/sing-sa-derriere-le-limogeage-du-dg-des-manquements-lies-a-sa-gestion-devoiles-par-un-audit/ — "La SING ne serait donc pas fermée, apprend-on ce jeudi de nos confrères de L'Union."; "la société entre plutôt dans une phase de réorganisation dont les contours restent à définir."; "certains assurent qu'elle ne serait toutefois pas officiellement appelée à disparaître."; "L'hypothèse actuellement privilégiée serait celle d'une gestion intérimaire"; "plusieurs scénarios seraient à l'étude : reprise de la SING par l'État, transformation en entité parapublique ou placement sous la tutelle de la SPIN"; "L'hypothèse d'une fusion avec le Centre gabonais de l'innovation (CGI) est également sur la table."; "La décision finale devrait revenir au ministère de l'Économie numérique"; "l'intérim a été confié à Cyrille Ndong" ("directeur général adjoint de la Société du patrimoine et des infrastructures numériques (SPIN)"); DG Yannick Ebibie Nze removed after a Deloitte audit found "plusieurs manquements et incohérences". Sources are unnamed / L'Union; no official statement. No spam links.
- AfriLabs Gabon country page, https://www.afrilabs.com/hub_country/gabon/ — lists exactly 3 hubs: "Akewa Acelerateur", "Société d'Incubation Numérique du Gabon", "Ogooue Labs" (footer "AfriLabs ©2011 – 2026"). No spam links.
- Searches (2, FR) for later news (Sept–Dec 2026) on SING closure, merger or the interim found nothing newer than 27 Aug 2026. One hit (Gabonreview communiqué, SING startup–corporate day) is from 2 Apr 2019, so not relevant. allAfrica 29 Jun 2026 headline "Participation de Finance Solid' au Salon de l'innovation de la SING" shows SING active in June 2026 (headline only, not fetched).

Decisions:
- R33 KEEP — AfriLabs still lists the same 3 hubs, SING included (3 Dec 2026), and the newest report says SING is not closed but reorganising under an interim.
- R50 KEEP — the note's "SING (AfriLabs)" still matches the AfriLabs directory.
- R25 KEEP — a dated 2022 fact (Moov challenge run with SING); it stays true whatever SING's later status.
- R48 KEEP — a dated June 2026 event co-run with SING SA, before the August reports; still true.
- T3 R106 KEEP — the status has not officially changed. The current sentence ("A merger of SING with the Centre gabonais de l'innovation was reported to be under study (Aug 2026, not officially confirmed)") is still accurate: the 27 Aug follow-up keeps the merger "sur la table". Optional wording if the lead wants the newer report reflected (not proposed): "SING was reported to be reorganising under interim management, with a merger with the Centre gabonais de l'innovation among the options (Aug 2026, not officially confirmed)".

## 8. Congo R47 — DeepTech programmes — UPDATE (note only; year added to finding)

Current: `ARCAI AI research centre (UNECA) at UDSN` | `Only explicit deep-tech programme found` | https://www.uneca.org/node/7975

Evidence (fetched 3 Dec 2026):
- UNECA "AI Research Center, Congo Brazaville", https://www.uneca.org/node/7975 — "ECA and the Government of the Republic of Congo inaugurated the African Research Center for Artificial Intelligence" (24 February 2022); "Located within the Denis Sassou-Nguesso University in Kintélé"; objective "Incentivize entrepreneurship and facilitate collaboration between AI researchers and experts in different sectors". No spam.
- BusinessDay, 13 Apr 2026, https://businessday.ng/technology/article/qualcomm-taps-nigerian-startups-others-for-elite-africa-deep-tech-cohort-as-ip-race-intensifies/ — programme helps African startups "scale deep-technology innovation on the continent"; 10 selected, including "MVUTU (Republic of the Congo)": "Solar‑powered IoT cold storage solution that reduces post‑harvest losses for smallholder farmers."; "now in its fourth year". No spam.
- Qualcomm programme page, https://www.qualcomm.com/company/locations/africa/qualcomm-make-in-africa.md (generated 2026-11-04) — "equity-free mentorship program"; startups in "advanced connectivity and processing technologies to innovative end-to-end systems solutions, including hardware"; masterclasses on AI, IoT, XR, 5G, IP law; mentorship April–November 2026, virtual finale/Demo Day December 2026. **No host city or country is named** on either page.

Decision: UPDATE. The note "Only explicit deep-tech programme found" is contradicted under ruling 19: Qualcomm Make in Africa is a pan-African deep-tech programme that selected the Congolese IoT startup Mvutu (2026). The ARCAI finding still holds and stays; "(2022)" is added (inauguration date from the source; every point-in-time value carries its year). The same programme is in R25 (corporate grant), which is allowed under ruling 9 because R47 asks a different question. Ruling 19 asks the finding to say where a pan-African programme is based; here it is a note fact and no page states a base, so none is given.

Proposed entry:
```json
{"slug": "congo", "row": 47, "status": "VERIFIED", "finding": "ARCAI AI research centre (UNECA) at UDSN (2022)", "note": "Also pan-African Qualcomm Make in Africa: IoT startup Mvutu (2026)", "source": "https://www.uneca.org/node/7975", "year": 2022, "value": null, "unit": "deep-tech programme (qualitative)", "quote": "UNECA 'AI Research Center, Congo Brazaville' (fetched 3 Dec 2026): 'ECA and the Government of the Republic of Congo inaugurated the African Research Center for Artificial Intelligence' (24 February 2022); 'Located within the Denis Sassou-Nguesso University in Kintélé'; objective 'Incentivize entrepreneurship and facilitate collaboration between AI researchers and experts in different sectors'. Note: BusinessDay (13 Apr 2026, https://businessday.ng/technology/article/qualcomm-taps-nigerian-startups-others-for-elite-africa-deep-tech-cohort-as-ip-race-intensifies/): the programme helps African startups 'scale deep-technology innovation on the continent'; 10 selected, incl. 'MVUTU (Republic of the Congo)': 'Solar‑powered IoT cold storage solution that reduces post‑harvest losses for smallholder farmers.' Qualcomm programme page (https://www.qualcomm.com/company/locations/africa/qualcomm-make-in-africa.md, generated 2026-11-04): 'equity-free mentorship program'; startups in 'advanced connectivity and processing technologies to innovative end-to-end systems solutions, including hardware'; mentorship April–November 2026, virtual finale December 2026; no host city named. Ruling 19; replaces the note 'Only explicit deep-tech programme found', which no longer holds.", "basis": "refresh"}
```

## 9. DRC R30 — Size and maturity — UPDATE

Current: `Nascent; unranked globally (StartupBlink 2026)` | `Ecosystem tracked but not ranked` | https://startupblink.com/startup-ecosystem/democratic-republic-of-the-congo

Evidence (fetched 3 Dec 2026):
- StartupBlink DRC page (bare domain; the www host gave client_error in Phase 2) — "Democratic Republic of the Congo's startup scene is still young and is not ranked in the Global Startup Ecosystem Index 2024" (sentence continues with startup names); city row under "2024 National Rank City Global Rank": "1st new 878th new 0.154" (city name not printed); ecosystem table "Number of Startups" 16 (Fyatu, Altech Group, Nuru, CIYA! shown). The page also carries a template sentence, "Democratic Republic of the Congo is ranked below the top 1000 startup ecosystems globally.", which conflicts with the 878th city row. No 2025 or 2026 label anywhere on the page.
- Osiris, 11 Jul 2024 (citing Agence Ecofin), https://www.osiris.sn/rdc-kinshasa-entre-dans-le-classement-mondial-des-meilleurs-ecosystemes-start.html — Kinshasa "a fait son entrée dans le classement" of "le « Global Startup Ecosystem Index 2024 » de StartupBlink"; "Bien qu'elle occupe la 878e place"; "n'était pas présente dans le classement en 2023"; "Elle abrite 70 % des start-up de la RDC." No spam.

Decision: UPDATE. The edition is 2024, not 2026 (the page prints no 2026 data). "Unranked globally" was also partly wrong: the country is unranked, but Kinshasa entered the city ranking at 878th in 2024. "Nascent" (researcher label) is replaced by the page's own "still young".

Proposed entry:
```json
{"slug": "drc", "row": 30, "status": "VERIFIED", "finding": "Still young; unranked in StartupBlink GSEI 2024; Kinshasa 878th city", "note": "16 startups tracked; Kinshasa entered city ranking 2024 (Ecofin via Osiris)", "source": "https://startupblink.com/startup-ecosystem/democratic-republic-of-the-congo", "year": 2024, "value": null, "unit": "qualitative (StartupBlink rank)", "quote": "StartupBlink DRC page (fetched 3 Dec 2026): 'Democratic Republic of the Congo's startup scene is still young and is not ranked in the Global Startup Ecosystem Index 2024'; city row under '2024 National Rank City Global Rank': '1st new 878th new 0.154' (city name not printed); ecosystem table 'Number of Startups' 16; page also carries the template sentence 'Democratic Republic of the Congo is ranked below the top 1000 startup ecosystems globally.' No 2025 or 2026 label on the page. City identified by Osiris (11 Jul 2024, citing Agence Ecofin, https://www.osiris.sn/rdc-kinshasa-entre-dans-le-classement-mondial-des-meilleurs-ecosystemes-start.html): Kinshasa 'a fait son entrée dans le classement' of 'le « Global Startup Ecosystem Index 2024 » de StartupBlink'; 'Bien qu'elle occupe la 878e place'; 'n'était pas présente dans le classement en 2023'. Replaces 'unranked globally (StartupBlink 2026)': the page's edition is 2024.", "basis": "refresh"}
```

## 10. DRC R20 — Diaspora engagement — UPDATE (finding replaced; BRIDGE in note)

Current: `Diaspora in Canada, US, France, Belgium seen as talent/capital pool` | `TechCabal op-ed, 2023` | https://techcabal.com/2023/07/11/why-drc-will-soon-be-a-major-player-in-global-tech-scene/

Evidence (fetched 3 Dec 2026):
- EUDiF DRC factsheet v.1, https://diasporafordevelopment.eu/wp-content/uploads/2020/07/CF_DRC-v.1.pdf — "Original research:" AFFORD (2020); "Editing & update:" EUDiF (2026). "through the Inter-ministerial Order n° 130/CAB/MINAFFECI/014 of 13 July 2006," ... "the creation, organisation and functioning of the Directorate of Congolese Abroad (DCE)."; lead ministry "Ministry of Foreign Affairs and International Cooperation"; "As of 2025, the Democratic Republic of the Congo still does not have a comprehensive national diaspora engagement policy,"; "Remittances inflow (USD million): 2,001"; "Remittances as a share of GDP: 2.82%" (World Bank 2024). Also lists MIDA (IOM, Belgian-funded, 2001–2013, over 200 diaspora skills-transfer missions), House of Congolese Abroad and Migrations (2009), Fédération de la Diaspora Congolaise (entrepreneurship network). Country confirmed as DRC.
- AFFORD, "ABC-DRC: Building Resilient Investment and Diaspora Growth Ecosystems (BRIDGE)", https://afford-uk.org/?p=18291 (no date; © 2026) — "was an incubator and accelerator programme running between January and March 2026."; "Funded by the UK Foreign, Commonwealth and Development Office (FCDO)"; "delivered by AFFORD UK and MDF"; aims to "position the diaspora as a catalyst for wider UK investor participation."; "A Demo and Policy Day held in Kinshasa in late March 2026". No number of SMEs, mentors or awards on the page. The ToR's "20+ mentors" is a target and is not used (as the Phase 2 DRC checker ruled for R51).

Decision: UPDATE. The lead asked only for a note, but the search for it turned up the EUDiF factsheet, which is protocol check (1) (national diaspora agency/policy) with a 2026 edit. That source follows the protocol better than a 2023 op-ed (rule 8), as in the Rwanda, Eswatini and Angola R20 precedents (EUDiF factsheets). The finding now names the agency and states the policy gap. The note carries check (3) (remittances %) and the BRIDGE programme. The old note was only a source label ("TechCabal op-ed, 2023") and holds no fact to keep. Fallback if the lead wants the smallest change: keep the current finding and set the note to `TechCabal op-ed 2023; UK-funded diaspora BRIDGE programme (2026)`.

Proposed entry:
```json
{"slug": "drc", "row": 20, "status": "VERIFIED", "finding": "Directorate of Congolese Abroad (2006); no comprehensive diaspora policy (2025)", "note": "Remittances 2.82% of GDP (2024); UK-funded diaspora BRIDGE programme (2026)", "source": "https://diasporafordevelopment.eu/wp-content/uploads/2020/07/CF_DRC-v.1.pdf", "year": 2026, "value": null, "unit": "qualitative", "quote": "EUDiF DRC factsheet v.1 ('Original research:' AFFORD (2020); 'Editing & update:' EUDiF (2026); fetched 3 Dec 2026): 'through the Inter-ministerial Order n° 130/CAB/MINAFFECI/014 of 13 July 2006,' ... 'the creation, organisation and functioning of the Directorate of Congolese Abroad (DCE).'; lead ministry 'Ministry of Foreign Affairs and International Cooperation'; 'As of 2025, the Democratic Republic of the Congo still does not have a comprehensive national diaspora engagement policy,'; 'Remittances inflow (USD million): 2,001'; 'Remittances as a share of GDP: 2.82%' (World Bank 2024). Note: AFFORD 'ABC-DRC: Building Resilient Investment and Diaspora Growth Ecosystems (BRIDGE)' (https://afford-uk.org/?p=18291, © 2026): 'was an incubator and accelerator programme running between January and March 2026.'; 'Funded by the UK Foreign, Commonwealth and Development Office (FCDO)'; 'delivered by AFFORD UK and MDF'; aims to 'position the diaspora as a catalyst for wider UK investor participation.'; 'A Demo and Policy Day held in Kinshasa in late March 2026'. The ToR's '20+ mentors' is a target, not a count, and is not used. Replaces the 2023 TechCabal op-ed finding with protocol check (1).", "basis": "refresh"}
```

## 11. Angola R30 — Size and maturity — UPDATE

Current: `Nascent; Luanda #473 globally, 37 startups (StartupBlink 2026)` | `Deep tech near-absent` | https://startupblink.com/startup-ecosystem/luanda-ao

Evidence (fetched 3 Dec 2026):
- StartupBlink Luanda ecosystem page, https://startupblink.com/startup-ecosystem/luanda-ao (the cell's own source) — "Luanda is ranked 485th in the world"; "In 2024, the startup scene of Luanda developed considerably and increased in the Global Ecosystem Index by 90 spots."; "Luanda is Angola's 1st best startup ecosystem."; only year label "2024 National Rank CityGlobal Rank"; funding chart "2017 - 2024"; no 2025 or 2026 label.
- StartupBlink "37 Top startups in Luanda for January 2025", https://startupblink.com/top-startups/luanda-ao — "We rank Tupuca, Jobartis and Mamboo in Luanda along with 34 other startups"; "Luanda ranks #485 globally and #1 in Angola."
- Expansão, José Gonga, 2 Jun 2026, https://expansao.co.ao/angola/detalhe/luanda-sobe-no-ranking-de-startups-mas-continua-na-cauda-no-ambiente-para-inovadores-72142.html — cites StartupBlink's GSEI and IBEI; Luanda's ecosystem "é o que mais cresce em África", growth 76.9% "este ano"; "Angola figura também entre os países com o ambiente mais difícil do mundo para iniciar e sustentar um negócio inovador". The rank is behind the paywall ("Leia o artigo integral na edição 878"). No spam.

Decision: UPDATE. "#473" and "2026" are printed on no page reached, and the cell's own source shows 485 with 2024 labels. "37 startups" is confirmed (January 2025 page). The 2026 index's growth statement (Expansão) goes in the note. "Nascent" (researcher label) and "Deep tech near-absent" (no source) are dropped.
Caveat for the cross-checker: the headline "Luanda sobe no ranking" (Jun 2026) suggests a newer 2026 rank exists. If the gated StartupBlink 2026 report (https://lp.startupblink.com/report/) prints Luanda at #473, the old value could return with that report as source. I could not reach a page that prints it.

Proposed entry:
```json
{"slug": "angola", "row": 30, "status": "VERIFIED", "finding": "Luanda #485 globally, 37 startups (StartupBlink, Jan 2025)", "note": "2024 index rank, up 90 places; Africa's fastest-growing ecosystem (2026)", "source": "https://startupblink.com/top-startups/luanda-ao", "year": 2025, "value": null, "unit": "qualitative (StartupBlink rank)", "quote": "StartupBlink '37 Top startups in Luanda for January 2025' (fetched 3 Dec 2026): 'We rank Tupuca, Jobartis and Mamboo in Luanda along with 34 other startups'; 'Luanda ranks #485 globally and #1 in Angola.' StartupBlink Luanda ecosystem page (https://startupblink.com/startup-ecosystem/luanda-ao): 'Luanda is ranked 485th in the world'; 'In 2024, the startup scene of Luanda developed considerably and increased in the Global Ecosystem Index by 90 spots.'; only year label '2024 National Rank CityGlobal Rank'; no 2025 or 2026 label. Expansão, José Gonga, 2 Jun 2026 (https://expansao.co.ao/angola/detalhe/luanda-sobe-no-ranking-de-startups-mas-continua-na-cauda-no-ambiente-para-inovadores-72142.html; paywalled after the lead), citing StartupBlink's GSEI and IBEI: Luanda's ecosystem 'é o que mais cresce em África', 76.9% growth 'este ano'; no rank printed. The previous '#473' and '2026' are not printed on any page reached; the cell's own source shows 485 (2024). 'Deep tech near-absent' (old note) had no source and is dropped.", "basis": "refresh"}
```

## 12. Angola R34 — HPC / AI compute — KEEP

Current: `No national HPC found; Government Data Center and Cloud opened April 2026` | `Luanda; capacity not disclosed` | verangola.net (Apr 2026)

Evidence (Phase 2, checker-confirmed on the live page; not re-fetched here): Expansão, José Gonga, 11 Aug 2026 (R46 source), https://expansao.co.ao/empresas/detalhe/ia-sai-do-laboratorio-chega-a-banca-aos-petroleos-a-saude-e-a-outros-sectores-73863.html — "A Sonangol inaugurou, no início do ano, um centro de dados corporativo (pilar da IA)" "que está a permitir simular reservatórios e fazer manutenção preditiva".

Decision: KEEP. The Sonangol facility is one state oil company's in-house data centre (reservoir simulation, predictive maintenance) and is not open to researchers or startups. It does not change "No national HPC found", and the current note holds a verified fact about the April 2026 government data centre and cloud, which is the more relevant shared facility. Adding Sonangol would mean dropping that fact to fit the note limit, so the cell would not follow the protocol better (rule 8). Optional note wording if the lead disagrees: `Gov DC capacity undisclosed; Sonangol in-house AI data centre (early 2026)`.

## 13. Angola R8 — Research centres — KEEP

Current: `No official count; 23 Angolan institutions in AD Scientific Index 2025` | `Key public: CNIC, INIS; FUNDECIT funds research` | Expansão

Evidence (Phase 2 Angola A, R14 search; not re-fetched here): ANGOP via allAfrica, 28 Jan 2026 — Agostinho Neto University (UAN) "has trained 40,000 professionals" and "currently employs only 47 researchers".

Decision: KEEP. R8 counts research institutions. A headcount of researchers at one university does not answer R8, and the current note names research bodies (CNIC, INIS, FUNDECIT), which is on-target. The figure fits R9/R16 better, but R9 is the World Bank series (18.9 per million, 2016) and R16 is about specialised AI/deep-tech talent, where a general staff count at one university is off-target (ruling 1). Not proposed for any row. It could serve as Table 3 context (R101 or R103) if the lead wants it.

## Issues for the cross-checker

1. **Cameroon R12, GII edition.** A GII 2026 Cameroon profile exists (https://www.wipo.int/edocs/gii-ranking/2026/cm.pdf, surfaced by search, not fetched). The protocol designates GII 2025 for R12, so 2025 is kept. Rule on whether GII 2026 should replace 2025 across all countries; doing it for one country only would break consistency.
2. **Cameroon T3 R106 (consequential).** If R47 becomes VERIFIED, "without a dedicated deep-tech pipeline" reads against it. A minimal T3 proposal (adds "national" and the ManuTech clause) is in central_t3.json.
3. **DRC R47 (not on my list).** The same ManuTech booklet lists 4 DRC startups (Burundi entry quote: "DRC 4"), and the 5 Mar 2026 acceleration post names "DR Congo". The current DRC R47 reads `No dedicated DeepTech program; AI academy announced Oct 2025`. Under ruling 19 this cell probably needs the same reopening as Cameroon. Not researched here (DRC startup names not checked).
4. **DRC R27 and T3 R101 (not on my list; flagged in Phase 2).** R27 reads `12 startups tracked (StartupBlink 2026)`, but the live page shows 16 and only 2024 labels. A consequential T3 R101 proposal is in central_t3.json; it must be applied together with an R27 fix. Validated draft (not in central_proposed.json):
```json
{"slug": "drc", "row": 27, "status": "VERIFIED", "finding": "16 startups tracked (StartupBlink, 2024 index page)", "note": "StartupList Africa tracks 48 (Dec 2026); likely an underestimate", "source": "https://startupblink.com/startup-ecosystem/democratic-republic-of-the-congo", "year": 2024, "value": 16, "unit": "startups tracked (StartupBlink, all sectors)", "quote": "StartupBlink DRC page (fetched 3 Dec 2026): ecosystem table 'Number of Startups' 16; 'not ranked in the Global Startup Ecosystem Index 2024'. StartupList (Phase 2, 2 Dec 2026): 'StartupList Africa tracks 48 DR Congo startups'.", "basis": "refresh"}
```
5. **Angola R30, possible 2026 rank.** See the caveat in item 11 (Expansão headline "Luanda sobe no ranking", Jun 2026; the rank sits behind a paywall or in the gated StartupBlink 2026 report).
6. **DRC R20 scope.** The item asked only for a note. I propose replacing the finding because the designated check (1) source (EUDiF 2026) was found. The minimal-change fallback is given in item 10.
7. **Congo R47, programme base.** Ruling 19 wants the base stated. Neither Qualcomm's page nor BusinessDay names one (the finale is virtual), so the note says "pan-African" only.
8. **Congo R47 finding on-target?** ARCAI is a research centre whose stated objectives include "Incentivize entrepreneurship". It was kept as is (outside this item), but the lead may want to test it against the R47 definition ("programmes specifically supporting DeepTech startups"). If it fails, the Qualcomm programme can become the finding under ruling 19.
9. **Fetch provenance.** The first WebFetch of a URL taken from the project files (the GII cm.pdf) was blocked ("PROVENANCE_REQUIRED"; a permission request timed out). Every later fetch used URLs surfaced by WebSearch. No usage or rate limit was hit.

## Method log
- WebSearch 10 of 10: (1) GII 2025 Cameroon profile; (2) ManuTech acceleration cohort; (3) SING SA fusion CGI (FR); (4) SING interim/SPIN (FR); (5) AfriLabs Gabon; (6) Qualcomm Make in Africa 2026 Mvutu; (7) StartupBlink DRC; (8) AFFORD ABC-DRC BRIDGE; (9) StartupBlink Luanda; (10) ARCAI UNECA.
- WebFetch, one at a time: GII cm.pdf (first try blocked, provenance; then OK); UNDP Ethiopia acceleration-cohort post; ManuTech booklet; UNDP first-cohort page; Gabonreview SING 27 Aug 2026; Gabonreview SING communiqué (2019, irrelevant); AfriLabs Gabon; Qualcomm programme page; BusinessDay Qualcomm 2026; StartupBlink DRC ×2; Osiris Kinshasa 2024; AFFORD BRIDGE; EUDiF DRC ×2; StartupBlink Luanda ecosystem; Expansão 2 Jun 2026; StartupBlink Luanda top-startups; UNECA ARCAI.
- No compromised page met (no casino or betting spam on any page fetched). No banned domain cited.
- Files written: work/refresh/central_research.md, central_proposed.json (6 entries, all validate_entry = []), central_t3.json (2 consequential proposals, validate_t3 = []).
