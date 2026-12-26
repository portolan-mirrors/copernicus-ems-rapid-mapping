# emsr849-analysis-extent: agent guide

EMSR849, Storm Claudia in Ireland (Ireland), activated 2025-11-14. AOIs: 01 Athlone, 02 Mountmellick, 03 Durrow, 04 Tipperary.

Layers `imageFootprintA`, `areaOfInterestA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR849_AOI01_DEL_MONIT01_v1.zip`, `EMSR849_AOI01_DEL_MONIT02_v2.zip`, `EMSR849_AOI01_DEL_PRODUCT_v2.zip`, `EMSR849_AOI02_DEL_MONIT01_v1.zip`, `EMSR849_AOI02_DEL_MONIT02_v1.zip`, `EMSR849_AOI02_DEL_MONIT03_v1.zip`, `EMSR849_AOI02_DEL_PRODUCT_v1.zip`, `EMSR849_AOI03_DEL_MONIT01_v1.zip`, `EMSR849_AOI03_DEL_MONIT02_v1.zip`, `EMSR849_AOI03_DEL_MONIT03_v1.zip`, `EMSR849_AOI03_DEL_PRODUCT_v1.zip`, `EMSR849_AOI04_DEL_MONIT01_v1.zip`, `EMSR849_AOI04_DEL_MONIT02_v1.zip`, `EMSR849_AOI04_DEL_MONIT03_v1.zip`, `EMSR849_AOI04_DEL_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `imageFootprintA` 36; `areaOfInterestA` 15
- `product_type`: `DEL` 51
- `obj_type`: `Image Footprint` 30; `<null>` 15; `Not Analysed - No data` 6
- `or_src_name`: `<null>` 15; `Sentinel-2` 15; `ICEYE` 11; `Sentinel-1` 10

`source_layer` = `imageFootprintA` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/storm/2025/emsr849/emsr849-analysis-extent/emsr849-analysis-extent.parquet')
WHERE "source_layer" = 'imageFootprintA'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR849](../README.md).
- All activations' `areaOfInterestA` rows: [combined/areas-of-interest](../../../../combined/areas-of-interest/README.md); `activation` = 'EMSR849' selects this activation's. Not in it: `imageFootprintA`.
