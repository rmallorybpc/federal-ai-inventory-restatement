# Federal AI Inventory Restatement

One line: test how much of the reported growth in federal AI use cases survives a constant definition restatement. OMB changed its own reporting rules mid series, and the resulting counts are still cited as an adoption trend.

Status: revised after scoring. Changes are listed in the revision log at the end.

## Origin and fit

This runs on the measurement fragility thesis, not the transfer thesis. It is the second study in the lane opened by Federal AI Spend Audit. That study found that headline federal AI counts shift 19 percent based solely on keyword list width.

The portfolio reason for choosing this lane: seven of the published research pieces are talent portability in sports, and that lane is near saturation. The AI and systems group holds four items. Three are tools and only one is a research finding. This study adds a second finding to the underbuilt lane that matches the working domain.

## Research question

Primary: decompose the year over year change in reported federal AI use cases between the 2024 and 2025 inventories into its component causes. Report what share of the published change survives restatement under a constant definition.

Components are signed. A rule or composition change can inflate or deflate the published figure, so restated growth can be larger or smaller than published growth.

The headline is a range, not a point. It is computed under two or more explicit classification rulesets. See the analyst discretion section.

Restatement runs in both directions where the data allows. Restate the earlier year under the newer rules. Restate the later year under the older rules. If the two restatements disagree about the size of the change, the choice of ruler is itself load bearing, and that disagreement is the finding.

Both directions depend on the field crosswalk check. If the 2024 records lack the fields the M-25-21 scope rule needs, the newer ruler cannot be applied to the earlier year. In that case the study runs the direction the data supports and states the limit plainly.

## Conventional wisdom under test

Inventory growth is read as adoption growth. Published counts are quoted as a barometer of federal AI uptake. The claim under test is that the reported change differs materially from the real change in AI use because of reporting rule changes, agency composition changes, and recategorization. The difference can run in either direction.

Numbers in circulation that this speaks to: roughly 700 use cases in the 2023 consolidated list against 2,133 publicly reportable use cases across 41 agencies in 2024. A GAO cut of 12 selected agencies reported 1,110 use cases in 2024 against 571 the prior year, with generative AI use cases at 282 against 32.

## Self-differentiation risk, stated up front

The obvious objection is that Federal AI Spend Audit already showed a federal AI headline moving on definition choice. A second study concluding the same thing adds little.

The defense rests on what each study targets.

- Spend Audit tested sensitivity on a hypothetical. It showed how a count would move if an analyst chose a different keyword list. No published trend rested on that list.
- This study tests a number already in circulation. The inventory counts are quoted as an adoption trend. OMB changed the reporting rules between years while that trend kept being cited.

Spend Audit showed the scale is sensitive. This study checks whether a specific published reading is wrong.

The mechanism difference supports this but cannot carry it alone. Described by mechanism, both studies reduce to the same takeaway: the federal AI number moves on definition. The target is what separates them.

This should be scored on whether that distinction holds, not assumed to hold.

## Analyst discretion inside the method

The decomposition assigns every changed record to one of five buckets. Each assignment is an analyst judgment. A reworded entry could be a recategorization or a genuine new use case. A DHS commercial off the shelf consolidation could be a scope change or a composition change. Reasonable analysts will split these differently.

Spend Audit found that analyst discretion moves a federal AI headline by 19 percent. A single point estimate here would carry the same weakness this study sets out to measure.

The response is to make discretion part of the method.

- Run the full decomposition under at least two classification rulesets, strict and loose. A middle ruleset is optional.
- Strict: a record counts as genuine new only when it has no plausible prior year match by identifier or by description, and no documented rule or composition explanation applies.
- Loose: a record counts as genuine new whenever its identifier is new and no documented rule or composition change applies.
- Report the headline as a range across rulesets.

Target headline form: under every classification ruleset tested, the share of reported growth that is genuine falls between X and Y.

Exact ruleset text is locked in the definition spec before any classification starts.

## Residual verification

Genuine new use cases are the residual. Four buckets are positively identified: composition, scope, retirement, and disappearance. Genuine growth is what is left over, and it is also the headline.

A residual absorbs all classification error in the exercise. That error does not cancel. A systematic tendency to under-assign scope changes inflates genuine growth in one direction.

Mitigation: draw a random sample of 50 entries classified as genuine new under the loose ruleset. Confirm each against the agency record, including historical inventory versions and public descriptions. Report the verified rate alongside the range. This converts the residual from an assumption into a measured quantity.

Result, 2026-12-03:

- The residual at the eight agencies is 926 entries before the software list step and 895 after it.
- A random 50 were drawn, seed 20261111. Each was checked by keyword search of the agency's full 2024 list.
- 40 verified as new. 6 are research the field rule missed. 4 are software list entries, now removed by their own step. None continue a 2024 entry that matching missed.
- Of the 46 sampled entries still in the residual, 40 are new, or 87 percent. The 95 percent range is about 74 to 94 percent, Wilson interval.
- The research misses suggest about 117 research entries remain in the residual. Removing them would put restated growth near 38 percent, inside the judgment range.
- Commercial products listed individually in 2025 count as new use, because 2024 rules counted them individually too.

## Differentiation scan result

Two passes. First pass on 2026-09-03. Second pass on 2026-09-16, targeted at GAO, inspector general, and CRS products, plus the think tanks that analyze the inventories.

Verdict: the gap is open. No source separates published growth into genuine new use cases versus rule and composition artifacts. None restates the series under a constant definition. This is the differentiated shape.

Covered by others:

