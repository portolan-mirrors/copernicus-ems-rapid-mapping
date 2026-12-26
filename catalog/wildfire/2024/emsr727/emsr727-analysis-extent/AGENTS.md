# emsr727-analysis-extent: agent guide

EMSR727, Wildfires in Guatemala (Guatemala), activated 2024-05-24. AOIs: 01 Chahal, 02 La Quinta, 03 Paso Caballos, 04 El Peru, 05 Sierra del Lacandon, 06 La Union Barrios, 08 Jacaltenango.

Layers `imageFootprintA`, `areaOfInterestA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR727_AOI01_DEL_MONIT01_v1.zip`, `EMSR727_AOI01_DEL_MONIT02_v1.zip`, `EMSR727_AOI01_DEL_MONIT03_v1.zip`, `EMSR727_AOI01_DEL_PRODUCT_v2.zip`, `EMSR727_AOI02_DEL_MONIT01_v1.zip`, `EMSR727_AOI02_DEL_PRODUCT_v1.zip`, `EMSR727_AOI03_DEL_MONIT01_v1.zip`, `EMSR727_AOI03_DEL_MONIT02_v1.zip`, `EMSR727_AOI03_DEL_MONIT03_v1.zip`, `EMSR727_AOI03_DEL_MONIT04_v1.zip`, `EMSR727_AOI03_DEL_MONIT05_v1.zip`, `EMSR727_AOI03_DEL_MONIT06_v1.zip`, `EMSR727_AOI03_DEL_MONIT07_v1.zip`, `EMSR727_AOI03_DEL_MONIT08_v1.zip`, `EMSR727_AOI03_DEL_PRODUCT_v1.zip`, `EMSR727_AOI04_DEL_MONIT01_v1.zip`, `EMSR727_AOI04_DEL_MONIT02_v1.zip`, `EMSR727_AOI04_DEL_MONIT03_v1.zip`, `EMSR727_AOI04_DEL_MONIT04_v1.zip`, `EMSR727_AOI04_DEL_MONIT05_v1.zip`, `EMSR727_AOI04_DEL_MONIT06_v1.zip`, `EMSR727_AOI04_DEL_PRODUCT_v1.zip`, `EMSR727_AOI04_GRA_PRODUCT_v1.zip`, `EMSR727_AOI05_DEL_MONIT01_v1.zip`, `EMSR727_AOI05_DEL_MONIT02_v1.zip`, `EMSR727_AOI05_DEL_MONIT03_v1.zip`, `EMSR727_AOI05_DEL_MONIT04_v1.zip`, `EMSR727_AOI05_DEL_PRODUCT_v1.zip`, `EMSR727_AOI06_DEL_MONIT01_v1.zip`, `EMSR727_AOI06_DEL_MONIT02_v1.zip`, `EMSR727_AOI06_DEL_PRODUCT_v1.zip`, `EMSR727_AOI08_DEL_PRODUCT_v1.zip`, `EMSR727_AOI08_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `imageFootprintA` 6,022; `areaOfInterestA` 33
- `product_type`: `DEL` 6,023; `GRA` 32
- `obj_type`: `Not Analysed` 5,907; `Image Footprint` 70; `Not Analysed - No data` 45; `<null>` 33
- `or_src_name`: `SPOT-6-7` 3,480; `Sentinel-2` 2,212; `WorldView-2` 133; `GeoEye-1` 116; `WorldView-3` 69; `<null>` 33; `Not Applicable` 10; `Pleiades-1A-1B` 2

`source_layer` = `imageFootprintA` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2024/emsr727/emsr727-analysis-extent/emsr727-analysis-extent.parquet')
WHERE "source_layer" = 'imageFootprintA'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR727](../README.md).
- All activations' `areaOfInterestA` rows: [combined/areas-of-interest](../../../../combined/areas-of-interest/README.md); `activation` = 'EMSR727' selects this activation's. Not in it: `imageFootprintA`.
