# Crosswalk, 2024 to 2025

Federal AI use case inventories, eight agencies: DOJ, HHS, VA, DOI, NASA, DOE, USDA, and DHS.

File: `crosswalk-2024-2025.csv`. Built 2026-12-03 by `crosswalk.py` from the reviewed match files. Rules are in `definition-spec.md`.

## What it contains

One row for each 2024 entry with a reviewed link to the 2025 inventory. 1,156 of 1,287 entries from 2024.

| Link | Meaning |
|---|---|
| continues | Same use case in 2025, same or nearly the same name. |
| renamed | Same use case in 2025 under a new name. |
| merged | Two or more 2024 entries reported as one entry in 2025. Each 2024 entry has its own row. |
| retired | The agency marked the use case retired, in 2024 or in 2025. |
| cots | A commercial product used as sold. It left the individual list for the 2025 commercial product file, or falls under spec 1.7. |

## Columns

| Column | Content |
|---|---|
| agency | Agency abbreviation. |
| key_2024 | 2024 key. See Keys. |
| name_2024, bureau_2024 | As reported in 2024. |
| link | Link type, from the table above. |
| key_2025 | 2025 key. Blank when no individual 2025 entry exists. |
| id_2025 | The agency's 2025 identifier in the OMB file, where one was reported. |
| name_2025, bureau_2025, stage_2025 | As reported in 2025. |

## Keys

- DOJ and VA keys are the agency's own identifiers. VA changed format between years: VA-36 in 2024 is VA-24-36 in 2025.
- Other agencies have no identifier that carries across both years. Their keys give row order within the agency in the OMB files: `2024_consolidated_ai_inventory_raw_v2.csv` and `2025_individually_reported_AI_use_cases.csv`. H24-001 is the first HHS row in the 2024 file. H25-001 is the first HHS row in the 2025 file.
- Prefixes: H for HHS, D for DOI, N for NASA, E for DOE, U for USDA, S for DHS.

## What it leaves out

- 131 entries from 2024 have no 2025 counterpart and no retirement record. They are not listed. The study reports them only as a total across the eight agencies, 10.2 percent.
- Subtracting an agency's rows from its 2024 count gives a ceiling for that agency, not a finding. Text review can miss renamed entries, so some unlisted entries may continue under a name the review did not match. The study does not publish per agency figures for entries with no counterpart.
- New 2025 entries with no 2024 record are not listed.

## Limits

- One analyst reviewed every link, with proposals from an AI-assisted rater. A blind test on VA identifiers measured the error of the review method. See the brief.
- The agencies were selected for size and for the reporting patterns under study. They are not a random sample and not the whole government.