- Narrative, per agency coverage of removals. FedScoop reports State Department removals including a behavioral analytics system, with OMB declining to comment on the removals or on guidance about deleting items. FedScoop also reports DHS deleting its entry for a TSA use case called AskTSA, and ICE moving its license plate capture and analysis tool back to pilot while removing the high impact risk management information.
- Aggregate growth counts and stage breakdowns. GAO has published use case totals, generative AI totals, and deployment stage shares.
- Anecdotal acknowledgment of rule effects. In its generative AI report, GAO notes that DOE and NASA officials attributed a year over year drop to a clarified research and development definition in the 2024 guidance. This is a footnote, not a measurement.
- Agency level inventory quality audits. GAO found IRS lacked a comprehensive quality assurance process for inventory entries as of June 2025. GAO found SBA did not consistently meet reporting requirements and published its first inventory in March 2026. Neither addresses the governmentwide trend.
- No inspector general or CRS product on inventory comparability surfaced.

Closest adjacent work:

- Brookings, April 2026. Matched more than 1,000 use cases across the 2024 and 2025 inventories by agency and name. The match was used only to track risk designation changes. The report says some growth likely reflects guidance changes but does not quantify it. This is the nearest competitor, and the author already has matching infrastructure.
- CDT, April 2026. Argues the roughly 70 percent increase likely understates AI use, because the new consolidated commercial off the shelf category moves common commercial tool use out of the individual count. Not quantified.

New evidence for the thesis:

- Published growth figures for the same transition already disagree. Nextgov reported 105 percent growth against a 2024 base of 1,757. Brookings and CDT reported roughly 69 to 70 percent against a base of 2,133. The 1,757 figure was a December 2024 snapshot across 37 agencies. Same 2025 count, two growth rates, from baseline choice alone.

Design signals for the pilot:

- Rule effects may run in both directions. CDT's argument implies the COTS change deflated the individual count. Artifacts cannot be assumed to only inflate growth.
- Identifier coverage is weaker than the brief assumed. Brookings reports that several 2025 agency inventories, including Education, HHS, State, and GSA, did not include unique use case IDs, and Treasury ID conventions vary by office. It also reports that OMB's consolidated 2023 and 2024 lists excluded IDs. Renamed use cases also defeat name matching.
- The field crosswalk may cut the other way. OMB reduced the number of questions for 2025. Dropped fields could block restating 2025 under the older rules. The new COTS category has no 2024 equivalent field.

Residual risk: Brookings extends its match into a growth decomposition, or GAO issues a governmentwide review of the 2025 inventories. No in-progress GAO product was found.

## Scope decision

Narrow. The 2024 to 2025 transition only.

Reason: this is the single transition where the governing guidance changed, which makes it the cleanest natural experiment. The full 2022 to 2025 panel offers more data, but the early years are messier and less consolidated.

Rescoped 2026-12-02. The study publishes on eight agencies: DOJ, HHS, VA, DOI, NASA, DOE, USDA, and DHS. They hold 1,287 of 2,133 use cases from 2024, or 60 percent, and 2,540 of 3,611 from 2025, or 70 percent. The agencies were not drawn at random. They were selected for size and for the reporting patterns under study: identifiers, commercial product moves, retired entries, and research scope. Results describe these eight agencies, not the whole government. The remaining agencies are an optional second phase. The 2025 ruler is dropped. The headline uses the 2024 ruler only.

## Measurement approach

Decompose the year over year change into mutually exclusive categories:

- Genuine new use cases. Computed as the residual and verified by sample.
- Agency composition change. Agencies entering or exiting reporting. The 2024 inventory covered 41 agencies. The 2025 repository reflects 56 total agency submissions, which include individually reported use cases, consolidated commercial off the shelf entries, or confirmation that AI is not in use. That mix needs unpacking before the counts are comparable.
- Scope and rule changes. OMB amended the scope for reporting AI research and development use cases to align to M-25-21. Recategorization also occurred at agency level, for example DHS moving most common commercial AI use cases into a separate reporting category.
- Disclosed retirements. Use cases marked retired under the OMB instruction.
- Unexplained disappearances. Entries that vanish with no retirement record. Published as an aggregate only. See the framing section.

Headline output: share of published change that survives constant definition restatement. Reported as a range across classification rulesets, under each ruler the data supports, with the verified residual rate alongside.

## Definition spec

Lock before analysis. Definition drift is the known failure mode.

- Use case identity: the OMB unique use case identifier. OMB instructs that retired use cases must be reported as such in the inventory immediately following the year the use case was last operational. After that, the identifier must not be repeated. This persistence rule is the load bearing assumption for matching. It is an instruction to agencies, not a guarantee, and the identifier pilot measures how well it holds.
- Retired: present in the inventory with a retired status.
- Disappeared: identifier present in the prior year, absent in the current year, with no retired record.
- In scope: pin one scope rule per ruler and hold it. The two rulers are the prior guidance scope and the M-25-21 scope.
- Commercial off the shelf entries: decide inclusion explicitly, since consolidated COTS reporting is a category that moved.
- Classification rulesets: strict and loose rules written out in full, with worked examples for reworded entries and COTS consolidations.
- Verification sample: sample size, draw method, and what counts as confirmation against the agency record.

## Sample picture

No rare cell problem at the top line. Thousands of use cases across both years. This inverts the constraint that governed the NHL PTO study.

One cell may be rare and is flagged for the n-count gate: unexplained disappearances. Sketched, not counted. If that cell is small, it stays a secondary observation and no framing should lean on it.

All counts above are from published sources. The decomposition shares are not yet counted.

## Feasibility checks

Two checks run together before the build depends on either.

Pilot sequence: DOJ first, then HHS as a second increment once DOJ verifies. DOJ publishes identifiers, so it tests matching under good conditions. HHS did not publish identifiers in 2025, so it tests the fallback matching key. The first DOJ check reproduces DOJ's published counts before any matching: 240 use cases in the OMB 2024 file, and 315 in 2025, which DOJ reports as a 30.7 percent increase.

Identifier stability pilot. Measure what share of prior year identifiers can be matched into the current year. Agencies have deleted entries outright rather than marking them retired, so identifier discipline is likely uneven. The match rate is reported as a finding whatever it shows. A low rate is a disclosure integrity result on its own and is publishable in short form. That gives the study a floor if the full decomposition fails.

