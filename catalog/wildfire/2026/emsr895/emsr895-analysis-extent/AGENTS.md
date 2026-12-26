# emsr895-analysis-extent: agent guide

EMSR895, Wildfire in Glenmore, United Kingdom (United Kingdom), activated 2026-07-15. AOIs: 01 Glenmore.

Layers `notAnalysedA`, `imageFootprintA`, `areaOfInterestA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR895_AOI01_DEL_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `notAnalysedA` 296; `imageFootprintA` 2; `areaOfInterestA` 1
- `product_type`: `DEL` 299
- `obj_type`: `Not Analysed` 296; `Image Footprint` 2; `<null>` 1
- `or_src_name`: `SPOT-6-7` 297; `<null>` 1; `ESRI World Imagery` 1

`source_layer` = `notAnalysedA` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2026/emsr895/emsr895-analysis-extent/emsr895-analysis-extent.parquet')
WHERE "source_layer" = 'notAnalysedA'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR895](../README.md).
- All activations' `areaOfInterestA` rows: [combined/areas-of-interest](../../../../combined/areas-of-interest/README.md); `activation` = 'EMSR895' selects this activation's. Not in it: `notAnalysedA`, `imageFootprintA`.
