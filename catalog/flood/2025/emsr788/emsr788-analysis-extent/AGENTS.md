# emsr788-analysis-extent: agent guide

EMSR788, Flood in Ille-et-Vilaine, France (France), activated 2025-01-29. AOIs: 01 Ille-et-vilaine, 02 Rennes, 03 Bruz, 04 Guichen, 05 Guipry-messac, 06 Redon.

Layers `imageFootprintA`, `areaOfInterestA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR788_AOI01_DEL_MONIT01_v1.zip`, `EMSR788_AOI01_DEL_MONIT02_v1.zip`, `EMSR788_AOI01_DEL_MONIT03_v2.zip`, `EMSR788_AOI01_DEL_MONIT04_v2.zip`, `EMSR788_AOI01_DEL_MONIT05_v1.zip`, `EMSR788_AOI01_DEL_PRODUCT_v1.zip`, `EMSR788_AOI02_DEL_MONIT01_v2.zip`, `EMSR788_AOI02_DEL_MONIT02_v2.zip`, `EMSR788_AOI02_DEL_PRODUCT_v2.zip`, `EMSR788_AOI03_DEL_MONIT01_v1.zip`, `EMSR788_AOI03_DEL_MONIT02_v1.zip`, `EMSR788_AOI03_DEL_PRODUCT_v2.zip`, `EMSR788_AOI04_DEL_MONIT01_v1.zip`, `EMSR788_AOI04_DEL_MONIT02_v1.zip`, `EMSR788_AOI04_DEL_MONIT03_v1.zip`, `EMSR788_AOI04_DEL_PRODUCT_v1.zip`, `EMSR788_AOI05_DEL_MONIT01_v1.zip`, `EMSR788_AOI05_DEL_MONIT02_v3.zip`, `EMSR788_AOI05_DEL_PRODUCT_v1.zip`, `EMSR788_AOI06_DEL_MONIT01_v1.zip`, `EMSR788_AOI06_DEL_MONIT02_v1.zip`, `EMSR788_AOI06_DEL_MONIT03_v1.zip`, `EMSR788_AOI06_DEL_MONIT04_v1.zip`, `EMSR788_AOI06_DEL_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `imageFootprintA` 65; `areaOfInterestA` 24
- `product_type`: `DEL` 89
- `obj_type`: `Image Footprint` 48; `<null>` 24; `Not Analysed - No data` 17
- `or_src_name`: `<null>` 24; `PAZ-1` 12; `Sentinel-2` 10; `ESRI World Imagery` 10; `COSMO-SkyMed Second Generation` 8; `Sentinel-1` 7; `RADARSAT-2` 4; `TerraSAR-X` 4; `Pleiades-1A-1B` 3; `ICEYE` 3; `Not Applicable` 2; `COSMO-SkyMed` 2

`source_layer` = `imageFootprintA` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/flood/2025/emsr788/emsr788-analysis-extent/emsr788-analysis-extent.parquet')
WHERE "source_layer" = 'imageFootprintA'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR788](../README.md).
- All activations' `areaOfInterestA` rows: [combined/areas-of-interest](../../../../combined/areas-of-interest/README.md); `activation` = 'EMSR788' selects this activation's. Not in it: `imageFootprintA`.
