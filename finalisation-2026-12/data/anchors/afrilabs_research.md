# AfriLabs member hubs per country (R33 anchor) - PARTIAL

**Status: PARTIAL - 3 of 54 countries read (Nigeria 127, Côte d'Ivoire 4, South Sudan 3; total 134). 51 countries are null.**
The reason is access, not missing data. WebFetch accepts only URLs that a search returned or a fetched page linked to. AfriLabs' per-country pages (`/hub_country/<slug>/`) are not linked from any AfriLabs page I read, and the 4 allowed searches returned only 3 of them. Direct fetches of other country URLs (Morocco, Egypt, Kenya) were refused with PROVENANCE_REQUIRED: "The user did not answer an earlier permission request in time, so the request for this URL was not sent to them." `curl` from Bash is blocked by the egress proxy (CONNECT 403, a policy denial, so not retried).

Read date: 2026-12-03.

## Method

1. Source: AfriLabs' own site. Its per-country listing is the WordPress taxonomy archive "Hub Country: <country>" at `https://www.afrilabs.com/hub_country/<slug>/`. It lists 10 hubs per page, with "Next ->" links to `/page/N/`. It has no count line and no date. The members directory (`https://www.afrilabs.com/members/`) has heading "Meet Our 500+ Hub Members" and 25 pages of 21 cards. Its filter offers only regions (All, Central Africa, Eastern Africa, France, Northern Africa, Southern Africa, United States of America, Western Africa), with no per-country view and no country on the cards. The hub archive (`/hub/page/N/`, "Page 26 of 53") shows no countries. Region pages (`/hub_region/southern-africa/`) show no countries. Single hub pages (e.g. `/hub/konetahub/`) do not link to their country.
2. Count = number of hub entries on the country page, summed over all pagination pages.
3. Read via WebFetch. A small model reads each page and reports names and counts, so the "verbatim" excerpts are its quotes, not raw HTML. Nigeria pages 2-12 were read only as "10 hub entries" plus "Page X of 13". Page 1 and page 13 hub names were listed.
4. Searches used: 4 of 4. (a) "AfriLabs member hubs by country hub_country" returned news only. (b) "afrilabs.com hub_country Archives..." returned Nigeria and South Sudan. (c) A multi-country query returned none. (d) An extended query returned Côte d'Ivoire, South Sudan and 2 region pages.
5. Process note: I sent Nigeria page 3 and page 4 at the same time, which broke the one-at-a-time rule. Page 4 was refused because the page 3 result that would have made it reachable had not come back yet. I retried it once after page 3 returned, and the retry succeeded. This is within the brief's "one retry" rule, although the tool's message said not to retry.

## 54-country table

| # | Country | ISO3 | AfriLabs hubs (n) | URL | Date read | Evidence / excerpt |
|---|---|---|---|---|---|---|
| 1 | Morocco | MAR | null | https://www.afrilabs.com/hub_country/morocco/ | 2026-12-03 | Blocked: WebFetch PROVENANCE_REQUIRED (not retried) |
| 2 | South Africa | ZAF | null | - | - | Not read: no reachable hub_country URL (not linked on site, not in search results) |
| 3 | Egypt | EGY | null | https://www.afrilabs.com/hub_country/egypt/ | 2026-12-03 | Blocked: WebFetch PROVENANCE_REQUIRED (not retried) |
| 4 | Kenya | KEN | null | https://www.afrilabs.com/hub_country/kenya/ | 2026-12-03 | Blocked: WebFetch PROVENANCE_REQUIRED (not retried) |
| 5 | Nigeria | NGA | 127 | https://www.afrilabs.com/hub_country/nigeria/ | 2026-12-03 | H1 'Hub Country: Nigeria'; 13 pages ('Page 2 of 13' ... 'Page 13 of 13'); pages 1-12 list 10 hubs each; p1: NASENI Innovation Hub, Climate Emerge Innovation Development (CEID) Hub, The Incubator Hub, AlphaZone Tech Hub, The Hive Incubator, Collective Lab (Affiliate to Nile University of Nigeria), She Leads Africa, CIATECH Africa, Ice Hub, Innovia Labs; p13 (7): Wennovation Hub, TVC Labs, Founders Hub, Aiivon Innovation Hub, Uplift Nigeria, Innovation Growth Hub, Roothub. 12x10+7 = 127. |
| 6 | Senegal | SEN | null | - | - | Not read: no reachable hub_country URL (not linked on site, not in search results) |
| 7 | Côte d’Ivoire | CIV | 4 | https://www.afrilabs.com/hub_country/cote-divoire/ | 2026-12-03 | H1 'Hub Country: Côte d’Ivoire'; no pagination; hubs: Fondation BantuHub, Adei Technology Hub, Impact Hub Abidjan, OVillage |
| 8 | Ghana | GHA | null | - | - | Not read: no reachable hub_country URL (not linked on site, not in search results) |
| 9 | Tunisia | TUN | null | - | - | Not read: no reachable hub_country URL (not linked on site, not in search results) |
| 10 | Algeria | DZA | null | - | - | Not read: no reachable hub_country URL (not linked on site, not in search results) |
| 11 | Somalia | SOM | null | - | - | Not read: no reachable hub_country URL (not linked on site, not in search results) |
| 12 | Rwanda | RWA | null | - | - | Not read: no reachable hub_country URL (not linked on site, not in search results) |
| 13 | Ethiopia | ETH | null | - | - | Not read: no reachable hub_country URL (not linked on site, not in search results) |
| 14 | Uganda | UGA | null | - | - | Not read: no reachable hub_country URL (not linked on site, not in search results) |
| 15 | Mauritius | MUS | null | - | - | Not read: no reachable hub_country URL (not linked on site, not in search results) |
| 16 | Tanzania | TZA | null | - | - | Not read: no reachable hub_country URL (not linked on site, not in search results) |
| 17 | Namibia | NAM | null | - | - | Not read: no reachable hub_country URL (not linked on site, not in search results) |
| 18 | Zambia | ZMB | null | - | - | Not read: no reachable hub_country URL (not linked on site, not in search results) |
| 19 | Zimbabwe | ZWE | null | - | - | Not read: no reachable hub_country URL (not linked on site, not in search results) |
| 20 | Botswana | BWA | null | - | - | Not read: no reachable hub_country URL (not linked on site, not in search results) |
| 21 | Cameroon | CMR | null | - | - | Not read: no reachable hub_country URL (not linked on site, not in search results) |
| 22 | Malawi | MWI | null | - | - | Not read: no reachable hub_country URL (not linked on site, not in search results) |
| 23 | Democratic Republic of the Cong | COD | null | - | - | Not read: no reachable hub_country URL (not linked on site, not in search results) |
| 24 | Mozambique | MOZ | null | - | - | Not read: no reachable hub_country URL (not linked on site, not in search results) |
| 25 | Madagascar | MDG | null | - | - | Not read: no reachable hub_country URL (not linked on site, not in search results) |
| 26 | Benin | BEN | null | - | - | Not read: no reachable hub_country URL (not linked on site, not in search results) |
| 27 | Togo | TGO | null | - | - | Not read: no reachable hub_country URL (not linked on site, not in search results) |
| 28 | Burkina Faso | BFA | null | - | - | Not read: no reachable hub_country URL (not linked on site, not in search results) |
| 29 | Mali | MLI | null | - | - | Not read: no reachable hub_country URL (not linked on site, not in search results) |
| 30 | Niger | NER | null | - | - | Not read: no reachable hub_country URL (not linked on site, not in search results) |
| 31 | Cabo Verde | CPV | null | - | - | Not read: no reachable hub_country URL (not linked on site, not in search results) |
| 32 | Seychelles | SYC | null | - | - | Not read: no reachable hub_country URL (not linked on site, not in search results) |
| 33 | Libya | LBY | null | - | - | Not read: no reachable hub_country URL (not linked on site, not in search results) |
| 34 | Sudan | SDN | null | - | - | Not read: no reachable hub_country URL (not linked on site, not in search results) |
| 35 | Angola | AGO | null | - | - | Not read: no reachable hub_country URL (not linked on site, not in search results) |
| 36 | Gabon | GAB | null | - | - | Not read: no reachable hub_country URL (not linked on site, not in search results) |
| 37 | Republic of the Congo | COG | null | - | - | Not read: no reachable hub_country URL (not linked on site, not in search results) |
| 38 | Sierra Leone | SLE | null | - | - | Not read: no reachable hub_country URL (not linked on site, not in search results) |
| 39 | Liberia | LBR | null | - | - | Not read: no reachable hub_country URL (not linked on site, not in search results) |
| 40 | Gambia | GMB | null | - | - | Not read: no reachable hub_country URL (not linked on site, not in search results) |
| 41 | Guinea | GIN | null | - | - | Not read: no reachable hub_country URL (not linked on site, not in search results) |
| 42 | Mauritania | MRT | null | - | - | Not read: no reachable hub_country URL (not linked on site, not in search results) |
| 43 | Burundi | BDI | null | - | - | Not read: no reachable hub_country URL (not linked on site, not in search results) |
| 44 | Djibouti | DJI | null | - | - | Not read: no reachable hub_country URL (not linked on site, not in search results) |
| 45 | Comoros | COM | null | - | - | Not read: no reachable hub_country URL (not linked on site, not in search results) |
| 46 | Eritrea | ERI | null | - | - | Not read: no reachable hub_country URL (not linked on site, not in search results) |
| 47 | South Sudan | SSD | 3 | https://www.afrilabs.com/hub_country/south-sudan/ | 2026-12-03 | H1 'Hub Country: South Sudan'; no pagination; hubs: Konetahub, Ataka Hub, Junub Open Space |
| 48 | Chad | TCD | null | - | - | Not read: no reachable hub_country URL (not linked on site, not in search results) |
| 49 | Central African Republic | CAF | null | - | - | Not read: no reachable hub_country URL (not linked on site, not in search results) |
| 50 | Equatorial Guinea | GNQ | null | - | - | Not read: no reachable hub_country URL (not linked on site, not in search results) |
| 51 | São Tomé and Príncipe | STP | null | - | - | Not read: no reachable hub_country URL (not linked on site, not in search results) |
| 52 | Guinea-Bissau | GNB | null | - | - | Not read: no reachable hub_country URL (not linked on site, not in search results) |
| 53 | Eswatini | SWZ | null | - | - | Not read: no reachable hub_country URL (not linked on site, not in search results) |
| 54 | Lesotho | LSO | null | - | - | Not read: no reachable hub_country URL (not linked on site, not in search results) |

## Earlier reads of the same pages (NOT re-verified, NOT used as values)

Earlier cells in `work/current_values_post.json` cite the same AfriLabs country pages. Their read dates are unknown (some say "(2026)"). They are listed here only so a later pass can re-read them; they are not in `afrilabs.json` `n`.

| ISO3 | Earlier cell value |
|---|---|
| MAR | 8 |
| EGY | 19 (from 2 pages) |
| DZA | 4 (5 listings, 1 duplicate) |
| MUS | 4 |
| BWA | 1 (BIH; 2nd listing Dream Factory cites Eastern Cape) |
| MOZ | 3 |
| GAB | 3 |
| GMB | 3 |
| BDI | 4 |
| DJI | names only (CLE, Startup Factory, CTID) |
| SSD | 3 |
| GNQ | 5 |
| TGO | 2 (in R50 note) |
| COD | names only, cites hub_country/congo (Silikin Village, CINOLU, Kobo Hub, Kinshasa Digital) in R50 |

The South Sudan value (3, the same three hubs) matches today's read.

## Doubts

- **Coverage of the taxonomy.** AfriLabs says it has "500+" members, and the hub archive has 53 pages (about 521-530 hubs). A country page lists only hubs tagged with that country. Some hubs may have no tag or more than one, so the per-country counts may not add up to the network total. Nigeria at 127 is about a quarter of the network, which fits AfriLabs' Nigeria-heavy membership (AfriLabs is headquartered in Abuja).
- **Tag quality.** Konetahub is tagged South Sudan, but the only address on its page is the site footer's AfriLabs office in Abuja, so its location is unconfirmed. Earlier cells also note an Algeria duplicate and a "Botswana" listing (Dream Factory) that cites the Eastern Cape (South Africa). Counts measure AfriLabs' tagging, not checked locations.
- **Currency.** The country pages show no date. The members page was last modified 2025-02-04 and the footer says "©2011 – 2026". AfriLabs news put the network at 370 hubs in 52 countries in Aug 2022 (article dated 2022-08-31). Another post, "A New Era of Growth", gives 320 hubs in 51 countries; its date was not read. The directory is growing, so counts read on different dates are not comparable. All 3 values here were read on 2026-12-03.
- **Same-name traps.** For Niger/Nigeria, the Nigeria page H1 is "Hub Country: Nigeria". Congo vs DRC is unresolved: an earlier cell cites `hub_country/congo` for DRC hubs (Kinshasa, Lubumbashi), so the AfriLabs slug "congo" may mean the DRC. The Republic of the Congo slug is unknown. Slugs must be taken from links, not guessed.
- **Counts are model-reported.** For Nigeria, pages 1-12 at 10 each fits WordPress' default of 10 per page and the "Page 13 of 13" total. Raw HTML was not visible.

## How to finish

Any one of these will finish the pass. (1) The user approves afrilabs.com in a WebFetch permission prompt; the country pages then fetch directly at `https://www.afrilabs.com/hub_country/<slug>/`. (2) The parent session fetches them itself if it has approval. (3) Read the site's hub_country sitemap or `wp-json/wp/v2/hub_country?per_page=100` (each term carries a `count` field and its `link`). Both were refused here for the same reason.
