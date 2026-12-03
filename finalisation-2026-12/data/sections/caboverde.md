## Finalisation pass (Dec 2026)

Rows of the Cabo Verde tab changed in the Dec 2026 finalisation pass: 5 (3 from Phase 1 numeric harmonisation, one source and reference year for all 54 countries; 2 from Phase 2 country gap-closing with an independent cross-check). Statuses: VERIFIED (value passed the cross-check), ABSENT (a source states it does not exist), NO-SERIES (the designated international series is empty for every year), NOT-FOUND (full search list run, nothing verifiable).

| Row | Status | Finding | Note | Source URL | Quote |
|---|---|---|---|---|---|
| R9 Researchers per million inhabitants (P1) | VERIFIED | 125 researchers per million (2014) | Latest available; 49 in 2011; GII 2025 n/a | https://api.worldbank.org/v2/country/CPV/indicator/SP.POP.SCIE.RD.P6?format=json&mrv=15 | CPV\|2014\|124.92558; 2011\|48.91143; UIS 2016+: none; GII 2025 2.3.1 n/a |
| R13 Annual STEM graduates (P1) | VERIFIED | STEM 16.1% of tertiary graduates (2018) | Share, not headcount; matches GII 2025 (16.1%, 2018) | https://api.uis.unesco.org/api/public/data/indicators?indicator=FOSGP.5T8.F500600700&geoUnit=CPV&indicatorMetadata=false&version=20261110-392b682a | CPV\|2018\|16.12676 |
| R14 Annual PhD graduates (P2) | VERIFIED | 11 doctoral graduates nationally (2021/22) | Latest available; all fields; doctoral cycles listed only in non-STEM areas | https://esct.cplp.org/media/5ojlpoqe/estudo-final-ares_cplp-24-10-2024-1.pdf | CPLP final study (executing entity ARES Cabo Verde; file dated 24-10-2024), section C. Cabo-Verde, Tabela 47 "Número de diplomados" (pp.93–94), 2021/22 column: "1. Total nacional … 1.146"; Licenciaturas 1.037; Mestrados 80; Mestrados Integrados 18; "Doutoramento S/I S/I S/I S/I S/I S/I S/I S/I S/I S/I 11"; "Fonte: Dados recolhidos pelo ponto focal de Cabo Verde." Check: 1,037 + 80 + 18 + 11 = 1,146. Tabela 44: doctoral cycles only in Ciências Sociais, Jornalismo e Informação (2), Gestão, Administração e Direito (2), Serviços (2); all other areas 0. Tabela 46: 36 doctoral students enrolled (2021/22). |
| R23 Total annual startup funding (P2) | ABSENT | None above US$100k (2025) | Big Deal 2025 map: no deal of US$100k or more | https://thebigdeal.substack.com/p/2025ir2 | Map legend 'No deal activity above $100k' (country shown grey; read twice independently, 1 Dec 2026). Text: 'In 26 country though, we were not able to identify any deal above $100k' |
| R37 Ease of doing business (P1) | VERIFIED | WGI regulatory quality score 0.01 (2025) | B-READY 2025: regulatory framework 63.7, public services 34.5, operational efficiency 56.6 | https://api.worldbank.org/v2/country/CPV/indicator/GOV_WGI_RQ.EST?source=3&format=json&mrv=5 | CPV\|2025\|0.0080803; IC.BRE.P1.RF 2025\|63.7101899450858; IC.BRE.P2.PS 2025\|34.5439321789322; IC.BRE.P3.OE 2025\|56.5516311132933 |

### Table 3 lines changed

- **R103 (gaps)**: 'with no PhD graduate output reported' is contradicted by R14 (11 doctoral graduates nationally, 2021/22, CPLP/ARES final study).
  - Was: R&D is minimal: GERD last measured at 0.07% of GDP (2011), c. 125 researchers per million (2014), about 18 indexed articles and 1-2 resident patents a year, with no PhD graduate output reported. Emigration pressure is strong (64.6% of youth intend to leave) and private VC is negligible, with no exits.
  - Now: R&D is minimal: GERD last measured at 0.07% of GDP (2011), c. 125 researchers per million (2014), about 18 indexed articles and 1-2 resident patents a year, and 11 doctoral graduates nationally (2021/22, all fields). Emigration pressure is strong (64.6% of youth intend to leave) and private VC is negligible, with no exits.
- **R105 (ecosystem model)**: 'Tracxn: c. US$28M cumulative across 20 startups' rests on Tracxn (a banned source) and was the old R23 cell; R23 is now ABSENT (no deal of US$100k or more in 2025, Big Deal).
  - Was: State- and donor-led: Cabo Verde Digital grants (c. 100 startups), Pró-Capital and the AfDB-financed €24M Fundo Morabeza, with TechPark CV (AfDB c. €31.6M plus €14M) and the ZEET 2.5% corporate tax regime as infrastructure. Private capital is thin (Tracxn: c. US$28M cumulative across 20 startups; Dealroom $0 VC).
  - Now: State- and donor-led: Cabo Verde Digital grants (c. 100 startups), Pró-Capital and the AfDB-financed €24M Fundo Morabeza, with TechPark CV (AfDB c. €31.6M plus €14M) and the ZEET 2.5% corporate tax regime as infrastructure. Private capital is thin (no 2025 deal of US$100k or more per Big Deal; Dealroom $0 VC).
- Unchanged: R101, R102, R104, R106, R107 (no contradiction with the verified values).

### Notes

- Cabo Verde's only Phase 2 research row was R14 (wave-7 mop-up); R23 was set centrally from the Big Deal 2025 map.
- R14 covers all fields; the CPLP study lists doctoral cycles only in social sciences, business and law, and services. The old cell's '9 doctoral programmes (2020/21)' came from the preliminary study; the final study lists 6 doctoral cycles (2 public, 4 private).