Field crosswalk check. Compare the fields in the 2024 records against what the M-25-21 scope rule requires. This determines whether bidirectional restatement is available. The disagreement between rulers is the sharpest possible result, so this check protects the most important claim in the design.

## Data findings from source pull

Recorded 2026-11-03. These come from the OMB consolidated files only. No agency files read yet.

Baselines:

- Both 2024 baselines are OMB files in the same repo. The original file holds 1,757 rows. The revised v2 file holds 2,133 rows. The commit adding v2 says 376 use cases were added. The two circulating growth rates trace to which file each outlet used.
- 2025 individually reported file holds 3,611 rows, matching OMB's published count.

Encoding:

- 2024 original: UTF-8. 2024 v2: Windows-1252. 2025 files: UTF-8.
- Text matching requires per-file decoding, then normalization of quotes, non-breaking spaces, and whitespace. Some fields contain run-together words, so exact string matching is not a safe key.

Schema:

- 2024 original and v2 share a 62-column layout. Labels differ: coded names in the original, question text in v2. Columns align by position.
- 2025 has 36 columns.
- The 2024 consolidated files carry no use case identifier. OMB's 2024 data dictionary starts at field 2 under its identifier section. ID matching needs agency-hosted 2024 files for every agency.
- The 2025 file carries an id column, but coverage is uneven. HHS (447 rows), State (60), TVA (59), and Education (56) have no ids. HHS is the largest agency in 2025.

Stage:

- 2024 stage values: Initiated, Acquisition and/or Development, Implementation and Assessment, Operation and Maintenance, Retired, plus several nonstandard values. 2025 values: Pre-deployment, Pilot, Deployed, Retired. A stage crosswalk is needed. Retired exists in both.
- Retired rows are inside both published totals: 142 in 2024 v2, 314 in 2025. 2025 also has 338 rows with blank stage.

Commercial product reporting:

- The 2025 COTS file is an agency by category grid, not a list of use cases. 900 rows: 45 agencies by 20 categories. Each row certifies use or non-use. It cannot be counted alongside use cases.
- 2024 field 10 flags use cases implemented solely with a listed commercial product. 436 of 2,133 rows carry a listed category. Two carry off-list text. 47 are blank.
- Category alignment between the 2024 list and the 2025 grid:
  - Matched or near-identical: 11 categories, 155 flagged 2024 rows.
  - Reworded in 2025, scope changed: 4 categories, 225 rows. Includes searching for information, the largest 2024 category at 177 rows.
  - Present in 2024 only: 3 categories, 56 rows.
  - New in 2025 only: 4 categories, including document drafting and code generation. 2024 rows that would fall here were not flagged and need text classification.

Restatement feasibility:

- 2024 under 2025 rules: feasible for the COTS change by dropping flagged rows. Reworded categories map onto the strict and loose rulesets. The four new categories need text classification, which adds analyst discretion.
- 2025 under 2024 rules: not feasible for the COTS change. Uses moved into the grid have no individual record to add back.
- R&D scope change: not observable in either file, since excluded R&D was never reported. Estimable only from agency notes.
- Bidirectional restatement holds for some components only. The headline must say which components were restated in which direction.

Preliminary arithmetic, not findings:

- Excluding retired rows from both years moves published growth from 69.3 percent to 65.6 percent.
- If every flagged 2024 commercial use left individual reporting in 2025, the restated 2024 base falls. Matched categories only: growth of about 83 percent. Matched plus reworded: about 106 percent.
- Both bounds assume flagged uses vanished from the 2025 individual file. The DOJ pilot shows this fails for at least one large agency. Treat both figures as upper bounds, not estimates.
- Direction: the COTS rule change likely deflated published growth. This supports the signed decomposition.

## DOJ pilot results

Completed 2026-11-11. First increment of the identifier stability pilot. Per agency detail, including tool names, stays in results/ and out of the public repo.

Reconciliation:

- DOJ's own 2024 file has 241 rows. One is a placeholder recorded as removed for administrative error. OMB dropped it. DOJ had 240 real use cases, and OMB's count is correct.
- OMB's 2025 file has 314 DOJ rows but 312 distinct ids. Two use cases are listed twice. Published DOJ growth overstates by 2.

Identifiers:

- 79.2 percent of 2024 ids reappear in 2025 (190 of 240).
- 8 use cases continue under a new id. Each one breaks OMB's rule that identifiers persist.
- 59 of 191 id-matched pairs changed name. 17 changed substantially. A recurring pattern: a named product in 2024 became a generic function label in 2025.

Restatement:

| Measure | 2024 base | 2025 count | Growth |
|---|---|---|---|
| Published | 240 | 314 | 30.8% |
| Duplicates removed | 240 | 312 | 30.0% |
| 2024 ruler | 240 | 330 | 37.5% |
| 2025 ruler | 222 | 312 | 40.5% |

- Under either constant ruler, DOJ growth runs 7 to 10 points above published. Consolidation shrank the 2025 count.
- The gap between the two rulers is arithmetic, not a finding. Both rows use the same 18 merges. A ruler disagreement counts as a finding only when the rulers adjust different components.

Commercial product reporting:

- DOJ is not in the 2025 COTS grid. Neither are several other agencies with individual use cases. The grid is a partial roster, which makes it a composition issue.
- DOJ flagged 18 uses as commercial in 2024. 14 continue in the 2025 individual file. DOJ kept reporting commercial tools one by one, so the COTS rule barely affected its growth.
- DOJ left its 2024 commercial flag blank on 223 of 241 rows. A blank does not mean non-commercial.
- Full build, 2026-12-02: 9 DOJ entries from 2024 for commercial products used as sold have no 2025 individual entry. They are labeled cots under spec 1.7.

Matcher calibration, for agencies without identifiers:

- Text matching alone finds the true 2025 partner 86 percent of the time at best. The true partner is in the top 3 candidates 93 percent of the time.
- Misclassification runs from about 14 percent at a low threshold to about 26 percent at a high one. No threshold does better than 14 percent.
- At the low threshold, errors are wrong pairings. At high thresholds, errors are missed matches, which count as one disappearance plus one new entry.
- The threshold is the ruleset knob. Low maps to strict, high maps to loose. Each ruleset now carries a measured error rate.
- Calibrated on DOJ only. HHS may describe use cases differently.

