# emsr838-analysis-extent: agent guide

EMSR838, Flood in Pakistan (Pakistan), activated 2025-08-29. AOIs: 01 Rasoo Nagar, 02 Sharaqpur, 03 Pir Khalis, 04 Najabat, 05 Trimmu, 07 Sahuka, 08 Vanike, 10 Daggar, 11 Wakeel Abad.

Layers `notAnalysedA`, `imageFootprintA`, `areaOfInterestA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR838_AOI01_DEL_MONIT01_v1.zip`, `EMSR838_AOI01_DEL_PRODUCT_v1.zip`, `EMSR838_AOI02_DEL_MONIT01_v1.zip`, `EMSR838_AOI02_DEL_MONIT02_v1.zip`, `EMSR838_AOI02_DEL_PRODUCT_v1.zip`, `EMSR838_AOI03_DEL_MONIT01_v1.zip`, `EMSR838_AOI03_DEL_MONIT02_v1.zip`, `EMSR838_AOI03_DEL_PRODUCT_v2.zip`, `EMSR838_AOI04_DEL_MONIT01_v1.zip`, `EMSR838_AOI04_DEL_PRODUCT_v1.zip`, `EMSR838_AOI05_DEL_MONIT01_v1.zip`, `EMSR838_AOI05_DEL_MONIT02_v1.zip`, `EMSR838_AOI05_DEL_MONIT03_v1.zip`, `EMSR838_AOI05_DEL_MONIT04_v1.zip`, `EMSR838_AOI05_DEL_PRODUCT_v1.zip`, `EMSR838_AOI07_DEL_MONIT01_v1.zip`, `EMSR838_AOI07_DEL_PRODUCT_v2.zip`, `EMSR838_AOI08_DEL_MONIT01_v1.zip`, `EMSR838_AOI08_DEL_PRODUCT_v1.zip`, `EMSR838_AOI10_GRA_PRODUCT_v1.zip`, `EMSR838_AOI11_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `notAnalysedA` 165; `imageFootprintA` 70; `areaOfInterestA` 21
- `product_type`: `GRA` 172; `DEL` 84
- `obj_type`: `Not Analysed` 165; `Image Footprint` 49; `Not Analysed - No data` 21; `<null>` 21
- `or_src_name`: `Pleiades Neo` 169; `Sentinel-2` 25; `<null>` 21; `ICEYE` 19; `Sentinel-1` 11; `COSMO-SkyMed Second Generation` 5; `COSMO-SkyMed` 5; `ESRI World Imagery` 1

`source_layer` = `notAnalysedA` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/flood/2025/emsr838/emsr838-analysis-extent/emsr838-analysis-extent.parquet')
WHERE "source_layer" = 'notAnalysedA'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR838](../README.md).
- All activations' `areaOfInterestA` rows: [combined/areas-of-interest](../../../../combined/areas-of-interest/README.md); `activation` = 'EMSR838' selects this activation's. Not in it: `notAnalysedA`, `imageFootprintA`.
