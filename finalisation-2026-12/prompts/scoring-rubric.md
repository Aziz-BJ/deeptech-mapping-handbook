# Scoring rubric for qualitative rows (Deliverable 3, Dec 2026) — v3.1

You score one country's Table 1 cells against fixed 0–4 levels. Your input is the
country's whole Table 1 (all 48 rows: finding, note, source, and a verbatim quote where
one is stored). Score **only what that evidence states**. Do not use outside knowledge,
do not search the web, and do not reward a country for being well known.

**Cross-row evidence (v2).** A row's level may rest on evidence written in another row of
the same country when it directly speaks to this row (e.g. R25 corporate investors for
R44; R33/R50 hub counts for each other; R39/R47 programmes for R49; R45 for R52). Cite
the row you used in the reason ("per R25: …"). Never use Table 3 or outside facts.

**Proxy cells (v3).** Some cells hold only a global-index figure instead of a description
(e.g. "GII 2025: 61st of 139", "University–industry R&D collaboration 44.1, rank 46",
"StartupBlink 65th"). A proxy may be converted **only when its indicator matches the row**:

| Row | Index indicators that match |
|---|---|
| R12 | GII university–industry R&D collaboration; GII public research–industry co-publications |
| R22 | GII venture-capital indicators (VC investors, VC recipients, late-stage VC deals) |
| R25, R44 | GII GERD performed by business; GII GERD financed by business |
| R30 | StartupBlink country rank |
| every other row | none |

The overall GII rank and any pillar rank never match a row. Software spending is not an
openness measure (R36). Cluster development is not a PPP measure (R45).

If no other evidence in the tab speaks to the row, convert a matching proxy with this table
and mark `conf: "proxy"`:
- GII 2025 indicator rank (of 139): 1–35 → 4 · 36–70 → 3 · 71–105 → 2 · 106–139 → 1.
- StartupBlink country rank: 1–50 → 3 · 51–80 → 2 · 81 or lower, or unranked → 1.
- An index score without a rank: do not convert.
- Two matching indicators that convert to different levels: take the lower one.
If the cell's only evidence is a figure that does not match its row (or an unconvertible
score), and no other row speaks to it, write `level: null`, `conf: "proxy"`, reason
"no matching evidence". The method then fills the row from the country's other scores
with a wide range. If the tab also holds descriptive evidence for the row, score the
description and use a matching proxy only to break a tie between two levels.

General rules
- Pick the highest level whose description the evidence fully meets.
- Quantity words in the levels: "a few" = two or three; "several" = three or more;
  "many" = six or more. Count distinct qualifying items across the tab.
- A researcher's own judgement in a finding or note ("Donor-led ecosystem", "Nascent",
  "strong", "vibrant") is not evidence. Score only the facts it rests on.
- A VERIFIED cell that describes the row's subject but holds nothing that qualifies under
  the row's rule is level 0, `thin` (e.g. total World Bank lending for R52; a mining joint
  venture for R45). This differs from a non-matching index figure (see Proxy cells).
- If the evidence names only one example (e.g. "University incubators, e.g. TuksNovation")
  and no other row adds to it, score what is shown and mark `thin`. Mark `clear` when the
  evidence describes the whole picture (a national count, an explicit statement of absence,
  a register, a survey, or several named items that each meet the level).
- Bracketed examples in a level illustrate it; matching an example is not enough on its
  own if the cell's note describes something smaller (e.g. a one-off "testing sandbox").
- Levels with two conditions: go up a level when the evidence shows the main feature of
  the higher level, and mark `thin` if the second condition is not shown. This allowance
  **never relaxes** a number or quantity word ("a few", "several", "many", "four or more",
  "≥10,000"), a scale requirement ("at scale", "with stated scale"), "stated as
  international", or the R25/R44 level 4 need for several corporates. Those must be met
  in full.
- Items listed in a row's own cell count as that row's type unless the evidence says
  otherwise (e.g. programmes listed under R39 count as government programmes). The
  stricter funder-tag rule below applies only to funder tags.
- An event, programme or fund that has not yet started counts only if an earlier edition
  or round already took place.
- "Planned", "draft", "to be launched" never count as existing.
- Status rules: ABSENT = level 0 (`clear`). NOT-FOUND and NO-SERIES are not scored by you
  (write `null`, `conf: "thin"`); the method handles them.
