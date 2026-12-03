# IP treaty anchor research for R40 "IP protection" (COMPLETE)

All 54 countries have all seven fields filled from official lists. Nothing is null in `countries`. Two Paris accession *dates* (Cabo Verde, Ethiopia) were not read; Paris *membership* for both was read. See section 4.

Fetched 2026-12-03 through WebFetch. WebFetch returns a small model's copy of the page, so every list except one was read twice: by two fetches of the same page or from two different official pages. Bash egress to wipo.int, oapi.int and aripo.org is blocked by the proxy (`CONNECT tunnel failed, response 403`), so no page could be downloaded or parsed locally.

## 1. Sources

| Field | Main source (URL) | Status / date printed | Second read |
|---|---|---|---|
| WIPO member | WIPO status document, https://www.wipo.int/export/sites/www/treaties/en/docs/pdf/wipo_convention.pdf | "Status on August 4, 2026", "(Total: 194 States)" | WIPO pub 423, https://www.wipo.int/edocs/pubdocs/en/wipo_pub_423.pdf, section 1, "Status on April 15, 2019": same 53 African states, same dates. South Sudan is absent from both. |
| Paris | WIPO PCT-system table, https://www.wipo.int/en/web/pct-system/paris_wto_pct | "(status on 19 August 2026)"; totals PCT (159), Paris (181), WTO (166) | WIPO pub 423 section 2 (status April 15, 2019) gives the accession dates. The 49 states in its list are all still X in 2026. Cabo Verde and Ethiopia are X in 2026 but absent in 2019. |
| PCT | WIPO, https://www.wipo.int/en/web/pct-system/pct-contracting-states | Title "The PCT now has 159 Contracting States"; no as-of date; latest row Bahamas bound 19 August 2026 | Two full reads of the page agree on all 48 African dates. The paris_wto_pct table gives the same PCT yes/no for all 54. |
| Madrid Protocol | WIPO Lex, https://www.wipo.int/wipolex/en/treaties/ShowResults?search_what=C&treaty_id=8 | "Total Contracting Parties: 117"; no date; latest row Saudi Arabia in force October 8, 2026 | Second fetch listed all 118 rows (117 parties plus Senegal, signature only). Same 23 African parties, same dates. |
| OAPI | OAPI, https://oapi.int/en/presentation/member-states/ | Page modified 2025-02-04; 17 states | Bangui Agreement, Act of December 14, 2015, https://www.oapi.int/wp-content/uploads/2023/11/anglais.pdf: the preamble names the same 17 governments |
| ARIPO | ARIPO, https://www.aripo.org/browse/about-us/member-state-ip-offices-heads | Undated, footer "Copyright ARIPO © 2026"; 22 states | https://www.aripo.org/member-states: "As of 14 July 2022, ARIPO was comprised of 22 Member States". That page shows flags only and prints no names. |
| Harare Protocol | ARIPO, https://www.aripo.org/ip-services/patents | Undated, footer © 2026; "There are 21 Contracting States, namely:" | ARIPO news, 27 August 2025, https://www.aripo.org/news/The+Harare+Protocol+Enters+into+Force+for+the+Republic+of+Mauritius-1756309395: Mauritius is the "21st Contracting State to the Protocol", and "all ARIPO Member States, except Somalia, are now parties to the Harare Protocol." |

**Not used / blocked:**
- https://www.wipo.int/wipolex/en/treaties/ShowResults?search_what=C&treaty_id=6 (the PCT page on WIPO Lex) returned PROVENANCE_REQUIRED, because an earlier permission prompt went unanswered. It was not retried. The PCT-system page above replaced it.
- WIPO Lex pages for Paris (treaty_id=2) and the WIPO Convention were not fetched. Their URLs never appeared in a search result, so a fetch would have needed the same unanswered approval. The WIPO status PDF and the paris_wto_pct table replaced them.
- http://www.aripo.org/index.php/about-aripo/legal-framework returned a client error at the site.
- 5 of 5 WebSearch calls used. They were limited to wipo.int, oapi.int and aripo.org.

## 2. Verbatim excerpts

**WIPO Convention** (status document, August 4, 2026). Heading: "Convention Establishing the World Intellectual Property Organization", "Status on August 4, 2026", "(Total: 194 States)". Sample rows as printed: "Somalia November 18, 1982"; "Sudan February 15, 1974"; "Niger May 18, 1975"; "Nigeria April 9, 1995"; "Congo December 2, 1975"; "Democratic Republic of the Congo January 28, 1975"; "Eswatini August 18, 1988" (no "Swaziland"); "Cabo Verde July 7, 1997"; "Eritrea February 20, 1997". **South Sudan: not printed.** Every African date matches pub 423 (2019).

