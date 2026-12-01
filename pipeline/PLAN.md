# DeepTech mapping — full completion plan (started Fri 23 Oct 2026)
User asked: audit all existing tabs (incl. Aicha's) then build ALL 37 remaining countries; update workplan tracker (mark Done + Aziz for ones we build). No verdict logs.

## Phase 1 — audit (DONE 23 Oct)
17 tabs re-verified and re-pasted: Morocco Kenya Nigeria CdI Algeria Somalia Rwanda Tanzania Namibia Egypt Ghana Senegal SouthAfrica (+ titles on Tunisia Uganda Ethiopia Mauritius; those 4 were cross-checked earlier today).
TODO small: B98 "(3) ..." heading on Egypt & South Africa (mkbatch titles now writes B98).

## Constraints
- WebSearch: 200 per TURN shared by all agents -> ~6 countries per turn. WebFetch ~800/hour shared.
- Continue across turns with send_later self-wakeups.

## Pipeline per new country
1. research agent: new_spec.md -> <slug>_research.md (≤30 searches)
2. independent verify agent: verify_spec.md -> <slug>_t1/t2/t3.tsv + gaps
3. entry agent (sequential, browser): create tab by duplicating the LAST country tab (lands at end of country block), rename, then mkbatch.py full paste; verify no leftover data.
4. tracker: Country Workplan Status=Done, Assigned To=Aziz.

## Waves
W1 (DONE, entered + tracker): Zambia, Zimbabwe, Botswana, Cameroon, Malawi, DRC
W2 (DONE, entered + tracker): Mozambique, Madagascar, Benin, Togo, Burkina Faso, Mali
W3 (DONE, entered + tracker): Niger, Cabo Verde, Seychelles, Libya, Sudan, Angola
W4 (DONE, entered + tracker): Gabon, Republic of the Congo, Sierra Leone, Liberia, Gambia, Guinea
W5 (DONE, entered + tracker): Mauritania, Burundi, Djibouti, Comoros, Eritrea, South Sudan
W6 (DONE, entered + tracker): Chad, Central African Republic, Equatorial Guinea, São Tomé and Príncipe, Guinea-Bissau, Eswatini, Lesotho

## Notes
- Tab rename: use right-click → Rename (double-click+ctrl+a fails).
- Tracker Done option text is 'Done ' (trailing space). Malawi row left as Aicha/Done (flag to user).
- Tracker TODO done (Uganda, Mauritius Aziz/Done; Tanzania, Namibia Done).
- Compromised official sites are not linked (website blank + note): inrb.net, itra.tg, unilurio.ac.mz, beoogolab.org, snas.org.sd.
- Rename: right-click → Rename, select name text via JS, then type.
- Read-back hash check helpers: pipeline/{hashes.py,mkcheck.py,check.js}
- Tracker rows: find by screenshot of column D, NOT gviz line numbers (off by one from row 13).
- FINAL (23 Oct 2026): 54 country tabs confirmed; all 54 tracker rows Done.
