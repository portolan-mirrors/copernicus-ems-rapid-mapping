# emsr875-analysis-extent: agent guide

EMSR875, Wildfire in Bavaria, Germany (Germany), activated 2026-05-05. AOIs: 01 Sauruesselkopf.

Layers `imageFootprintA`, `notAnalysedA`, `areaOfInterestA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR875_AOI01_DEL_PRODUCT_v1.zip`, `EMSR875_AOI01_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `imageFootprintA` 5; `notAnalysedA` 4; `areaOfInterestA` 2
- `product_type`: `DEL` 7; `GRA` 4
- `obj_type`: `Image Footprint` 4; `Not Analysed` 4; `<null>` 2; `Not Analysed - No data` 1
- `or_src_name`: `PlanetScope` 5; `ESRI World Imagery` 2; `Legion` 2; `<null>` 2

`source_layer` = `imageFootprintA` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2026/emsr875/emsr875-analysis-extent/emsr875-analysis-extent.parquet')
WHERE "source_layer" = 'imageFootprintA'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR875](../README.md).
- All activations' `areaOfInterestA` rows: [combined/areas-of-interest](../../../../combined/areas-of-interest/README.md); `activation` = 'EMSR875' selects this activation's. Not in it: `imageFootprintA`, `notAnalysedA`.
