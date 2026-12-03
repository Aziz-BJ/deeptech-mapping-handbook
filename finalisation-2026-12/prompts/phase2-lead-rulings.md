# Lead rulings for Phase 2 cross-checks (1 Dec 2026)

1. **On-target test.** A VERIFIED finding must answer the indicator as defined in
   `protocol/indicator-definitions.md`. A source that itself characterises the
   landscape ("the only USD risk-capital provider", "very few organisations able to
   run incubators", "no strategy") is on-target. A fact about something adjacent
   (a diaspora expert scheme offered as "mentorship for startups") is off-target:
   use NOT-FOUND, and mention the adjacent fact in your verdict notes for synthesis.
2. **R13 after national checks found nothing:** NO-SERIES with the UIS series URL
   (`No data: UIS STEM share empty for all years`), not NOT-FOUND.
3. **Computed shares** from printed counts are allowed (e.g. 345 of 1,921 graduates);
   note must say `computed from <source table>`. Reverse-engineering a hidden value
   (e.g. from a % change) is not allowed.
4. **StartupList "not among the listed countries"** → VERIFIED `0 startups listed
   (StartupList Africa, 2026)` is allowed when the page's country list is checked.
5. **Mirrors:** a faithful copy of an official report (e.g. Oxford Insights GAIRI
   2025 on nsp.nanet.go.kr) is acceptable; note says `GAIRI 2025 (mirror copy)`.
6. **Dated evidence** (2020–2023) is acceptable with its year; before 2016 only if
   nothing newer exists (`latest available`); before 2006 never.
7. **ABSENT** needs a page that states absence for that country (e.g. "Doctoral
   programmes are not offered in Eritrea"; a CPLP report stating no doctoral cycles).
   Omission from a list is never ABSENT.
8. **R23 and the Big Deal map image:** keep NOT-FOUND for now; record the backup
   ABSENT entry (`None (2025)`, https://thebigdeal.substack.com/p/2025ir2) in your
   verdict notes. It is applied only after the map is read in a browser.
9. **Same programme in several rows** is fine when each row asks a different
   question; wording must answer that row's question.
10. **Fetch limits:** if WebFetch reports a usage/rate limit, do not mark rows
    UNVERIFIABLE because of it. Stop, write what you have, and list the unchecked
    rows in your final message.
11. **R14 PhD graduates:** a national count from 2016 or later is preferred
    (e.g. Ghana GTEC 221 in 2018), with flagship figures in the note. With no national
    count, a flagship-university or single-session count is allowed as VERIFIED; the
    note must say `flagship only` / `one session; lower bound`.
12. **R13** is the UIS STEM *share*. A partial national count (e.g. engineering
    graduates only) does not answer it: use NO-SERIES (`No data: UIS STEM share empty;
    <count> in note form`) and keep the count in the note.
13. **R26 exits:** payments/lending fintech or e-commerce exits are off-target (not
    "DeepTech or advanced technology"); AI, biometrics/ID-verification, IoT, hardware,
    semiconductors, biotech, climate-hardware exits are on-target. An off-target-only
    country → NOT-FOUND, with the exit named in the verdict notes.
14. **R23** is closed centrally from the Big Deal 2025 map (do not research it).
15. **R13 unreliable UIS share** (1 Dec 2026, Gambia). When every usable UIS STEM-share
    point is contradicted by the series' own field breakdown (e.g. ICT alone 48.5% and
    natural sciences 0 in one year, total 2.4% in another) and no GII or national
    figure exists, neither point is entered: NO-SERIES, note
    `No data: UIS STEM share unreliable; <v1> (<y1>), <v2> (<y2>)`, source = series URL.
    Rule 7's "use the previous point" does not apply to a point shown to be wrong.
16. **R26 PAYG solar** (1 Dec 2026, Senegal Oolu / Burkina Faso Qotto). Pay-as-you-go
    solar-home-system companies count as climate hardware under ruling 13 (remotely
    locked, metered kits), even when they distribute rather than manufacture. The note
    says `PAYG solar distributor`. Apply the same way in every country.
17. **R51 programme mentoring.** Structured mentoring by external mentors or experts
    inside a named accelerator, challenge or SME programme is VERIFIED, with note
    `programme mentoring; no standing mentor network` when no network exists. Generic
    "coaching" by the programme's own staff with no mentors named or counted → NOT-FOUND.
18. **R38 consistency.** A page stating there is no startup or MSME legal framework is
    ABSENT `None (<year>)` (Chad precedent), even when a fintech sandbox exists; the
    sandbox and any planned act go in the note. A tabled draft bill is VERIFIED.
19. **R47 pan-African programmes** (2 Dec 2026, Burundi). A named deeptech programme run
    outside the country counts for R47 when a venture from the country is selected into
    it (protocol check 3). The finding says the programme is pan-African and where it is
    based; the note gives the cohort date. Apply the same way in every country.
20. **ABSENT needs the newest statement** (2 Dec 2026, Mauritania). ABSENT applies only
    when the newest dated statement about the country states absence. An older absence
    statement contradicted by a newer landscape statement ("minimal", "limited") goes in
    the note, and the row is VERIFIED on the newer statement (ruling 1).

## Ruling 21 (3 Dec 2026, Libya R14)
A statement that only part of an indicator is absent (e.g. "no provision for doctoral students in science, technology or engineering" while non-STEM doctorates exist) is not ABSENT for the whole row, and its value is never 0. Enter VERIFIED with the partial-absence statement as the finding, value null and a qualitative unit, so the clustering input reads the count as missing rather than zero. Full absence (no doctoral provision at all, e.g. Djibouti R14) stays ABSENT.

## Ruling 22 (3 Dec 2026, Seychelles R33/R50 refresh)
A general statement of absence ("there are no tech hubs or incubators") does not make a row ABSENT, even when it is the newest dated statement, if specific dated evidence shows a named entity operating at about the same time (a 2026 call for applicants, a groundbreaking). The row stays VERIFIED on the specific evidence and the general statement goes in the note. Ruling 20 still applies when the newest evidence is an absence statement and no specific evidence contradicts it.

## Ruling 23 (3 Dec 2026, Botswana R12)
A qualitative label taken from an index ("Weak", "Strong") may stay in a finding only if the index itself marks it (e.g. the GII country profile's strength/weakness markers for that indicator). Otherwise strip it (Cameroon "Moderate" precedent).