Method notes for the definition spec:

- Labels: continues, merged, renamed, retired, gone, scope, cots, unsure.
- Retired requires the agency's own retired status. An active use case that vanished is gone, even when it probably ended.
- A 2025 entry that already carries a 2024 id makes any second 2024 match a merge, not a rename.
- Manual review needs the full agency 2025 list. A partial list of new ids hides every merge target.
- Label agreement was 39 of 50, but the review was guided by proposals. It is not inter-rater evidence. A blind second rater is needed for that, best done on HHS.

## HHS pilot results

Completed 2026-11-12. Second increment of the identifier stability pilot. HHS's 2024 file has ids. Its 2025 file has none, so every match comes from text. Per agency detail stays in results/.

Reconciliation:

- 2024: 271 use cases in HHS's own file, OMB's original file, and OMB's revised file. Both 2024 baselines agree for HHS.
- 2025: 446 in HHS's own file, 447 in OMB's. OMB carries one HHS entry that HHS's public file does not.
- Both HHS files are Windows-1252, with extra header rows in the 2024 file.

Matching:

- 140 of 271 entries keep the exact same name. 15 more are strong two-way matches. 116 needed review.
- HHS names either stay the same or change completely. Match scores barely moved between thresholds of 0.6 and 0.9.
- HHS disclosed 10 renames inside the 2025 name field, written as "Renamed: X Previously: Y." The matcher missed them. The full build should read that text.
- Matching within an operating division was the right design. Cross-division matches at 0.5 to 0.6 were all false.

Retired anchor:

- HHS defines a 2025 retired entry as one reported in the prior year's inventory. 49 entries are marked retired.
- 33 match a 2024 entry. 5 match only the 2023 inventory and were absent from 2024. 11 match nothing in either year.
- The matcher miss rate for HHS is at most 25 percent, in line with the DOJ calibration. It is a ceiling, because some of the 11 may never have been reported.

Review design:

- All 15 commercial rows, plus a random 40 of the remaining 101, seed 20261111.
- Labels were proposed, then confirmed by the reviewer. Agreement was 53 of 55, but the review was guided. It is not inter-rater evidence.

Outcomes:

- Per agency outcome tables are kept in results/, out of the public repo. See the cross-agency section for combined figures.
- The 155 exact and mutual matches were not reviewed at HHS. VA later tested these tiers against identifiers.

Commercial product reporting:

- HHS certified all 20 categories in its 2025 grid. DOJ filed no grid.
- All 15 uses HHS flagged as commercial in 2024 left the individual list. 12 map to a 2025 grid category. 3 belong to 2024 categories that no longer exist, so they left reporting entirely.
- This is the first direct evidence that the COTS rule shrank an agency's individual count. DOJ and HHS behaved in opposite ways under the same rule.

Restatement:

| Measure | 2024 base | 2025 count | Growth |
|---|---|---|---|
| Published | 271 | 446 | 64.6% |
| 2024 ruler | 271 | 464 | 71.0% |
| 2025 ruler | 253 | 446 | 76.0% |

- Under either constant ruler, HHS growth runs 6 to 11 points above published. Same direction as DOJ.
- The 2025 ruler row is exact for the COTS component. The 2024 ruler row is a floor, because commercial uses that began in 2025 have no use case records.
- The gap between rulers is still arithmetic, not a finding.

## VA results

Completed 2026-11-14. First agency of the full build. VA has ids in both years, in two formats.

Reconciliation:

- 2024: 227 use cases in VA's own file, 229 in both OMB files. OMB carries two entries VA's posted file lacks.
- 2025: 367 in VA's file and in OMB's, with identical ids.

Identifiers:

- VA changed its id format. VA-36 in 2024 became VA-24-36 in 2025. No id matches directly, but the number carries over.
- On the number, 222 of 227 ids from 2024 reappear, or 97.8 percent. Names confirm the crosswalk: 151 identical, 40 close, 31 renamed.
- 143 entries carry a 25 prefix and are new. 102 of those are pre-deployment.

Matcher test against identifiers:

- With ids hidden, the matcher made 187 automatic matches. 3 were wrong, or 1.6 percent. This passes the spot check in the definition spec.
- All 148 exact name matches were right. All 3 errors were in the mutual best tier, 3 of 39.
- 40 rows fell to review. 35 were real continuations with changed names. For 26 of them the true partner was not in the top 3 candidates.
- Manual review from candidate lists can mistake a renamed entry for a vanished one. The blind test below measured how often.

Blind test against identifiers, 2026-11-20:

- 40 VA review rows. VA's ids were masked. 35 rows have a real 2025 partner and 5 do not.
- The analyst worked mostly from the matcher's three candidates. The AI-assisted rater searched the full 2025 list. Ten rows had appeared in earlier output and are excluded for the AI rater.

| On 25 unseen rows with a real partner | Analyst | AI-assisted rater |
|---|---|---|
| Continuation found | 2 (8%) | 20 (80%) |
| Wrong partner | 1 | 4 |
| Wrongly labeled gone | 22 (88%) | 1 (4%) |

- Both raters labeled all rows with no partner as gone or unsure, apart from one false match by the AI rater.
- Agreement between raters was 22 percent, kappa 0.04.
- The difference is the search method, not the rater. Review from candidate lists labels most renamed entries as gone. Full-list search does not. The definition spec now requires a documented full-list search before any gone label.
- The AI rater knew from earlier output that most rows had partners. That hint may have pushed it to search harder. The analyst saw the same hint and still labeled by candidates, so the method effect is not explained by the hint.

Retired entries:

- 74 of VA's 367 entries in 2025 are marked retired, against 1 in 2024. 73 carry a 2024 id.
- Published growth is 61.7 percent. Growth in active use cases is 29.6 percent.

