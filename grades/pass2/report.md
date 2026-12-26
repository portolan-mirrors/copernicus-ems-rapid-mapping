# Grade pass 2: A

The grade is A. The lowest areas (documentation, visuals and concision) are B, and the other five areas are A, so the rubric raises the grade one step. rashid reports 0 errors and 0 warnings, and there are no invented claims.

This report grades the local tree at 73a4616, with the built data linked in. The run used `--registry-submission`. The grader's working files (facts.json, saved docs and thumbnails) are not committed.

| Area | Grade | Main reason |
|---|---|---|
| Machine contract | A | rashid is clean. Every column is described, and the coded values are explained |
| Honesty | A | The counts are generated or come with a query. 4 claim checks and 400 blocks hold |
| Documentation | B | Docs at every level. The collection README links to its query and caveats instead of holding them (F3) |
| Access | A | 400 of 400 blocks pass against published URLs, including cross-activation recipes |
| Visuals | B | One style per collection (F1). The sparse thumbnails were viewed and are not blank (F2) |
| Organization | A | Category, year, activation, then family. 3 combined collections |
| Maintenance | A | Generated docs, current `updated`, via links, contact, icon, daily sync |
| Concision | B | The template repeats in small collections: the top pairs are 0.969 and 0.964 (F4) |

## A and A+ requirements not met

- A: all are met (git, ci, logo). The registry requirement is waived for a submission.
- A+, candid: EMS publishes no quantified accuracy for its damage grading.
- A+, experience: not assessed.

## Findings

1. F1 (minor, visuals): 992 of 993 collections have only a default style. Fix: add a second data-driven style per family.
2. F2 (minor, visuals): 79 thumbnails are flagged as likely blank. I viewed all of them: they are sparse, not blank. Fix: draw larger markers when a collection has few features.
3. F3 (minor, documentation): the collection README has no query or caveats of its own. Fix: add the one-line query and the main caveats.
4. F4 (minor, concision): the template sections are most of the text in small collections. Fix: fold the licence, credit and provenance lines into one line.

## Not checked

- 1594 generated code blocks were over the 400-block limit. The repo gate `tests/test_queries.py` runs the hand-written blocks and a sample of the generated ones.
- 8077 links were over the 1500-link limit. The 1500 that were checked are all ok, and `tests/test_links.py` resolves all 11327 hrefs.

All 993 collections and 279 catalogs were crawled.
