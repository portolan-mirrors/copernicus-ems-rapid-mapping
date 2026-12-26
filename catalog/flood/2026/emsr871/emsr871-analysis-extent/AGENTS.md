# emsr871-analysis-extent: agent guide

EMSR871, Flood in Abruzzo, Molise and Basilicata regions, Italy (Italy), activated 2026-04-01. AOIs: 01 Romualdi, 02 Montero di Bisaccia, 03 San Paolo di Civitate, 04 Pisticci.

Layers `imageFootprintA`, `areaOfInterestA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR871_AOI01_DEL_MONIT02_v1.zip`, `EMSR871_AOI01_DEL_PRODUCT_v2.zip`, `EMSR871_AOI01_FEP_PRODUCT_v1.zip`, `EMSR871_AOI01_GRA_PRODUCT_v1.zip`, `EMSR871_AOI02_DEL_PRODUCT_v2.zip`, `EMSR871_AOI02_FEP_PRODUCT_v2.zip`, `EMSR871_AOI03_DEL_MONIT01_v1.zip`, `EMSR871_AOI03_DEL_PRODUCT_v1.zip`, `EMSR871_AOI04_DEL_MONIT01_v1.zip`, `EMSR871_AOI04_DEL_PRODUCT_v1.zip`, `EMSR871_AOI04_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `imageFootprintA` 22; `areaOfInterestA` 11
- `product_type`: `DEL` 22; `GRA` 7; `FEP` 4
- `obj_type`: `Image Footprint` 21; `<null>` 11; `Not Analysed - No data` 1
- `or_src_name`: `<null>` 11; `Sentinel-1` 9; `Sentinel-2` 8; `TerraSAR-X` 1; `Legion` 1; `ESRI World Imagery` 1; `WorldView-3` 1; `Pleiades Neo` 1

`source_layer` = `imageFootprintA` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/flood/2026/emsr871/emsr871-analysis-extent/emsr871-analysis-extent.parquet')
WHERE "source_layer" = 'imageFootprintA'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR871](../README.md).
- All activations' `areaOfInterestA` rows: [combined/areas-of-interest](../../../../combined/areas-of-interest/README.md); `activation` = 'EMSR871' selects this activation's. Not in it: `imageFootprintA`.