**Paris** (paris_wto_pct, 19 August 2026). Columns "Two-Letter Code | States/Members | PCT | Paris | WTO"; "X" = party/member, "-" = not. Rows: "BI Burundi - X X"; "CD Democratic Republic of the Congo - X X"; "ET Ethiopia – X –"; "CV Cabo Verde X X X"; "DZ Algeria X X -"; "LY Libya X X -"; "SD Sudan X X -". **Eritrea, Somalia, South Sudan: no row** (not party to any of the three). Pub 423 (2019) Paris list: "Morocco: July 30, 1917"; "Tunisia: July 7, 1884"; "South Africa: December 1, 1947"; "Nigeria: September 2, 1963"; "Niger: July 5, 1964". Cabo Verde, Eritrea, Ethiopia, Somalia and South Sudan are not in the 2019 list.

**PCT** (pct-contracting-states). Columns "Two-Letter Code | Name of State | Date on Which State Became Bound by the PCT". Rows: "DZ Algeria 8 March 2000 [2]"; "CG Congo 24 January 1978"; "NE Niger 21 March 1993"; "NG Nigeria 8 May 2005"; "SD Sudan 16 April 1984"; "SZ Eswatini 20 September 1994"; "CV Cabo Verde 6 July 2022"; "MU Mauritius 15 March 2023"; "GN Guinea 27 May 1991"; "GW Guinea-Bissau 12 December 1997"; "GQ Equatorial Guinea 17 July 2001". Note 2: "With the declaration provided for in PCT Article 64(5)." (DZ, MZ, ZA, TN). **Not in table: Burundi, Democratic Republic of the Congo, Eritrea, Ethiopia, Somalia, South Sudan.** "Recent Accessions and Ratifications": "Mauritius, December 15, 2022", "Cabo Verde, April 6, 2022". Both are three months before the table date, so they look like deposit dates. The table's "became bound" date is used.

**Madrid Protocol** (WIPO Lex treaty_id=8). Columns: Signature | Instrument | In Force. Rows: "Algeria | Accession: July 31, 2015 | October 31, 2015"; "Egypt | June 28, 1989 | Ratification: June 3, 2009 | September 3, 2009"; "Morocco | June 28, 1989 | Ratification: July 8, 1999 | October 8, 1999"; "Sudan | Accession: November 16, 2009 | February 16, 2010"; "Zimbabwe | Accession: December 11, 2014 | March 11, 2015"; "Mauritius | Accession: February 6, 2023 | May 6, 2023"; "Senegal | December 27, 1989 |" (signature only: no instrument, no in-force date); "African Intellectual Property Organization (OAPI) | Accession: December 5, 2014 | March 5, 2015". ARIPO itself is not a party. **Not in table:** Nigeria, South Africa, Ethiopia, Uganda, United Republic of Tanzania, Seychelles, Angola, Libya, DRC, the 17 OAPI states (as states), and others. The full list is in the table below.

**OAPI** (member-states page). "Member States": "Benign" [sic; the meta description says "Benin"], "Burkina Faso", "Cameroon", "Central African Republic", "Comoros", "Congo", "Ivory Coast", "Gabon", "Guinea", "Guinea-Bissau", "Equatorial Guinea", "Mali", "Mauritania", "Niger", "Senegal", "Chad", "Togo" (17). The Bangui Agreement preamble (2015 Act) settles the traps: "The Government of the Republic of the Congo;" (not the DRC), "The Government of the Republic of the Niger;" (not Nigeria), "The Government of the Union of the Comoros;", plus Guinea, Guinea-Bissau and Equatorial Guinea as three separate entries, and "The Government of the Republic of Côte d’Ivoire;".

**ARIPO** (IP office heads page). In order: "Botswana", "Cabo Verde", "Kingdom of Eswatini", "The Gambia", "Ghana", "Kenya", "Kingdom of Lesotho", "Liberia", "Malawi", "Mauritius", "Mozambique", "Namibia", "Rwanda", "Sào Tomé and Príncipe", "Seychelles", "Sierra Leone", "Somalia", "Sudan", "Tanzania", "Uganda", "Zambia", "Zimbabwe" (22). South Sudan, Ethiopia, Nigeria, Egypt, Angola, Burundi and Eritrea are not printed.