Commercial product reporting:

- VA flagged 63 of 227 use cases as listed commercial products in 2024. Some flags look loose.
- 59 of the 63 still appear in the 2025 individual list, even though VA filed a grid with 9 categories.
- Full build, 2026-12-02: 2 VA entries are labeled cots.
- 19 entries flagged as commercial in 2024 are marked retired in 2025. The commercial file does not name the same products, so they stay retired.

## DOI results

Completed 2026-11-23. Second agency of the full build. The OMB 2024 file carries no DOI ids.

Reconciliation:

- 2024: 180 entries in the OMB file. 2025: 247 entries, one with no name.
- Name matching alone linked 6 of 180. DOI reworded most names, so name scores were not enough.

Disclosed links:

- 125 of 247 entries in 2025 carry a tag in the name that cites a 2024 inventory number. The numbers are DOI's internal ones. The OMB 2024 file does not carry them.
- The tags settled most matches. They also exposed errors in the name matcher. Three pairings that scored 0.6 or higher were wrong, and the tag pointed to the right entry.
- 8 tagged entries have no row in the OMB 2024 file. DOI says they existed in 2024. The published file left them out.
- Definition spec rule: a 2025 name that cites a prior inventory number counts as a disclosed link, even when the OMB file lacks the number.

Labels, 180 entries from 2024: 87 continue, 18 renamed, 26 merged, 11 retired, 3 counted as cots under spec 1.7. The rest have no counterpart and are counted in the aggregate rate only.

Findings:

- Retirement was disclosed in the 2025 file, not the 2024 file. 13 entries in 2025 carry the stage Retired. 11 trace to 2024. The build checks both years for retirement.
- Half the merges are 2024 duplicates. Six pairs were listed twice in 2024 under the same name. The duplicates inflated the 2024 base. They are separate from consolidation.
- Active growth, with each year's retired entries excluded, is 30.0 percent, 180 to 234. 116 active entries in 2025 have no 2024 link.
- The commercial product file lists 20 rows for DOI. They are categories of use, not tools. A tool that moved there cannot be matched unless the product is named. The cots label is undercounted at every agency for this reason.

## NASA results

Completed 2026-11-23. Third agency of the full build.

- 2024: 18 entries. 2025: 425, of which 5 are retired.
- All 18 entries from 2024 link to 2025. 17 continue. One is marked retired in the 2025 file. 17 match by exact name, and one spells out an abbreviation.
- All 18 were in production or in mission in 2024. None were in development. The 2024 file reads as a list of operational tools, which fits the 2024 exclusion of research.
- About 400 active entries in 2025 have no 2024 link. The agency does not cite prior inventory numbers, so no hidden links remain.
- Matching does not shrink this agency's scope pool. The field rule count of 355 stands, with the judgment range of 256 to 355.

## DOE results

Completed 2026-11-23. Fourth agency of the full build.

- 2024: 79 entries, 1 marked retired. 2025: 340, of which 15 are retired.
- Labels: 56 continue, 3 renamed, 10 retired, 2 counted as cots. One is named in the commercial file. One is counted under spec 1.7. The rest have no counterpart and are counted in the aggregate rate only.
- Retirement was disclosed in both years. 10 entries from 2024 are marked retired in 2025, one of them in both files. 5 retired entries in 2025 have no 2024 link.
- Active growth, with each year's retired entries excluded, is 317 percent, 78 to 325. 266 active entries in 2025 have no 2024 link.
- 66 of the 266 meet the research field rule. Most new entries are filed under administrative, IT, and other topics. Research scope explains little of this agency's growth.
- The 31 entries that say the AI was integrated into a commercial product without an identified benefit sit in one block. They are desktop and office software products with no stated purpose. They read as a software list, not use cases.
- The matcher paired two entries with unrelated programs at other sites at a score above 0.6. Review caught both.
- The commercial file named one 2024 tool, a security product. That entry is labeled cots.

## USDA results

Completed 2026-11-23. Fifth agency of the full build.

- 2024: 89 entries, 7 marked retired. 2025: 162, of which 19 are retired.
- 72 of 89 names carry over exactly. Seven more changed wording but kept the same purpose.
- Labels: 54 continue, 7 renamed, 25 retired. One row is unresolved. The rest have no counterpart and are counted in the aggregate rate only.
- Retirement was disclosed in both years. 18 active entries from 2024 are marked retired in 2025. Every retired entry in 2025 traces to 2024. This agency reported what it stopped more completely than any agency so far.
- Active growth, with each year's retired entries excluded, is 74.4 percent, 82 to 143.
- 35 of the 82 active entries in 2025 with no 2024 link meet the research field rule.

## DHS results

Completed 2026-11-23. Sixth agency of the full build.

- 2024: 183 entries, 39 marked retired. 2025: 238, of which 33 are retired.
- Published growth is 30.1 percent. Active growth, with each year's retired entries excluded, is 42.4 percent, 144 to 205. Here the retired entries pull published growth down, not up, because the 2024 file held more of them.
- Labels: 93 continue, 18 renamed, 65 retired, 4 moved to the commercial file. The rest have no counterpart and are counted in the aggregate rate only.
- 29 active entries from 2024 are marked retired in 2025. Three of them moved to the commercial file. With the 39 retired in 2024, this agency disclosed retirement more fully than any agency so far.
- Three 2024 entries for commercial generative AI (text, image, code) are marked retired in 2025. The commercial file lists the same uses: chat tools under report summarizing, image tools under image editing, code assistants under code generation. They are labeled cots. The retired stage reflects the 2025 reporting rule, not a stopped use.
- A retired stage in 2025 can hide a move to the commercial file. Retired entries at other agencies need the same check before the retired share is final.
- 96 active entries in 2025 have no 2024 link. None meet the research field rule.
- The matcher paired a climate assessment tool with an unrelated data assistant at a score above 0.6. Review caught it.

## HHS results

Completed 2026-11-25. Seventh agency of the full build. This full review replaces the pilot's sample estimate.

