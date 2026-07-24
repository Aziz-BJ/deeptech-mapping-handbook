# 03 — Sheet reference (exact rows, columns, titles, dropdown values)

Every country tab is an identical copy of the template. These coordinates are
the contract. If you enter data anywhere else, it won't line up across countries.

## Titles / headers (overwrite with the new country name)

| Cell | Content (example = Morocco) | Notes |
|------|------------------------------|-------|
| `B1`  | `Counntry Analysis: Morocco` | Keep the `Counntry` typo — it's in the template on every tab; consistency > correcting it. |
| `B3`  | `(1) Country Snapshot — Morocco` | em dash `—` |
| `B54` | `(2) Country Snapshot — Morocco` | em dash `—` |
| `C100`| `Morocco — Preliminary Reading` | Table 3 banner; merged across C:E |

## Table 1 — Country Snapshot (header row 4, data rows 5–52)

Columns: **B** Category (band label, don't touch) · **C** Indicator / KPI (don't
touch) · **D** Data / Finding · **E** Notes / Interpretation · **F** Sources (URL).

You only ever write to **D, E, F**. Indicator by row:

| Row | Indicator (col C) | Band (col B) |
|----|--------------------|--------------|
| 5  | R&D expenditure as % of GDP | Research & Development |
| 6  | Number of STEM universities | |
| 7  | Recent scientific publications | |
| 8  | Number of research centers | |
| 9  | Researchers per million inhabitants | |
| 10 | University research focus areas | |
| 11 | Number of patents | |
| 12 | Research commercialization | |
| 13 | Annual STEM graduates | Talent & Human Capital |
| 14 | Annual PhD graduates | |
| 15 | Engineers and scientists | |
| 16 | DeepTech talent pool | |
| 17 | Brain drain | |
| 18 | University clubs / student innovation | |
| 19 | Gender balance | |
| 20 | Diaspora engagement | |
| 21 | Business angel networks | Funding |
| 22 | DeepTech investors | |
| 23 | Total annual startup funding | |
| 24 | Grants availability | |
| 25 | Corporate funding / contracts | |
| 26 | Number of DeepTech exits | Startups & Innovation Output |
| 27 | Percentage / number of active DeepTech startups | |
| 28 | Survival rate | |
| 29 | Founder background | |
| 30 | Size and maturity of DeepTech | |
| 31 | Tech parks / labs | Infrastructure & Technology |
| 32 | Technology adoption | |
| 33 | Hubs | |
| 34 | HPC / AI compute availability | |
| 35 | Manufacturers / industrial base | |
| 36 | DeepTech adoption / openness to innovation | |
| 37 | Ease of doing business | Regulation & Policy |
| 38 | Startup Act / startup regulation | |
| 39 | Government support programs | |
| 40 | IP protection | |
| 41 | National strategy | |
| 42 | Ministry in charge | |
| 43 | Key industries | Market & Industry |
| 44 | Corporate innovation | |
| 45 | Public-private partnerships | |
| 46 | Industry demand for DeepTech | |
| 47 | DeepTech programs | Ecosystem Support |
| 48 | Events | |
| 49 | Accelerator programs | |
| 50 | Incubators / hubs | |
| 51 | Mentorship / expert networks | |
| 52 | Donor / development support | |

## Table 2 — Actor Map / CRM (title row 54, header row 56, data rows 57–96)

Columns: **B** Actor-type band label (don't touch) · **C** Name · **D** Category
· **E** Sector / Focus Area (**dropdown**) · **F** Description · **G** Website ·
**H** General Contact (**leave blank, always**) · **I** Notes.

Bands (which rows belong to which actor type):

| Rows | Band |
|------|------|
| 57–62 | Government / Policy |
| 63–68 | Universities |
| 69–74 | Research Institutes |
| 75–80 | Startups |
| 81–86 | Investors |
| 87–92 | Incubator / Infrastructure / Accelerator |
| 93    | Business Support Organization |
| 94    | Development Partner |
| 95    | Development Partner / Ecosystem |
| 96    | Ecosystem Data Source |

You don't have to fill every row in a band — put the strongest verifiable actors
at the top of each band and leave the rest blank.

### Column E — allowed dropdown values (type EXACTLY one of these)

```
AI & Machine Learning
IoT & Big Data
Robotics & Automation
Software & Digital Infrastructure
Digital Transformation & Digital Economy
Innovation Policy & Ecosystem Support
Science-Based Innovation
Engineering & Applied Technology
Agriculture & Food Systems
Biotech & Biomedical Research
HealthTech & Diagnostics
Circular Economy
Climate Tech & Low-Carbon Materials
Hardware & Industrial Technology
```

Common defaults: ministries/agencies/IP offices/data sources →
`Innovation Policy & Ecosystem Support`; universities/research bodies →
`Science-Based Innovation` or `Engineering & Applied Technology`; fintech/payments
→ `Software & Digital Infrastructure`; agri startups → `Agriculture & Food
Systems`; clean-energy → `Climate Tech & Low-Carbon Materials`; drones/robotics →
`Robotics & Automation`; hardware → `Hardware & Industrial Technology`.

## Table 3 — Preliminary reading (banner row 100, rows 101–107)

Column B holds the fixed analysis-area label; you write the reading into the
merged **C:E** cell of each row.

| Row | Analysis area |
|-----|----------------|
| 101 | Overall DeepTech maturity |
| 102 | Key strengths |
| 103 | Main gaps |
| 104 | Most promising areas |
| 105 | Ecosystem model |
| 106 | Preliminary classification |
| 107 | What to investigate next |

## Clear-ranges (when creating a tab from a duplicate)

Clearing exactly these three ranges wipes the inherited data but keeps labels,
dropdown validation, merges and formatting:

```
D5:F52      C57:I96      C101:E107
```
