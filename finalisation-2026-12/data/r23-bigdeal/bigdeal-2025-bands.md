# Africa: The Big Deal — 2025 funding map, country bands (read 1 Dec 2026)

Source page: https://thebigdeal.substack.com/p/2025ir2 ("2025 IN REVIEW - Mapping the money").
Map image: https://substack-post-media.s3.amazonaws.com/public/images/19820052-fa99-44a2-b6fd-268c1d87e879_3000x3313.png (3000×3313).
Page text: "An additional 8 markets attracted between $1m and $10m in funding, and another 6
saw some minimal deal activity. In 26 country though, we were not able to identify any
deal above $100k." Map legend: Big Four · Over $100m · $10m to $100m · $1m to $10m ·
$100k to $1m · No deal activity above $100k. Method note: "Equity, debt, grant deals
(exc. exits); $100k+ deals".

## Method (orchestrator, built-in browser)
1. Loaded the full-resolution map, drew it to a canvas and counted pixel colours. Six fill
   colours exist: grey 217,217,217 (no deal ≥ $100k); 218,227,243 ($100k–$1m);
   143,170,220 ($1m–$10m); 68,114,196 ($10m–$100m); 32,56,100 (> $100m); 255,192,0 (Big Four).
2. Flood-filled connected regions of each colour; recorded area and centroid.
3. Fitted an affine pixel → (lon, lat) transform on the 13 countries the legend names
   (max error 1.4° lon / 0.5° lat), and matched every region's centroid to the nearest
   country centroid. Small islands and The Gambia were confirmed by pixel sampling and
   by eye at full resolution.
4. Consistency check: group sizes match the text exactly — 4 + 2 + 8 + 8 + 6 + 26 = 54.
   Non-country shapes ignored: Western Sahara (drawn with Morocco), Cabinda (drawn grey,
   part of Angola), Réunion (grey, French). Eritrea is mostly under the logo banner; its
   visible south-east tip is grey and the count requires it.

## Bands
- **Big Four:** Kenya $984m · Egypt $614m · South Africa $599m · Nigeria $343m
- **Over $100m:** Senegal $157m · Benin $100m
- **$10m–$100m:** Morocco $58m · Ghana $56m · Tunisia $37m · Togo $31m · Côte d'Ivoire $28m · Rwanda $25m · Uganda $22m · Mali $18m
- **$1m–$10m (8):** Algeria · Guinea · Ethiopia · Cameroon · Gabon · Tanzania · Angola · Zimbabwe
- **$100k–$1m (6):** Libya · DRC · Malawi · Zambia · Mauritius · Seychelles (Seychelles by elimination; islands too small to read)
- **No deal above $100k (26):** Mauritania · Niger · Chad · Sudan · Eritrea · Djibouti · Somalia · South Sudan · CAR · Burkina Faso · The Gambia · Guinea-Bissau · Sierra Leone · Liberia · Cabo Verde · Equatorial Guinea · São Tomé and Príncipe · Republic of the Congo · Burundi · Comoros · Madagascar · Mozambique · Namibia · Botswana · Eswatini · Lesotho

Region data and the fit script: `work/bigdeal/match.py`.

## Independent check (separate agent, 1 Dec 2026)
Agrees on 53 of 54 countries. Disagreement: Seychelles — read as grey by the
independent check (neutral-grey island pixels), as $100k–$1m by this read (elimination
against the text's "6"). If Seychelles is grey, the map shows 27 grey vs the text's 26,
an inconsistency within the source. Decision: the 26 countries both reads place in grey
→ ABSENT `None above US$100k (2025)`; Seychelles R23 left NOT-FOUND (conflict noted).
The $100k–$1m swatch colour (180,199,231) differs from the map fill (218,227,243); the
fill is the only remaining colour, so the band assignment is by elimination.
