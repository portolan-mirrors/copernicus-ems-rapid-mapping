# emsr925-analysis-extent: agent guide

EMSR925, Wildfire in Segorbe, Spain (Spain), activated 2026-08-21. AOIs: 01 Gátova.

Layers `notAnalysedA`, `imageFootprintA`, `areaOfInterestA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR925_AOI01_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `notAnalysedA` 15; `imageFootprintA` 3; `areaOfInterestA` 1
- `product_type`: `GRA` 19
- `obj_type`: `Not Analysed` 15; `Image Footprint` 3; `<null>` 1
- `or_src_name`: `Not Applicable` 15; `<null>` 1; `ESRI World Imagery` 1; `GeoSat-2` 1; `SPOT-6-7` 1

`source_layer` = `notAnalysedA` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2026/emsr925/emsr925-analysis-extent/emsr925-analysis-extent.parquet')
WHERE "source_layer" = 'notAnalysedA'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR925](../README.md).
- All activations' `areaOfInterestA` rows: [combined/areas-of-interest](../../../../combined/areas-of-interest/README.md); `activation` = 'EMSR925' selects this activation's. Not in it: `notAnalysedA`, `imageFootprintA`.
