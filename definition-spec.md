# Definition spec: Federal AI Inventory Restatement

Version 1.9, 2026-12-04. Locked when committed to the repo.

This spec fixes every definition and rule the build uses. It was committed after the DOJ and HHS pilots and before the eight-agency build. After it is locked, a change requires a dated entry in the amendment log, and any results produced under the earlier version are rerun.

## 1. Scope

- Transition: the 2024 inventory to the 2025 inventory.
- Unit of analysis: one individually reported use case.
- Agencies: DOJ, HHS, VA, DOI, NASA, DOE, USDA, and DHS, from 2026-12-02. They were selected for size and for the reporting patterns under study, not drawn at random. The remaining agencies are an optional second phase.
- Out of the use case count: the 2025 commercial product grid. It records agency by category certifications, not use cases. It is used only as evidence for the `cots` label.

## 2. Baselines

- Primary 2024 baseline: OMB's revised file, 2,133 use cases.
- Sensitivity baseline: OMB's original file, 1,757 use cases. Every headline growth figure is also reported against it.
- 2025 count: OMB's individually reported file, 3,611 use cases.
- The revised file is primary because it is the complete 2024 inventory. The original file is a December 2024 snapshot missing several agencies.

## 3. Sources of record

- Counts come from the OMB consolidated files.
- Matching uses the agency's own file when it carries identifiers that OMB's file lacks.
- When an agency file and OMB disagree on a count, the difference is reconciled row by row and logged. Neither source is silently preferred.
- Agency files no longer hosted may come from the Internet Archive. The capture URL and date go in the manifest.
- Every source file is committed under data/raw with its URL, retrieval date, size, SHA-256 hash, and encoding in data/raw/manifest.csv.

## 4. Text handling

- Identifier normalization: uppercase, spaces removed, every dash character made a plain hyphen, leading zeros dropped from the number. Agencies format ids inconsistently, sometimes within one agency.

- Each file is decoded with the encoding recorded in the manifest. Agency files are not assumed to be UTF-8.
- Normalization for all comparisons: Unicode NFKC, curly quotes to straight, en and em dashes to hyphens, whitespace collapsed, lowercase.
- Name key: the normalized name with everything except letters and digits removed.
- Word set: words of three or more characters from the name and description fields, minus a fixed stop list. The stop list is the one in hhs-match.py.

## 5. Matching

Matching links each 2024 use case to its 2025 counterpart, if one exists. Tiers run in order. A use case matched at one tier is not passed to the next.

1. **Identifier.** Both years carry the same agency identifier.
2. **Disclosed rename.** The 2025 name field states the prior name, for example "Renamed: X Previously: Y" or "previously named Y." The prior name is matched against 2024 names by name key.
3. **Exact name.** Same name key, within the same operating division.
4. **Mutual best match.** Within the same operating division, each is the other's highest scoring candidate, with a score of at least 0.6.
5. **Manual review.** Everything left.

Scoring: the higher of name similarity (sequence ratio on name keys) and word overlap (Jaccard on word sets).

Blocking: candidates come from the same operating division. When a division has no rows in the other year, or the 2024 entry is filed at department level, the whole agency is the pool.

Matching error: DOJ's identifier-matched pairs give the calibration. Text matching alone finds the true partner 86 percent of the time at best. Misclassification runs from about 14 percent at a 0.5 threshold to about 26 percent at 0.9. These rates are carried into the range for agencies without identifiers.

## 6. Labels for 2024 use cases

Every 2024 use case gets exactly one label. When more than one could apply, the first in this list wins.

| Label | Rule |
|---|---|
| `retired` | The agency's own 2024 stage is retired. No other evidence qualifies. |
| `continues` | Matched one to one, at tier 1, 3, or 4, with the same or nearly the same name. |
| `renamed` | Matched one to one, under a new identifier or a clearly different name. Includes tier 2. |
| `merged` | The matched 2025 entry also carries another 2024 entry, or several 2024 entries point to one 2025 entry. |
| `cots` | No individual 2025 entry, the use is a listed commercial product use, and the agency certified a matching 2025 grid category as in use. |
| `scope` | No individual 2025 entry, and either the 2024 entry states the AI is unused or not AI, or its 2024 commercial category has no 2025 equivalent. |
| `gone` | Active in 2024, no 2025 counterpart after the search in section 6a, and no documented reason. |
| `unsure` | Still unresolved after review against the full agency 2025 list. |