**Harare Protocol** (ARIPO patents page). "There are 21 Contracting States, namely:" Botswana, Cabo Verde, Kingdom of Eswatini, The Gambia, Ghana, Kenya, Kingdom of Lesotho, Liberia, Mauritius, Malawi, Mozambique, Namibia, Rwanda, Sao Tome and Principe, Sierra Leone, Seychelles, Sudan, Tanzania, Uganda, Zambia, Zimbabwe. Mauritius: instrument deposited "27 May 2025", in force 27 August 2025 (ARIPO news).

## 3. 54-country table

Y/N as read from the sources above. Dates are ISO. WIPO = date of membership. Paris = date the state became party (2019 list). PCT = date bound. Madrid = in-force date. "OAPI route" means the state is not itself a Madrid party, but OAPI has been a party since 2015-03-05. Harare is shown only for ARIPO members.

| ISO3 | Country (project) | WIPO (date) | Paris (date) | PCT (bound) | Madrid (in force) | OAPI | ARIPO | Harare |
|---|---|---|---|---|---|---|---|---|
| MAR | Morocco | Y (1971-07-27) | Y (1917-07-30) | Y (1999-10-08) | Y (1999-10-08) | N | N | N (not ARIPO) |
| ZAF | South Africa | Y (1975-03-23) | Y (1947-12-01) | Y (1999-03-16) | N | N | N | N (not ARIPO) |
| EGY | Egypt | Y (1975-04-21) | Y (1951-07-01) | Y (2003-09-06) | Y (2009-09-03) | N | N | N (not ARIPO) |
| KEN | Kenya | Y (1971-10-05) | Y (1965-06-14) | Y (1994-06-08) | Y (1998-06-26) | N | Y | Y |
| NGA | Nigeria | Y (1995-04-09) | Y (1963-09-02) | Y (2005-05-08) | N | N | N | N (not ARIPO) |
| SEN | Senegal | Y (1970-04-26) | Y (1963-12-21) | Y (1978-01-24) | N (signatory only; OAPI route) | Y | N | N (not ARIPO) |
| CIV | Côte d’Ivoire | Y (1974-05-01) | Y (1963-10-23) | Y (1991-04-30) | N (OAPI route) | Y | N | N (not ARIPO) |
| GHA | Ghana | Y (1976-06-12) | Y (1976-09-28) | Y (1997-02-26) | Y (2008-09-16) | N | Y | Y |
| TUN | Tunisia | Y (1975-11-28) | Y (1884-07-07) | Y (2001-12-10) | Y (2013-10-16) | N | N | N (not ARIPO) |
| DZA | Algeria | Y (1975-04-16) | Y (1966-03-01) | Y (2000-03-08) | Y (2015-10-31) | N | N | N (not ARIPO) |
| SOM | Somalia | Y (1982-11-18) | N | N | N | N | Y | N |
| RWA | Rwanda | Y (1984-02-03) | Y (1984-03-01) | Y (2011-08-31) | Y (2013-08-17) | N | Y | Y |
| ETH | Ethiopia | Y (1998-02-19) | Y (date not read) | N | N | N | N | N (not ARIPO) |
| UGA | Uganda | Y (1973-10-18) | Y (1965-06-14) | Y (1995-02-09) | N | N | Y | Y |
| MUS | Mauritius | Y (1976-09-21) | Y (1976-09-24) | Y (2023-03-15) | Y (2023-05-06) | N | Y | Y |
| TZA | Tanzania | Y (1983-12-30) | Y (1963-06-16) | Y (1999-09-14) | N | N | Y | Y |
| NAM | Namibia | Y (1991-12-23) | Y (2004-01-01) | Y (2004-01-01) | Y (2004-06-30) | N | Y | Y |
| ZMB | Zambia | Y (1977-05-14) | Y (1965-04-06) | Y (2001-11-15) | Y (2001-11-15) | N | Y | Y |
| ZWE | Zimbabwe | Y (1981-12-29) | Y (1980-04-18) | Y (1997-06-11) | Y (2015-03-11) | N | Y | Y |
| BWA | Botswana | Y (1998-04-15) | Y (1998-04-15) | Y (2003-10-30) | Y (2006-12-05) | N | Y | Y |
| CMR | Cameroon | Y (1973-11-03) | Y (1964-05-10) | Y (1978-01-24) | N (OAPI route) | Y | N | N (not ARIPO) |
| MWI | Malawi | Y (1970-06-11) | Y (1964-07-06) | Y (1978-01-24) | Y (2018-12-25) | N | Y | Y |
| COD | Democratic Republic of the Congo | Y (1975-01-28) | Y (1975-01-31) | N | N | N | N | N (not ARIPO) |
| MOZ | Mozambique | Y (1996-12-23) | Y (1998-07-09) | Y (2000-05-18) | Y (1998-10-07) | N | Y | Y |
| MDG | Madagascar | Y (1989-12-22) | Y (1963-12-21) | Y (1978-01-24) | Y (2008-04-28) | N | N | N (not ARIPO) |
| BEN | Benin | Y (1975-03-09) | Y (1967-01-10) | Y (1987-02-26) | N (OAPI route) | Y | N | N (not ARIPO) |
| TGO | Togo | Y (1975-04-28) | Y (1967-09-10) | Y (1978-01-24) | N (OAPI route) | Y | N | N (not ARIPO) |
| BFA | Burkina Faso | Y (1975-08-23) | Y (1963-11-19) | Y (1989-03-21) | N (OAPI route) | Y | N | N (not ARIPO) |
| MLI | Mali | Y (1982-08-14) | Y (1983-03-01) | Y (1984-10-19) | N (OAPI route) | Y | N | N (not ARIPO) |
| NER | Niger | Y (1975-05-18) | Y (1964-07-05) | Y (1993-03-21) | N (OAPI route) | Y | N | N (not ARIPO) |
| CPV | Cabo Verde | Y (1997-07-07) | Y (date not read) | Y (2022-07-06) | Y (2022-07-06) | N | Y | Y |
| SYC | Seychelles | Y (2000-03-16) | Y (2002-11-07) | Y (2002-11-07) | N | N | Y | Y |
| LBY | Libya | Y (1976-09-28) | Y (1976-09-28) | Y (2005-09-15) | N | N | N | N (not ARIPO) |
| SDN | Sudan | Y (1974-02-15) | Y (1984-04-16) | Y (1984-04-16) | Y (2010-02-16) | N | Y | Y |
| AGO | Angola | Y (1985-04-15) | Y (2007-12-27) | Y (2007-12-27) | N | N | N | N (not ARIPO) |
| GAB | Gabon | Y (1975-06-06) | Y (1964-02-29) | Y (1978-01-24) | N (OAPI route) | Y | N | N (not ARIPO) |
| COG | Republic of the Congo | Y (1975-12-02) | Y (1963-09-02) | Y (1978-01-24) | N (OAPI route) | Y | N | N (not ARIPO) |
| SLE | Sierra Leone | Y (1986-05-18) | Y (1997-06-17) | Y (1997-06-17) | Y (1999-12-28) | N | Y | Y |
| LBR | Liberia | Y (1989-03-08) | Y (1994-08-27) | Y (1994-08-27) | Y (2009-12-11) | N | Y | Y |
| GMB | Gambia | Y (1980-12-10) | Y (1992-01-21) | Y (1997-12-09) | Y (2015-12-18) | N | Y | Y |
| GIN | Guinea | Y (1980-11-13) | Y (1982-02-05) | Y (1991-05-27) | N (OAPI route) | Y | N | N (not ARIPO) |
| MRT | Mauritania | Y (1976-09-17) | Y (1965-04-11) | Y (1983-04-13) | N (OAPI route) | Y | N | N (not ARIPO) |
| BDI | Burundi | Y (1977-03-30) | Y (1977-09-03) | N | N | N | N | N (not ARIPO) |
| DJI | Djibouti | Y (2002-05-13) | Y (2002-05-13) | Y (2016-09-23) | N | N | N | N (not ARIPO) |
| COM | Comoros | Y (2005-04-03) | Y (2005-04-03) | Y (2005-04-03) | N (OAPI route) | Y | N | N (not ARIPO) |
| ERI | Eritrea | Y (1997-02-20) | N | N | N | N | N | N (not ARIPO) |
| SSD | South Sudan | N | N | N | N | N | N | N (not ARIPO) |
| TCD | Chad | Y (1970-09-26) | Y (1963-11-19) | Y (1978-01-24) | N (OAPI route) | Y | N | N (not ARIPO) |
| CAF | Central African Republic | Y (1978-08-23) | Y (1963-11-19) | Y (1978-01-24) | N (OAPI route) | Y | N | N (not ARIPO) |
| GNQ | Equatorial Guinea | Y (1997-06-26) | Y (1997-06-26) | Y (2001-07-17) | N (OAPI route) | Y | N | N (not ARIPO) |
| STP | São Tomé and Príncipe | Y (1998-05-12) | Y (1998-05-12) | Y (2008-07-03) | Y (2008-12-08) | N | Y | Y |
| GNB | Guinea-Bissau | Y (1988-06-28) | Y (1988-06-28) | Y (1997-12-12) | N (OAPI route) | Y | N | N (not ARIPO) |
| SWZ | Eswatini | Y (1988-08-18) | Y (1991-05-12) | Y (1994-09-20) | Y (1998-12-14) | N | Y | Y |
| LSO | Lesotho | Y (1986-11-18) | Y (1989-09-28) | Y (1995-10-21) | Y (1999-02-12) | N | Y | Y |

