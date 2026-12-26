# emsr930-analysis-extent: agent guide

EMSR930, Storm in Basilicata, Italy. (Italy), activated 2026-09-07. AOIs: 01 Policoro, 02 Scanzano Jonico.

Layers `imageFootprintA`, `notAnalysedA`, `areaOfInterestA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR930_AOI01_GRA_MONIT01_v1.zip`, `EMSR930_AOI01_GRA_PRODUCT_v1.zip`, `EMSR930_AOI02_GRA_PRODUCT_v2.zip`.

Rows by value:

- `source_layer`: `imageFootprintA` 13; `notAnalysedA` 9; `areaOfInterestA` 3
- `product_type`: `GRA` 25
- `obj_type`: `Image Footprint` 13; `Not Analysed` 9; `<null>` 3
- `or_src_name`: `Legion` 14; `WorldView-3` 4; `<null>` 3; `Pleiades-1A-1B` 3; `ESRI World Imagery` 1

`source_layer` = `imageFootprintA` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/storm/2026/emsr930/emsr930-analysis-extent/emsr930-analysis-extent.parquet')
WHERE "source_layer" = 'imageFootprintA'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR930](../README.md).
- All activations' `areaOfInterestA` rows: [combined/areas-of-interest](../../../../combined/areas-of-interest/README.md); `activation` = 'EMSR930' selects this activation's. Not in it: `imageFootprintA`, `notAnalysedA`.