- 2024: 271 entries, 16 marked retired. 2025: 447, of which 49 are retired.
- Labels: 110 continue, 19 renamed, 15 merged, 39 retired, 15 counted as cots. The rest have no counterpart and are counted in the aggregate rate only.
- The full count of entries with no counterpart fell inside the pilot's sample range. The sample method held up against a full review.
- Eight renames were disclosed in the 2025 name field as "Renamed" and "Previously". The full build reads that text.
- One center listed its general chatbot five times in 2024, once per task, plus two data variants. 2025 lists one chatbot and one data assistant. This consolidation alone lowered the 2025 count by seven.
- All 15 commercial product entries from 2024 are labeled cots. Ten have a matching row in the 2025 commercial file. Five fall outside its fixed categories and are counted under spec 1.7.
- Active growth, with each year's retired entries excluded, is 56.1 percent, 255 to 398. Published growth is 64.9 percent.
- 25 active entries in 2025 with no 2024 link meet the research field rule. The reviewed count matches the exact-name pool.

## Composition across all agencies

From OMB's counts, recorded 2026-11-20. No judgment calls.

- Nine agencies reported in 2024 and not in 2025, totaling 171 use cases. One of them accounts for 137.
- Nine agencies reported in 2025 and not in 2024, totaling 60 use cases.
- Published growth, 2,133 to 3,611, is 69.3 percent.
- Growth among agencies that reported in both years, 1,962 to 3,551, is 81.0 percent.
- Composition change pulled published growth down by about 12 points. Same direction as the consolidation effects, opposite to the retired entries effect.

Research and development scope:

- 2024 guidance excluded research and development use cases, except those influencing decisions about individuals or with an approved agreement to move into agency operations.
- 2025 guidance excludes basic or applied research, but includes research whose purpose is to develop particular AI applications for agency use, plus the same two exceptions. The 2025 rule is broader than the 2024 rule.
- Two agencies show the pattern this predicts. Counts were 33, 18, and 425 at one, and 178, 79, and 340 at the other, across 2023, 2024, and 2025. Together they account for 668 of the net growth of 1,478.
- Few 2025 entries at these two agencies trace to earlier inventories by exact name: 47 to 2023 only, 84 to 2024. 634 have no prior record. Of those, 483 are pre-deployment.
- The 634 are an upper bound on the scope effect at these two agencies, not an estimate. Some are renamed entries. Some are operational uses reported for the first time.
- Scope sample, 2026-11-23: 20 entries per agency, labeled by two raters. Agreement 13 of 40, kappa 0.09. Both raters labeled most of one agency's sample as research (13 and 15 of 20). They split on the other (5 and 18 of 20).
- Because the judgment did not reproduce, the scope component uses a field rule: topic area Science and stage not Deployed. On the sample, the rule agreed with the first rater on 30 of 38 rows and the second on 21 of 39.
- The rule is a proxy. It misses research filed under other topics and counts science group tools that are operational. Judgment labels are reported beside it as a check.
- 31 entries at one agency say the AI was automatically integrated into a commercial product without an identified benefit. They are removed from the 2025 count as software list entries, not use cases.
- Field rule applied, 2026-11-23. 671 of 3,611 entries in 2025 meet the rule. Five agencies hold 663 of them. Every other agency has 3 or fewer.
- Among entries with no 2023 or 2024 name match at those five agencies, 615 meet the rule.
- Judgment labels exist for two of the five agencies only. Scaled to their pools, they give 311 to 571 entries in place of the rule's 410 for those two. The other three use the rule alone.
- On the 2024 ruler, removing the scope entries lowers growth from 69.3% to 40.5% under the rule. The range is 32.9% to 45.1%. This is one component on one ruler, not a restated figure.
- The pool is an upper bound. An exact name match misses renamed entries, so some entries counted as new existed in 2024. Matching at each agency will shrink the pool.
- 13 entries use the topic "Other - Applied Mathematical Sciences". The rule as written excludes them. They are reported as a sensitivity note.
- Scope recount from reviewed matches, 2026-11-23. All five agencies now have reviewed links.
- 548 entries meet the field rule. Removing them lowers growth on the 2024 ruler from 69.3 percent to 43.6 percent, a scope component of about 26 points.
- Judgment labels for the two agencies with a labeled sample, scaled to their reviewed pools, give a range of 446 to 721 entries. Growth after removal ranges from 35.5 to 48.4 percent. The component ranges from 21 to 34 points.
- Treating entries that cite a prior inventory number as prior records changes the count by 7 and growth by 0.3 points.
- Matching shrank the pool most where the agency had reworded names. At one agency the rule count fell from 141 to 58. At the two largest scope agencies it barely moved.
- This is one component on one ruler. The full restatement is in the section Restatement across eight agencies.

## Restatement across eight agencies

Completed 2026-12-02. 2024 ruler. Labels come from the full review at each agency.

| Step | 2025 | 2024 | Growth | Change |
|---|---|---|---|---|
| Published | 2,540 | 1,287 | 97.4% | |
| Retired entries removed, both years | 2,315 | 1,214 | 90.7% | -6.7 |
| Commercial products added back | 2,350 | 1,214 | 93.6% | +2.9 |
| Merged entries split back out | 2,379 | 1,214 | 96.0% | +2.4 |
| Software list entries removed | 2,348 | 1,214 | 93.4% | -2.6 |
| Research entries removed, field rule | 1,797 | 1,214 | 48.0% | -45.4 |

