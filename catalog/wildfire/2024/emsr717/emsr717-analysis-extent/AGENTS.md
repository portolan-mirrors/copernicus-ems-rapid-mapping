# emsr717-analysis-extent: agent guide

EMSR717, Wildfires in Mexico (Mexico), activated 2024-04-06. AOIs: 01 Benito Juarez, 02 La Ciruela.

Layers `imageFootprintA`, `areaOfInterestA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR717_AOI01_DEL_MONIT01_v2.zip`, `EMSR717_AOI01_DEL_MONIT02_v1.zip`, `EMSR717_AOI01_DEL_MONIT03_v1.zip`, `EMSR717_AOI01_DEL_MONIT04_v1.zip`, `EMSR717_AOI01_DEL_MONIT05_v1.zip`, `EMSR717_AOI01_DEL_MONIT06_v1.zip`, `EMSR717_AOI01_DEL_MONIT07_v2.zip`, `EMSR717_AOI01_DEL_MONIT08_v1.zip`, `EMSR717_AOI01_DEL_MONIT09_v1.zip`, `EMSR717_AOI01_DEL_PRODUCT_v2.zip`, `EMSR717_AOI01_GRA_PRODUCT_v1.zip`, `EMSR717_AOI02_DEL_MONIT01_v2.zip`, `EMSR717_AOI02_DEL_MONIT02_v1.zip`, `EMSR717_AOI02_DEL_MONIT03_v1.zip`, `EMSR717_AOI02_DEL_MONIT04_v1.zip`, `EMSR717_AOI02_DEL_MONIT05_v1.zip`, `EMSR717_AOI02_DEL_MONIT06_v1.zip`, `EMSR717_AOI02_DEL_MONIT07_v1.zip`, `EMSR717_AOI02_DEL_MONIT08_v1.zip`, `EMSR717_AOI02_DEL_MONIT09_v1.zip`, `EMSR717_AOI02_DEL_MONIT10_v2.zip`, `EMSR717_AOI02_DEL_PRODUCT_v2.zip`, `EMSR717_AOI02_FEP_PRODUCT_v1.zip`, `EMSR717_AOI02_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `imageFootprintA` 1,686; `areaOfInterestA` 24
- `product_type`: `DEL` 1,605; `GRA` 102; `FEP` 3
- `obj_type`: `Not Analysed` 1,600; `Image Footprint` 62; `Not Analysed - No data` 24; `<null>` 24
- `or_src_name`: `Pleiades Neo` 815; `GeoEye-1` 282; `WorldView-2` 219; `Sentinel-2` 170; `SPOT-6-7` 113; `Pleiades-1A-1B` 55; `WorldView-3` 31; `<null>` 24; `Sentinel-3` 1

`source_layer` = `imageFootprintA` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2024/emsr717/emsr717-analysis-extent/emsr717-analysis-extent.parquet')
WHERE "source_layer" = 'imageFootprintA'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR717](../README.md).
- All activations' `areaOfInterestA` rows: [combined/areas-of-interest](../../../../combined/areas-of-interest/README.md); `activation` = 'EMSR717' selects this activation's. Not in it: `imageFootprintA`.
