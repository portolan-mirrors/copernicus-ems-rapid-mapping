# Grade pass 2: A

The grade is A. Five areas are A. The three lowest (documentation, visuals and concision) are B, so the rubric raises the grade one step. rashid reports 0 errors and 0 warnings, and there are no invented claims.

The grade is for the local tree at 8cc48e0 (plus the EMSR780 credit-year note of 9725446), with the built data linked in. The run used `--registry-submission`. The grader's working files (facts.json, saved docs and thumbnails) are not committed.

| Area | Grade | Main reason |
|---|---|---|
| Machine contract | A | rashid is clean. Every column is described and the coded values are explained |
| Honesty | A | Counts are generated or come with a query. 4 claim checks and 400 blocks hold |
| Documentation | B | Docs at every level. A collection README links to its AGENTS.md (query), which links to the caveats (F3) |
| Access | A | 400 of 400 run blocks pass against published URLs, including cross-activation recipes |
| Visuals | B | One style per collection (F1). The sparse thumbnails were viewed and are not blank (F2) |
| Organization | A | Category, year, activation, then family. 3 combined collections |
| Maintenance | A | Generated docs, current `updated`, via links, contact, icon, daily sync |
| Concision | B | In a 199-collection sample, 40% (AGENTS.md) and 45% (README.md) have a near copy (F4) |

## A and A+ requirements not met

- A: all are met (git, ci, logo). The registry requirement is waived for a submission.
  - CI: `ci.yml` validates pull requests.
  - The weekly `docs-check.yml` runs the queries and claim checks against the published data. Run 51923697690 passed 30 of 30.
- A+, candid: EMS publishes no quantified accuracy for damage grading.
- A+, experience: not assessed.

## Findings

1. F1 (minor, visuals): 992 of 993 collections have only a default style. Only combined/observed-events has a second style. Fix: add a second data-driven style per family.
2. F2 (minor, visuals): the collector flagged 79 thumbnails as likely blank. I viewed all of them: they are sparse, not blank. Fix: draw larger markers when a collection has few features.
3. F3 (minor, documentation): a collection README has no query or caveats of its own. Fix: add a one-line query and the main caveats.
4. F4 (minor, concision): the collector compares only the first 60 collections in crawl order (3 combined, 51 earthquake, 6 flood). On every 5th collection (199, all categories), 40% have an AGENTS.md pair at 0.9 or more, and 45% a README.md pair. These are mostly small collections with near-identical data. Fix: give small collections more of their own content, such as the imagery dates and sensors of their products.

## Not checked

- 604 generated code blocks were over the 400-block limit.
- 7087 links were over the 1500-link limit. The 1500 that were checked are all ok, and the repo gate resolves every href.
- The doc similarity of the 794 collections outside my sample.

All 993 collections and 279 catalogs were crawled.