- Restated growth on the 2024 ruler is 48.0 percent, against 97.4 percent as published.
- VA's 2024 count uses VA's own file, 227 entries. OMB's file lists 229. On OMB's count, published growth is 97.1 percent and restated growth is 47.8 percent.
- Research scope is the largest component. Under the judgment bounds, restated growth ranges from 33.8 to 56.4 percent.
- One agency drives most of the research component. It reported 18 use cases in 2024 and 420 active entries in 2025. 364 of its 2025 entries meet the field rule.
- Retired entries remove 6.7 points. Commercial products and consolidation add 2.9 and 2.4 points. Software list entries remove 2.6 points.
- Software list entries are 31 entries at one agency that say AI was automatically integrated into the product without an identified benefit. They are removed as not use cases.
- The commercial product count is a floor. The 2025 commercial file has fixed categories, so some moves cannot be traced.
- The published count includes two DOJ entries listed twice. They are not removed here. The effect is under 0.1 point.
- 131 of 1,287 use cases from 2024 have no 2025 counterpart and no retirement record, or 10.2 percent. This is reported as an aggregate only.
- Per agency figures stay in results/ and out of the public repo.

## Conclusions across three agencies

- The HHS gone labels rest on full-list keyword searches by the AI-assisted rater. The analyst's confirmations add little independent checking, given the VA blind test. The VA false gone rate for full-list search, about 4 percent, is the error that applies.

- The published count moves for reasons that differ by agency and pull in different directions. Consolidation and commercial moves shrink the 2025 count. Retired entries held in the inventory enlarge it. The net direction is not the same everywhere.
- An earlier version of this section said published growth understated the change at both pilot agencies. That holds for merges, commercial moves, and scope. It did not net out retired entries, which push the other way.
- The COTS rule acted differently by agency. Two agencies kept commercial tools in the individual list. One moved them all to the grid.
- Identifier discipline ranged from persistent ids in a new format, to ids with some renumbering, to no 2025 ids at all.
- Attrition and disclosure are separate. Agencies lost comparable shares of their 2024 use cases but differed sharply in how much they reported as retired. Combined across three agencies, about 92 of 738 use cases from 2024 have no 2025 counterpart and no retirement record. That figure is a ceiling, because text review can miss renames. Across all eight reviewed agencies, the combined figure is 131 of 1,287 use cases from 2024, or 10.2 percent, after the spec 1.7 labels. The HHS figure comes from a full review, not a sample.
- A 2024 entry for a commercial product used as sold can leave the 2025 individual list with no matching row in the commercial file, because the 2025 file has fixed categories. Spec 1.7 counts these as cots. Five HHS entries and four at two other agencies fall under this rule. The DOJ and VA full builds add 11 cots labels, 9 and 2.
- The disappearance cell clears the n-count gate for an aggregate rate. No per agency disappearance figure is published.

## Complexity

This is the largest build in the portfolio. It involves dozens of agency CSVs with different schemas across two years, thousands of records, manual classification under multiple rulesets, a verification sample, and up to two ruler passes. Plan it as a multi week build.

The offset is the artifact, described below.

## Artifact assessment

One falls out naturally. A year over year crosswalk of the inventories, with the constant definition restatement, is a dataset others could apply to their own questions. It is a byproduct of the method rather than a bolt on. The classification rules served the same role for Federal AI Spend Audit.

The crosswalk is published as a dataset with the study.

Published 2026-12-03 as data/crosswalk/crosswalk-2024-2025.csv, with a methods note in data/crosswalk/README.md.

- 1,156 rows, one for each 2024 entry at the eight agencies with a reviewed link: 741 continue, 247 retired, 74 renamed, 59 merged, 35 cots.
- 1,065 rows point to a 2025 entry.
- The 131 entries with no 2025 counterpart are not listed. They are reported only as a total across the eight agencies.
- Subtracting an agency's rows from its 2024 count gives a ceiling, not a finding, because text review can miss renamed entries. The methods note says so.
- The scripts that rebuild the restatement, the residual sample, and the crosswalk are in the repo root: restate-eight.py, residual-sample.py, crosswalk.py.

This is the first study in the queue where the artifact check returns yes without forcing.

## Framing constraint

The most vivid disappearance examples involve the State Department, DHS, and ICE. A count of undisclosed removals reads as a political finding regardless of the framing sentence around it, because the removals are the story and the agencies are named in the data.

Decision: publish the disappearance count as an aggregate disclosure compliance rate. No per agency naming in the published findings. The measurement claim survives intact.

Fallback, either or: if the aggregate still reads as an agency story in review, fold disappearances into a general unmatched category and keep the study strictly on the ruler change.

## Timing

Hold for the second differentiation pass, then publish once the analysis holds. The 2025 inventory is already released, so there is no data wait. GAO is the live risk, and one pass is not enough against an audit body that publishes on this subject.

## Data sources

- OMB consolidated 2025 federal agency AI use case inventory repository on GitHub.
- Agency hosted machine readable CSV inventories, linked from the OMB data sourcing summary.
- Prior year agency inventories, including agency inventory libraries that retain 2022 through 2024 versions.
- OMB reporting instructions and guidance memoranda for the scope rules under each ruler.
- GAO reporting for published totals and cross checks.
- Internet Archive captures of agency files no longer hosted, such as DOJ's 2024 inventory. Used only when the OMB consolidated file lacks identifiers. Capture URL and date are logged.

Source handling:

- Both OMB repositories are cloned with full history, since OMB processes updates on a rolling basis.
- Raw source files are committed to the public repo as snapshots. A manifest records the URL, retrieval date, and file hash for each file.
- Pilot outputs stay out of the public repo. Per agency match and disappearance results are not published before framing review.

All live data runs locally, not in a sandbox.

## Gates remaining before build

In order, cheapest first:

1. Second differentiation pass against GAO and inspector general products. Complete on 2026-09-16. Gap open.
2. Identifier stability pilot, with the field crosswalk check attached. DOJ complete on 2026-11-11. HHS complete on 2026-11-12.
3. N-count gate on the unexplained disappearance cell, using pilot agencies. Passed on 2026-11-12 for an aggregate rate.
4. Definition spec locked in writing, including classification rulesets and the verification sample. Locked as definition-spec.md version 1.0 on 2026-11-12.
5. Continuation gate on the pilot evidence: continue to build, convert to the short form match rate finding, or archive. Continue, on 2026-11-12.

Before the full build, from the definition spec: the single-analyst consistency check and the automatic match spot check. Neither blocks the build. Both are published.