**Counts (of 54):** WIPO 53 · Paris 51 · PCT 48 · Madrid 23 (plus 17 OAPI states reachable through the OAPI designation) · OAPI 17 · ARIPO 22 · Harare 21. OAPI and ARIPO do not overlap. 15 countries are in neither: MAR, ZAF, EGY, NGA, TUN, DZA, ETH, COD, MDG, LBY, AGO, BDI, DJI, ERI, SSD.

**Notable gaps:**
- South Sudan is in none of the six: not a WIPO member, not in Paris, PCT, Madrid, OAPI or ARIPO.
- Eritrea and Somalia are WIPO members only. Somalia is also an ARIPO member, but not a Harare party.
- Ethiopia is in WIPO and Paris only.
- Burundi and the DRC are in WIPO and Paris only.
- Nigeria, South Africa, Angola, Libya, Djibouti, Seychelles, Uganda and Tanzania are in PCT but not Madrid.

## 4. Doubts and judgment calls

1. **Madrid for OAPI states.** The JSON `madrid` field is true only when the state itself is a Contracting Party. All 17 OAPI states are `false`, even though Madrid marks reach them through OAPI's own accession (in force March 5, 2015). This is recorded in `notes.madrid_meaning`. If R40 scoring should credit regional coverage, OAPI membership already carries it. Senegal signed on December 27, 1989 but never ratified, so it is `false`.
2. **Paris dates for Cabo Verde and Ethiopia were not read.** Both are X in the 19 August 2026 table and absent from the April 2019 list, so they joined between 2019 and 2026. The exact date would need the WIPO Lex Paris page, which could not be fetched (see section 1). Their `paris_date` is null in `dates_other`. Ethiopia's Paris "X" comes from one read of one table. The same row shows "–" for PCT and WTO, which the PCT page and the Madrid page agree with for PCT. It was not checked against a second Paris source.
3. **Paris accession dates come from the 2019 edition** of pub 423. Membership yes/no comes from the 2026 table. A state that changed after 2019 would show up as a mismatch, and only CPV and ETH (new joiners) differ.
4. **Madrid count.** The page states 117 Contracting Parties and the table has 118 rows. The extra row is Senegal, which has a signature only. So the count is consistent.
5. **PCT date for Mauritius.** The table says 15 March 2023 and the "Recent Accessions" list says December 15, 2022. The list seems to give deposit dates (Cabo Verde: list April 6, 2022, table 6 July 2022). The table's "became bound" date is used.
6. **ARIPO member list is undated.** The heads-of-office page has a © 2026 footer and no date. It agrees with the "22 Member States" count (as of 14 July 2022) and with the 2025 statement that all members except Somalia are Harare parties (21 + Somalia = 22).
7. **OAPI page text has errors.** It prints "Benign" and "Ivory Coast". Identity was confirmed against the Bangui Agreement preamble. "Congo" in OAPI is the Republic of the Congo (COG), confirmed by the preamble.
8. **Same-name traps checked:** Niger (OAPI, PCT 1993) and Nigeria (non-OAPI, PCT 2005) are separate rows everywhere. Sudan (ARIPO, Harare, Madrid 2010) is not South Sudan (in no list). Guinea, Guinea-Bissau and Equatorial Guinea are three separate rows, all OAPI. Congo (COG, OAPI, PCT) is not the DRC (COD, neither). Eswatini is printed as "Eswatini" or "Kingdom of Eswatini" everywhere, never "Swaziland". Cabo Verde is printed "Cabo Verde" everywhere. Tanzania is "United Republic of Tanzania" (WIPO) and "Tanzania" (ARIPO).
9. **Harare = false for non-ARIPO states.** It means the state is not in the 21-state list. It is not null. The Protocol is an ARIPO instrument. See `notes.harare_false_meaning`.

## 5. Files

- `work/anchors/ip_treaties.json` holds `sources`, `countries` (the requested schema), plus `dates_other` (wipo_date, paris_date per ISO3) and `notes`. The two extra top-level keys can be ignored by any consumer that reads only `countries`.