- Old evidence: score it as stated, and set `old` when the facts the chosen level rests on
  are dated before 2022 (judge the decisive facts, not the newest date in the cell).
- Write one short reason per score that quotes the decisive words.

## Levels by row

**R12 Research commercialisation**
0 stated negligible/none · 1 weak, isolated cases only · 2 some tech-transfer offices,
spin-offs or university–industry projects · 3 working TTOs with several spin-offs or
licences · 4 systematic, measured tech transfer (licensing income, spin-off pipelines).

**R16 DeepTech talent pool** and **R34 HPC / AI compute** — not scored by you: both are
anchored on the GAIRI 2025 pillars for all 54 countries. **R40 IP protection** — not
scored by you: anchored on treaty memberships.

**R18 University clubs / student innovation groups**
0 none found stated · 1 a single club, competition or hackathon · 2 a few clubs or recurring
events at 1–2 universities · 3 national networks (e.g. Enactus 10+ teams, GDG/IEEE chapters
at several universities) · 4 dense, multi-network culture across many universities.

**R21 Business angel networks**
0 none · 1 informal investor club or newly launched network · 2 one network with members
· 3 two or three networks, or one with a deal track record · 4 four or more, or networks
with sustained, reported deal flow.

**R22 DeepTech investors**
0 none · 1 only donor/impact funds or general SME finance; "very few" · 2 one to three
local or regional VCs active · 3 several local VCs, some investing in technical ventures
· 4 dedicated deeptech or hardware funds investing locally.

**R24 Grants availability**
0 none · 1 small donor grants only · 2 one national fund, or several donor schemes
· 3 a national research/innovation fund with calls plus donor schemes, or several national
funds · 4 large multi-instrument non-dilutive system (national + donor, research + startup)
with stated scale.

**R25 Corporate funding / contracts** and **R44 Corporate innovation**
0 none, or stated lack of corporate engagement · 1 one-off prizes or hackathons
· 2 a recurring corporate programme (accelerator, challenge, repeated editions)
· 3 several corporates running programmes, pilots or contracts, or corporate venture funds
investing in startups · 4 corporate venture capital **plus** programmes/pilots/contracts,
from several corporates. Corporate venture funds alone, however many, stay at 3.
(Corporate R&D spending figures alone are a proxy, not a programme.)

**R30 Size and maturity of DeepTech ventures**
0 none identifiable · 1 idea/very early stage only · 2 early stage, a few funded ventures
· 3 revenue-stage ventures, several Series A · 4 scale-ups (Series B+), international
expansion, unicorns.
Judge the most mature technology ventures the evidence names. A venture that the evidence
itself describes as not deeptech (e.g. "fintech, not DeepTech") counts one level below its
stage. Prize money alone is not funding.

**R31 Tech parks / labs**
0 none, or planned only · 1 one small lab/fablab · 2 an operating park or a national lab
· 3 several parks or specialised labs · 4 network of accredited science parks plus
specialised labs.

**R33 Hubs** · **R49 Accelerator programmes** · **R50 Incubators / hubs**
Use the count when one is given: 0 none · 1 one or two · 2 three to ten · 3 eleven to thirty
· 4 more than thirty. "Dozens" without a number = level 3; "hundreds" = level 4.
Corporate-run innovation centres (e.g. Orange Digital Centers) count as hubs. Use the largest single count the tab states for the whole country;
do not add counts from different lists unless the evidence says they do not overlap.
Without a count, count the distinct items named across the tab (one named → 1, `thin`).

**R36 DeepTech adoption / openness to innovation**
0 closed (state monopolies, bans, closed to foreign investment) · 1 limited openness
· 2 one pilot regime, testing corridor or regulatory sandbox · 3 sandboxes or open regimes
in two or more sectors · 4 openness across many sectors with evidence of adoption at scale.

**R38 Startup Act / startup regulation**
0 a source states there is no startup or MSME framework · 1 SME law, general
entrepreneurship policy, or only announced plans · 2 a startup bill drafted (text exists),
validated or tabled, or a startup-specific policy, charter or strategy in force
· 3 Startup Act enacted · 4 enacted and operating (labels issued, incentives used).

