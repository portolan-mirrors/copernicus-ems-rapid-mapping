# emsr933-analysis-extent: agent guide

EMSR933, Flood in Crete, Greece (Greece), activated 2026-10-04. AOIs: 01 Kastelli, 03 Tzermiado, 04 Agios Ioannis, 06 Agios Nikolaos, 07 Omalos.

Layers `notAnalysedA`, `imageFootprintA`, `areaOfInterestA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR933_AOI01_DEL_MONIT01_v1.zip`, `EMSR933_AOI03_DEL_MONIT02_v1.zip`, `EMSR933_AOI03_DEL_PRODUCT_v1.zip`, `EMSR933_AOI03_GRA_PRODUCT_v1.zip`, `EMSR933_AOI04_DEL_MONIT01_v1.zip`, `EMSR933_AOI06_DEL_MONIT01_v1.zip`, `EMSR933_AOI07_DEL_MONIT01_v1.zip`.

Rows by value:

- `source_layer`: `notAnalysedA` 370; `imageFootprintA` 16; `areaOfInterestA` 7
- `product_type`: `DEL` 390; `GRA` 3
- `obj_type`: `Not Analysed` 370; `Image Footprint` 14; `<null>` 7; `Not Analysed - No data` 2
- `or_src_name`: `Legion` 375; `<null>` 7; `ESRI World Imagery` 3; `PlanetScope` 2; `WorldView-3` 2; `Sentinel-1` 1; `Pleiades Neo` 1; `GeoEye-1` 1; `Sentinel-2` 1

`source_layer` = `notAnalysedA` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/flood/2026/emsr933/emsr933-analysis-extent/emsr933-analysis-extent.parquet')
WHERE "source_layer" = 'notAnalysedA'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR933](../README.md).
- All activations' `areaOfInterestA` rows: [combined/areas-of-interest](../../../../combined/areas-of-interest/README.md); `activation` = 'EMSR933' selects this activation's. Not in it: `notAnalysedA`, `imageFootprintA`.
