# Refresh pass — SOUTH group research (Seychelles, Zimbabwe, Zambia, Botswana, Mauritius)

Status: COMPLETE (3 Dec 2026). WebSearch used: 10 of 10.

Brief: prompts/refresh-research.md. Rulings 1–21 binding. WebSearch cap 10.

## Zambia — zambiamonitor.com spam check (R38, R39, R45, R48, R52)

Method: WebFetch of each cited page (3 Dec 2026), asking for every link/ad outside the article body
and any casino/betting/adult/pills/loan promotion. (Shell curl is blocked by the proxy, so raw HTML
could not be grepped; the check rests on WebFetch's page reading.)

| Cited page | Rows | Article (date) | Third-party spam? | Ads seen |
|---|---|---|---|---|
| https://www.zambiamonitor.com/?p=72565 | 38, 39, 48 | "Techbytes: Zambian govt finalises innovation and inventors bill, sets up venture capital fund" (12 Oct 2025, A. Sichula) | **None** | 2 display banners: bread brand (labambam.com), "SmartBusiness" (bit.ly/4iejtdc shortener); AdSense tag |
| https://www.zambiamonitor.com/google-to-establish-ai-center-of-excellence-at-university-of-zambia/ | 45 | "Google to establish AI center of excellence at University of Zambia" (4 Sep 2024) | **None** | same 2 banners |
| https://www.zambiamonitor.com/zambia-launches-artificial-intelligence-strategy-to-boost-digital-economy/ | 52 | "Zambia launches artificial intelligence strategy to boost digital economy" (22 Nov 2024) | **None** | same 2 banners |

Sidebar/related-story widgets are all zambiamonitor.com news headlines (e.g. "Zambia arrests 20 over
unregistered pharmacies…" is enforcement news, not a pharmacy ad). Footer links: zambiamonitor social
accounts only. Verdict: **domain clean — ordinary display advertising, no third-party spam links.**
Caveat: the "SmartBusiness" banner goes through a bit.ly shortener whose destination is not visible;
nothing suggests spam, but it could not be resolved.

### Zambia R38 — KEEP
Current: "Innovation and Inventors Bill finalised (Oct 2025)" | "Enactment not confirmed; no Startup Act found" | ?p=72565.
- Page re-read, clean. Quote (12 Oct 2025): "Government has finalized the Innovation and Inventors Bill, which introduces a Venture Capital Fund".
- Newer-looking evidence checked: Lusaka Times ?p=490250 shows "Tuesday, June 9, 2026" only as the site's date banner; the
  article is the 30 Aug 2025 piece ("In the next sitting in Parliament, we are going to present the innovators and inventors bill") — not newer.
- ITU Digital Innovation Profile Zambia (© ITU 2026; methodology says finalised 2025) https://www.itu.int/dms_pub/itu-d/opb/inno/D-INNO-PROFILE.ZAMBIA-2026-PDF-E.pdf
  p.10: "…the Start-up Bill, currently being finalized by the Ministry of Technology and Science." — consistent with the cell
  (bill not enacted); its content dates from 2025, not newer than Oct 2025. No enactment evidence found. Cross-checker may wish to
  note "Start-up Bill (ITU 2026)" in the note; not proposed (rule 8: not clearly better).

### Zambia R39 — KEEP
Current: "Government venture capital fund announced (Oct 2025)" | "To be managed independently, youth on board" | ?p=72565.
- Quote (12 Oct 2025): "the fund would be managed independently of the government and would include young innovators on its board". Page clean; cell supported.

### Zambia R48 — KEEP
Current: "Innovation & Technology Summit (Kopala), made annual" | "2025 edition in Kitwe; announced by MoTS" | ?p=72565.
- Quotes (12 Oct 2025): "affirming the government's commitment to make the Innovation and Technology Summit an annual event";
  "The Copperbelt-based summit will be elevated as the 'Kopala Summit' to attract wider participation"; "This year's summit will take place in Kitwe at Garden Court".
  Announced by "Technology and Science Minister, Felix Mutati". Page clean; cell supported.

### Zambia R45 — KEEP (source clean) — support gap flagged
Current: "Google AI Centre of Excellence at UNZA; Huawei AI/cloud MoU" | "2024 (Google) and 2026 (Huawei)" | google-to-establish… page.
- Page clean. Quote (4 Sep 2024): "The Zambian government has announced that Google will establish an Artificial Intelligence (AI) Center of Excellence";
  "The center would be set up at the Zambia Research and Education Network (ZAMREN)"; follows a June 2024 MoU with the Ministry of Technology and Science.
- **Issue:** the cited page does not mention Huawei; the Huawei half of the finding and the "2026 (Huawei)" note rest on another page
  (zambiamonitor "Techbytes: Zambia targets digital hub status as govt signs AI partnership with Huawei"), which returned a server error twice
  and could not be read. Also the page places the centre at ZAMREN (headline says UNZA). Not changed: no readable replacement found.

### Zambia R52 — KEEP (source clean) — support gap flagged
Current: "UNDP timbuktoo; Google, Huawei; Finland and TBI on AI strategy" | "Donor- and corporate-led support" | AI-strategy page.
- Page clean. Quote (22 Nov 2024): "with support from international partners such as Finland and the Tony Blair Institute for Global Change."
- **Issue:** the page names only Finland and TBI; UNDP timbuktoo, Google and Huawei are not on it. UNDP timbuktoo is independently supported by
  the ITU profile p.14 ("In January 2025, the UNDP, in partnership with the Africa Innovation Foundation…" launched the Timbuktoo MineTech
  Accelerator Programme) and by the UNDP Mukuba UniPod page (https://www.undp.org/node/449901, title only seen). Not changed (rule 8; the cell is
  not wrong, only partly sourced); cross-checker to rule whether a source swap to the ITU profile is wanted.

## Seychelles R33 and R50 — ruling 20 conflict (WB PID "no tech hubs or incubators")

Evidence:
- WB PID P519389 "Seychelles Transformative and Resilient Inclusive Digital Economy", Date Prepared/Updated 05-Oct-2026,
  https://documents1.worldbank.org/curated/en/099100726053521931/pdf/P519389-3686ebf0-3571-42c6-8a87-daf4b73c4551.pdf —
  "Only 6 percent of tertiary graduates specialize in ICT, 59 percent of firms have a website, and there are no tech hubs or incubators"
  (quote as re-fetched by the Phase 2 checker, work/phase2/seychelles_verdicts.md; **not re-fetched in this pass**: WebFetch refused the URL
  with a provenance/permission block). The figure carries no year or footnote (checker).
- SeyCCAT https://seyccat.org/?p=3724 (fetched 3 Dec 2026; undated, application deadline 15 September 2026; no spam links):
  "Seychelles launches an incubator for coral-positive and nature-based enterprises"; NISTI "has launched" the "Business, Technology &
  Innovation Incubator"; "Successful applicants will join a 12-month cohort"; "competitive access to the BTI Seed Fund for prototyping and piloting".
- Nation 25 Jul 2026 "The COMFWB Seychelles Incubation Hub" (https://nation.sc/articles/31642/the-comfwb-seychelles-incubation-hub): teaser only,
  "Since its establishment in 2021, COMFWB Seychelles has played a pivotal role in advancing entrepreneurship". Nation 27 Jul 2026 (31669): no hub content.
- Search for post-Oct-2026 statements (BTI cohort selected, hub opened, new hub): none found (1 search + 2 fetches).

Ruling analysis: ruling 20 makes "newest statement states absence" a *necessary* condition for ABSENT, not a sufficient one; ruling 7
likewise. Here the newest dated statement (PID, 5 Oct 2026) is a generic background line with no data year, and it is contradicted by
primary evidence three weeks older: the BTI incubator's own 2026 incubation call (NISTI, deadline 15 Sep 2026, 12-month cohort, seed fund)
and a COMFWB hub under construction (groundbreaking Jul 2026). The PID line is therefore wrong on the facts for incubators. Recommendation:
both rows stay VERIFIED; the PID statement goes in the note (mirror of ruling 20's handling). **Cross-checker to confirm this reading of ruling 20.**

### Seychelles R33 — KEEP
Current: "BTI Incubator (DSTI, 2022); COMFWB hub due mid-2027" | "COMFWB hub at Ile Perseverance, groundbreaking Jul 2026" | nation.sc 31607.
- Still right: BTI exists and ran a 2026 call; COMFWB hub broke ground Jul 2026 (not yet open). No AfriLabs/StartupBlink-type hub count found.
- Not updated: the Nation 31607 page could not be re-read this pass (WebFetch provenance block), so I cannot re-quote it for a note-only change.
  Suggest the cross-checker append "WB PID Oct 2026 says no hubs" to the note if a note-only edit without re-fetch is allowed.

### Seychelles R50 — UPDATE
Current: "BTI Incubator (DSTI), est. 14 Nov 2022" | "Only one staff member allocated" | UNCTAD 2024.
Why: newer dated evidence (2026 incubation call by NISTI, the incubator now named "Business, Technology & Innovation Incubator") and records the
PID conflict in the note. Keeps the 2022 establishment and one-staff facts (UNCTAD 2024) in the note. Same SeyCCAT page as R47 (ruling 9: R47 asks
about deeptech programmes, R50 about incubators).
Proposed entry: `{"slug": "seychelles", "row": 50, "status": "VERIFIED", "finding": "BTI Incubator (NISTI): 12-month incubation cohort and seed fund (2026)", "note": "Est. 2022, one staff (UNCTAD 2024); WB PID (2026) states none exist", "source": "https://seyccat.org/?p=3724", "year": 2026, "value": null, "unit": "qualitative (named incubator)", "quote": "SeyCCAT, 'Seychelles launches an incubator for coral-positive and nature-based enterprises' (undated; application deadline 15 September 2026; fetched 3 Dec 2026): NISTI 'has launched' the 'Business, Technology & Innovation Incubator'; 'Successful applicants will join a 12-month cohort'; 'competitive access to the BTI Seed Fund for prototyping and piloting'. Note facts: UNCTAD STIP review 2024 (current cell: est. 14 Nov 2022, one staff member); WB PID P519389 (Date Prepared/Updated 05-Oct-2026, per Phase 2 checker re-fetch): 'there are no tech hubs or incubators'.", "basis": "refresh"}`

## Zimbabwe R30 — KEEP
Current: "Very early; StartupBlink #118 globally (2026)" | "#4 in Southern Africa; GII VC deals 0.03/bn PPP$" | https://startupblink.com/top-startups/zimbabwe
- Page re-fetched 3 Dec 2026 (https://www.startupblink.com/top-startups/zimbabwe): "Zimbabwe startup ecosystem ranks #118 globally and #4 in Southern Africa";
  box "Regional Rank (Southern Africa): 4th"; title "38 Top startups in Zimbabwe for November 2026". No edition label beside the rank.
- Edition check: the published GSEI 2025 report (StartupBlink, via startupsg.gov.sg PDF) ranks only 100 countries; Zimbabwe is not in the country
  table and appears only under "Contender Ecosystems" p.345: "Zimbabwe Harare 895 –40.8% 0.174". The Harare city page
  (https://startupblink.com/startup-ecosystem/harare-zw) is still the 2024 edition ("2024 National Rank", Harare 642nd). So #118 is not a 2025
  published-report rank; it is what the live country page shows in Nov 2026, matching the cell. The "#109, #3" reading in the lead could not be
  reproduced. Cell matches the live page; "(2026)" is the page date (edition unprinted). Optional wording tweak for the cross-checker: note could say
  "edition unprinted" — not proposed.

## Zimbabwe R34 — UPDATE
Current: "ZCHPC national HPC centre at UZ" | "36 TF Inspur cluster; 300 TF upgrade planned 2018" | top500.org news (2018).
Evidence (all fetched 3 Dec 2026, no spam links on any):
- Zimbabwe Now, 20 Aug 2025, https://www.zimbabwenow.co.zw/articles/17077/govt-launches-landmark-high-performance-computing-centre-in-strategic-china-zim-alliance —
  President Mnangagwa commissioned the "China-Aided Zimbabwe Centre for High Performance Computing — Phase 2 — at the University of Zimbabwe"; no capacity figure.
- Herald "Supercomputer to drive innovation, development" (undated) https://www.heraldonline.co.zw/supercomputer-to-drive-innovation-development/ —
  "housed at the Zimbabwe Centre for High Performance Computing (ZCHPC) in Harare"; "The second phase, installed in 2024, incorporates High-Performance Computing Cloud and Data Centre services".
- Herald "Computing launch: A leap into the future of innovation" (undated) — HPC Phase II "capable of performing quadrillions of calculations per second"; launch "at the Zimbabwe Science Park 1 Complex, University of Zimbabwe".
- Herald "Treasury backs high-performance computing role in digital economy" (undated; refers to the 2026 budget) — "we need to launch phase three, which will ensure that we are AI-enabled"; "For 2026, there will be a budget line to cover this high-performance computer."
- The AI-strategy 2026 "business case for a National HPC Centre" lead was not re-read (OECD.AI PDF not reachable without provenance); not used.
Why update: the "300 TF upgrade planned 2018" note is stale — Phase 2 was installed (2024) and commissioned (Aug 2025). Newer dated evidence. Keeps
the 36 TF Phase 1 fact. Capacity of Phase 2 is not printed in any source found ("quadrillions of calculations per second" is undated and unquantified, so not used).
Proposed entry: `{"slug": "zimbabwe", "row": 34, "status": "VERIFIED", "finding": "ZCHPC at UZ; China-aided Phase 2 commissioned (Aug 2025)", "note": "Phase 1: 36 TF Inspur; Phase 2 adds HPC cloud; capacity unpublished", "source": "https://www.zimbabwenow.co.zw/articles/17077/govt-launches-landmark-high-performance-computing-centre-in-strategic-china-zim-alliance", "year": 2025, "value": null, "unit": "qualitative (national HPC centre)", "quote": "Zimbabwe Now, 'Govt Launches Landmark High Performance Computing Centre in Strategic China–Zim Alliance' (20 August 2025; fetched 3 Dec 2026): President Mnangagwa commissioned and accepted handover of the 'China-Aided Zimbabwe Centre for High Performance Computing — Phase 2 — at the University of Zimbabwe'; no capacity figure printed. Note facts: Herald 'Supercomputer to drive innovation, development' (undated): 'The second phase, installed in 2024, incorporates High-Performance Computing Cloud and Data Centre services'; 36 TF Inspur Phase 1 from current cell (top500.org news).", "basis": "refresh"}`

## Zambia R24 — KEEP (flag: fund name)
Current: "NSTC National Research Fund and STI Youth Fund" | "Amounts not published" | nstc.org.zm [link removed: compromised domain] (undated homepage).
- Leads (Women in Tech equity-free grant; MTN Pachipanda 2025) not pursued: corporate/donor programmes would not improve a cell that already
  rests on the national research-council fund (check 1); search budget spent elsewhere. nstc.org.zm could not be re-read (no provenance for WebFetch).
- ITU Digital Innovation Profile Zambia (© ITU 2026) https://www.itu.int/dms_pub/itu-d/opb/inno/D-INNO-PROFILE.ZAMBIA-2026-PDF-E.pdf p.22:
  "Governmentbacked [sic] funds such as the Strategic Research Fund and the Science and Technology Innovation Youth Fund also provide financial
  support for research and tech commercialization. Though government support exists, it remains limited in scale and public investment in R&D
  continues to fall short of what is needed to drive the development and commercialization of new products, services, and business models."
  p.23: "Early-stage enterprises often rely on grants and seed funding competitions managed by organizations such as ZICTA, NTBC, and BongoHive."
- **Flag:** ITU names a "Strategic Research Fund", the cell a "National Research Fund". If the NSTC page does not name a National Research Fund,
  replace with this fallback (validated, not put in proposed.json because the current cell may be right):
  `{"slug":"zambia","row":24,"status":"VERIFIED","finding":"Strategic Research Fund, STI Youth Fund; government support 'limited in scale' (2026)","note":"Amounts not published; early-stage grants via ZICTA, NTBC, BongoHive","source":"https://www.itu.int/dms_pub/itu-d/opb/inno/D-INNO-PROFILE.ZAMBIA-2026-PDF-E.pdf","year":2026,"value":null,"unit":"qualitative (named grant funds)","basis":"refresh"}`

## Zambia R49 — KEEP
Current: "BongoHive accelerators, e.g. AI for Business (12 weeks)" | "BongoHive reports 200+ startups supported" | https://bongohive.co.zm/.
- Lead AUG10FORD/BongoHive (May 2026) not checked (search budget). ITU profile 2026 names Jacaranda Hub "BoostUP 2024 Accelerator, a three-month
  hybrid programme" (p.13), the "Timbuktoo MineTech Accelerator Programme" (UNDP, Jan 2025, p.14) and the "Growth Africa Accelerator" (p.17) —
  a fuller list, but its 2024–2025 programmes are not newer than the cell's. Not clearly better (rule 8).
- Flag: ITU p.9 says BongoHive has supported "nearly 1 300 start-ups and MSMEs", vs the cell note's "200+ startups" (different scope/metric; check).

## Botswana R12 — KEEP (flag: label)
Current: "Weak: university–industry R&D collaboration ranks 133/139" | "GII 2025" | https://www.wipo.int/edocs/gii-ranking/2025/bw.pdf
- Lead: National Research and Innovation Council Bill. Minister's statement (https://www.parliament.gov.bw/documents/Statement-Minister-NR-I-Council-Parliament-Presentation-National-Research---Innovation-Council-Bill---2026_10_30_16_29_07_2026.pdf,
  undated; refers to Cabinet approval 8 June 2026): Council functions include promoting "valorisation and commercialisation of the results"; incubators
  such as BDIH are a bridge between discovery and commercialisation. Passed by Parliament 29 Jul 2026 (Daily News 92477, 30 Jul 2026). This is a
  mandate, not evidence of commercialisation; the GII rank (check 3) stays the on-target anchor. UB UniPod "6 ventures" not verified (no budget).
- **Flag:** "Weak:" is a label the GII profile may not print (cf. Cameroon R12 "Moderate" stripped). The protocol's own R12 example uses "Weak;".
  Cross-checker to rule; if stripped: "University–industry R&D collaboration ranks 133 of 139 (GII 2025)", note could add "Research Council Bill (Jul 2026) mandates commercialisation".
  Not proposed: bw.pdf could not be re-fetched (provenance block) to quote.

## Botswana R41 — UPDATE
Current: "SmartBots digital strategy; AI policy being finalised" | "2025-08-01 00:00:00" | https://dailynews.gov.bw/news-detail/88106
- Note is a date-format glitch (and the wrong date: the article is 13 Aug 2025).
- Daily News 88106 (fetched 3 Dec 2026): "Artificial Intelligence Policy in final stage" (13 August 2025): "Government is working on finalising a National
  Artificial Intelligence (AI) Policy" (Assistant Minister of Communications and Innovation Shawn Nthaile); VP Gaolathe: "through the SmartBots programme, Botswana was already taking steps".
- Daily News 92477 (30 Jul 2026): "Parliament has passed the National Research and Innovation Council Bill on Wednesday." "Presented by the Minister of Communication and Innovation Mr David Tshere."
- Daily News 93397 (23 Sep 2026): "SmartBots is the country's digital transformation strategy and action plan"; President Boko said SmartBots would be formally launched in November.
- No adoption of the AI policy found (Daily News 93397; Business Weekly 7 Aug 2026 "The strategy of Botswana to attain sustainable growth via AI technology": no status; one search).
Why update: fixes the glitch, dates the AI-policy statement, adds the Jul 2026 Council Bill (lead). Finding wording kept as close as possible.
Proposed entry: `{"slug": "botswana", "row": 41, "status": "VERIFIED", "finding": "SmartBots digital strategy; national AI policy being finalised (Aug 2025)", "note": "Research & Innovation Council Bill passed Jul 2026; AI policy adoption unconfirmed", "source": "https://dailynews.gov.bw/news-detail/88106", "year": 2025, "value": null, "unit": "qualitative (strategy/policy)", "quote": "Daily News (Botswana), 'Artificial Intelligence Policy in final stage' (13 August 2025; fetched 3 Dec 2026): Assistant Minister of Communications and Innovation Shawn Nthaile: 'Government is working on finalising a National Artificial Intelligence (AI) Policy'; Vice President Ndaba Gaolathe: 'through the SmartBots programme, Botswana was already taking steps'. Note facts: Daily News 30 Jul 2026 (news-detail/92477): 'Parliament has passed the National Research and Innovation Council Bill on Wednesday.' 'Presented by the Minister of Communication and Innovation Mr David Tshere.' Daily News 23 Sep 2026 (93397): 'SmartBots is the country's digital transformation strategy and action plan'. No AI policy adoption found in Daily News 93397, Business Weekly 7 Aug 2026 or search (Dec 2026).", "basis": "refresh"}`

## Botswana T3 105 — T3 (ministry claim verified; optional one-clause addition)
Current: "State-led model: the Ministry of Communications and Innovation steers BITRI, BDIH and BoFiNet, CEDA and LEA provide debt and SMME support, …"
Evidence (fetched 3 Dec 2026, no spam on any page):
- Guardian Sun "Tshere dismisses BITRI-BDIH merger" (25 Jul 2025) https://guardiansun.co.bw/ampArticle/113545 — "Minister of Communications and Innovation"
  (David Tshere); "BITRI serves as the Ministry's research arm"; BITRI "will remain focused on research within the Ministry"; on a merger with BDIH:
  "this is not the direction we're taking" — BDIH to handle innovation, prototyping, incubation and commercialisation.
- Daily News "Bill seeks to create national research and innovation council" (29 Jul 2026) https://dailynews.gov.bw/news-detail/92434 —
  "The Minister of Communications and Innovation Mr David Tshere has presented before Parliament" the Bill.
- Daily News "National Research and Innovation Council Bill passes" (30 Jul 2026) https://dailynews.gov.bw/news-detail/92477 — "Parliament has passed
  the National Research and Innovation Council Bill on Wednesday."
- Minister's statement (parliament.gov.bw PDF; after Cabinet approval 8 June 2026): "Botswana Innovation Fund Secretariat under my Ministry".
Verdict: the T3 claim holds — research and innovation (BITRI, BDIH, the new Council) still sit with the Ministry of Communications and Innovation in
2026; no source places BITRI/BIH under a "Ministry of Tertiary Education, Research, Science and Technology" (that was the pre-2022 arrangement). BDIH's
placement is implied (minister directing its role), not stated outright; BoFiNet not re-checked.
Proposal (south_t3.json): keep the sentence, add one clause "(and carried the National Research and Innovation Council Bill, passed July 2026)". Optional —
if the cross-checker wants no change, the current text stands.

## Mauritius R6 — KEEP
Current: "10 public + 50 private HEIs (HEC 2019)" | "All fields; not STEM-only" | https://arua.org/wp-content/uploads/Mauritius-Report.pdf
- Lead "Statistics Mauritius: 43 tertiary institutions": not verified. Search (1) for Statistics Mauritius education statistics returned no
  statsmauritius page; the lead stays unverified.
- ADEA Knowledge Hub "Mauritius Education and Skills Country Profile" (© 2024, undated) https://knowledgehub.adeanet.org/node/162 — "Total number of
  Higher Education institutions: 42" (source HEC), but its own breakdown lists 23 public and 10 private (= 33): internally inconsistent, undated — not usable.
- Erasmus+ National Policy Reviews 2024: Mauritius https://erasmus-networks.ec.europa.eu/system/files/2025-01/Mauritius%20Policy%20review%202024_0.pdf
  p.2 — "the ten publicly funded higher education institutions (HEIs) receive government grants but offer overlapping programs" (no year/source; consistent with the cell's 10 public).
- Nothing found is newer *and* cleaner than the cell; still not a STEM count. Rule 8 → KEEP. A Statistics Mauritius / HEC register read remains the open check.

## Summary
| Item | Decision | Reason |
|---|---|---|
| seychelles 33 | KEEP | BTI exists (2026 call) and COMFWB hub broke ground Jul 2026; PID line contradicted by primary evidence; note edit suggested (PID) |
| seychelles 50 | UPDATE | 2026 NISTI BTI cohort (newer); PID conflict recorded in note |
| zimbabwe 30 | KEEP | Live page (Nov 2026) shows #118 / #4 as in cell; GSEI 2025 report does not rank Zimbabwe; #109/#3 not reproduced |
| zimbabwe 34 | UPDATE | ZCHPC Phase 2 installed 2024, commissioned Aug 2025; "300 TF planned 2018" stale |
| zambia 38/39/48 | KEEP | zambiamonitor ?p=72565 clean (display ads only); text supports cells |
| zambia 45 | KEEP | page clean; Huawei half not on cited page (flag) |
| zambia 52 | KEEP | page clean; only Finland/TBI on cited page (flag) |
| zambia 24 | KEEP | fund-name flag (ITU: "Strategic Research Fund"); fallback entry given |
| zambia 49 | KEEP | no clearly better list; BongoHive count flag |
| botswana 12 | KEEP | GII anchor stays; "Weak:" label flag |
| botswana 41 | UPDATE | note glitch "2025-08-01 00:00:00"; adds Jul 2026 Council Bill |
| botswana T3 105 | T3 | ministry claim verified; optional Council Bill clause |
| mauritius 6 | KEEP | "43" lead unverified; alternatives inconsistent/undated |

Blocked URLs (WebFetch provenance/permission refusal, not retried): WB PID P519389 PDF; zambiamonitor Huawei article (server error x2);
botswanaspeaks.gov.bw order paper (robots unreachable). nation.sc 31607, nstc.org.zm, bongohive.co.zm, wipo GII bw.pdf, OECD.AI Zimbabwe strategy PDF
were not fetched (no provenance; search budget spent).
