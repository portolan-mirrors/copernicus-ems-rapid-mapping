# emsr898-analysis-extent: agent guide

EMSR898, Wildfire in La Mierla, Spain (Spain), activated 2026-07-20. AOIs: 01 La Mierla, 02 Selas.

Layers `notAnalysedA`, `imageFootprintA`, `areaOfInterestA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR898_AOI01_DEL_MONIT01_v1.zip`, `EMSR898_AOI01_DEL_MONIT02_v1.zip`, `EMSR898_AOI01_DEL_MONIT03_v2.zip`, `EMSR898_AOI01_DEL_PRODUCT_v1.zip`, `EMSR898_AOI01_GRA_PRODUCT_v1.zip`, `EMSR898_AOI02_DEL_MONIT01_v1.zip`, `EMSR898_AOI02_DEL_PRODUCT_v1.zip`, `EMSR898_AOI02_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `notAnalysedA` 68; `imageFootprintA` 20; `areaOfInterestA` 8
- `product_type`: `DEL` 88; `GRA` 8
- `obj_type`: `Not Analysed` 68; `Image Footprint` 16; `<null>` 8; `Not Analysed - No data` 4
- `or_src_name`: `Sentinel-2` 58; `Pleiades-1A-1B` 9; `<null>` 8; `Legion` 7; `PlanetScope` 7; `ESRI World Imagery` 5; `WorldView-2` 2

`source_layer` = `notAnalysedA` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2026/emsr898/emsr898-analysis-extent/emsr898-analysis-extent.parquet')
WHERE "source_layer" = 'notAnalysedA'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR898](../README.md).
- All activations' `areaOfInterestA` rows: [combined/areas-of-interest](../../../../combined/areas-of-interest/README.md); `activation` = 'EMSR898' selects this activation's. Not in it: `notAnalysedA`, `imageFootprintA`.
