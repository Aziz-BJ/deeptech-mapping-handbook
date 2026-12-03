# Eritrea (ERI) — Phase 2 Research A (R&D · Talent · Infrastructure)

Rows: 12, 14, 16, 31, 34. Dec 2026 finalisation pass. Complete (11/11 WebSearch used).

Inputs read: current_values.json (rows 12, 14, 16, 31, 34 all empty), updates/eritrea.json
(Phase 1: rows 5, 9, 11, 13, 35, 37 — none of mine), g4 research note for R14 (UIS public API
has no ISCED 8 graduate-count series; no GII equivalent; Eritrea has no GII 2025 profile), hints.md
(nothing for these rows).

## Results

| row | proposed status | finding | note | source URL | year | value | unit | quote | sources checked |
|---|---|---|---|---|---|---|---|---|---|
| 12 | NOT-FOUND |  | Not found after full source check (Dec 2026) |  |  |  |  |  | (1) TTO/research pages of top 3 institutions: eit.edu.er unreachable; Mai-Nefhi CET (Shabait 18 Jul 2026), Hamelmalo, Orotta graduation releases 2024-26 - no TTO/research office; (2) national research/innovation body: none found; UN Technology Bank mission blog Mar 2025 (un.org/technologybank/node/1287) - no commercialisation content; Shabait 19 Dec 2025 education article; (3) GII 2025: Eritrea not ranked (no profile); (4) press: EN search S5, AR search S6 - no spin-offs, licences or patents |
| 14 | ABSENT | None (2021) | Doctoral programmes not offered; PhDs earned via foreign partners | https://www.aacrao.org/edge/country/eritrea/ | 2021 |  | PhD graduates per year | "Doctoral programs are not offered in Eritrea." (AACRAO EDGE, updated 31 May 2021) | UIS: no ISCED 8 graduate-count series (Phase 1 g4); GII: no ERI profile; national HE stats: Shabait 19 Dec 2025 (domestic provision up to "master's-level programs"; "Eritrean graduates have continued to pursue master's and doctoral degrees" via international partnerships); flagship reports: 2024-26 college graduation releases (diploma/first degree only); NOKUT country briefing 2017 (master's only); EN searches S1-S3, AR search S4 |
| 16 | VERIFIED | Very thin; GAIRI 2024 rank 180, tech-sector pillar 23.07 | Oxford Insights data; near bottom in 2025; no IndabaX (2026) | https://dig.watch/?p=670 | 2024 | 23.07 | GAIRI Technology Sector pillar score (0-100) | "Estimate for 2024": Ranking 180; Total 22.20; Technology Sector pillar 23.07; "Oxford Insights places Eritrea near the bottom of its 2025 Government AI Readiness Index." | (1) AI/digital strategy: none; dig.watch names only a National Policy for ICT in Education; (2) GAIRI 2025 page (scores behind form), dig.watch 2024 profile, primary GAIRI 2023 PDF (digdir.no copy) Annex II "190 Eritrea 19.62 9.73 19.49 29.65", >40% imputed; (3) IndabaX 2026 page - 48 countries, Eritrea absent; no Zindi/DSA trace; Startup Grind Asmara data-science talk 2019 only; (4) DE4A diagnostics page - Eritrea not listed; UNDP 2021 Cisco ToT; UN Tech Bank 2025; EN searches S7-S8, AR search S9 |
| 31 | VERIFIED | National Animal and Plant Health Laboratory: 34 specialised units (2026) | Five regional labs; no tech park or fab lab identified | https://shabait.com/2026/05/22/eritreas-agricultural-development-over-the-past-35-years-scientific-research-and-laboratory-excellence-strengthening-national-food-and-nutrition-security-part-iii/ | 2026 | 34 | specialised laboratory units (NAPHL) | "These divisions encompass 34 specialized units, each containing three to six functional sections." | (1) tech-park authority: none (EN S10, AR S11); (2) IASP directory: robots_disallowed, not checked; (3) fablabs.io: Eritrea not in country list, no lab; (4) flagship labs: eit.edu.er unreachable; Shabait lab search (12 articles 2017-26, incl. EIT EdTech Lab 2017, Hamelmalo lab 2018) |
| 34 | NOT-FOUND |  | Not found after full source check (Dec 2026) |  |  |  |  |  | (1) NREN: none; NSRC ER page (no NREN/HPC, latest 2006 entry); (2) government data-centre news: none in EN S10 / AR S11; UNDP May 2026 data story; French Treasury telecom page 2022 (fibre core only); (3) operator pages: datacentermap ER client_error; ISOC Pulse ER (no DC/IXP); (4) UbuntuNet home page: 16 members, no Eritrea; WACREN/ASREN not applicable |

