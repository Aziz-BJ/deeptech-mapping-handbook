# Kenya (KEN) — Phase 2 Research A (R&D · Talent · Infrastructure)

Rows: 8, 16, 18. Dec 2026 finalisation pass. COMPLETE. WebSearch: first call refused (shared budget);
4 used after the limit reset (follow-up checks, see end of log).

Inputs read: current_values.json (rows 8, 16, 18 all empty), updates/kenya.json
(Phase 1: rows 13, 14, 23, 37 — none of mine), rework files (no Kenya entries for my rows),
hints.md (nothing for Kenya), project data-gaps doc ("R8, R16, R18: no source states a Kenya
figure; old values cited generic homepages").

## Results

| row | proposed status | finding | note | source URL | year | value | unit | quote | sources checked |
|---|---|---|---|---|---|---|---|---|---|
| 8 | VERIFIED | 46 research institutions registered with NACOSTI (2025) | Partial register: state, CGIAR, private; up from 23 (Strategic Plan 2023–27) | https://www.nacosti.go.ke/registration-of-research-institutions-in-kenya/ | 2025 | 46 | research institutions registered by NACOSTI under the STI Act 2013 | "NACOSTI has registered forty six (46) research institutions in Kenya." Linked list (https://www.nacosti.go.ke/nacosti/Docs/Information%20Centre/Registered%20Research%20Institutions.pdf): "S/No / Registered Name / Year of Registration / Physical Location", rows 1–46, years 2016–2025 (1 "Kenya Forestry Research Institute (KEFRI) 2016 Nairobi" … 46 "Sabatia Eye Hospital 2025 Vihiga"). Earlier point: "Increased number of Research institutions registered to 23. Six (6) others were recommended." (NACOSTI Strategic Plan 2023-2027, p.34, Table 6) | (1) NACOSTI registration page (used) + registered-institutions PDF (46 rows) + accreditation page (no count; guidelines being developed); (2) ASTI https://www.asti.cgiar.org/kenya — Key Trends empty, no agency count/year; (3) STI policy doc: NACOSTI Strategic Plan 2023-2027 p.34 (23 registered, earlier point); (4) Swahili search "taasisi za utafiti Kenya idadi NACOSTI" (follow-up): only NACOSTI pages already used, plus STIR bulletins; nothing new |
| 16 | VERIFIED | Huge shortage of advanced AI experts; 40,000+ people AI-trained (2025) | National AI Strategy 2025–2030 (KII figure); Data Science Africa based in Kenya | https://ict.go.ke/sites/default/files/2025-03/Kenya%20AI%20Strategy%202025%20-%202030.pdf | 2025 | 40000 | people who have received AI training (key-informant figure cited in the strategy) | p.55: "Kenya faces a huge shortage of advanced-level AI experts with the skills to design and train"; p.45 (key informant interviews): "Over 40,000 people have received AI training, entrenching Kenya as a hub of youthful talent ready to harness the power of AI"; p.43 (Table 3.1): "There is a critical gap in the labour market, with demand for ICT and AI skills far exceeding supply"; p.54: "Kenya has a large, young workforce already actively engaging in technology and, now, AI." DSA: "DSA is a registered non-profit organization since 2019, and is based in Kenya." (https://www.datascienceafrica.org/) | (1) Kenya AI Strategy 2025-2030 (MoICDE, node/641, 27 Mar 2025) talent sections, full PDF read (used); (2) Oxford Insights GAIRI 2025 page — Kenya only in selector, data behind gated form, no value; UNESCO RAM: strategy's own Table 3.1 readiness table; (3) AI community: Data Science Africa (based in Kenya), IndabaX 2026 page lists Kenya (bare heading), Zindi not fetched; (4) DE4A: country-diagnostics page lists "Kenya (October 2019)" without link; DE4A five-country digital-skills demand study (2021) has no Kenya AI-talent supply figure |
| 18 | VERIFIED | Enactus Kenya: 22 active student teams, 665 students (2026) | GDG on Campus at 17+ universities; IndabaX Kenya listed | https://enactus.org/network/ | 2026 | 22 | active Enactus teams (Enactus network page) | "KENYA" / "Country Leader: James Shikwati" / "Founded: 2003" / "Active Teams: 22" / "Students: 665" (undated page, fetched 1 Dec 2026). GDG on Campus: 17 Kenyan university chapter pages on gdg.community.dev in one search (Kenyatta, Technical Univ. of Kenya, CUEA, Co-operative, Strathmore, Multimedia, Machakos, MMUST, Maseno, DeKUT, Mount Kenya, Kisii, KCA, Kabarak, Zetech, Technical Univ. of Mombasa, Daystar; search capped at 20 results, so lower bound); "GDG on Campus Kenyatta University - Nairobi, Kenya" / "1171 Group members", event 5 Nov 2026 (https://gdg.community.dev/gdg-on-campus-kenyatta-university-nairobi-kenya, fetched). IEEE: Kenyatta Univ. branch "technical hub at Kenyatta University" (https://edu.ieee.org/ke-ku/about). IndabaX: "#### Kenya" under "IndabaX Participating Countries" (https://deeplearningindaba.com/2026/indabax/). FIRST Global: "Team Kenya had a TV spot on Digital Citizen for its wildfire resilience innovations ahead of the 2026 FIRST Global Challenge." (https://first.global/in-the-news/citizen-tv-kenya-kenyan-students-turn-to-ai-and-robotics-to-fight-wildfires/, 5 Nov 2026) | (1) IndabaX 2026 page — Kenya listed, no event page; (2) GDG on Campus: directory JS shell/API blocked; search (1 Dec 2026, after limit reset) found 17 Kenyan campus chapter pages, Kenyatta page fetched (1,171 members); (3) IEEE: r8.ieee.org/kenya template placeholder, ieeekenya.org robots_unreachable; search found branch sites edu.ieee.org/ke-ku, ke-uonbi, ke-tuk and a SEKU launch; KU page fetched; Kenya Section AGM 2026 and officers-training 2024 vTools pages give no branch count; (4) FIRST Global: Team Kenya 2026 (news item); (5) Enactus network page (used) |

## Data gaps

- R8: no complete national census of research centres; NACOSTI register counts only institutions that
  applied (excludes most university research centres; includes hospitals, NGOs and two consultancies).
  ASTI Kenya agency count not readable (dynamic charts). Swahili search (follow-up) found no fuller count.
- R16: no numeric AI-talent stock (strategy KPIs are unquantified); GAIRI 2025 human-capital score for
  Kenya not retrievable (gated download); DE4A Kenya diagnostic (Oct 2019) not linked online; 2021 DE4A skills study gives demand only.
- R18: no official IEEE Kenya student-branch count (Section site is a template; vTools AGM/training pages
  give none); GDG on Campus count is a lower bound from one search (17 chapter pages).

## Issues for cross-check

1. WebSearch was refused on the very first call; after the limit reset (coordinator follow-up) the
   missed checks ran with 4 searches: R8 Swahili search, R18 IEEE and GDG on Campus, R16 DE4A. Only R18's
   note changed (GDG on Campus 17+ universities replaces the FIRST Global mention).
2. R8: 46 vs earlier 23 is exactly double (46/23 = 2.0), not "more than double", so protocol rule 7 is
   not triggered; the 46-row list (25 rows registered 2024–2025) confirms it independently of the page
   sentence. Year 2025 = latest registration year on the list (page undated).
3. R16: the 40,000 figure is a key-informant statement printed in the official strategy; if the
   cross-checker prefers a non-KII anchor, fall back to finding "AI Strategy: huge shortage of
   advanced AI experts (2025)" with the same source and quote.
4. R18: Enactus page does not say "university"; Enactus teams are campus-based, finding says "student
   teams". FIRST Global (secondary-school level) was dropped from the note in the
   follow-up; GDG on Campus 17+ is a lower bound from one search.
5. The /index.php/ variant of the AI Strategy PDF URL returns client_error; use the URL without it.

## Working log

- NOTE: WebSearch refused on first call ("this turn's web search budget is used up", shared 200-call
  limit). Continuing with WebFetch of known/linked sources only; no searches ran (0 used).
  Shell curl blocked by proxy (403), so all quotes come via WebFetch.
- R8 check 1 (research council directory): NACOSTI home https://www.nacosti.go.ke/ (fetched) links
  "Registered Research Institutions" PDF
  https://www.nacosti.go.ke/nacosti/Docs/Information%20Centre/Registered%20Research%20Institutions.pdf
  (fetched twice). Heading "National Commission for Science, Technology and Innovation" /
  "Registered Research Institutions"; columns "S/No | Registered Name | Year of Registration |
  Physical Location"; 46 rows, registration years 2016–2025; row 1 "Kenya Forestry Research Institute
  (KEFRI) | 2016 | Nairobi"; row 46 "Sabatia Eye Hospital | 2025 | Vihiga". Mix: state research
  institutes (KEFRI, KMFRI, KEMRI, KIRDI, KALRO, WRTI, NMK, KIPRE), CGIAR/international (icipe, ICRAF,
  ILRI, CIP, CIAT, Bioversity, CABI), NGOs/hospitals/private firms. Undated PDF; latest entries 2025.
- R8 NACOSTI registration page https://www.nacosti.go.ke/registration-of-research-institutions-in-kenya/
  (fetched): "NACOSTI has registered forty six (46) research institutions in Kenya." Registration under
  the STI Act 2013 ("mandates the Commission to register and accredit research institutions in Kenya").
  Undated page; matches the 46-row PDF list (latest registrations 2025). -> candidate VERIFIED.
- R8 NACOSTI accreditation page https://www.nacosti.go.ke/accreditation-of-research-institutions/
  (fetched): no count; accreditation guidelines still being developed.
- R8 check 2 (ASTI): https://www.asti.cgiar.org/kenya (fetched) — "Key Trends" empty; no agency count,
  no data year (charts load dynamically).
- R8 check 3 (STI policy doc): NACOSTI Strategic Plan 2023-2027
  https://www.nacosti.go.ke/nacosti/Docs/Information%20Centre/NACOSTI%20Strategic%20Plan%202023-2027.pdf
  (fetched, first 100k chars) p.34 Table 6: "Increased number of Research institutions registered to 23.
  Six (6) others were recommended." -> earlier point 23 (previous plan period), now 46: exactly double,
  not "more than double" (rule 7 not triggered); the 46-row list with per-row registration years
  confirms the count (25 rows registered 2024–2025).
- R8 check 4 (national-language search "research institutes in Kenya" / Swahili "taasisi za utafiti"):
  NOT RUN — WebSearch refused (shared turn budget exhausted).
- R16 check 1 (national AI strategy talent section): MoICDE policy page https://ict.go.ke/policy-documents
  -> node/641 "Kenya AI Strategy 2025-2030" (submitted 27 Mar 2025) -> PDF
  https://ict.go.ke/sites/default/files/2025-03/Kenya%20AI%20Strategy%202025%20-%202030.pdf (fetched,
  chars 0-100k; the /index.php/ variant returned client_error). Quotes: p.43 Table 3.1 (UNESCO RAM
  readiness): "There is a critical gap in the labour market, with demand for ICT and AI skills far
  exceeding supply"; p.42: "The availability of AI-related educational programmes is limited";
  p.44 Table 3.2 (Oxford Insights, Talent): "Only 25% of university graduates complete a STEM course";
  "the high demand for AI skills and the limited number of qualified professionals"; p.45 (KIIs):
  "Over 40,000 people have received AI training, entrenching Kenya as a hub of youthful talent ready
  to harness the power of AI"; "Many Kenyans work in AI but remain stuck in bottom-of-pyramid";
  p.20: "brain drain could result"; p.33: "A number of tech communities have been set up locally in
  Kenya, and most are still active".