**R39 Government support programmes**
0 none · 1 one small scheme · 2 several programmes, or one national agency/fund
· 3 a national agency with several funding instruments, or many programmes
· 4 comprehensive, multi-instrument system with stated scale.

**R41 National strategy**
0 none · 1 only an old (pre-2018) or expired plan · 2 one current national strategy
(digital, STI or AI) · 3 two current strategies among digital, STI and AI · 4 all three
current, or two with stated funding and implementation.

**R45 Public–private partnerships**
Count only innovation, technology, digital or research PPPs (the same scope as R52).
Mining, energy, transport and general infrastructure joint ventures do not count.
0 none · 1 one donor-brokered PPP · 2 a few · 3 several active, including digital or
research infrastructure (data centres, tech parks, broadband built with private partners)
· 4 systematic PPP framework in use for innovation projects.

**R46 Industry demand for DeepTech**
0 stated absent · 1 low (survey shows very low adoption) · 2 some sectors adopting
· 3 several sectors adopting, survey shows majority interest · 4 broad demand, firms buying
advanced tech at scale.

**R47 DeepTech programmes**
0 none · 1 general programmes only, touching tech · 2 one deeptech-relevant programme
(e.g. UNDP UniPod, drone lab, pan-African deeptech cohort under ruling 19) · 3 several
· 4 a dedicated national deeptech programme with funding.

**R48 Events**
0 none · 1 occasional local events · 2 an annual national event · 3 several recurring
events, or one with international participation · 4 large international events hosted:
the evidence states the event is international **and** gives ≥10,000 attendees, or names
several events each stated as international. A large event not stated as international
stays at 3.

**R51 Mentorship / expert networks**
0 none · 1 programme mentoring only (ruling 17) · 2 several programmes with external
mentors · 3 standing networks (e.g. Endeavor, active Startup Grind) · 4 dense, multiple
standing networks.

**Driver-only rows (not in maturity)**
**R20 Diaspora engagement**: 0 none (remittance figures alone count as nothing) · 1 a
ministry portfolio or a private diaspora network only · 2 diaspora policy or strategy
· 3 active programmes · 4 programmes channelling investment or mentoring at scale.
**R52 Donor / development support**: judge innovation/entrepreneurship-related support only
(total national lending does not count): 0 none · 1 one donor programme · 2 a few
· 3 several major donors active in innovation · 4 large, multi-donor support central to
the ecosystem.

## Count extraction rows
**R6 STEM universities** and **R8 research centres**: extract the number the finding
states (e.g. "12 public universities" → 12; "Over 66" → 66 with `lower_bound`). Record the
scope: `universities` / `all_HEIs` / `public_only` / `register` / `examples`. Mark
`lower_bound` for "over", "at least", "partial", "examples only". Then, in this order:
1. If the finding states one number for the row, use it, even if the note breaks it down
   ("10 non-university research institutes" with note "5 public, 3 private, 2 foreign" → 10).
2. If the finding joins counts of non-overlapping parts of the same kind with "+", "plus" or
   "and", add them and give the scope of the whole ("10 public universities + 53 private
   HEIs" → 63, `all_HEIs`; "12 public universities plus 1 under another ministry" → 13,
   `public_only`).
3. If the cell lists counts of different kinds that may overlap or measure different
   things (institutes vs labs vs research teams), or the note says they are not summed,
   record the largest single count with `lower_bound: true`.
If no number is stated, write `n: null`.

## Funder tags
For R24, R31, R33, R47, R49, R50: tag who funds or runs each named item: `state`,
`private`, `donor` (development partners, foreign governments, UN agencies, foundations,
programmes such as Orange Corners), `university`, `mixed`, or `unknown`. Tag `private` or
`state` only when the evidence says so (a company, a ministry, a state agency); a counted
set without names is `mixed`; if the evidence names no funder or operator, use `unknown`.
One tag per named item, including items named only in the note. Do not tag items that do
not count (planned, recommended or announced only). A university-run item
funded by a donor or the state is `mixed`.

## Output (per country)
`{"slug": "...", "scores": {"<row>": {"level": 0-4|null, "conf": "clear|thin|proxy",
"old": true|false, "reason": "..."}}, "counts": {"6": {"n": int|null, "scope": "...",
"lower_bound": bool}, "8": {...}}, "funders": {"<row>": ["state", "donor", ...]}}`
