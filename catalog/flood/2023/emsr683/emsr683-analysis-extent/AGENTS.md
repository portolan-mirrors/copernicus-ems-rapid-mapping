# emsr683-analysis-extent: agent guide

EMSR683, Flood in Norway (Norway), activated 2023-08-08. AOIs: 01 Vagamo, 02 Selsverket, 03 Ringebu, 04 Segalstad, 05 Fagernes, 06 Hemsedal, 07 Bromma, 08 Dokka, 09 Honefoss, 11 Bismo, 12 Fossbergom, 13 Tessand, 14 Otta, 15 Kvam, 16 Kvikne, 17 Frya, 18 Skabu, 20 Aurdal, 21 Ulnes, 22 Bagn, 23 Al.

Layers `imageFootprintA`, `areaOfInterestA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR683_AOI01_DEL_MONIT01_v2.zip`, `EMSR683_AOI01_DEL_PRODUCT_v2.zip`, `EMSR683_AOI02_DEL_MONIT01_v2.zip`, `EMSR683_AOI02_DEL_PRODUCT_v1.zip`, `EMSR683_AOI03_DEL_MONIT01_v1.zip`, `EMSR683_AOI03_DEL_PRODUCT_v2.zip`, `EMSR683_AOI04_DEL_PRODUCT_v1.zip`, `EMSR683_AOI05_DEL_PRODUCT_v2.zip`, `EMSR683_AOI06_DEL_MONIT01_v2.zip`, `EMSR683_AOI06_DEL_PRODUCT_v1.zip`, `EMSR683_AOI07_DEL_PRODUCT_v1.zip`, `EMSR683_AOI08_DEL_MONIT01_v3.zip`, `EMSR683_AOI08_DEL_PRODUCT_v2.zip`, `EMSR683_AOI09_DEL_PRODUCT_v2.zip`, `EMSR683_AOI11_DEL_PRODUCT_v2.zip`, `EMSR683_AOI12_DEL_PRODUCT_v1.zip`, `EMSR683_AOI13_DEL_PRODUCT_v1.zip`, `EMSR683_AOI14_DEL_PRODUCT_v1.zip`, `EMSR683_AOI15_DEL_PRODUCT_v1.zip`, `EMSR683_AOI16_DEL_PRODUCT_v1.zip`, `EMSR683_AOI17_DEL_PRODUCT_v1.zip`, `EMSR683_AOI18_DEL_PRODUCT_v1.zip`, `EMSR683_AOI20_DEL_PRODUCT_v2.zip`, `EMSR683_AOI21_DEL_PRODUCT_v2.zip`, `EMSR683_AOI22_DEL_PRODUCT_v1.zip`, `EMSR683_AOI23_DEL_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `imageFootprintA` 117; `areaOfInterestA` 26
- `product_type`: `DEL` 143
- `obj_type`: `Image Footprint` 60; `Not Analysed` 52; `<null>` 26; `Not Analysed - No data` 5
- `or_src_name`: `Pleiades-1A-1B` 35; `<null>` 26; `Pleiades Neo` 17; `ESRI World Imagery` 11; `WorldView-3` 11; `TERRASAR-X` 8; `Sentinel-2` 8; `RADARSAT-2` 6; `Not Applicable` 6; `PAZ-1` 5; `WorldView-2` 5; `GeoEye-1` 4; `COSMO-SkyMed` 1

`source_layer` = `imageFootprintA` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/flood/2023/emsr683/emsr683-analysis-extent/emsr683-analysis-extent.parquet')
WHERE "source_layer" = 'imageFootprintA'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR683](../README.md).
- All activations' `areaOfInterestA` rows: [combined/areas-of-interest](../../../../combined/areas-of-interest/README.md); `activation` = 'EMSR683' selects this activation's. Not in it: `imageFootprintA`.