- R16 AI strategy PDF (chars 100k-180k, fetched): p.55: "Kenya faces a huge shortage of advanced-level
  AI experts with the skills to design and train"; p.54: "Kenya has a large, young workforce already
  actively engaging in technology and, now, AI."; p.47 (FGD): "Kenya has a shortage of specialised AI
  professionals"; p.60: "The risk of brain drain among skilled AI professionals exacerbates this
  challenge". Talent KPIs unquantified (p.75-77: "Number of people with Deep AI skills", "Number of
  foreign AI professionals acquired"); no numeric talent target.
- R16/R18 check (IndabaX): https://deeplearningindaba.com/2026/indabax/ (fetched): Kenya listed under
  "IndabaX Participating Countries" as a bare heading ("#### Kenya"), no event page/host/date.
- R16 check 3 (AI community): Data Science Africa https://www.datascienceafrica.org/ (fetched):
  "Data Science Africa (DSA) is a grassroots organization that was founded in 2015 to provide quality
  training in data science," ... "DSA is a registered non-profit organization since 2019, and is based
  in Kenya." No member counts. Zindi not fetched.
- R16 check 2 (Oxford Insights GAIRI 2025): https://oxfordinsights.com/ai-readiness/ and
  https://oxfordinsights.com/ai-readiness/government-ai-readiness-index-2025/ (both fetched): Kenya
  only in country selector; scores in interactive chart / gated download form -> no Kenya value
  retrieved. UNESCO RAM: the AI Strategy itself carries a UNESCO-readiness table (Table 3.1, quoted).
