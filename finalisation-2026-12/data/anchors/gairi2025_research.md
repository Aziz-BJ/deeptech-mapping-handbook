# GAIRI 2025 anchor research (COMPLETE)

Anchor-pass research for the DeepTech mapping clustering work: one comparable index for R16 (DeepTech talent pool), R34 (HPC/AI compute) and R36 (openness to innovation), covering all 54 African countries.

## 1. Index identification

- **Name:** Government AI Readiness Index 2025 ("GAIRI 2025"). The report says (p.5): "This is the 8th edition of the Government AI Readiness Index."
- **Publisher:** Oxford Insights. p.1: "This report was produced by Oxford Insights."; "© 2026 Oxford Insights"; "This work is licensed under a Creative Commons Attribution-ShareAlike 4.0 International License."
- **Version:** p.1: "This version was published in January 2026. It supersedes the report published in December 2025". p.59, footnote 6 (on the December 2025 report): "included incorrect scores and rankings. This report includes updated, validated data."
- **Coverage:** p.5: "In this year's edition, we assess the AI readiness of 195 countries."
- **Structure:** p.5: "69 Indicators across 14 Dimensions within six core Pillars". The six pillars (p.5): Policy Capacity, Governance, AI Infrastructure, Public Sector Adoption, Development and Diffusion, Resilience.
- **Copy used:** mirror on the Korean National Assembly Library server, https://nsp.nanet.go.kr/nsp-data/plan/doc/20260223/202602231041504921.pdf (lead ruling 5). The publisher page https://oxfordinsights.com/ai-readiness/government-ai-readiness-index-2025/ was not fetched: the permission prompt for it went unanswered. Earlier agents (car_A.md, equatorialguinea_A.md) report the official PDF is behind a download form.
- **Full Rankings table:** "Full Rankings and Pillar Scores", pp.59-68. Header as printed (p.59): "Country Rank Policy Capacity AI Infrastructure Governance Public Sector Adoption Development & Diffusion Resilience". Column order in the table differs from the p.5 pillar order (AI Infrastructure comes before Governance).

## 2. Pillar definitions (verbatim, p.10)

Lead-in (p.10): "To what extent can a government harness AI to benefit the public? Each Pillar provides us with an answer." Each definition completes the phrase "To the extent that…". The **first sentence** is in bold; any further sentences follow it. The text was copied in chunks of 100 characters or fewer and joined, keeping the report's curly apostrophes.

| Pillar (table column label) | Definition as printed (p.10) | Other one-line description in the report |
|---|---|---|
| Policy Capacity | **"…the government can design and implement effective AI policies aligned with a clear, national policy vision for how AI benefits the country."** "It must demonstrate clear commitment to this policy by assigning resources to this vision and engaging in international cooperation to address AI’s global nature." | — |
| AI Infrastructure | **"…there is adequate compute capacity and enabling technical infrastructure that the government and other actors can rely on over the long term to develop and use AI."** "There is sufficient, high-quality data for working on a wide range of problems using AI that is accessible and flows securely within and across the border." | — |
| Governance | **"…the government has clear governance principles that it promotes to shape how AI can be developed and adopted while protecting people’s rights and societal interests."** "These principles are promoted through its own public sector practices and structures, supporting their wider implementation, and ensuring an adaptive environment for regulatory compliance with respect to AI." | — |
| Public Sector Adoption | **"…the government’s digital policy encourages testing how AI can help to solve public sector challenges."** "Where AI proves effective, the government scales AI solutions, demonstrating this through its e-government delivery capabilities." | — |
| Development & Diffusion (in text: "Development and Diffusion") | **"…there is a mature AI sector that can meet the needs of local clients and consumers, and can push forward long-term AI innovation backed up by sufficient human capital to meet the demand for wider AI technology diffusion among industry players, researchers, and civil society who work on AI applications in their domains."** | p.24: "'Development and Diffusion' - the Index pillar measuring human capital, sector maturity and technology diffusion" |
| Resilience | **"…the government manages the social, economic, and environmental challenges brought by a societal transition towards widespread AI adoption."** "This includes actively monitoring and preparing for new risks to national safety and security as AI development and diffusion progresses." | p.48 (Pacific section): "This pillar measures how countries are engaging with AI safety and security." |

