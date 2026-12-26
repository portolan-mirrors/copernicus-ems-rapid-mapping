# emsr728-analysis-extent: agent guide

EMSR728, Flood in Germany (Germany), activated 2024-05-30. AOIs: 01 Stuttgart, 03 Regensburg, 04 Donauwoerth, 05 Landshut, 06 Landsberg am Lech, 07 Weiden in der Oberpfalz, 08 Cham, 09 Bogen.

Layers `imageFootprintA`, `areaOfInterestA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR728_AOI01_DEL_MONIT01_v1.zip`, `EMSR728_AOI01_DEL_MONIT02_v1.zip`, `EMSR728_AOI01_DEL_PRODUCT_v2.zip`, `EMSR728_AOI03_DEL_MONIT01_v2.zip`, `EMSR728_AOI03_DEL_MONIT02_v2.zip`, `EMSR728_AOI03_DEL_MONIT03_v2.zip`, `EMSR728_AOI03_DEL_MONIT04_v3.zip`, `EMSR728_AOI03_DEL_MONIT05_v1.zip`, `EMSR728_AOI03_DEL_MONIT06_v1.zip`, `EMSR728_AOI04_DEL_MONIT01_v1.zip`, `EMSR728_AOI04_DEL_MONIT02_v1.zip`, `EMSR728_AOI04_DEL_MONIT03_v1.zip`, `EMSR728_AOI04_DEL_MONIT04_v1.zip`, `EMSR728_AOI04_DEL_PRODUCT_v2.zip`, `EMSR728_AOI05_DEL_MONIT01_v1.zip`, `EMSR728_AOI05_DEL_PRODUCT_v2.zip`, `EMSR728_AOI06_DEL_MONIT01_v1.zip`, `EMSR728_AOI06_DEL_PRODUCT_v2.zip`, `EMSR728_AOI07_DEL_MONIT01_v1.zip`, `EMSR728_AOI07_DEL_MONIT02_v2.zip`, `EMSR728_AOI07_DEL_MONIT03_v2.zip`, `EMSR728_AOI08_DEL_MONIT01_v1.zip`, `EMSR728_AOI08_DEL_PRODUCT_v2.zip`, `EMSR728_AOI09_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `imageFootprintA` 569; `areaOfInterestA` 24
- `product_type`: `DEL` 513; `GRA` 80
- `obj_type`: `Not Analysed` 477; `Image Footprint` 58; `Not Analysed - No data` 34; `<null>` 24
- `or_src_name`: `Sentinel-2` 428; `Pleiades-1A-1B` 76; `<null>` 24; `COSMO-SkyMed` 13; `PAZ-1` 11; `COSMO-SkyMed Second Generation` 11; `Sentinel-1` 10; `Not Applicable` 6; `TerraSAR-X` 6; `RADARSAT-2` 5; `WorldView-2` 3

`source_layer` = `imageFootprintA` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/flood/2024/emsr728/emsr728-analysis-extent/emsr728-analysis-extent.parquet')
WHERE "source_layer" = 'imageFootprintA'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR728](../README.md).
- All activations' `areaOfInterestA` rows: [combined/areas-of-interest](../../../../combined/areas-of-interest/README.md); `activation` = 'EMSR728' selects this activation's. Not in it: `imageFootprintA`.
