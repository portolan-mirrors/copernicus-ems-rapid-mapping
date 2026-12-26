# emsr825-analysis-extent: agent guide

EMSR825, Wildfire in Central Macedonia, Greece (Greece), activated 2025-07-30. AOIs: 01 Assiros.

Layers `notAnalysedA`, `imageFootprintA`, `areaOfInterestA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR825_AOI01_DEL_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `notAnalysedA` 257; `imageFootprintA` 2; `areaOfInterestA` 1
- `product_type`: `DEL` 260
- `obj_type`: `Not Analysed` 257; `Image Footprint` 2; `<null>` 1
- `or_src_name`: `SPOT-6-7` 258; `ESRI World Imagery` 1; `<null>` 1

`source_layer` = `notAnalysedA` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2025/emsr825/emsr825-analysis-extent/emsr825-analysis-extent.parquet')
WHERE "source_layer" = 'notAnalysedA'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR825](../README.md).
- All activations' `areaOfInterestA` rows: [combined/areas-of-interest](../../../../combined/areas-of-interest/README.md); `activation` = 'EMSR825' selects this activation's. Not in it: `notAnalysedA`, `imageFootprintA`.
