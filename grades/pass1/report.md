# Grade pass 1: D

Local tree (`catalog/` with the built data linked in, and the sync tooling) graded as a registry submission on 2026-12-26. The grade is D because the collection docs were near copies of each other (concision: emsr782-built-up and emsr798-built-up AGENTS.md at similarity 0.999). The run is incomplete: see the last section. The grader's working files (facts.json, saved docs) are not committed. rashid: 0 errors, 0 warnings.

| Area | Grade | Main reason |
|---|---|---|
| Machine contract | A | rashid clean; columns described; coded values explained |
| Honesty | B | one generated note contradicts its inputs (F1); hazard and monitoring guidance incomplete (F4, F5) |
| Documentation | B | docs at every level; template-heavy collection docs (F2) |
| Access | A | 80 blocks run with 0 failures on published URLs |
| Visuals | B | thumbnails of the 308 crawled collections; the 20 flagged were viewed: sparse, not blank (F6) |
| Organization | A | category, year, activation; one family per collection |
| Maintenance | B | generated docs and provenance links; no icon (F3) |
| Concision | D | collection AGENTS.md and README.md near copies (F2) |

A requirements not met: `logo` (no icon link). A+ not met: `candid` (no quantified accuracy), `experience`.

## Findings

1. F1 (invented, honesty): built-up-damage says `Shape_Area` and `SHAPE_Area` were folded; its inputs have neither. Fix: derive the note from the inputs.
2. F2 (major, concision): collection docs are the template plus a shared 30-row column table. Fix: one column reference page; per-collection products, values and query.
3. F3 (minor, maintenance): no root icon. Fix: add a logo drawn for the mirror.
4. F4 (minor, honesty): the extents note omits `maximumFloodExtentA`; no claim checks. Fix: name it and add claim checks.
5. F5 (minor, honesty): "keep the highest `monitoring_number`" is wrong across product types (EMSR675 AOI01). Fix: per product type, with a query and imagery dates.
6. F6 (minor, visuals): 20 likely-blank thumbnails are sparse, not blank. No change needed.

## Not checked

Incomplete: the collector stopped at 400 nodes (308 of 993 collections; wildfire, storm, volcanic-activity, mass-movement, industrial-accident, other and many 2026 floods not reached), and ran 80 of 318 code blocks (block limit). The local test gate (`tests/test_queries.py`) runs every block of the hand-written guides and a sample of the generated ones.