Rules settled by the pilots:

- An active use case that vanished is `gone`, even when it probably ended. Only the agency's own disclosure makes it `retired`.

## 6a. Search before gone

The candidate list from the matcher is a starting point, never the search. On VA, the true partner of a renamed entry was outside the top 3 candidates for 26 of 35 rows. A reviewer who stayed inside the candidates labeled 86 percent of real continuations as gone.

Before a row is labeled `gone`, the reviewer searches the agency's full 2025 list for:

1. The product or vendor name, and any short form or acronym.
2. Two or three distinctive words from the 2024 purpose.
3. The program or system name, if one is given.

The search covers every office in the agency, not only the 2024 office. Entries moved between offices in all three pilot agencies. The terms searched are recorded in `notes`. A `gone` label with no recorded search is invalid and returns to review.

Review sheets list the three candidates and state at the top that the full list must be searched.
- A merge target is often an entry that already continues an older use case. Manual review uses the full agency 2025 list, never a list of new entries alone.
- An agency that filed no 2025 grid cannot produce a `cots` label. Its vanished commercial uses are `gone`.
- A 2025 identifier reused for a different use case is logged as a persistence violation and treated as unmatched.

Commercial category alignment between 2024 and 2025 follows the crosswalk in the brief: matched, reworded, 2024 only, and 2025 only.

## 7. Categories for 2025 use cases

- `continuation`: the counterpart of a 2024 use case labeled continues, renamed, or merged.
- `new`: no 2024 counterpart.
- `retired, traced`: marked retired and matched to a 2024 entry.
- `retired, backfilled`: marked retired, absent from 2024, present in 2023.
- `retired, untraced`: marked retired with no match in 2024 or 2023.
- `duplicate`: a second row for the same use case. Removed before any growth figure.

## 8. Rulesets

The headline is a range across two rulesets. They differ only on judgment calls.

| Judgment call | Strict ruleset | Loose ruleset |
|---|---|---|
| Matching threshold for review candidates | 0.5 | 0.8 |
| `unsure` rows | Counted as continuations | Counted as gone, and the 2025 candidate as new |
| Reworded commercial categories | Counted as `cots` | Counted as `gone` |
| Placeholder entries consolidated into one 2025 entry | `merged` | `merged` |

Strict minimizes genuine new use cases. Loose maximizes them.

The rulesets were not run in the eight-agency build. Every review row was resolved, so no `unsure` rows remained. The headline range comes from the research judgment bounds in section 9 instead.

## 9. Rulers

- **2024 ruler:** the 2025 count restated at 2024 granularity and scope. Merged, cots, and scope rows are added to the 2025 count.
- **2025 ruler:** the 2024 count restated at 2025 granularity and scope. The same rows are removed from the 2024 base. Dropped 2026-12-02. The headline uses the 2024 ruler only.
- For the commercial component, the 2025 ruler is exact. The 2024 ruler is a floor, because commercial uses that began in 2025 have no use case records.
- Research and development scope: 2024 excluded research use cases, with limited exceptions. 2025 includes research whose purpose is to develop an AI application for agency use. The scope component is measured by a field rule, not by judgment: an entry counts as research when its topic area is Science and its stage is not Deployed. Applied to active 2025 entries with no reviewed 2024 link. Restated in one direction only: removed from 2025 under the 2024 ruler.
- Judgment labels (`research-app`, `research-basic`, `operational`) are reported beside the rule as a check, never as the estimate. Two raters agreed on 13 of 40 sample rows, kappa 0.09, so the judgment cannot carry the figure.
- Entries whose benefits text says the AI was automatically integrated without an identified benefit are software list entries, not use cases. Under the 2024 ruler, active 2025 entries of this kind with no 2024 link are removed from the 2025 count as their own step.
- The gap between rulers that comes from applying the same adjustments to two different bases is arithmetic. It is not reported as a finding.

## 10. Headline metrics

- Published growth, against the revised 2024 baseline. VA's 2024 count uses VA's own file, 227 entries, where OMB's file lists 229. The difference is logged in the brief.
- Growth with duplicates removed.
- Growth in active use cases: entries the agency marks retired are excluded in both years. Uses the agency's own stage field. No judgment calls.
- Restated growth under the 2024 ruler, with a range from the research judgment bounds.
- Continuity rate: 2024 use cases that continue in some form.
- Disappearance rate: share of 2024 use cases labeled gone. Aggregate only.
- Verified residual rate, from section 12.
- Gross turnover: new 2025 entries and vanished 2024 entries, next to net growth.

