# Deliverable 3 — Country clusters: method note

Built 4 Dec 2026 from the finalised Table 1 data of the 54 country tabs (sheet export of
3 Dec 2026, 19:20). Results are in the sheet tab "Deliverable 3 – Country Clusters".

## Result in brief

Three clusters, ordered by maturity:

| Cluster | Countries | Maturity (country medians) | What drives them |
|---|---|---|---|
| C1 Leading ecosystems (market- and state-driven) | 14 | 50–72 | Ahead on every pillar; state and market both high in almost every country; donor support low in 8 of 14 |
| C2 Emerging ecosystems (balanced drivers) | 13 | 42–56 | Between the other two on every pillar; close to the African mean on every driver (state stands out in 8, market in 5) |
| C3 Nascent ecosystems (donor-supported) | 27 | 20–46 | Funding by far the weakest pillar; donor support stands out in 19 of 27, and in 8 no driver stands out |

Maturity ranges overlap because the clusters combine maturity with the driver profile.
For example, Cabo Verde and the DRC (index 42) sit with the nascent group because donor
support dominates them, while Togo and Eswatini (also 42) are in the emerging group.

The **maturity index** (0–100) is the "index we build" that the brief calls a cherry on the
cake. It compares African countries with each other; it is not an absolute grade.

The brief's example typology (government-driven, market-driven, emerging) is only partly
borne out. The data separates maturity levels far more clearly than it separates
government-driven from market-driven ecosystems. Within the leading cluster, 9 countries
lean market-driven and 5 state-driven, but finer clusterings (4 to 6 clusters) never split
them along that line: they split off Egypt and South Africa (and Côte d'Ivoire) instead,
and the state- and market-leaning countries stay together. On these measures Egypt is high
on both drivers (market slightly ahead), and South Africa is far more market- than
state-driven, so neither is a purely government-driven ecosystem.

## 1. From criteria to scores

Each of the 40 in-scope Table 1 indicators becomes a 0–100 score with an uncertainty
range, in one of four ways.

**Numeric indicators** (official series and counts). The raw value is transformed, then
placed on a 0–100 scale between the 5th and 95th percentile of the 54 countries:
- R&D spending % GDP (R5), researchers per million (R9): log of the value.
- Publications (R7), patents (R11), PhD graduates (R14): log per million people.
- STEM universities (R6) and research centres (R8): count extracted by the scorers, log
  per 10 million people.
- Startup funding (R23), exits (R26), active startups (R27): log of the absolute value
  (critical mass matters, so these are not divided by population). Active startups use one
  source for all 54 (StartupList Africa, Dec 2026); where another verified source gives a
  larger count, the upper end of the range is widened.
- STEM share of graduates (R13), internet use (R32), manufacturing % GDP (R35), World Bank
  regulatory quality (R37): as is.
Uncertainty: ±5% for official series (World Bank, UNESCO, WIPO), ±15% for other sources or
estimates, wider for data more than three years old, and skewed upward where the value
is stated as a lower bound ("over", "partial"). Funding bands (Big Deal) are kept as
ranges.

**Anchored indicators**, where a consistent external index exists for all 54 countries:
- DeepTech talent pool (R16) and HPC / AI compute (R34): the GAIRI 2025 pillar scores,
  ±4 points.
- IP protection (R40): treaty membership level (Paris, PCT, Madrid, regional office),
  0–4, ±0.25.
- Hubs (R33): AfriLabs member-hub counts, ±10%.

**Qualitative indicators** (such as research commercialisation, investors, grants,
corporate innovation, startup act, programmes). 23 rows were scored 0–4 against a fixed
rubric (prompts/scoring-rubric.md, v3.1) and multiplied by 25. Hubs (R33) is then replaced
by its anchor, and diaspora (R20) and donor support (R52) feed the drivers only. See section 3 for how the scoring
was done and checked. When both scorers and the final level agree, the range is ±0.25
for clear evidence and ±0.5 for thin evidence or an index proxy. When they differ, it spans
the levels given, widened by 0.25 more if the evidence is thin. Either way, evidence
from before 2022 adds a further 0.25.

**Missing cells.**
- Six indicators where a full search that found nothing is itself weak evidence of a low
  level (angel networks, deeptech investors, corporate funding, startup act, deeptech
  programmes, mentorship) score between 0 and 25, most likely 10.
- Exits not found: 0 to 1 exit.
- A numeric cell that is verified but has no usable value (e.g. "no STEM doctorates
  reported" while other doctorates exist) scores between 0 and 30, most likely 10.
- All other missing cells are filled from the country's other indicators in the same
  pillar (or from its other pillars if the whole pillar is missing), ±30 points, so a gap
  widens the range without pulling the score up or down.

## 2. From scores to the index, drivers and clusters

**Pillars and maturity.** The 38 scored indicators are grouped into the eight Deliverable 1
pillars: R&D, Talent, Funding, Startups, Infrastructure, Policy, Market and Support. Each
pillar is the average of its indicators. The maturity index is the equal-weight average of
the eight pillars. Diaspora engagement (R20) and donor support (R52) describe who drives
the ecosystem, not how mature it is, so they feed the drivers only.

**Drivers.** Three driver intensities per country:
- State: R&D spending, startup act, government programmes, national strategy, and the
  share of named support programmes run by the state.
- Market: angel networks, investors, startup funding, corporate funding, exits, active
  startups, corporate innovation, and the share of programmes run privately.
- Donor: diaspora engagement, donor support, and the share of programmes run by donors.
The driver profile compares each driver with the other countries (z-score), then with the
country's other drivers. It shows which driver stands out, not its absolute size. When even
a country's strongest driver is below the average country, the tab says no driver stands
out (8 countries).

A fourth, research-led driver was tested, as agreed. With three clusters it lowered
stability (84% to 81%), and it lowered separation for every number of clusters (see
section 4). Research stands out in 10 countries (11 by frequency alone, but in
Eritrea all drivers are below the mean), and they are spread across all three
clusters (e.g. Morocco and Mauritius in C1, Namibia and Eswatini in C2, Cabo Verde and
Mauritania in C3). Research strength cuts across maturity rather than forming a group of
its own. It is therefore shown in the tab as a Research driver column (High / Average /
Low), not used to form the clusters.

**Simulation.** Every uncertain input is drawn 10,000 times. Each draw gives every
country a maturity index, pillar scores and a driver profile. The tab reports the median
and the 10th–90th percentile range, widened to include the country's score under the two
alternative versions in section 4.

**Clustering.** Countries are clustered on two axes that weigh the same: maturity, and the
driver profile. Ward clustering is run on every draw, labels are aligned across draws, and
each country is placed in the cluster it falls in most often. Its membership is that share
of draws; below 60% is borderline.

## 3. How the qualitative scoring was done and checked

- **Two independent scorers per country.** Each of 18 scorers covered six countries, and
  the two sets were grouped differently, so no two scorers saw the same set of countries
  together. Scorers used only the evidence in the tab: no web, no outside knowledge.
- **Rubric calibration.** The rubric was tested in three trial rounds before the full run:
  94.6% exact agreement in round 2 and 89% in round 3. After each round the wording that
  caused disagreements was fixed (v1 → v3.1).
- **Full run.** 1,179 scored pairs: 87.4% exact agreement, 99.2% within one level.
- **Adjudication.** Three independent adjudicators, who had not scored, settled 159
  cells: 148 where the two levels differed and 11 where one scorer found no evidence. 76
  went to scorer A's level, 76 to scorer B's, 1 to a third level and 6 to null. They also reviewed 104 cells for consistency under four lead rulings that
  settle rubric conflicts:
  - openness needs evidence about openness, not a default of "closed";
  - the scope of donor support;
  - a startup-label decree counts as an enacted startup act;
  - a matching index figure is preferred over a default 0.
  In those reviews 98 levels held (12 of them were already "no evidence" from both
  scorers), 1 became "no evidence" (Comoros openness) and 5 changed.
- **Lead correction.** One adjudicator counted research labs from the research-centres row
  as specialised labs for Comoros; the other two did not. The lead aligned Comoros with
  the majority rule, which put its labs indicator at level 2 instead of 3.
- **Shared scorer leniency** within a country is small: about 1.4 points on the
  qualitative rows, and under 1 point on the index.

## 4. Robustness

| Check | Result |
|---|---|
| Number of clusters | 3: countries stay in their own cluster in 84% of draws on average. With 4 clusters 73%, 5: 73%, 6: 72%, 7: 68%. Four clusters separate marginally better on median scores (silhouette 0.35 vs 0.34), but the fourth group is not the most frequent cluster of any country. |
| Brief's weights (R&D 20%, Funding 30%, other pillars share 50%) | Two countries near a boundary change cluster: Mali (to C2) and Rwanda (to C1). Ranking correlation 0.99. |
| All size indicators per person | 3 to 6 countries move down one cluster depending on the random seed: always Burkina Faso, Ethiopia (to C3) and Côte d'Ivoire (to C2); in one of three seeds also Botswana, Tanzania and Uganda (to C2). Ranking correlation 0.99. This can move even Tanzania, which is firmly in C1 under the main method (92%). |
| Research-led as a fourth driver | With 3 clusters, stability 81% instead of 84%; separation lower for every number of clusters |
| Random seed | The base clustering is identical across three seeds (10,000 draws each). |

## 5. Limits

- **Visibility bias.** The data reflects what is documented online and in international
  databases. Countries that are poorly documented may be under-rated. The ranges do not
  cover this bias.
- **Evidence coverage** is lowest for the Central African Republic and Comoros (75%), and
  for Eritrea, South Sudan and São Tomé and Príncipe (77%).
- **Weak indicators.** Exits are verified or confirmed absent for only 40% of countries.
  The openness indicator (R36) is mostly "no evidence" or level 1, and the accelerator
  indicator (R49) is almost always level 1 or 2. Both separate countries little.
- **Relative drivers.** "Market-led" means the market stands out compared with other
  countries and with the country's own state and donor drivers; it does not mean the
  market is large.
- **Clusters overlap at the edges.** Five countries are borderline (membership below
  60%): Côte d'Ivoire, Uganda and Botswana (C1, next to C2), Gambia (C2) and Mali (C3,
  next to C2; 51%, effectively a coin flip). Cameroon (C2) is at 59.7%, shown as 60%.
- **The leading/emerging line is sensitive** to dividing size indicators by population
  (section 4).
- **Independent check.** A separate agent re-ran the pipeline and checked every value in
  the tab against the results. Its findings were fixed before entry: an assignment rule
  that left three countries in a cluster they fall into less than half the time, a
  robustness check run at too few draws, an overstated research claim, and display
  details.

## Files

Code and data are in the handbook repo, folder `finalisation-2026-12/`:
- `tools/`: scoring.py, simulate.py, clusters.py, run_clustering.py, k_scan.py,
  rubric_merge.py, d3_tab.py
- `prompts/`: scoring-rubric.md, scoring-dispatch.md, scoring-adjudication.md
- `data/deliverable3/`: `rubric_final.json` (both scorers' levels and reasons, the adjudicated
  level and ruling for every qualitative cell), `lead_corrections.json`, `result_k3.json`
  (the clustering result), `k_scan.json`, `intensity_4drivers.json`, `cluster_names.json`,
  `d3_blocks.json` (the tab content as pasted)