## Data gaps / issues for cross-check
- R14: ABSENT rests on AACRAO EDGE (updated 2021); Shabait Dec 2025 corroborates (master's highest domestic level; doctorates via foreign partners) but does not state absence verbatim. Shabait 22 May 2026 notes "two to three MSc and PhD candidates" research at NAPHL yearly - likely foreign-enrolled; no domestic PhD programme or graduate count found.
- R16: anchor values come from dig.watch (secondary, citing Oxford Insights 2024 estimate); GAIRI 2025 primary scores behind a download form; Eritrea's scores are largely imputed (2023 report). Human-capital dimension not published separately.
- R31: IASP directory not reachable; fab-lab absence inferred from fablabs.io country list. NAPHL is a diagnostic/research lab, not a tech park; no tech park exists in any source seen.
- R34: no source states absence of HPC, so NOT-FOUND (not ABSENT). datacentermap and UbuntuNet members pages unreachable; UbuntuNet home page used instead.
- R12: college websites (.edu.er) unreachable; no GII coverage.
- Same-name trap: no NARI material used for these rows (NARI mentions are Eritrea's, from Shabait).

## Working log

### R14 Annual PhD graduates (searches 1-4 of 11)
- S1 (EN) "Eritrea PhD graduates doctoral programme first graduation shabait" -> only 2025-26 college graduation releases (zawya/APO mirrors); none mention PhD.
- Fetched zawya mirror of Mai-Nefhi College of Science graduation (11 Jul 2026): "the College has graduated 4,441 students in diploma and first-degree programmes"; no PhD/master's mention.
- S2 (EN) "Eritrea PhD graduates ... National Commission for Higher Education" -> same graduation releases; nothing.
- Fetched Shabait 19 Dec 2025 (R6 source, Ministry of Information): domestic provision = "advanced postgraduate coursework, higher professional certifications, and master's-level programs in selected disciplines"; via international partnerships "Eritrean graduates have continued to pursue master's and doctoral degrees". No domestic PhD mentioned.
- S3 (EN) "Eritrea higher education system doctoral programmes not offered ..." -> AACRAO EDGE, NOKUT briefings.
- Fetched AACRAO EDGE Eritrea country page (last updated 31 May 2021): "Doctoral programs are not offered in Eritrea." Only doctorate = 6-year Doctorate in Medicine (Orotta), not a PhD.
- S4 (AR) "إريتريا برنامج الدكتوراه كليات التعليم العالي خريجين ماجستير" -> English results only (AACRAO, NOKUT); nothing new.
- Fetched NOKUT country briefing Eritrea (Apr 2017): master's programmes only ("The master degree is a 2-year program"; College of Science has four master's programmes); no doctoral programme mentioned.
- UIS: per Phase 1 g4, the UIS public API has no ISCED 8 graduate-count series (not re-run). No GII 2025 profile for ERI.
- Flagship institution reports: Eritrea has no university (six colleges since 2006); the college graduation releases (2024-26) list diploma/first-degree graduates only.
- Conclusion: ABSENT, None (2021), AACRAO EDGE states doctoral programmes are not offered; Shabait 2025 corroborates (doctorates obtained through foreign partners). Residual risk: AACRAO page dates from 2021; no newer page states absence explicitly, and none reports a domestic PhD programme.

### R12 Research commercialisation (searches 5-6 of 11)
- S5 (EN) "Eritrea college research commercialization technology transfer innovation product students prototype Mai-Nefhi Hamelmalo shabait" -> Wikipedia mirrors of Eritrea Institute of Technology (banned, not used), APO vocational-training release, UN Technology Bank blog.
- Fetched UN Technology Bank blog (Mar 2025, first mission to Eritrea 24-28 Feb 2025): met Commission of Higher Education, no details; no mention of research commercialisation, technology transfer, university-industry links, science parks or labs.
- S6 (AR) "إريتريا البحث العلمي نقل التكنولوجيا الابتكار معهد التكنولوجيا ماي نفحي مشاريع الطلاب" -> same EIT mirrors, graduation releases, UN Technology Bank (es); nothing new.
- Fetched Shabait 18 Jul 2026 Mai-Nefhi CET graduation (289 first-degree + 8 diploma): no research, projects, industry links or tech transfer mentioned.
- Fetched Shabait 19 Dec 2025 education article: mentions "knowledge transfer" via foreign partnerships only; no research, innovation or technology transfer.
- GII 2025: Eritrea not among 139 ranked economies (Phase 1 g1/g4: no er profile) -> no university-industry collaboration value.
- National research council / innovation agency: none identified; national higher-education body = Commission/National Commission for Higher Education (no published report found). NARI (agriculture) is a research agency, not a commercialisation body.
- Flagship institution site: https://www.eit.edu.er/ (Eritrea Institute of Technology) unreachable (robots.txt unreadable / no answer). Hamelmalo and Orotta have no known reachable site; their 2024-26 graduation releases (APO/zawya mirrors of Ministry of Information) mention no research office or TTO.
- Conclusion: NOT-FOUND. All four minimum checks run; no TTO, spin-off, licensing or university-industry data. Not ABSENT: no page states commercialisation is absent.

### R16 DeepTech talent pool (searches 7-9 of 11)
- (1) National AI/digital strategy talent section: none identified. dig.watch Eritrea country page (Geneva Internet Platform) describes no AI strategy; only "a more sector-specific National Policy for ICT in Education" (no year given).
- (2) Oxford Insights GAIRI: 2025 page lists Eritrea in the country selector but scores sit behind a download form (https://oxfordinsights.com/ai-readiness/government-ai-readiness-index-2025/). S7 (EN) "Eritrea Government AI Readiness Index 2025 score rank human capital" -> dig.watch Eritrea page: "Oxford Insights places Eritrea near the bottom of its 2025 Government AI Readiness Index"; profile "Estimate for 2024": Ranking 180, Total 22.20, Government 8.30, Technology Sector 23.07, Data and Infrastructure 35.22. Primary 2023 report (digdir.no copy of the Oxford Insights PDF), Annex II: "190 Eritrea 19.62 9.73 19.49 29.65"; listed among countries whose scores rest on >40% imputed data. UNDP Digital Development Compass ERI: Skills and Literacy 2.33 (Stage 3), Innovation Ecosystem 0.19 (Stage 1), no years given (not used).
- (3) AI community: S8 (EN) "Eritrea IndabaX OR Zindi OR Data Science Africa ..." -> Deep Learning Indaba 2026 IndabaX page lists 48 participating countries; Eritrea not listed. Only Eritrea AI-community trace: Startup Grind Asmara talk on data science/AI, 30 Oct 2019 (speaker: Mai-Nefhi CET assistant professor) - too old to anchor. No Zindi or Data Science Africa result for Eritrea.
- S9 (AR) "إريتريا الذكاء الاصطناعي المهارات الرقمية الشباب البرمجة تدريب أسمرا" -> UNDP Eritrea pages. Fetched UNDP "The future of development is digital" (26 Jul 2021): Cisco Networking Academy ToT for six engineers/trainers in Massawa; no AI.
- UN Technology Bank mission (Feb 2025): Ministry of Education talks on "strengthening digital skills"; no numbers.
- (4) DE4A: World Bank country-diagnostics page lists 40 countries (V1.0 30, V2.0 10); Eritrea not listed.
- Conclusion: VERIFIED (qualitative + anchor): GAIRI 2024 rank 180, Technology Sector pillar 23.07 (pillar includes the human-capital dimension), via dig.watch citing Oxford Insights; corroborated by primary 2023 report (rank 190, tech pillar 19.49) and dig.watch 2025 "near the bottom". Caveat for cross-check: dig.watch is secondary; GAIRI 2025 primary values not reachable (download form); scores largely imputed.

### R31 Tech parks / labs (searches 10-11 of 11, shared with R34)
- (1) National tech-park authority: none found. S10 (EN) "Eritrea data center OR data centre OR research and education network OR technology park OR high performance computing EriTel Asmara" -> no tech park; results were Wikipedia (banned), dcdeployed.com SEO template pages (machine-made, not used), NSRC, ISOC Pulse, French Treasury. S11 (AR) "إريتريا مركز بيانات وطني حوسبة عالية الأداء حديقة تكنولوجية مختبرات أسمرا" -> UNDP data-survey item, dig.watch, UN Technology Bank; no tech park.
- (2) IASP member directory: https://www.iasp.ws/our-members/directory not fetchable (robots_disallowed). Not checked directly; noted as a gap.
- (3) fablabs.io: https://www.fablabs.io/labs?country=er - filter not applied, but "Eritrea isn't in the country list" (the list shows only countries with registered labs); no Eritrean lab shown.
- (4) Flagship institution lab pages: https://www.eit.edu.er/ unreachable. Shabait search page (https://shabait.com/?s=laboratory) lists 12 lab articles 2017-2026, incl. "EIT EdTech Laboratory" (23 Sep 2017), "Hamelmalo College: New laboratory contributing in research development" (6 Feb 2018), "Progress of National Animal and Plant Health Laboratory" (29 May 2026).
- Fetched Shabait 22 May 2026 (Ermias Solomon), "Scientific Research and Laboratory Excellence ... (Part III)": NAPHL "organized into seven divisions"; "These divisions encompass 34 specialized units, each containing three to six functional sections."; regional animal and plant health labs "in five regions"; NARI analytical labs (soil, water, plant, fertilizer) and a tissue-culture programme; no technology park, science park, innovation lab or computing facility mentioned.
- Conclusion: VERIFIED (lab fact). No tech park or fab lab found anywhere.

### R34 HPC / AI compute
- (1) NREN HPC page: no Eritrean NREN found. NSRC Eritrea page (https://nsrc.org/db/lookup/ISO=ER, modified 4 Jan 2022) lists only connectivity providers, latest University of Asmara (9 Jun 2006); no NREN, IXP, data centre or HPC.
- (2) National/government data-centre announcements: none in S10/S11. UNDP 8 May 2026 data-systems story (CAPI survey) mentions no servers/data centres. French Treasury telecom page (2 Jun 2022): EriTel fibre core in Asmara and Massawa, ~4% of households own a computer; no data centres or cloud.
- (3) Cloud-region / data-centre operator pages: https://www.datacentermap.com/eritrea/ not fetchable (client_error). ISOC Pulse ER report: no data-centre or IXP content; upstream diversity "Poor" (2026). dcdeployed.com pages are generic SEO templates, not evidence.
- (4) UbuntuNet/WACREN/ASREN: UbuntuNet home page lists 16 member NRENs; Eritrea not among them (https://ubuntunet.net/; /members/ returned client_error). WACREN (West/Central Africa) and ASREN (Arab League members; Eritrea is not one) not applicable/not checked.
- Conclusion: NOT-FOUND. Not ABSENT: no source states that no HPC facility exists.