## Known limitation: single analyst

One analyst runs this study. Every label is one person's judgment. The pilots used labels proposed by an AI-assisted rater and then confirmed by the analyst, so their agreement figures are not independent. The consistency check in the definition spec measures how far the written rules alone produce the same labels, by comparing the analyst's cold labels with a separate AI-assisted rater. It is not agreement between two people. The methods page states this.

## Revision log

- Title set: Federal AI Inventory Restatement.
- Self-differentiation defense rebuilt on target rather than mechanism.
- Added analyst discretion section. Headline is now a range across classification rulesets.
- Added residual verification sample.
- Added field crosswalk check. Bidirectional restatement is now conditional on it.
- Identifier match rate is now reported as a finding and sets a short form floor.
- Framing constraint resolved to aggregate disappearance reporting, with a fallback.
- Added complexity section. Crosswalk is published as a dataset.
- Timing resolved to hold for the second differentiation pass.
- Gates reordered cheapest first, with the continuation gate added.
- Decomposition made signed. Artifacts can inflate or deflate published growth.
- Pilot sequence set: DOJ first, then HHS. First check reproduces DOJ's published counts.
- Source handling set: full history clones, committed raw snapshots with a manifest, archive captures allowed with provenance, pilot outputs kept out of the public repo.
- Second differentiation pass complete. Gap confirmed open. Added adjacent work, the conflicting published growth rates, and three design signals for the pilot.
- Added data findings from the source pull.
- Added DOJ pilot results. The governmentwide COTS figures are now labeled upper bounds. The ruler gap is reframed as arithmetic.
- Added HHS pilot results and conclusions across both agencies. N-count gate passed for an aggregate rate.
- Definition spec locked as version 1.0.
- Continuation gate: Continue. Spec amended to version 1.1 for a single analyst. Added the single-analyst limitation.
- Added VA results. Corrected the cross-agency conclusion on direction. Moved per agency outcome tables and disappearance rates out of the public brief.
- Spec amended to version 1.2: active use case growth added as a headline metric, and the consistency check became a blind test against VA identifiers.
- Added composition across all agencies and the research and development scope evidence, with the 2024 and 2025 rule text.
- Scope sample result. Scope component moved to a field rule. Spec version 1.5.
- DHS results added. Commercial file check moved four DHS entries to cots, three of them marked retired in 2025.
- HHS full build added. Spec 1.7 commercial product rule applied at three agencies. Combined gone ceiling updated to eight agencies.
- Rescoped to eight agencies with a selection caveat. 2025 ruler dropped. Eight-agency restatement added on the 2024 ruler. DOJ and VA labels converted to the full build format. Combined gone figure updated to 131 of 1,287.
- Software list step added. Restated growth 48.0 percent. Residual check: 40 of 46 remaining sampled entries verified as new.
- Crosswalk published for eight agencies with a methods note. Unmatched entries reported as a total only.
- Site audit corrections. VA 2024 count source disclosed. Research rule wording matched to OMB guidance. Residual range changed to a Wilson interval, 74 to 94 percent. Spec amended to version 1.9.
- USDA results added.
- NASA: one linked entry is retired in the 2025 file. Label corrected.
- Scope component recounted from reviewed matches. Range set from the judgment labels.
- NASA and DOE results added.
- Corrected active growth for two agencies. The first figures removed entries retired in 2025 from the 2024 base. Each year now excludes only its own retired entries, as in the VA figure.
- DOI results added. Disclosed link rule. Scope pool revised after DOI matching. Combined gone ceiling updated to four agencies.
- Field rule applied governmentwide. Scope component range added.
- Added the VA blind test result. Spec amended to version 1.3: full-list search required before a gone label. Noted what the HHS gone labels rest on.

<!-- sources
OMB 2025 consolidated inventory repository, identifier persistence and retirement instruction, 56 agency submissions: https://github.com/ombegov/2025-Federal-Agency-AI-Use-Case-Inventory
FedScoop, 2024 inventory total 2,133 across 41 agencies and roughly 700 in 2023: https://fedscoop.com/us-government-annual-tally-ai-use-cases-coming-soon/
FedScoop, DHS updated inventory, AskTSA deletion, ICE license plate reversion: https://fedscoop.com/dhs-updated-ai-inventory-risk-management-high-impact/
FedScoop, State Department removals and OMB declining comment: https://fedscoop.com/state-department-removes-several-ai-uses/
GAO figures via The Register, 1,110 vs 571 use cases and 282 vs 32 generative AI: https://www.theregister.com/2025/07/29/us_government_identified_ai_use/
DHS inventory library, historical versions and COTS recategorization: https://www.dhs.gov/publication/ai-use-case-inventory-library
DOJ AI inventory, M-25-21 reference: https://www.justice.gov/ai/ai-inventory
GAO-25-107653, DOE and NASA R&D definition footnote: https://files.gao.gov/reports/GAO-25-107653/index.html
GAO-26-107522, IRS inventory quality assurance: https://files.gao.gov/reports/GAO-26-107522/index.html
GAO-26-107828, SBA inventory reporting: https://www.gao.gov/products/gao-26-107828
Brookings, 2024 to 2025 matching, missing identifiers, 69 percent growth: https://www.brookings.edu/articles/assessing-the-state-of-ai-adoption-across-the-federal-government/
CDT, COTS consolidation may understate growth: https://cdt.org/insights/one-year-retrospective-on-the-federal-governments-implementation-of-updated-ai-guidance-accelerating-usage-with-incomplete-safeguards/
Nextgov, 105 percent growth against 1,757 base: https://www.nextgov.com/artificial-intelligence/2026/04/agencies-report-over-3000-ai-use-cases-2025/412898/
FedScoop, December 2024 snapshot of 1,757 across 37 agencies: https://fedscoop.com/federal-government-discloses-more-than-1700-ai-use-cases/
OMB 2024 consolidated inventory repository: https://github.com/ombegov/2024-Federal-AI-Use-Case-Inventory
-->

