# emsr675-analysis-extent: agent guide

EMSR675, Wildfire on Rhodes island, Greece (Greece), activated 2023-07-19. AOIs: 01 Salakos.

Layers `imageFootprintA`, `areaOfInterestA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR675_AOI01_DEL_MONIT01_v2.zip`, `EMSR675_AOI01_DEL_MONIT02_v1.zip`, `EMSR675_AOI01_DEL_MONIT03_v1.zip`, `EMSR675_AOI01_DEL_MONIT04_v1.zip`, `EMSR675_AOI01_DEL_MONIT05_v1.zip`, `EMSR675_AOI01_DEL_MONIT06_v1.zip`, `EMSR675_AOI01_DEL_MONIT07_v1.zip`, `EMSR675_AOI01_DEL_MONIT08_v1.zip`, `EMSR675_AOI01_DEL_PRODUCT_v3.zip`, `EMSR675_AOI01_FEP_PRODUCT_v1.zip`, `EMSR675_AOI01_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `imageFootprintA` 26; `areaOfInterestA` 11
- `product_type`: `DEL` 31; `GRA` 4; `FEP` 2
- `obj_type`: `Image Footprint` 22; `<null>` 11; `Not Analysed` 4
- `or_src_name`: `<null>` 11; `Sentinel-2` 9; `GeoEye-1` 5; `WorldView-3` 4; `Pleiades-1A-1B` 4; `WorldView-2` 2; `SPOT-6-7` 1; `Sentinel-3` 1

`source_layer` = `imageFootprintA` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2023/emsr675/emsr675-analysis-extent/emsr675-analysis-extent.parquet')
WHERE "source_layer" = 'imageFootprintA'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR675](../README.md).
- All activations' `areaOfInterestA` rows: [combined/areas-of-interest](../../../../combined/areas-of-interest/README.md); `activation` = 'EMSR675' selects this activation's. Not in it: `imageFootprintA`.
