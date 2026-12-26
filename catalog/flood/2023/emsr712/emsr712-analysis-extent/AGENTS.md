# emsr712-analysis-extent: agent guide

EMSR712, Flood in Lower Saxony region, Germany (Germany), activated 2023-12-22. AOIs: 01 Hase River, 02 Hunte River, 03 Weser River North, 04 Weser River South, 05 Aller River, 06 Leine-Rhume Rivers, 07 Innerste River, 08 Fuhse River, 09 Oker-Schunter Rivers, 10 Berga.

Layers `imageFootprintA`, `areaOfInterestA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR712_AOI01_DEL_MONIT01_v2.zip`, `EMSR712_AOI01_DEL_MONIT02_v2.zip`, `EMSR712_AOI01_DEL_MONIT03_v2.zip`, `EMSR712_AOI01_DEL_MONIT04_v2.zip`, `EMSR712_AOI01_DEL_MONIT05_v2.zip`, `EMSR712_AOI01_DEL_MONIT06_v2.zip`, `EMSR712_AOI01_DEL_MONIT07_v3.zip`, `EMSR712_AOI01_DEL_PRODUCT_v2.zip`, `EMSR712_AOI02_DEL_MONIT01_v3.zip`, `EMSR712_AOI02_DEL_MONIT02_v3.zip`, `EMSR712_AOI02_DEL_MONIT03_v2.zip`, `EMSR712_AOI02_DEL_MONIT05_v2.zip`, `EMSR712_AOI02_DEL_MONIT06_v2.zip`, `EMSR712_AOI02_DEL_PRODUCT_v2.zip`, `EMSR712_AOI03_DEL_MONIT01_v2.zip`, `EMSR712_AOI03_DEL_MONIT02_v2.zip`, `EMSR712_AOI03_DEL_MONIT03_v2.zip`, `EMSR712_AOI03_DEL_MONIT04_v2.zip`, `EMSR712_AOI03_DEL_MONIT05_v2.zip`, `EMSR712_AOI03_DEL_MONIT06_v3.zip`, `EMSR712_AOI03_DEL_MONIT07_v2.zip`, `EMSR712_AOI03_DEL_MONIT08_v2.zip`, `EMSR712_AOI03_DEL_PRODUCT_v2.zip`, `EMSR712_AOI04_DEL_MONIT01_v3.zip`, `EMSR712_AOI04_DEL_MONIT02_v3.zip`, `EMSR712_AOI04_DEL_MONIT03_v4.zip`, `EMSR712_AOI04_DEL_MONIT04_v3.zip`, `EMSR712_AOI04_DEL_MONIT05_v2.zip`, `EMSR712_AOI04_DEL_MONIT06_v2.zip`, `EMSR712_AOI04_DEL_PRODUCT_v2.zip`, `EMSR712_AOI05_DEL_MONIT01_v2.zip`, `EMSR712_AOI05_DEL_MONIT02_v2.zip`, `EMSR712_AOI05_DEL_MONIT03_v3.zip`, `EMSR712_AOI05_DEL_MONIT04_v2.zip`, `EMSR712_AOI05_DEL_MONIT05_v2.zip`, `EMSR712_AOI05_DEL_MONIT06_v2.zip`, `EMSR712_AOI05_DEL_MONIT07_v2.zip`, `EMSR712_AOI05_DEL_MONIT08_v2.zip`, `EMSR712_AOI05_DEL_PRODUCT_v2.zip`, `EMSR712_AOI06_DEL_MONIT01_v3.zip`, `EMSR712_AOI06_DEL_MONIT02_v3.zip`, `EMSR712_AOI06_DEL_MONIT03_v3.zip`, `EMSR712_AOI06_DEL_MONIT04_v4.zip`, `EMSR712_AOI06_DEL_MONIT05_v2.zip`, `EMSR712_AOI06_DEL_MONIT06_v2.zip`, `EMSR712_AOI06_DEL_MONIT07_v2.zip`, `EMSR712_AOI06_DEL_PRODUCT_v3.zip`, `EMSR712_AOI07_DEL_MONIT01_v3.zip`, `EMSR712_AOI07_DEL_MONIT02_v3.zip`, `EMSR712_AOI07_DEL_MONIT03_v3.zip`, `EMSR712_AOI07_DEL_MONIT04_v2.zip`, `EMSR712_AOI07_DEL_MONIT05_v3.zip`, `EMSR712_AOI07_DEL_MONIT06_v3.zip`, `EMSR712_AOI07_DEL_PRODUCT_v3.zip`, `EMSR712_AOI08_DEL_MONIT01_v3.zip`, `EMSR712_AOI08_DEL_MONIT02_v2.zip`, `EMSR712_AOI08_DEL_MONIT03_v3.zip`, `EMSR712_AOI08_DEL_MONIT04_v2.zip`, `EMSR712_AOI08_DEL_MONIT05_v2.zip`, `EMSR712_AOI08_DEL_MONIT06_v2.zip`, `EMSR712_AOI08_DEL_MONIT07_v2.zip`, `EMSR712_AOI08_DEL_PRODUCT_v3.zip`, `EMSR712_AOI09_DEL_MONIT01_v2.zip`, `EMSR712_AOI09_DEL_MONIT02_v3.zip`, `EMSR712_AOI09_DEL_MONIT03_v3.zip`, `EMSR712_AOI09_DEL_MONIT04_v3.zip`, `EMSR712_AOI09_DEL_MONIT05_v2.zip`, `EMSR712_AOI09_DEL_PRODUCT_v2.zip`, `EMSR712_AOI10_DEL_MONIT01_v3.zip`, `EMSR712_AOI10_DEL_MONIT03_v2.zip`, `EMSR712_AOI10_DEL_PRODUCT_v2.zip`.

Rows by value:

- `source_layer`: `imageFootprintA` 183; `areaOfInterestA` 71
- `product_type`: `DEL` 254
- `obj_type`: `Image Footprint` 143; `<null>` 71; `Not Analysed - No data` 39; `Not Analysed` 1
- `or_src_name`: `<null>` 71; `Sentinel-2` 70; `Sentinel-1` 41; `COSMO-SkyMed` 36; `PAZ-1` 28; `RADARSAT-2` 6; `Not Applicable` 2

`source_layer` = `imageFootprintA` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/flood/2023/emsr712/emsr712-analysis-extent/emsr712-analysis-extent.parquet')
WHERE "source_layer" = 'imageFootprintA'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR712](../README.md).
- All activations' `areaOfInterestA` rows: [combined/areas-of-interest](../../../../combined/areas-of-interest/README.md); `activation` = 'EMSR712' selects this activation's. Not in it: `imageFootprintA`.