## 11. Sampling

- Agencies with 60 or fewer review rows: every row is reviewed.
- Larger agencies: every commercial-flagged review row, plus a random sample of 40 from the rest.
- Seed: 20261111 for every agency.
- Sample counts are scaled to the pool with a finite population correction and reported with a 95 percent range.

## 12. Verification

- **Single analyst.** One analyst runs this study. No second human rater is used. This is stated on the methods page as a limitation.
- **Blind test against identifiers.** VA has identifiers in both years, so it supplies ground truth. The analyst labels VA's review rows with the 2025 identifiers masked and no proposals visible. An AI-assisted rater labels the same rows separately. Both are scored against VA's identifiers. Reported: the share of true continuations each rater found, the share wrongly labeled gone, and agreement between the two raters with Cohen's kappa. The false gone rate is used to widen the range on gone estimates for agencies without identifiers. Result, 2026-11-20: see the brief. The analyst's candidate-based review missed most renames. The full-list search found 80 percent of continuations on unseen rows, with a 4 percent false gone rate.
- **Benchmark, not a gate.** 80 percent of true continuations found is the benchmark. Below it, the label rules with the most disagreement are tightened, the change is logged, and the build continues. The result is published whatever it shows.
- **Automatic match spot check.** Where an agency has identifiers in both years, the exact and mutual matches are scored against the identifiers. Elsewhere, a random 30 are reviewed, seed 20261111. More than 5 percent wrong pairs, meaning two or more of 30, triggers a review of every automatic match.
- **Residual check.** A random 50 entries classified as new under the loose ruleset are confirmed against agency records, including prior inventories and public descriptions. The verified rate is reported next to the range.

## 13. Publication rules

- Disappearance results are published as aggregate rates only. No agency or tool is named as having removed a use case.
- Per agency detail stays in results/, which is excluded from the public repo.
- The crosswalk dataset is published with its matches. Gone labels appear only as totals in aggregate tables, never at row level.

## Amendment log

| Date | Version | Change |
|---|---|---|
| 2026-11-12 | 0.1 | Draft from DOJ and HHS pilots. |
| 2026-11-12 | 1.0 | Decisions settled: revised baseline primary, 80 percent blind check bar, 5 percent spot check trigger, gone labels aggregate only. Locked. |
| 2026-11-12 | 1.1 | Blind check replaced by a single-analyst consistency check against an AI-assisted rater. The 80 percent bar becomes a reported benchmark and no longer blocks the build. Single analyst disclosed as a limitation. |
| 2026-11-14 | 1.2 | Added growth in active use cases as a headline metric. Consistency check became a blind test scored against VA identifiers. Automatic matches are scored against identifiers where both years have them. |
| 2026-11-20 | 1.3 | Added section 6a. A `gone` label requires a documented full-list search across offices. Driven by the VA blind test. |
| 2026-11-20 | 1.4 | Added identifier normalization. Research and development scope is now measured by a classified sample where an agency shows the pattern. |
| 2026-11-23 | 1.5 | Scope component moved to a field rule (topic Science, not deployed). Judgment labels kept as a check. Embedded features with no identified benefit counted separately. |
| 2026-11-23 | 1.6 | A 2025 name that cites a prior inventory number is a disclosed link, even when the OMB file lacks the number. Retirement is read from both years' stage fields. Duplicate 2024 entries under one name are labeled merged and counted separately from consolidation. |
| 2026-11-25 | 1.7 | A 2024 entry for a commercial product used as sold is labeled cots when it has no 2025 individual entry, whether or not the 2025 commercial file has a matching row. The 2025 file has fixed categories, so a use outside them has no place to be reported. An agency-built tool on a commercial platform is not covered and follows the usual gone rule. A matching row is recorded in notes when one exists. |
| 2026-12-04 | 1.8 | Software list entries are removed from the 2025 count as their own step, not grouped with the commercial product adjustments. Matches the eight-agency restatement in the brief. |
| 2026-12-04 | 1.9 | Scope set to eight agencies. 2025 ruler dropped. Rulesets not run, range from research judgment bounds. Research scope rule applies to entries with no reviewed 2024 link. VA 2024 count source stated. Provenance line corrected: the spec followed the DOJ and HHS pilots. |