**Sub-pillars / dimensions:** The report has "69 Indicators across 14 Dimensions" (p.5). The 14 Dimension names and their pillars appear only in Figure 2 (p.9), which is a graphic, so they are not in the extractable text. No dimension definitions or dimension scores are printed. In text, the North America section (p.20) refers to "strong scores in AI sector maturity and AI technology diffusion" as drivers of the D&D pillar, but does not label them as Dimensions.

## 3. Method notes

- **Two independent reads of every row.** Read 1 combined the rows already quoted by earlier phase-2 agents (36 countries, from work/phase2/*_A.md) with one targeted fetch for the other 18. Read 2 copied every row on each page of the Full Rankings table, pp.59-68, two pages per fetch. **All 54 African rows agree character-for-character between the two reads.** The page row counts (17, 21, 20, 21, 21, 21, 21, 21, 21, 11) sum to 195, which matches "195 countries" (p.5). The full page-by-page country list is kept in section 6.
- **Cross-checks against the report's own text.** p.51 says South Africa, Mauritius, Kenya and Nigeria rank "65th, 67th, 68th and 70th on the global AI Readiness Index", which matches the table. p.51 also says "Eight other countries on the continent made it into the top 100 globally". The table gives exactly eight more Sub-Saharan countries in the top 100: Rwanda 74, Ghana 78, Zambia 82, Benin 90, Ethiopia 91, Tanzania 93, Côte D'Ivoire 95, Senegal 96. p.15 says "Tanzania (moving into the global top 100)", which matches rank 93.
- **Overall score: not printed.** The table prints only Rank and the six pillar scores. No overall Index score is printed for any African country anywhere in the report: I checked the MENA section (pp.38-41) and the Sub-Saharan Africa section (pp.50-53). Overall scores appear only for a few non-African countries in regional text (p.19: the United States has "an overall AI readiness score of 88.36"). The overall score is **not** the simple mean of the pillars: the US pillar mean is 87.68 against the printed 88.36. So it cannot be rebuilt from the table, and it is `null` in the JSON. **Rank (of 195) is the only overall measure available.** Footnote 6: "The full dataset can be downloaded on our webpage." (no URL printed). That dataset, from the publisher's page, would be needed for overall scores or dimension scores.
- **Version trap.** The report says (p.1): "This version was published in January 2026. It supersedes the report published in December 2025". Footnote 6 (p.59): "Please note that an earlier publication of the Government AI Readiness Index 2025 in December 2025 included incorrect scores and rankings. This report includes updated, validated data." Press coverage of the December release gives different ranks (e.g. Egypt "51st", Nigeria "72nd"); in this table they are 52 and 70. **Use only the January 2026 figures.** Do not mix in press figures.
- **Regional context (as printed).** Sub-Saharan Africa, p.50: "Global rank: 9th", "Average score: 29.12". MENA, p.38: "Global rank: 5th", "Average score: 45.51". The report does not publish a full list of countries per region.
- **Same-name traps checked.** "Niger" (184) and "Nigeria" (70) are separate rows on p.65. "Sudan" (186, p.67) and "South Sudan" (194, p.66) are separate. "Guinea" (183), "Guinea Bissau" (195, no hyphen) and "Equatorial Guinea" (187) are separate, as is "Papua New Guinea" (135, not African). "Congo" (178, p.61) is the Republic of the Congo. "Democratic Republic of the Congo" (144, p.61) is the DRC. "Democratic People's Republic of Korea" (p.61) is not African. Printed names that differ from project names: "Côte D'Ivoire", "Gambia (Republic of The)", "United Republic of Tanzania", "Sao Tome and Principe" (no accents), "Guinea Bissau", "Cabo Verde", "Eswatini".
- **Access.** Bash egress to nsp.nanet.go.kr and oxfordinsights.com is blocked by proxy policy (403), so the PDF could not be downloaded or parsed locally. All reads went through WebFetch, which returns a small model's verbatim copy, hence the two-read design. The publisher page was not fetched: its permission prompt went unanswered. The mirror was fetched after a WebSearch returned its URL.
- **Scale.** Pillar scores are 0-100 as printed, to 2 decimals. Some pillar values are exactly 0.00 or 100.00 (e.g. Policy Capacity 0.00 for 8 African countries: Chad, Equatorial Guinea, Eritrea, Madagascar, Niger, Sao Tome and Principe, South Sudan, Sudan; Eritrea Public Sector Adoption 0.00; Egypt Policy Capacity 100.00).


## 54-country table

Source for every row: GAIRI 2025 Full Rankings and Pillar Scores (mirror URL above). Rank is out of 195. Overall = n/p means no overall score is printed (see section 3). Pillar columns follow the table's printed order. Check = both independent reads matched character-for-character.

| ISO3 | Country (project) | Rank /195 | Overall | Policy Capacity | AI Infrastructure | Governance | Public Sector Adoption | Development & Diffusion | Resilience | Page | Row as printed | Check |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| MAR | Morocco | 86 | n/p | 23.00 | 48.12 | 78.75 | 34.90 | 30.81 | 39.78 | p.64 | `Morocco 86 23.00 48.12 78.75 34.90 30.81 39.78` | 2 reads agree |
| ZAF | South Africa | 65 | n/p | 43.00 | 60.05 | 76.58 | 64.93 | 37.28 | 40.81 | p.66 | `South Africa 65 43.00 60.05 76.58 64.93 37.28 40.81` | 2 reads agree |
| EGY | Egypt | 52 | n/p | 100.00 | 47.71 | 67.50 | 60.07 | 47.68 | 61.14 | p.61 | `Egypt 52 100.00 47.71 67.50 60.07 47.68 61.14` | 2 reads agree |
| KEN | Kenya | 68 | n/p | 69.00 | 39.17 | 70.63 | 62.14 | 35.48 | 70.74 | p.63 | `Kenya 68 69.00 39.17 70.63 62.14 35.48 70.74` | 2 reads agree |
| NGA | Nigeria | 70 | n/p | 80.50 | 39.10 | 78.13 | 47.46 | 39.45 | 42.66 | p.65 | `Nigeria 70 80.50 39.10 78.13 47.46 39.45 42.66` | 2 reads agree |
| SEN | Senegal | 96 | n/p | 61.00 | 37.03 | 63.38 | 28.47 | 31.39 | 36.54 | p.66 | `Senegal 96 61.00 37.03 63.38 28.47 31.39 36.54` | 2 reads agree |
| CIV | Côte d’Ivoire | 95 | n/p | 57.50 | 41.21 | 60.63 | 19.02 | 27.94 | 57.53 | p.61 | `Côte D'Ivoire 95 57.50 41.21 60.63 19.02 27.94 57.53` | 2 reads agree |
| GHA | Ghana | 78 | n/p | 53.50 | 46.12 | 66.25 | 53.35 | 33.68 | 41.81 | p.62 | `Ghana 78 53.50 46.12 66.25 53.35 33.68 41.81` | 2 reads agree |
| TUN | Tunisia | 88 | n/p | 19.50 | 43.61 | 59.00 | 51.19 | 36.68 | 36.76 | p.67 | `Tunisia 88 19.50 43.61 59.00 51.19 36.68 36.76` | 2 reads agree |
| DZA | Algeria | 89 | n/p | 65.50 | 43.12 | 59.00 | 26.42 | 33.86 | 34.44 | p.59 | `Algeria 89 65.50 43.12 59.00 26.42 33.86 34.44` | 2 reads agree |
| SOM | Somalia | 164 | n/p | 15.00 | 25.10 | 25.29 | 11.21 | 22.33 | 29.85 | p.66 | `Somalia 164 15.00 25.10 25.29 11.21 22.33 29.85` | 2 reads agree |
| RWA | Rwanda | 74 | n/p | 73.00 | 33.92 | 78.75 | 53.62 | 29.36 | 55.62 | p.66 | `Rwanda 74 73.00 33.92 78.75 53.62 29.36 55.62` | 2 reads agree |
| ETH | Ethiopia | 91 | n/p | 49.50 | 28.45 | 54.88 | 44.65 | 38.70 | 49.09 | p.62 | `Ethiopia 91 49.50 28.45 54.88 44.65 38.70 49.09` | 2 reads agree |
| UGA | Uganda | 113 | n/p | 12.00 | 33.92 | 45.75 | 70.84 | 20.91 | 33.65 | p.67 | `Uganda 113 12.00 33.92 45.75 70.84 20.91 33.65` | 2 reads agree |
| MUS | Mauritius | 67 | n/p | 65.50 | 48.72 | 72.50 | 65.63 | 38.52 | 36.76 | p.64 | `Mauritius 67 65.50 48.72 72.50 65.63 38.52 36.76` | 2 reads agree |
| TZA | Tanzania | 93 | n/p | 15.50 | 34.68 | 66.25 | 69.24 | 29.23 | 35.98 | p.68 | `United Republic of Tanzania 93 15.50 34.68 66.25 69.24 29.23 35.98` | 2 reads agree |
| NAM | Namibia | 110 | n/p | 19.50 | 34.85 | 52.88 | 44.80 | 28.21 | 47.15 | p.64 | `Namibia 110 19.50 34.85 52.88 44.80 28.21 47.15` | 2 reads agree |
| ZMB | Zambia | 82 | n/p | 53.50 | 35.25 | 61.25 | 53.49 | 30.08 | 50.11 | p.68 | `Zambia 82 53.50 35.25 61.25 53.49 30.08 50.11` | 2 reads agree |
| ZWE | Zimbabwe | 126 | n/p | 12.00 | 29.37 | 53.00 | 27.63 | 23.00 | 31.45 | p.68 | `Zimbabwe 126 12.00 29.37 53.00 27.63 23.00 31.45` | 2 reads agree |
| BWA | Botswana | 109 | n/p | 19.50 | 40.13 | 60.63 | 39.11 | 27.83 | 32.04 | p.60 | `Botswana 109 19.50 40.13 60.63 39.11 27.83 32.04` | 2 reads agree |
| CMR | Cameroon | 116 | n/p | 34.50 | 34.92 | 53.75 | 22.49 | 29.23 | 39.93 | p.60 | `Cameroon 116 34.50 34.92 53.75 22.49 29.23 39.93` | 2 reads agree |
| MWI | Malawi | 149 | n/p | 23.00 | 28.70 | 37.88 | 5.78 | 18.57 | 35.60 | p.64 | `Malawi 149 23.00 28.70 37.88 5.78 18.57 35.60` | 2 reads agree |
| COD | Democratic Republic of the Cong | 144 | n/p | 23.00 | 19.98 | 46.75 | 17.58 | 23.45 | 28.09 | p.61 | `Democratic Republic of the Congo 144 23.00 19.98 46.75 17.58 23.45 28.09` | 2 reads agree |
| MOZ | Mozambique | 161 | n/p | 8.00 | 29.21 | 30.79 | 21.20 | 11.46 | 35.42 | p.64 | `Mozambique 161 8.00 29.21 30.79 21.20 11.46 35.42` | 2 reads agree |
| MDG | Madagascar | 168 | n/p | 0.00 | 27.37 | 30.16 | 30.87 | 11.93 | 19.54 | p.64 | `Madagascar 168 0.00 27.37 30.16 30.87 11.93 19.54` | 2 reads agree |
| BEN | Benin | 90 | n/p | 61.00 | 26.99 | 61.25 | 63.05 | 26.89 | 34.90 | p.60 | `Benin 90 61.00 26.99 61.25 63.05 26.89 34.90` | 2 reads agree |
| TGO | Togo | 124 | n/p | 16.00 | 32.13 | 55.00 | 41.04 | 12.04 | 35.37 | p.67 | `Togo 124 16.00 32.13 55.00 41.04 12.04 35.37` | 2 reads agree |
| BFA | Burkina Faso | 127 | n/p | 23.00 | 23.39 | 48.13 | 48.35 | 15.03 | 30.78 | p.60 | `Burkina Faso 127 23.00 23.39 48.13 48.35 15.03 30.78` | 2 reads agree |
| MLI | Mali | 152 | n/p | 4.00 | 29.54 | 38.00 | 26.67 | 18.12 | 17.64 | p.64 | `Mali 152 4.00 29.54 38.00 26.67 18.12 17.64` | 2 reads agree |
| NER | Niger | 184 | n/p | 0.00 | 18.43 | 38.92 | 16.35 | 9.19 | 22.46 | p.65 | `Niger 184 0.00 18.43 38.92 16.35 9.19 22.46` | 2 reads agree |
| CPV | Cabo Verde | 122 | n/p | 15.50 | 35.00 | 35.49 | 66.55 | 11.59 | 36.58 | p.60 | `Cabo Verde 122 15.50 35.00 35.49 66.55 11.59 36.58` | 2 reads agree |
| SYC | Seychelles | 140 | n/p | 8.00 | 43.75 | 39.66 | 26.98 | 11.77 | 25.67 | p.66 | `Seychelles 140 8.00 43.75 39.66 26.98 11.77 25.67` | 2 reads agree |
| LBY | Libya | 134 | n/p | 39.00 | 43.80 | 24.88 | 2.09 | 18.88 | 47.61 | p.63 | `Libya 134 39.00 43.80 24.88 2.09 18.88 47.61` | 2 reads agree |
| SDN | Sudan | 186 | n/p | 0.00 | 24.50 | 17.36 | 14.55 | 11.97 | 23.02 | p.67 | `Sudan 186 0.00 24.50 17.36 14.55 11.97 23.02` | 2 reads agree |
| AGO | Angola | 141 | n/p | 15.50 | 30.77 | 53.03 | 29.51 | 14.14 | 19.35 | p.59 | `Angola 141 15.50 30.77 53.03 29.51 14.14 19.35` | 2 reads agree |
| GAB | Gabon | 133 | n/p | 16.00 | 35.19 | 51.25 | 16.48 | 20.37 | 27.58 | p.62 | `Gabon 133 16.00 35.19 51.25 16.48 20.37 27.58` | 2 reads agree |
| COG | Republic of the Congo | 178 | n/p | 12.00 | 22.41 | 31.49 | 3.89 | 17.80 | 20.39 | p.61 | `Congo 178 12.00 22.41 31.49 3.89 17.80 20.39` | 2 reads agree |
| SLE | Sierra Leone | 175 | n/p | 27.50 | 25.64 | 15.92 | 15.28 | 10.91 | 31.16 | p.66 | `Sierra Leone 175 27.50 25.64 15.92 15.28 10.91 31.16` | 2 reads agree |
| LBR | Liberia | 189 | n/p | 8.00 | 27.05 | 3.50 | 24.92 | 9.77 | 13.85 | p.63 | `Liberia 189 8.00 27.05 3.50 24.92 9.77 13.85` | 2 reads agree |
| GMB | Gambia | 153 | n/p | 15.50 | 32.99 | 37.79 | 15.32 | 10.31 | 33.01 | p.62 | `Gambia (Republic of The) 153 15.50 32.99 37.79 15.32 10.31 33.01` | 2 reads agree |
| GIN | Guinea | 183 | n/p | 4.00 | 28.91 | 20.63 | 6.01 | 11.63 | 32.79 | p.62 | `Guinea 183 4.00 28.91 20.63 6.01 11.63 32.79` | 2 reads agree |
| MRT | Mauritania | 138 | n/p | 34.50 | 28.63 | 40.53 | 30.05 | 16.00 | 23.85 | p.64 | `Mauritania 138 34.50 28.63 40.53 30.05 16.00 23.85` | 2 reads agree |
| BDI | Burundi | 185 | n/p | 11.50 | 16.63 | 11.63 | 36.43 | 12.19 | 16.62 | p.60 | `Burundi 185 11.50 16.63 11.63 36.43 12.19 16.62` | 2 reads agree |
| DJI | Djibouti | 148 | n/p | 11.50 | 37.67 | 12.26 | 26.80 | 22.81 | 23.89 | p.61 | `Djibouti 148 11.50 37.67 12.26 26.80 22.81 23.89` | 2 reads agree |
| COM | Comoros | 171 | n/p | 7.50 | 31.82 | 10.24 | 34.47 | 10.01 | 27.53 | p.60 | `Comoros 171 7.50 31.82 10.24 34.47 10.01 27.53` | 2 reads agree |
| ERI | Eritrea | 193 | n/p | 0.00 | 25.35 | 6.67 | 0.00 | 15.96 | 13.69 | p.61 | `Eritrea 193 0.00 25.35 6.67 0.00 15.96 13.69` | 2 reads agree |
| SSD | South Sudan | 194 | n/p | 0.00 | 24.39 | 4.63 | 1.88 | 11.43 | 22.73 | p.66 | `South Sudan 194 0.00 24.39 4.63 1.88 11.43 22.73` | 2 reads agree |
| TCD | Chad | 182 | n/p | 0.00 | 20.51 | 48.67 | 4.53 | 10.10 | 26.76 | p.60 | `Chad 182 0.00 20.51 48.67 4.53 10.10 26.76` | 2 reads agree |
| CAF | Central African Republic | 192 | n/p | 11.50 | 22.64 | 2.25 | 13.91 | 9.56 | 11.77 | p.60 | `Central African Republic 192 11.50 22.64 2.25 13.91 9.56 11.77` | 2 reads agree |
| GNQ | Equatorial Guinea | 187 | n/p | 0.00 | 28.09 | 18.86 | 2.85 | 12.67 | 27.29 | p.61 | `Equatorial Guinea 187 0.00 28.09 18.86 2.85 12.67 27.29` | 2 reads agree |
| STP | São Tomé and Príncipe | 180 | n/p | 0.00 | 29.52 | 27.86 | 15.63 | 10.03 | 19.58 | p.66 | `Sao Tome and Principe 180 0.00 29.52 27.86 15.63 10.03 19.58` | 2 reads agree |
| GNB | Guinea-Bissau | 195 | n/p | 4.00 | 23.24 | 10.11 | 2.02 | 10.50 | 14.66 | p.62 | `Guinea Bissau 195 4.00 23.24 10.11 2.02 10.50 14.66` | 2 reads agree |
| SWZ | Eswatini | 137 | n/p | 16.00 | 35.45 | 42.99 | 34.88 | 10.61 | 29.06 | p.61 | `Eswatini 137 16.00 35.45 42.99 34.88 10.61 29.06` | 2 reads agree |
| LSO | Lesotho | 131 | n/p | 34.50 | 28.79 | 38.79 | 36.83 | 17.59 | 25.63 | p.63 | `Lesotho 131 34.50 28.79 38.79 36.83 17.59 25.63` | 2 reads agree |

## 4. Notes for the lead on mapping pillars to rows (observations only, not rulings)

- **R16 (DeepTech talent pool):** Development & Diffusion is the only pillar that names human capital ("backed up by sufficient human capital"; p.24 "measuring human capital, sector maturity and technology diffusion"). It mixes talent with sector maturity and diffusion, so it is not a pure talent measure. Earlier agents (Côte d'Ivoire, Comoros) flagged the same caveat. Range across the 54: 9.19 (Niger) to 47.68 (Egypt).
- **R34 (HPC/AI compute):** AI Infrastructure is the direct match ("adequate compute capacity and enabling technical infrastructure"), but its second sentence also covers data availability and cross-border data flows. Range: 16.63 (Burundi) to 60.05 (South Africa).
- **R36 (openness to innovation):** no single pillar is defined as openness. Candidates are overall rank of 195 (the only overall measure printed), Governance ("adaptive environment for regulatory compliance") and Public Sector Adoption ("encourages testing how AI can help to solve public sector challenges"). Earlier agents used the overall rank for R36. Rank range: 52 (Egypt) to 195 (Guinea Bissau, last of all 195).
- The table puts Policy Capacity in increments of 0.5 for most countries, and Governance takes repeated values (e.g. 78.75 for both Morocco and Rwanda; 66.25 for both Ghana and Tanzania; 60.63 for both Côte D'Ivoire and Botswana). These repeats were checked in both reads and are as printed.

## 5. Doubts and limits

1. **No overall score** exists for any African country in this report (see section 3). If the lead needs a continuous overall value, it has to come from the publisher's downloadable dataset (footnote 6), which this session could not reach.
2. **Mirror only.** The publisher's own copy was not reached: the permission prompt went unanswered, and earlier agents report the official PDF is behind a download form. The mirror carries the publisher's own version line (January 2026), licence and "© 2026 Oxford Insights", and its rows match p.51's narrative ranks. I have no reason to think it is altered, but it was not compared with the publisher's file.
3. **Verbatim via a summarising fetch.** Both reads came through WebFetch's model rather than local PDF text extraction (the PDF download was blocked). The risk is reduced, but not removed, by two independent reads agreeing on all 54 rows, plus the narrative cross-checks.
4. **Dimension (sub-pillar) names** were not obtainable as text (Figure 2, p.9, graphic only).
5. **Page numbers** are the page numbers the fetch tool reported for the Full Rankings section (pp.59-68). They agree with earlier agents' citations (Burkina Faso p.60, Seychelles p.66, header p.59).

## 6. Coverage evidence: all 195 rows by page (read 2)

All 54 African countries are covered. None is missing.

- p.59: Afghanistan, Albania, Algeria, Andorra, Angola, Antigua and Barbuda, Argentina, Armenia, Australia, Austria, Azerbaijan, Bahamas, Bahrain, Bangladesh, Barbados, Belarus, Belgium (17 rows)
- p.60: Belize, Benin, Bhutan, Bolivia (Plurinational State of), Bosnia and Herzegovina, Botswana, Brazil, Brunei Darussalam, Bulgaria, Burkina Faso, Burundi, Cabo Verde, Cambodia, Cameroon, Canada, Central African Republic, Chad, Chile, China, Colombia, Comoros (21 rows)
- p.61: Congo, Costa Rica, Côte D'Ivoire, Croatia, Cuba, Cyprus, Czechia, Democratic People's Republic of Korea, Democratic Republic of the Congo, Denmark, Djibouti, Dominica, Dominican Republic, Ecuador, Egypt, El Salvador, Equatorial Guinea, Eritrea, Estonia, Eswatini (20 rows)
- p.62: Ethiopia, Fiji, Finland, France, Gabon, Gambia (Republic of The), Georgia, Germany, Ghana, Greece, Grenada, Guatemala, Guinea, Guinea Bissau, Guyana, Haiti, Honduras, Hungary, Iceland, India, Indonesia (21 rows)
- p.63: Iran (Islamic Republic of), Iraq, Ireland, Israel, Italy, Jamaica, Japan, Jordan, Kazakhstan, Kenya, Kiribati, Kuwait, Kyrgyzstan, Lao People's Democratic Republic, Latvia, Lebanon, Lesotho, Liberia, Libya, Liechtenstein, Lithuania (21 rows)
- p.64: Luxembourg, Madagascar, Malawi, Malaysia, Maldives, Mali, Malta, Marshall Islands, Mauritania, Mauritius, Mexico, Micronesia (Federated States of), Monaco, Mongolia, Montenegro, Morocco, Mozambique, Myanmar, Namibia, Nauru, Nepal (21 rows)
- p.65: Netherlands, New Zealand, Nicaragua, Niger, Nigeria, North Macedonia, Norway, Oman, Pakistan, Palau, Panama, Papua New Guinea, Paraguay, Peru, Philippines, Poland, Portugal, Qatar, Republic of Korea, Republic of Moldova, Romania (21 rows)
- p.66: Russian Federation, Rwanda, Saint Kitts and Nevis, Saint Lucia, Saint Vincent and the Grenadines, Samoa, San Marino, Sao Tome and Principe, Saudi Arabia, Senegal, Serbia, Seychelles, Sierra Leone, Singapore, Slovakia, Slovenia, Solomon Islands, Somalia, South Africa, South Sudan, Spain (21 rows)
- p.67: Sri Lanka, State of Palestine, Sudan, Suriname, Sweden, Switzerland, Syrian Arab Republic, Taiwan, Tajikistan, Thailand, Timor-Leste, Togo, Tonga, Trinidad and Tobago, Tunisia, Türkiye, Turkmenistan, Tuvalu, Uganda, Ukraine, United Arab Emirates (21 rows)
- p.68: United Kingdom of Great Britain and Northern Ireland, United Republic of Tanzania, United States of America, Uruguay, Uzbekistan, Vanuatu, Venezuela, Bolivarian Republic of, Viet Nam, Yemen, Zambia, Zimbabwe (11 rows)

## 7. Source log

- WebFetch refused (permission prompt unanswered; not retried): https://oxfordinsights.com/ai-readiness/government-ai-readiness-index-2025/
- WebFetch refused once (permission prompt unanswered), then fetched successfully after WebSearch returned the URL: https://nsp.nanet.go.kr/nsp-data/plan/doc/20260223/202602231041504921.pdf
- WebSearch (1 of 6 used): "Government AI Readiness Index 2025" Oxford Insights full rankings Africa pillar scores. It returned the mirror plus press items on the December 2025 release (egypttoday.com "Egypt tops Africa ... ranks 51st globally"; guardian.ng "Nigeria ranks 72nd in AI readiness as Egypt leads region"). Those ranks come from the superseded edition.
- Mirror fetches: F1 front matter, F2 18 targeted rows, F3-F7 pages 59-68 (all rows), F8 regional sections and overall scores, F9 p.10 definitions in chunks, F10 dimensions, footnote 6 and regions.
- Bash curl to both hosts: proxy 403 (policy). Not routed around.
