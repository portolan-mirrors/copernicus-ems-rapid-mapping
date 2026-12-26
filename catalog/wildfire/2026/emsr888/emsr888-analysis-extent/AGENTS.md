# emsr888-analysis-extent: agent guide

EMSR888, Wildfires in Les Gavarres, Spain (Spain), activated 2026-07-03. AOIs: 01 Santa Cristina d'Aro.

Layers `imageFootprintA`, `areaOfInterestA`, `notAnalysedA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR888_AOI01_DEL_MONIT01_v1.zip`, `EMSR888_AOI01_DEL_MONIT02_v1.zip`, `EMSR888_AOI01_DEL_PRODUCT_v1.zip`, `EMSR888_AOI01_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `imageFootprintA` 10; `areaOfInterestA` 4; `notAnalysedA` 1
- `product_type`: `DEL` 12; `GRA` 3
- `obj_type`: `Image Footprint` 8; `<null>` 4; `Not Analysed - No data` 2; `Not Analysed` 1
- `or_src_name`: `Sentinel-2` 4; `<null>` 4; `WorldView-3` 3; `PlanetScope` 2; `Legion` 2

`source_layer` = `imageFootprintA` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2026/emsr888/emsr888-analysis-extent/emsr888-analysis-extent.parquet')
WHERE "source_layer" = 'imageFootprintA'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR888](../README.md).
- All activations' `areaOfInterestA` rows: [combined/areas-of-interest](../../../../combined/areas-of-interest/README.md); `activation` = 'EMSR888' selects this activation's. Not in it: `imageFootprintA`, `notAnalysedA`.
