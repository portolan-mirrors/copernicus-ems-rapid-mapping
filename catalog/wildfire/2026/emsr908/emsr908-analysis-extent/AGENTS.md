# emsr908-analysis-extent: agent guide

EMSR908, Wildfires in Castilla y Leon, Spain and Norte, Portugal (Spain, Portugal), activated 2026-07-30. AOIs: 01 Fermoselle.

Layers `imageFootprintA`, `areaOfInterestA`, `notAnalysedA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR908_AOI01_FEP_PRODUCT_v2.zip`, `EMSR908_AOI01_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `imageFootprintA` 4; `areaOfInterestA` 2; `notAnalysedA` 1
- `product_type`: `GRA` 4; `FEP` 3
- `obj_type`: `Image Footprint` 4; `<null>` 2; `Not Analysed` 1
- `or_src_name`: `SPOT-6-7` 3; `Sentinel-2` 2; `<null>` 2

`source_layer` = `imageFootprintA` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2026/emsr908/emsr908-analysis-extent/emsr908-analysis-extent.parquet')
WHERE "source_layer" = 'imageFootprintA'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR908](../README.md).
- All activations' `areaOfInterestA` rows: [combined/areas-of-interest](../../../../combined/areas-of-interest/README.md); `activation` = 'EMSR908' selects this activation's. Not in it: `imageFootprintA`, `notAnalysedA`.