- R16 check 4 (World Bank DE4A Kenya diagnostic): not fetched (no known URL; WebSearch refused).
- R18 check 3 (IEEE): https://r8.ieee.org/kenya (fetched): "IEEE Kenya Section" title but template
  placeholder content (lorem-ipsum 2018 posts); no student-branch count or names.
- R18 check 2 (GDG on Campus): https://gdg.community.dev/chapters/ (fetched) — JS shell, no chapter
  data; API https://gdg.community.dev/api/chapter_region?chapters=true robots_disallowed. No Kenya
  chapter list retrieved (search refused).
- R18 check 5 (Enactus): https://enactus.org/ ("Enactus is a network of 33 independent country
  offices") -> https://enactus.org/network/ (fetched): "KENYA" / "Country Leader: James Shikwati" /
  "Founded: 2003" / "Active Teams: 22" / "Students: 665". Undated page (fetched 1 Dec 2026).
  -> candidate anchor for R18.
- R18 check 3 (IEEE) cont.: https://ieeekenya.org/ — ROBOTS_UNREACHABLE (not fetched).
- R18 check 4 (FIRST Global): https://first.global/ (fetched) -> news item
  https://first.global/in-the-news/citizen-tv-kenya-kenyan-students-turn-to-ai-and-robotics-to-fight-wildfires/
  (posted 5 Nov 2026): "Team Kenya had a TV spot on Digital Citizen for its wildfire resilience
  innovations ahead of the 2026 FIRST Global Challenge." (school level not stated; FGC is a
  secondary-school competition).

