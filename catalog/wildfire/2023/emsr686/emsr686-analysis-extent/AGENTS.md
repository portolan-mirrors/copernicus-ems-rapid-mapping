# emsr686-analysis-extent: agent guide

EMSR686, Wildfire in East Macedonia, Greece (Greece), activated 2023-08-20. AOIs: 01 Aristino.

Layers `imageFootprintA`, `areaOfInterestA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR686_AOI01_DEL_MONIT01_v1.zip`, `EMSR686_AOI01_DEL_MONIT02_v3.zip`, `EMSR686_AOI01_DEL_MONIT03_v2.zip`, `EMSR686_AOI01_DEL_MONIT04_v1.zip`, `EMSR686_AOI01_DEL_MONIT05_v3.zip`, `EMSR686_AOI01_DEL_MONIT06_v1.zip`, `EMSR686_AOI01_DEL_MONIT07_v1.zip`, `EMSR686_AOI01_DEL_MONIT08_v1.zip`, `EMSR686_AOI01_DEL_MONIT09_v1.zip`, `EMSR686_AOI01_DEL_PRODUCT_v2.zip`, `EMSR686_AOI01_FEP_PRODUCT_v3.zip`.

Rows by value:

- `source_layer`: `imageFootprintA` 335; `areaOfInterestA` 11
- `product_type`: `DEL` 343; `FEP` 3
- `obj_type`: `Not Analysed` 293; `Image Footprint` 30; `Not Analysed - No data` 12; `<null>` 11
- `or_src_name`: `SPOT-6-7` 190; `WorldView-2` 115; `Sentinel-2` 12; `<null>` 12; `GeoEye-1` 11; `WorldView-3` 5; `Sentinel-3` 1

`source_layer` = `imageFootprintA` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2023/emsr686/emsr686-analysis-extent/emsr686-analysis-extent.parquet')
WHERE "source_layer" = 'imageFootprintA'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR686](../README.md).
- All activations' `areaOfInterestA` rows: [combined/areas-of-interest](../../../../combined/areas-of-interest/README.md); `activation` = 'EMSR686' selects this activation's. Not in it: `imageFootprintA`.
