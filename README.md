# Federal AI Inventory Restatement

A study by The Mallory Group.

**Site:** [rmallorybpc.github.io/federal-ai-inventory-restatement](https://rmallorybpc.github.io/federal-ai-inventory-restatement/)

## The question

Federal agencies publish an inventory of their AI use cases each year. The counts are quoted as a measure of how fast government is adopting AI.

Between the 2024 and 2025 inventories, OMB changed the reporting rules. Research meant to build AI for agency use came into scope. Commercial products moved to a separate file. Some agencies merged entries. Others listed software that has AI built in but no stated use.

This study asks one question. How much of the reported growth survives when both years are counted under the same rules?

## The answer

At eight large agencies, published use cases grew 97.4 percent from 2024 to 2025.

Counted under the 2024 rules, growth is 48.0 percent. Depending on how research entries are judged, the range is 33.8 to 56.4 percent.

Growth is still large. It is about half of what the published counts suggest.

| Step | 2025 | 2024 | Growth | Change |
|---|---|---|---|---|
| Published | 2,540 | 1,287 | 97.4% | |
| Retired entries removed, both years | 2,315 | 1,214 | 90.7% | -6.7 |
| Commercial products added back | 2,350 | 1,214 | 93.6% | +2.9 |
| Merged entries split back out | 2,379 | 1,214 | 96.0% | +2.4 |
| Software list entries removed | 2,348 | 1,214 | 93.4% | -2.6 |
| Research entries removed | 1,797 | 1,214 | 48.0% | -45.4 |

For VA, the 2024 count uses VA's own file, 227 entries. OMB's file lists 229. On OMB's count, published growth is 97.1 percent and restated growth is 47.8 percent.

## What drives the gap

- **Research entries.** 2025 rules brought in research meant to build AI for agency use. 2024 rules excluded nearly all research. This one change accounts for most of the gap, and one agency accounts for most of it.
- **Retired entries.** Both years list use cases the agency had already retired. They are removed from each year's count.
- **Commercial products.** In 2025, many commercial tools moved to a separate file with fixed categories. They are added back so 2025 counts them the way 2024 did.
- **Merged entries.** Some agencies combined several 2024 entries into one 2025 entry. They are split back out.
- **Software list entries.** 31 entries at one agency list software with AI built in and no identified benefit. They are not use cases.

## What else the study found

- 131 of 1,287 use cases from 2024, or 10.2 percent, have no 2025 counterpart and no retirement record. This is reported as a total only.
- A random check of 50 entries counted as new found 40 that are new. 6 were research the rule missed. 4 were software list entries. None were missed matches to a 2024 entry.

## Caveats

- **Eight selected agencies.** DOJ, HHS, VA, DOI, NASA, DOE, USDA, and DHS hold 60 percent of 2024 use cases and 70 percent of 2025 use cases. They were selected for size and for the reporting patterns under study. They are not a random sample.
- **One analyst.** Every link was reviewed by one analyst, with proposals from an AI-assisted rater. A blind test on VA identifiers measured the error of the review method.
- **Judgment calls.** Research scope uses a field rule, with a judgment range from two review samples. The headline is the rule. The range is the judgment.
- **No agency is named for disappearances.** Those figures appear only as a total.

## For technical readers

### Key files

| File | What it is |
|---|---|
| [federal-ai-inventory-restatement-brief.md](federal-ai-inventory-restatement-brief.md) | The study brief. Design, every agency result, decisions, and revision log. |
| [definition-spec.md](definition-spec.md) | The rules. Labels, the research field rule, commercial product rule, and search requirements. |
| [data/crosswalk/crosswalk-2024-2025.csv](data/crosswalk/crosswalk-2024-2025.csv) | Every reviewed link from a 2024 entry to the 2025 inventory. 1,156 rows. |
| [data/crosswalk/README.md](data/crosswalk/README.md) | How to read the crosswalk: link types, columns, and keys. |
| [data/raw/manifest.csv](data/raw/manifest.csv) | OMB source files with commit, retrieval date, and SHA-256 hash. |
| [restate-eight.py](restate-eight.py) | Builds the six-step restatement table. |
| [crosswalk.py](crosswalk.py) | Builds the public crosswalk. |
| [residual-sample.py](residual-sample.py) | Draws the random check of entries counted as new. |
| [agency-match.py](agency-match.py) | Proposes 2024 to 2025 matches for one agency, for review. |
| [pilot-convert.py](pilot-convert.py) | Converts the DOJ and VA pilot files to the common review format. |

Other scripts in the root are earlier pilot, inspection, and check steps. The brief says where each was used.

### Data sources

- [OMB 2024 Federal AI Use Case Inventory](https://github.com/ombegov/2024-Federal-AI-Use-Case-Inventory)
- [OMB 2025 Federal Agency AI Use Case Inventory](https://github.com/ombegov/2025-Federal-Agency-AI-Use-Case-Inventory)
- Snapshots of both, pinned to a commit, are in [data/raw](data/raw). DOJ, HHS, and VA files published by the agencies are in [agency-files](agency-files).

### Rerunning the figures

The scripts run with Python 3 and pandas. They read the OMB files from a local `sources/` folder and the review labels from a local `results/` folder.

1. Copy `data/raw/omb-2025` to `sources/2025-Federal-Agency-AI-Use-Case-Inventory/Data`.
2. Copy `data/raw/omb-2024` to `sources/2024-Federal-AI-Use-Case-Inventory/data`.
3. Run `python restate-eight.py`, then `python crosswalk.py`.

The review files in `results/` are not published, because they carry per agency figures for entries with no counterpart. The crosswalk carries every link the restatement uses, so each step can be checked against it.

### Site

The site is built from the `site/` folder and deployed by GitHub Actions on each push to main. See [.github/workflows/pages.yml](.github/workflows/pages.yml). Styles come from the TMG design system in [tmg.css](tmg.css).

## About

The Mallory Group publishes research on how federal technology is measured and on talent in sports. This is the second study in the measurement lane, after [Federal AI Spend Audit](https://rmallorybpc.github.io/federal-ai-spend-audit/).
