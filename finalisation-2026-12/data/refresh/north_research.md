STATUS: COMPLETE (3 Dec 2026)

# Refresh pass — NORTH group (Algeria, Morocco, Libya), 3 Dec 2026

Brief: prompts/refresh-research.md. Rulings 1–21 applied. Items from work/refresh/groups.json["north"].
Budget: WebSearch cap 10; WebFetch one at a time.

## Algeria R50 (Incubators / hubs) — UPDATE

Current cell: `104 entrepreneurial support centres (incubators) nationwide (July 2024)` / `Ministerial announcement; Decree 25-311 also labels incubators` / launchbaseafrica.com (Jul 2024).

Basis of each figure (all fetched 3 Dec 2026):
- **104 (cell).** launchbaseafrica, URL dated 2024/07/18 (https://launchbaseafrica.com/2024/07/18/... ; "Published on" field blank, no author): "This surge is part of a broader initiative that has seen the number of auto-entrepreneurs rise to 14,000" " and the creation of 104 entrepreneurial support centers designed to nurture small businesses." Attributed to Minister Yacine Walid in a "recent announcement" (undated). The 104 belong to the auto-entrepreneur / small-business drive; the page never calls them incubators. The cell's "(incubators)" is an added label. The same page: "The program's initial phase supports 220 project holders through 22 nationwide incubators." (Kick Start).
- **15 (GTAI).** GTAI, "Start-up-Ökosystem in Algerien wächst", Verena Matschoß, Tunis, 03.06.2025: "laut einer Studie der Konrad-Adenauer-Stiftung vom April 2025" Abdelhak Lamiri: "Heute haben wir nur 15 Inkubatoren im Land, es bräuchte mindestens 1.000, um die Entwicklung des Landes sicherzustellen." Also: "Sonst gibt es allerdings nur wenig Inkubatoren im Land." and "Neben dem Start-up-Label gibt es Label auch für Inkubatoren und für innovative Projekte." This is an economist's opinion in a think-tank study (no counting basis given), not an official count.
- **Newest official statement.** algerie-eco (Rédaction AE, credited to APS), 26 Jan 2026, https://algerie-eco.com/?p=234807, award ceremony for the five best incubators: Minister Noureddine Ouadah "a également annoncé, lors de cette cérémonie" "et en collaboration avec le ministère de l'Enseignement supérieur et de la Recherche scientifique," "le lancement prochain d'un réseau national d'incubateurs universitaires." "L'objectif de ce réseau est de mutualiser les moyens et de renforcer la coopération" "entre les différentes universités, a-t-il expliqué, rappelant que le pays compte" "plus de 100 incubateurs universitaires." No spam on page.
- Checked, no count: APS 14 Jun 2026 "lancement de la 2e édition du système d'évaluation des incubateurs d'entreprises pour l'année 2026" (no incubator numbers).

Decision: UPDATE. The 104 figure is not an incubator count (small-business support centres tied to auto-entrepreneurs), so the cell carries an invented label; the newest dated official statement (Jan 2026, minister) gives an incubator count. Lamiri's "only 15" goes in the note as the conflicting expert view. Decree 25-311 was not re-checked (not in any fetched page), so it is dropped from the note.

Proposed entry:
```json
{"slug":"algeria","row":50,"status":"VERIFIED","finding":"Over 100 university incubators; national university-incubator network announced (2026)","note":"University only; economist Lamiri says 'only 15' incubators (GTAI, 2025)","source":"https://algerie-eco.com/?p=234807","year":2026,"value":100,"unit":"university incubators (lower bound, 'plus de 100')","quote":"algerie-eco (Rédaction AE, credited to APS), 26 Jan 2026, fetched 3 Dec 2026: Minister Noureddine Ouadah announced 'le lancement prochain d'un réseau national d'incubateurs universitaires.' 'L'objectif de ce réseau est de mutualiser les moyens et de renforcer la coopération entre les différentes universités, a-t-il expliqué, rappelant que le pays compte plus de 100 incubateurs universitaires.' Note source: GTAI, 03.06.2025 (https://www.gtai.de/de/trade/algerien/specials/start-up-oekosystem-in-algerien-waechst-1898912): 'Heute haben wir nur 15 Inkubatoren im Land, es bräuchte mindestens 1.000' (Abdelhak Lamiri, KAS study April 2025). Old cell basis: launchbaseafrica 18 Jul 2024: 'the creation of 104 entrepreneurial support centers designed to nurture small businesses' (auto-entrepreneur drive, not incubators).","basis":"refresh"}
```

## Algeria R20 (Diaspora engagement) — KEEP (wording tweak optional)

Current cell: `15% of Algerian startups founded by the diaspora (Dec 2025 official statement)` / `Stated by state secretary for the national community abroad` / https://algerie-eco.com/?p=232020.

Evidence (fetched 3 Dec 2026):
- Cell source, algerie-eco, Rédaction AE, 8 Dec 2025, "Algérie : plus de 15 % des start-up fondées par la diaspora": Sofiane Chaib, Secretary of State in charge of the national community abroad, at the closing of the "Journée de la communauté" of the 4th African Start-up Conference (Algiers, 6–8 Dec 2025): "Il a indiqué que les start-up sont l'exemple concret de la contribution des compétences établies à l'étranger" "au développement d'un secteur vital, représentant une valeur ajoutée pour le revenu national, ajoutant que plus de" "« 15 % des start-up algériennes ont été fondées par des Algériens de la diaspora »." No spam.
- GTAI, 03.06.2025: "Nach Angaben von Sofiane Chaib, der für die nationale Gemeinschaft im Ausland zuständiger Staatssekretär," "entfallen rund 15 Prozent der Start-ups auf Algerierinnen und Algerier, die im Ausland leben."
- TSA 14 Dec 2025 (20%, per Phase 2 cross-checker's re-fetch; not re-fetched here, search budget): "20 % des start-ups crées sont l'œuvre des membres de la diaspora algérienne".

Decision: KEEP. The refresh-list premise ("15% = Jun 2025, GTAI") is wrong: the cell's own source is a Dec 2025 statement by the same official and says 15% ("plus de 15 %"). 15% is the figure given twice by Chaib on the record (Jun and Dec 2025); 20% is one press report of the same month. No replacement follows the protocol better. Optional precision for the cross-checker: "Over 15%" matches the source's "plus de 15 %" exactly. The 20% (TSA) goes to synthesis as a conflicting report.

## Algeria R47 (DeepTech programmes) — UPDATE (note only)

Current cell: `ENSIA incubator supports applied AI projects, especially smart agriculture` / `No dedicated national deeptech programme found` / UNCTAD CSTD 2025-26 Algeria contribution.

Evidence (fetched 3 Dec 2026):
- algerie-eco, Rédaction AE, 2 Jun 2025, "Partenariat ASF–CERIST–Deep Minds : Mobiliser 600 millions $ pour accélérer 1.000 projets technologiques d'ici 2029" (https://algerie-eco.com/2025/06/02/partenariat-asf-cerist-deep-minds-mobiliser-600-millions-pour-accelerer-1-000-projets-technologiques-dici-2029/): "Une convention de partenariat tripartite a été signée, dimanche à Alger, entre le Fonds algérien des start-up" "(Algerian Startup Fund -ASF), le Centre de recherche sur l'information scientifique et technique (CERIST)" "et l'entreprise Deep Minds" "en vue de lancer un programme national d'incubation et d'accélération des projets technologiques émergents"; "le programme se focaliserait sur les projets en phase avec les priorités nationales," "notamment en matière de deep tech et d'innovations futurs, tout en restant ouverts à d'autres domaines."; "Le programme tend à mobiliser plus de 600 millions de dollars (USD) de financements conjoints" "entre les secteurs public et privé". No spam.
- CERIST/DeepMinds joint press release, 28 May 2025 (https://www.cerist.dz/images/PRESSRELEASE.pdf): "CERIST and DeepMinds have signed a strategic partnership."; partners "will co-develop and scale transformative deep tech programs"; sectors "health, energy, sustainability, AI, and advanced technologies"; DeepMinds is "a deep tech venture builder".
- algerie-eco tag "deep-minds": only the Jun 2025 article; no later launch or cohort news found.

Decision: UPDATE the note only. The note's absence claim is not page-stated and is contradicted: a national deep-tech incubation/acceleration programme was agreed by the state startup fund (ASF) and CERIST in June 2025. It is still "to be launched" ("en vue de lancer"), so by the planned-facility precedent it stays in the note, and the operating ENSIA incubator stays as the finding. Finding and source are unchanged. The UNCTAD PDF was not re-fetched (URL not surfaced by search; a direct fetch of a non-surfaced URL was blocked earlier), so the quote below covers the new note fact; the finding's quote is the current cell's.

Proposed entry:
```json
{"slug":"algeria","row":47,"status":"VERIFIED","finding":"ENSIA incubator supports applied AI projects, especially smart agriculture","note":"ASF–CERIST–Deep Minds national deep-tech incubation programme agreed Jun 2025, to be launched","source":"https://unctad.org/system/files/non-official-document/cstd2025-26_ai_c01_algeria_en.pdf","year":2025,"value":null,"unit":"programme (qualitative)","quote":"Finding and source unchanged from the current cell (UNCTAD not re-fetched). Note source: algerie-eco, 2 Jun 2025 (https://algerie-eco.com/2025/06/02/partenariat-asf-cerist-deep-minds-mobiliser-600-millions-pour-accelerer-1-000-projets-technologiques-dici-2029/), fetched 3 Dec 2026: 'Une convention de partenariat tripartite a été signée, dimanche à Alger, entre le Fonds algérien des start-up (Algerian Startup Fund -ASF), le Centre de recherche sur l'information scientifique et technique (CERIST) et l'entreprise Deep Minds en vue de lancer un programme national d'incubation et d'accélération des projets technologiques émergents'; 'notamment en matière de deep tech et d'innovations futurs'. CERIST/DeepMinds press release 28 May 2025: 'will co-develop and scale transformative deep tech programs'.","basis":"refresh"}
```

## Algeria R30 (Size and maturity) — KEEP

Current cell: `StartupBlink 2026: 109th globally; ecosystem growth 38.7%` / `Ecosystem-level ranking, not deeptech-specific` / https://www.startupblink.com/startup-ecosystem/algeria.

Evidence:
- The "117th" seen by Phase 2 researchers in the country-page body sits beside a "2022 National Rank & Change" table and "sample of 10 startups" text (algeria_B.md issue 6): a stale render of an old edition, not the 2026 index.
- StartupBlink city page https://startupblink.com/startup-ecosystem/mostaganem-dz (fetched 3 Dec 2026, surfaced by search): "Since 2024, Algeria lost 1 spot in the Global Startup Ecosystem Index, having now positioned itself as 115th worldwide." Regional box "4th" "In Northern Africa". Calibration from Morocco (below): StartupBlink's "Since <year>" sentence compares with the previous edition, so this is 2025-edition text (114th in 2024 → 115th in 2025). It does not contradict 109th in 2026.
- No dated 2026 press item on Algeria's rank found (StartupBlink blog 2026 posts ?p=32738 and ?p=31463 do not mention Algeria). The country page itself was not re-fetched (URL not surfaced by search; non-surfaced URLs were blocked by the fetch permission gate).

Decision: KEEP. 117th is 2022-edition text and 115th is 2025-edition text; neither is a 2026 value, so neither follows the protocol better than the cell. Residual risk for the cross-checker: 109th rests on the country page's meta description only; anyone opening the link may see the stale 117th body.

## Morocco R50 (Incubators / hubs) — UPDATE

Current cell: `AfriLabs lists 8 Moroccan hubs incl. IMPACT Lab, H.SEVEN, Douar Tech` / `Plus Technopark's 5 sites` / https://www.afrilabs.com/hub_country/morocco/ — the same source and count as R33 (`8 AfriLabs member hubs listed (2026)`).

Evidence (fetched 3 Dec 2026):
- le360, Lahcen Oudoud, 8 Jan 2024, "Financement des startups innovantes: Tamwilcom dévoile la liste des structures d'accompagnement partenaires" (https://fr.le360.ma/economie/financement-des-startups-innovantes-tamwilcom-devoile-la-liste-des-structures-daccompagnement_YRW5EH374RBLRMAGLI72UPJDFA/): "Au nombre de douze, ces structures sélectionnées par une commission indépendante," "composée d'experts nationaux et internationaux, assureront le déploiement de la nouvelle génération" "de l'offre de financement en faveur des startups innovantes." Idéation: Enactus, Incubooster, Univers Startup & Entrepreneur, Euromed Innovation Center (EIC); Incubation: Cluster CE3M, Cluster EnR, Emerging Business Factory (EBF), R&D Maroc, Réseau Entreprendre Maroc (REM), Startup Maroc; Pré-accélération: Impact Lab, SB3S. No spam (Histats counter only).
- Corroboration: EcoActu, 8 Jan 2024 (https://ecoactu.ma/fonds-innov-invest-tamwilcom/): "douze SAP ont été sélectionnées par une commission indépendante"; "au titre de la 3e édition".
- Newer check: BourseNews, 1 Oct 2024 (Innov Invest AMI): a call to select one accelerator-type partner ("pour sélectionner une structure d'accompagnement ayant des références"); no new count. No later full list found.

Decision: UPDATE. R50 asks for incubators / entrepreneurship centres; the current cell repeats R33's hub count from the same page, so R50 adds nothing. The le360 list is an incubator-specific count (ideation, incubation, pre-acceleration structures for the national Innov Invest fund) and answers R50's question (ruling 9). The verified note fact "Technopark's 5 sites" is kept. Cross-checker point: AfriLabs is also R50 protocol check 1, and the new value is older (Jan 2024), so a KEEP is defensible under ruling 9; I propose the update because the Phase 2 R33 verdict ruled the duplication should be fixed in R50.

Proposed entry:
```json
{"slug":"morocco","row":50,"status":"VERIFIED","finding":"12 support structures (ideation, incubation, pre-acceleration) selected for Innov Invest (2024)","note":"Independent commission; incl. Startup Maroc, Impact Lab; plus Technopark's 5 sites","source":"https://fr.le360.ma/economie/financement-des-startups-innovantes-tamwilcom-devoile-la-liste-des-structures-daccompagnement_YRW5EH374RBLRMAGLI72UPJDFA/","year":2024,"value":12,"unit":"Innov Invest partner support structures, 3rd edition (4 ideation, 6 incubation, 2 pre-acceleration)","quote":"le360, Lahcen Oudoud, 8 Jan 2024, fetched 3 Dec 2026: 'Au nombre de douze, ces structures sélectionnées par une commission indépendante, composée d'experts nationaux et internationaux, assureront le déploiement de la nouvelle génération de l'offre de financement en faveur des startups innovantes.' Idéation: Enactus, Incubooster, Univers Startup & Entrepreneur, Euromed Innovation Center (EIC); Incubation: Cluster CE3M, Cluster EnR, Emerging Business Factory (EBF), R&D Maroc, Réseau Entreprendre Maroc (REM), Startup Maroc; Pré-accélération: Impact Lab, SB3S. EcoActu 8 Jan 2024: 'douze SAP ont été sélectionnées par une commission indépendante' 'au titre de la 3e édition'.","basis":"refresh"}
```

## Morocco T3 101 (StartupBlink rank) — KEEP (no T3 change)

Current T3 101: "... and StartupBlink 2026 places it 90th globally; ..."

Evidence (fetched 3 Dec 2026):
- Morocco World News, Hanane Afeznaoui, 23 Jun 2026, "Morocco ranks 90th globally in startup ecosystem index 2026" (https://www.moroccoworldnews.com/2026/06/323884/morocco-ranks-90th-globally-in-startup-ecosystem-index-2026/): "Morocco ranked 90th globally in the Global Startup Ecosystem Index 2026, down two places from last year"; "Morocco maintained its position as the third-ranked startup ecosystem in North Africa." No spam.
- The live StartupBlink text ("Since 2023, Morocco lost 14 spots ... having now positioned itself as 93rd worldwide", Phase 2) cannot be the 2026 edition (90th) or the 2025 edition (88th, implied by "down two places"); it is older-edition text comparing with 2023, i.e. the 2024 edition.

Decision: KEEP. "StartupBlink 2026 ... 90th" is correct; no T3 proposal. If the cross-checker wants a citable source for the rank, use the MWN article above.

## Libya R39 (Government support programmes) — KEEP

Current cell: `Donor programmes with GNU ministries (e.g. Deraya, 2023)` / `Deraya: MoLG and UNDP, EU/AfDB co-funded` / UNDP.

Decree check (3 Dec 2026):
- lawsociety.ly, every variant failed at the site (client_error): Decree 23 `/legislation/...?print=1`; Decree 81 `?p=103401`, `/akn/ly/act/decision/pm/2025/81` and `/legislation/...` slug. (Phase 2 already failed on Decree 23 `?p=101032` and AKN.) Not retried.
- Searches: AR exact phrase "صندوق دعم وضمان تمويل شركات الابتكار الناشئة" (only UAE MBR Innovation Fund items); AR decree-title search (only lawsociety.ly copies of Decrees 23, 81 and unrelated 121); EN "Libya Dbeibah decree fund support guarantee financing innovative startups 2025" (lawsociety.ly copies, Libya Herald 2 Jan 2025 Intilaqa item already read in Phase 2, EU special measure Dec 2025, UNDP pages).
- UNDP Libya, 8 Jul 2026, "Exploring Innovative Financing Pathways for Sustainable Development in Libya": no startup fund, guarantee fund or PM decree mentioned (closest: Deputy Finance Minister's aim to "expand access to innovative financing instruments for businesses of all sizes").

Decision: KEEP. The decrees exist by title only; text, capital and operation are unverified, so no entry (item condition "only if verified" not met).

## Libya R24 (Grants availability) — KEEP

Same decree check as R39; nothing verified. The fund in the titles is a financing and guarantee fund, not clearly a grant scheme, so even a readable copy may not answer R24. Current cell (AfDB EEYES grants) stands.

## Libya R22 (DeepTech investors) — UPDATE (reword, quote not re-fetched)

Current cell: `No institutional VC; Tadawul setting up first local VC fund` / `Bidaya Libyan–Tunisian fund domiciled in Tunisia` / https://techcabal.com/2023/03/02/finding-a-clear-exit-path-as-an-investor-in-libya/.

Problem: the finding carries no year (shared rule 5) and "setting up" reads as an ongoing process in Dec 2026. The only evidence is a 2023 plan; no launch or investment was found up to Dec 2026 (Phase 2 libya_A S9/S10 and libya_verdicts C6/C7: Libya Herald 20 Jun 2023 Innovation Garden launch mentions no fund; TechCabal Arabic item unreadable; tadawul.ly unreachable).

Evidence status: the TechCabal page could not be re-fetched in this pass (direct fetch blocked by the fetch permission gate; URL not surfaced by any search within budget). Quotes below are those recorded by Phase 2 researcher A from the same URL (work/phase2/libya_A.md, Dec 2026). The Bidaya note fact is carried from the current cell unchanged; no verbatim quote for it exists in the Phase 2 files.

Proposed entry (wording only; source unchanged):
```json
{"slug":"libya","row":22,"status":"VERIFIED","finding":"No institutional VC; Tadawul VC fund planned in 2023","note":"Launch unconfirmed by Dec 2026; Bidaya Libyan–Tunisian fund domiciled in Tunisia","source":"https://techcabal.com/2023/03/02/finding-a-clear-exit-path-as-an-investor-in-libya/","year":2023,"value":null,"unit":"investors (qualitative)","quote":"Not re-fetched in the refresh pass (fetch blocked). Phase 2 researcher A's verbatim record of this TechCabal page (URL dated 2 Mar 2023), work/phase2/libya_A.md: Tadawul is 'one of Libya's top financial firms that is launching Libya's first local accelerator and VC fund'; Libya has 'zero institutional venture funding activities'. No launch found after 2023: Libya Herald, 20 Jun 2023 (re-fetched by Phase 2 checker): 'The project comes within the Libya Startup project funded by the European Union' (Innovation Garden incubator; no fund).","basis":"refresh"}
```

## Libya T3 107 — KEEP (no T3 change)

T3 107 already reads "Obtain readable copies of PM Decrees 23 and 81 of 2025 on a fund to support and guarantee startup financing (only their titles were found); ... Tadawul's VC fund, planned in 2023, has no confirmed launch ...". The decrees remain unverified (see R39), so the sentence is still accurate. No proposal.

## Summary

| Item | Decision | Reason |
|---|---|---|
| algeria 50 | UPDATE | 104 = small-business support centres (auto-entrepreneur drive), not incubators; newest official count: 100+ university incubators (minister, Jan 2026); Lamiri's "only 15" (KAS 2025) in note |
| algeria 20 | KEEP | Cell source (8 Dec 2025) itself says "plus de 15 %" from the same official; 15% also in Jun 2025 (GTAI); 20% is one TSA report of the same month (synthesis) |
| algeria 47 | UPDATE (note) | Absence claim contradicted: ASF–CERIST–Deep Minds national deep-tech incubation programme agreed Jun 2025, "to be launched" (plan, so note only) |
| algeria 30 | KEEP | 117th = 2022-edition render; 115th = 2025-edition text; 109th (2026) not contradicted |
| morocco 50 | UPDATE | Cell duplicated R33 (AfriLabs 8); 12 Innov Invest incubation/support structures (le360, Jan 2024) answer R50 |
| morocco T3 101 | KEEP | MWN 23 Jun 2026: 90th in GSEI 2026 (down two); live 93rd is 2024-edition text |
| libya 39 | KEEP | Decrees 23/81 of 2025 still unreadable (lawsociety.ly client_error on 4 more variants); no press/government copy |
| libya 24 | KEEP | Same; fund is financing/guarantee, not clearly grants |
| libya 22 | UPDATE (reword) | Finding undated and "setting up" reads as ongoing; reworded to a dated 2023 plan; quote from Phase 2 record (page blocked here) |
| libya T3 107 | KEEP | Already says only titles found; still true |

## Issues for the cross-checker
1. Algeria R47 and Libya R22 quotes: the main-source pages (UNCTAD PDF; TechCabal 2 Mar 2023) were not re-fetched in this pass. Non-surfaced URLs hit the fetch permission gate (blocked: gtai.de on first try, then fetched after search surfaced it; techcabal.com/2023/03/02/... blocked, not retried; mfa.gov.dz Chaib interview URL too long for the proxy). Please re-fetch both before entry.
2. Morocco R50: AfriLabs is also R50 protocol check 1 and the new value is older (Jan 2024). Rule on whether de-duplication (ruling 9) outweighs date.
3. Algeria R30: 109th rests on the StartupBlink country-page meta description only; no dated 2026 press confirmation found. A browser read of the page or the 2026 report would close it.
4. Algeria R20: TSA 14 Dec 2025 quotes Chaib at 20% (verified by the Phase 2 checker, not re-fetched here); the algerie-eco 8 Dec 2025 cell source says "plus de 15 %". Synthesis may cite both; optional finding wording "Over 15%".
5. Algeria R50: the old note's "Decree 25-311 also labels incubators" was not checked and is dropped; GTAI confirms incubator labels exist ("Label auch für Inkubatoren").
6. Libya decrees: lawsociety.ly is the only host found; a browser task (or Libyan official gazette, if reachable) is needed.

## Budget
WebSearch 10 of 10: (1) DE GTAI Algerien Start-up; (2) FR incubateurs labellisés 2026; (3) EN launchbaseafrica labelling; (4) FR Chaib diaspora %; (5) EN/FR Deep Minds CERIST ASF; (6) EN StartupBlink 2026 Algeria Morocco; (7) AR exact fund title; (8) AR PM Decree 23 title; (9) EN Libya decree fund; (10) FR Tamwilcom Innov Invest structures le360.
WebFetch (one at a time): gtai.de (blocked, then OK), aps.dz 2026 incubator evaluation, algerie-eco ?p=234807 x2, launchbaseafrica x2, algerie-eco ?p=232020, mfa.gov.dz (URL too long), cerist.dz press release, algerie-eco tag deep-minds, algerie-eco 2 Jun 2025, MWN 23 Jun 2026, startupblink mostaganem-dz, lawsociety.ly x4 (client_error), startupblink blog x2, UNDP Libya 8 Jul 2026, techcabal (blocked), le360, ecoactu, boursenews. No usage limit hit. No banned or spam-carrying page used.
