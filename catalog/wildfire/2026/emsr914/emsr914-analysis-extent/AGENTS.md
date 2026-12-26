# emsr914-analysis-extent: agent guide

EMSR914, Wildfire in Serbia (Serbia), activated 2026-08-08. AOIs: 01 Kraljevo-Maglic-Stolovi Mountain, 02 Kovin-Deliblato Sands, 03 Zajecar-Gabrovnica, 04 Lukovo.

Layers `notAnalysedA`, `imageFootprintA`, `areaOfInterestA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR914_AOI01_DEL_MONIT01_v1.zip`, `EMSR914_AOI01_DEL_MONIT02_v1.zip`, `EMSR914_AOI01_DEL_MONIT03_v1.zip`, `EMSR914_AOI01_DEL_MONIT04_v1.zip`, `EMSR914_AOI01_DEL_MONIT05_v1.zip`, `EMSR914_AOI01_DEL_MONIT06_v1.zip`, `EMSR914_AOI01_DEL_MONIT07_v1.zip`, `EMSR914_AOI01_DEL_MONIT08_v1.zip`, `EMSR914_AOI01_DEL_MONIT09_v1.zip`, `EMSR914_AOI01_DEL_MONIT10_v1.zip`, `EMSR914_AOI01_DEL_MONIT11_v1.zip`, `EMSR914_AOI01_DEL_MONIT12_v1.zip`, `EMSR914_AOI01_DEL_MONIT13_v1.zip`, `EMSR914_AOI01_DEL_MONIT14_v1.zip`, `EMSR914_AOI01_DEL_MONIT15_v1.zip`, `EMSR914_AOI01_DEL_MONIT16_v1.zip`, `EMSR914_AOI01_DEL_PRODUCT_v1.zip`, `EMSR914_AOI01_FEP_PRODUCT_v1.zip`, `EMSR914_AOI02_DEL_MONIT01_v1.zip`, `EMSR914_AOI02_DEL_MONIT02_v1.zip`, `EMSR914_AOI02_DEL_MONIT03_v1.zip`, `EMSR914_AOI02_DEL_MONIT04_v1.zip`, `EMSR914_AOI02_DEL_MONIT05_v1.zip`, `EMSR914_AOI02_DEL_MONIT06_v1.zip`, `EMSR914_AOI02_DEL_MONIT07_v1.zip`, `EMSR914_AOI02_DEL_MONIT08_v2.zip`, `EMSR914_AOI02_DEL_MONIT09_v1.zip`, `EMSR914_AOI02_DEL_MONIT10_v1.zip`, `EMSR914_AOI02_DEL_MONIT11_v1.zip`, `EMSR914_AOI02_DEL_MONIT12_v1.zip`, `EMSR914_AOI02_DEL_MONIT13_v2.zip`, `EMSR914_AOI02_DEL_MONIT14_v1.zip`, `EMSR914_AOI02_DEL_MONIT15_v1.zip`, `EMSR914_AOI02_DEL_PRODUCT_v1.zip`, `EMSR914_AOI02_FEP_PRODUCT_v2.zip`, `EMSR914_AOI02_GRA_PRODUCT_v1.zip`, `EMSR914_AOI03_GRA_PRODUCT_v1.zip`, `EMSR914_AOI04_DEL_MONIT01_v1.zip`, `EMSR914_AOI04_DEL_PRODUCT_v1.zip`, `EMSR914_AOI04_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `notAnalysedA` 6,136; `imageFootprintA` 80; `areaOfInterestA` 40
- `product_type`: `DEL` 6,231; `FEP` 16; `GRA` 9
- `obj_type`: `Not Analysed` 6,136; `Image Footprint` 79; `<null>` 40; `Not Analysed - No data` 1
- `or_src_name`: `Legion` 5,773; `SPOT-6-7` 385; `Sentinel-2` 52; `<null>` 40; `Not Applicable` 4; `Pleiades-1A-1B` 1; `GeoSat-2` 1

`source_layer` = `notAnalysedA` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2026/emsr914/emsr914-analysis-extent/emsr914-analysis-extent.parquet')
WHERE "source_layer" = 'notAnalysedA'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR914](../README.md).
- All activations' `areaOfInterestA` rows: [combined/areas-of-interest](../../../../combined/areas-of-interest/README.md); `activation` = 'EMSR914' selects this activation's. Not in it: `notAnalysedA`, `imageFootprintA`.
