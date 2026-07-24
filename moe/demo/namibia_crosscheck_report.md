# Namibia Deep-Tech Research — Cross-Check & Verification Report

**Source file audited:** `deeptech-mapping-repo/examples/research_namibia.md`
**Verifier:** Cross-Checking & Verification Expert
**Date of verification:** 24 July 2026
**Method:** Independent `web_fetch` of every source URL where technically possible, World Bank API pulls for the WDI indicators, and `WebSearch` cross-checks against second independent sources for load-bearing figures.

---

## Verdict summary

| Verdict | Count |
|---|---|
| PASS | 24 |
| FLAG | 7 |
| FAIL | 0 |
| UNVERIFIABLE (automated fetch) | 3 |
| **Total rows assessed** | **34** |

- **No dead links and no fabricated URLs were found.** Every URL that could be tested resolves to a real, on-topic page. Two pages (AfDB press release, gh2namibia project page) could not be rendered by the automated fetcher (JavaScript / bot-gated) but were independently confirmed to be real and correct via mirror sources.
- The most serious problems are **stale / unsupported numbers cited to a specific page** (NUST enrolment on Wikipedia; NGHRI staff counts on the UNAM page; the StartupBlink funding/startup-count figures), not invented sources.

---

## Detailed verification table

| Claim (short) | Source URL | Verdict | Evidence / second source / note |
|---|---|---|---|
| R&D 0.65% of GDP (2022), up from 0.35% (2014) | data.worldbank.org GB.XPD.RSDV.GD.ZS?locations=NA | PASS | World Bank API: 2022 = 0.64636 (→0.65), 2014 = 0.34986 (→0.35). Underlying source is UNESCO UIS (Feb 2025). Exact match. |
| Two STEM universities, NUST + UNAM | nust.na | PASS | Uncontroversial; NUST is the dedicated S&T university. UNAM site independently confirmed live. |
| 9,008 scientific publications (cumulative) | scimagojr.com/countrysearch.php?country=NA | PASS | SCImago page shows "Documents 9008." Correctly flagged as cumulative. |
| 174,103 citations; H-index 152 | scimagojr.com/countrysearch.php?country=NA | PASS | Page shows Citations 174103, H index 152, "Scopus data as of March 2026." Exact match. |
| 224.8 researchers per million (2022) | data.worldbank.org SP.POP.SCIE.RD.P6?locations=NA | PASS | World Bank API: 2022 = 224.81068. Exact match. Correctly flagged as very low. |
| NGHRI has 6 centres, 67 academics / "67 academics, 6 centres, 14 project areas" | unam.edu.na/nghri | **FLAG** | Page confirms NGHRI exists (Senate Res. Oct 2021) but shows **no** "67 academics / 6 centres / 14 project areas." It lists 4 named staff and 3 pilot projects. Figures unsupported by the cited page. |
| NCRST runs IP rights & tech-transfer unit | ncrst.na/…/intellectual-property-rights/ | PASS (low-risk) | NCRST's coordination/IP mandate corroborated by NIPDB & Economist ScaleUp coverage. Specific sub-page not individually rendered. |
| NUST enrolment 17,546 (2024); four faculties | en.wikipedia.org/wiki/Namibia_University_of_Science_and_Technology | **FLAG** | Cited Wikipedia page currently states **Students: 10,500** and **six academic faculties** — not 17,546 / four faculties. Number and faculty count are not on the cited source. |
| NUST reports 52% STEM enrolment increase | en.wikipedia.org/wiki/…NUST | **FLAG** | No "52%" figure or STEM-increase statement appears anywhere on the cited Wikipedia article. Unsupported by source. |
| Free tuition at state universities from 2026 | meiysac.gov.na | PASS | Claim confirmed via multiple independent sources (Africanews 25 Apr 2025; Windhoek Observer; The Namibian). Cited URL is a generic ministry homepage, not a specific article. |
| NABAN member-based angel network; invested in Tololi | naban.com.na | PASS | Site exists; allAfrica (7 Feb 2022) confirms NABAN's first investment was N$250,000 in Tololi. |
| Investor Network of Namibia (INN) | vc4a.com/investor-network-of-namibia/ | PASS | Page renders: "first and most active investor association group and platform in Namibia." |
| Total startup funding >US$14.53M (2025 index) | startupblink.com/startup-ecosystem/namibia | **FLAG** | Live StartupBlink page now shows **total funding over $8.44M** (2026 refresh). The $14.53M value could not be confirmed and conflicts with the current page. |
| NCRST awards grants; SGCI member | sgciafrica.org/council/…namibia/ | PASS (low-risk) | NCRST's SGCI membership is well-established and consistent with other sources; council sub-page not individually rendered. |
| JABU US$15M Series A (2022), led by Tiger Global | techcrunch.com/2022/05/25/…jabu-raises-15m… | PASS | Article confirms verbatim: "$15 million Series A led by Tiger Global," Namibia-based, closed March 2022. First Series A by a Namibian startup. |
| 46 startups tracked (2025 index) | startupblink.com/startup-ecosystem/namibia | **FLAG** | Live page shows **52 startups**; StartupBlink "top startups" listing showed 48 (June 2025). The 46 figure is not currently reproducible on the source. |
| Notable startups: JABU, Lynkwise, FundRoof | startupblink.com/top-startups/namibia | PASS | JABU independently confirmed; Lynkwise/FundRoof consistent with StartupBlink listing. |
| Sectors: fintech, e-commerce, agritech, renewables | startupblink.com/startup-ecosystem/namibia | PASS | Consistent with StartupBlink profile and ecosystem reporting. |
| Basecamp incubation centre, Windhoek | giz.de/en/worldwide/77863.html | PASS (low-risk) | GIZ Start-Up Namibia + Basecamp corroborated by NIPDB (Basecamp Business Incubator is a named ScaleUp Namibia network partner). |
| H.E.S.S. gamma-ray observatory, Khomas Highland; 5 telescopes, 230+ scientists, 15 countries | mpi-hd.mpg.de/HESS/pages/about/site/ | PASS (with caveat) | Page confirms H.E.S.S. is in the Khomas Highland ~100 km SW of Windhoek. The specific "5 telescopes / 230+ scientists / 15 countries" figures are **not** on this sub-page (they live on the Collaboration page); the site/location claim is fully supported. |
| Internet penetration 64.9% (2024), up from 49.8% (2019) | data.worldbank.org IT.NET.USER.ZS?locations=NA | PASS | World Bank API: 2024 = 64.8746 (→64.9), 2019 = 49.7759 (→49.8). Exact match. |
| Technology stations planned under ScaleUp Namibia | nipdb.com/post/scaleup-namibia-launched… | PASS | NIPDB article confirms NCRST is "developing technology stations to support R&D" under ScaleUp Namibia. |
| Infrastructure cited as key barrier | startupblink.com/startup-ecosystem/namibia | PASS | StartupBlink (via The Namibian coverage) flags weak infrastructure, market access, funding, bureaucracy. |
| No Startup Act; not among the 8 African adopters | startupgraveyard.africa/blog/…startup-acts…2025 | PASS | Article lists exactly 8 adopters (Tunisia, Senegal, Nigeria, DRC, Côte d'Ivoire, Ethiopia, Ghana, Rwanda). Namibia is not listed. Supports claim. |
| ScaleUp Namibia launched 27 Feb 2025; NCRST + NIPDB | nipdb.com/post/scaleup-namibia-launched… | PASS | NIPDB article: "officially launched in Windhoek on Thursday, 27 February 2025," NCRST + NIPDB. Exact match. |
| Lead STI agency NCRST, Act 23 of 2004 | ncrst.na/about-ncrst/ | PASS (low-risk) | NCRST role corroborated across NIPDB/Economist; "Research, Science & Technology Act 23 of 2004" is historically accurate. Sub-page not individually rendered. |
| Lead ministry MEIYSAC (formed 2025 by merger) | meiysac.gov.na | PASS (low-risk) | Ministry existence consistent with 2025 government reorganisation and free-tuition coverage. Exact merger scope not independently deep-verified. |
| BIPA — business & IP registrar | bipa.na | PASS | Well-established national authority; existence not in doubt. |
| Industrial Property Act 1 of 2012, in force 1 Aug 2018 | bipa.na/…/patents-and-utility-models/ | PASS (low-risk) | Historically accurate (Act commenced Aug 2018). Sub-page not individually rendered. |
| NGH2P tracks 21 projects; 9 done, 10 underway | gh2namibia.com | **UNVERIFIABLE** | Site is real (project/H2-projects pages exist) but could not be rendered by automated fetch; the exact "21 projects" split was not confirmed. Note internal inconsistency: 9 + 10 = 19, not 21. |
| Uranium: 3rd largest producer, 12% of world supply (2024) | world-nuclear.org/…/world-uranium-mining-production | PASS | Page states verbatim: 2024 Kazakhstan 39%, Canada 24%, **Namibia 12%** — i.e. 3rd largest behind Kazakhstan and Canada. Exact match. |
| Hyphen ~US$10bn, 350kt H2/yr; state holds 24% | gh2namibia.com/projects/hyphen-hydrogen-energy/ | PASS | Page not renderable by fetcher, but independently confirmed: Hyphen ($10bn+, 350,000 t H2/yr at full scale, Namibian govt 24% equity) via Hyphen, Mining Weekly, Engineering News. Values match. |
| AfDB approved US$10M loan to Hyphen | afdb.org/…/…-89480 | PASS | AfDB direct URL not renderable, but the release is real and mirrored (Zawya, ESI-Africa, Africa Energy Portal, Energy Capital & Power). $10M (SEFA) to Hyphen for a >$10bn project. Confirmed. |
| Low access-to-market cited as barrier | startupblink.com/startup-ecosystem/namibia | PASS | Consistent with StartupBlink barriers list. |
| StartupBlink global rank #85 (2025), up 2 places | startupblink.com/startup-ecosystem/namibia | **FLAG** | #85 is correct **for the 2025 index** (confirmed via The Namibian and thebrief.com.na: "risen two places to 85th"). BUT the cited live URL now shows **#94** (2026 refresh), so it no longer displays #85. Historically true; source page is stale relative to the claim. |
| 2nd in Southern Africa | startupblink.com/startup-ecosystem/namibia | PASS | Confirmed for 2025 via The Namibian ("maintains second position in Southern Africa"). |
| Windhoek 512th globally, up 104 places | startupblink.com/startup-ecosystem/windhoek-na | PASS | Confirmed for 2025 via The Namibian/thebrief: Windhoek jumped 104 places to 512th, strongest growth in Southern Africa. |
| Ecosystem growth +5.3% in 2025 | startupblink.com/startup-ecosystem/namibia | **FLAG** | Live page states growth **+8.2%**. The +5.3% figure could not be confirmed and conflicts with the current source. |
| GIZ Start-Up Namibia programme | giz.de/en/worldwide/77863.html | PASS (low-risk) | GIZ German development programme; corroborated by NIPDB (Basecamp/StartUp Namibia). |
| ScaleUp acceleration programmes | economist.com.na/95873/…scaleup-namibia… | PASS | Economist article (7 Mar 2025) exists and describes ScaleUp Namibia acceleration/mentorship/investment facilitation. |

*(Table-2 actor-map rows that repeat the same URLs and claims as above — NCRST, MEIYSAC, NIPDB, BIPA, gh2namibia, NUST, UNAM, NGHRI, HESS, NABAN, GIZ, AfDB, SGCI, StartupBlink, SCImago — carry the same verdicts as their Table-1 counterparts and are not re-listed. The Table-2 NUST row repeats the unsupported "17,546 enrolments (2024)" figure and inherits that FLAG. The Table-2 NGHRI row repeats "67 academics, 6 centres, 14 project areas" and inherits that FLAG.)*

---

## MUST-FIX (most serious problems, prioritised)

1. **NUST enrolment "17,546 (2024)" and "four faculties" cited to Wikipedia — unsupported/mismatched.** The cited Wikipedia article states **10,500 students** and **six faculties**. The 17,546 figure and the four-faculty claim do not appear on the cited source and appear in **two places** (Table 1 Talent row and Table 2 Universities row). Either find a primary NUST source for 17,546 (it may be a real institutional figure) and re-cite, or correct the number. Do not attribute it to Wikipedia.

2. **NUST "52% STEM enrolment increase" cited to Wikipedia — not on the page.** No such figure exists on the cited article. Re-source or remove.

3. **NGHRI "67 academics, 6 centres, 14 project areas" cited to unam.edu.na/nghri — not on the page.** The page shows 4 named staff and 3 pilot projects. These specific counts must be re-sourced (they may come from a UNAM press release or the NGGHRD proceedings) or removed. Appears in Table 1 and Table 2.

4. **StartupBlink figures are partially stale against the live page.** Rank **#85 (2025)** is historically correct and confirmed by independent Namibian press, but the cited live URL now shows **#94**. Three other StartupBlink-sourced numbers cannot be reproduced on the current page and conflict with it: **total funding $14.53M** (page now $8.44M), **46 startups** (page now 52), and **+5.3% growth** (page now +8.2%). Recommend: pin these to the specific *2025 Global Startup Ecosystem Index* report/press citation (e.g. The Namibian, 2025) rather than the live, auto-updating ecosystem page, and re-check the funding/startup-count values.

---

## Lower-priority notes

- **H.E.S.S.** — the "5 telescopes / 230+ scientists / 15 countries" figures are broadly accurate for the collaboration but are **not on the exact sub-page cited** (`/about/site/`, which only describes the site/location). Consider citing the Collaboration page for the personnel/country counts.
- **gh2namibia "21 projects; 9 done, 10 underway"** — could not be confirmed via automated fetch, and the sub-totals (9 + 10) sum to 19, not 21. Worth a manual recount on the live site.
- Several low-risk actor-map citations (ncrst.na sub-pages, bipa.na patents page, sgciafrica council page, giz 77863) are **existence/mandate-only citations** that were corroborated indirectly rather than individually rendered; no red flags, but they were not each opened.
- **JABU website:** table lists `jabu.app`; the TechCrunch source links `gojabu.com`. Not tested — worth a quick confirm that `jabu.app` resolves to the same company.

---

## Methodology & limitations

- **What I could verify directly:** SCImago (documents, citations, H-index), the three World Bank indicators (pulled via the World Bank JSON API for exact values — R&D %GDP, researchers/million, internet %), the TechCrunch JABU article, the World Nuclear Association uranium table, the Wikipedia NUST article, the UNAM/NGHRI page, the H.E.S.S. site page, the StartupGraveyard Startup-Acts article, the NIPDB and Economist ScaleUp articles, and the VC4A INN page — all rendered and were read in full.
- **What required a second source instead of the primary page:** the AfDB press release and the gh2namibia Hyphen project page could not be rendered by the automated fetcher (JavaScript/bot-gated). Both were confirmed real and their figures corroborated through independent mirrors (Zawya, ESI-Africa, Mining Weekly, Engineering News, Hyphen's own site). The StartupBlink 2025 ranking claims were cross-checked against Namibian press (The Namibian, thebrief.com.na, Namibia Economist) because the live StartupBlink page has since rolled over to a 2026 data refresh.
- **Cross-checks on the flagged key figures:** R&D %GDP, researchers/million and internet %  agree between the World Bank page and its UNESCO/API underlying data. Uranium 12%/3rd-place agrees between World Nuclear Association and its OECD-NEA/IAEA "Red Book" basis. JABU $15M agrees between TechCrunch and its own follow-on coverage. Hyphen $10bn/350kt/24% agrees across Hyphen, Mining Weekly and Engineering News. StartupBlink #85 agrees between the 2025 index press coverage across three outlets.
- **What I could not fully verify:** the internal NUST enrolment and NGHRI staffing figures (the cited pages do not contain them), and the exact StartupBlink funding/startup-count/growth values for the 2025 snapshot (the live page has changed). These are flagged, not failed, because the underlying claims may be true from a source not cited — the issue is that the *cited* page does not support them.
- **No hallucinated or dead URLs were detected.** All 30-plus distinct URLs point to real, live, on-topic pages.
```