## Follow-up after limit reset (1 Dec 2026; 4 WebSearch used)
- R8 S1 (Swahili) "taasisi za utafiti Kenya idadi NACOSTI": results only NACOSTI pages already used
  (registration page, registered-institutions PDF, STI priorities, STIR bulletins) plus a 2015 French
  embassy research factsheet (pre-2016, not used). Nothing new; R8 entry unchanged.
- R18 S2 "IEEE Kenya Section student branches": branch sites edu.ieee.org/ke-ku, /ke-uonbi, /ke-tuk;
  SEKU branch launch (seku.ac.ke); vTools 2026 Section AGM https://events.vtools.ieee.org/m/555141
  (25 Apr 2026, fetched: no branch count) and officers training https://events.vtools.ieee.org/m/410692
  (Mar 2024, fetched: no count). https://edu.ieee.org/ke-ku/about (fetched): "technical hub at Kenyatta
  University"; members "0 +". mctaba.com blog (Aug 2026, training company) lists 8 branches with
  "include" - third-party, not used.
- R18 S3 "GDG on Campus Kenya": 17 distinct gdg.community.dev Kenyan campus chapter pages (list in the
  table quote); https://gdg.community.dev/gdg-on-campus-kenyatta-university-nairobi-kenya (fetched):
  "1171 Group members", event dated 5 Nov 2026. -> R18 note updated to "GDG on Campus at 17+
  universities; IndabaX Kenya listed" (FIRST Global mention dropped: secondary-school level).
- R16 S4 "World Bank Kenya Digital Economy Diagnostic DE4A": https://www.worldbank.org/en/programs/all-africa-digital-transformation/country-diagnostics
  (fetched): "Kenya (October 2019)", no link; DE4A/IFC "Demand for Digital Skills in Sub-Saharan Africa"
  (2021) https://documents1.worldbank.org/curated/en/099614312152318607/pdf/IDU0b36e9e030767f0417e0afb806e2ffdf1e8bf.pdf
  (fetched): "By 2030, some level of digital skills will be required by 50-55 percent of all jobs in
  Kenya"; no AI/data-science talent supply figure. Older and broader than the 2025 AI Strategy; R16
  entry unchanged.
