# emsr813-analysis-extent: agent guide

EMSR813, Flood in Ecuador (Ecuador), activated 2025-07-08. AOIs: 01 Cumbaratza.

Layers `notAnalysedA`, `imageFootprintA`, `areaOfInterestA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR813_AOI01_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `notAnalysedA` 8; `imageFootprintA` 2; `areaOfInterestA` 1
- `product_type`: `GRA` 11
- `obj_type`: `Not Analysed` 8; `Image Footprint` 2; `<null>` 1
- `or_src_name`: `Pleiades-1A-1B` 9; `<null>` 1; `WorldView-3` 1

`source_layer` = `notAnalysedA` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/flood/2025/emsr813/emsr813-analysis-extent/emsr813-analysis-extent.parquet')
WHERE "source_layer" = 'notAnalysedA'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR813](../README.md).
- All activations' `areaOfInterestA` rows: [combined/areas-of-interest](../../../../combined/areas-of-interest/README.md); `activation` = 'EMSR813' selects this activation's. Not in it: `notAnalysedA`, `imageFootprintA`.
