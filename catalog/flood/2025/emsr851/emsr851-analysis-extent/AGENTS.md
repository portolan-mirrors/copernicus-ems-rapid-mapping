# emsr851-analysis-extent: agent guide

EMSR851, Flood in  Sri Lanka (Sri Lanka), activated 2025-12-01. AOIs: 01 Colombo, 02 Kelani Ganga River, 03 Mahaveli Ganga River, 04 Hakgala, 05 Pulmoddai, 06 Angoda, 07 Malwana, 08 Pugoda, 09 Gampola, 10 Pottuvil, 11 Nainakadu, 13 Danowita, 15 Moragahakanda, 17 Saliyawewa, 18 Mannar, 19 Chemmalai, 20 Kaluwa Vaadi, 21 Mihintale.

Layers `notAnalysedA`, `imageFootprintA`, `areaOfInterestA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR851_AOI01_GRA_MONIT01_v1.zip`, `EMSR851_AOI01_GRA_PRODUCT_v1.zip`, `EMSR851_AOI02_DEL_MONIT01_v1.zip`, `EMSR851_AOI02_DEL_PRODUCT_v1.zip`, `EMSR851_AOI03_DEL_MONIT01_v1.zip`, `EMSR851_AOI04_GRA_PRODUCT_v1.zip`, `EMSR851_AOI05_DEL_PRODUCT_v1.zip`, `EMSR851_AOI05_GRA_MONIT01_v1.zip`, `EMSR851_AOI06_GRA_MONIT01_v1.zip`, `EMSR851_AOI06_GRA_MONIT02_v1.zip`, `EMSR851_AOI06_GRA_PRODUCT_v1.zip`, `EMSR851_AOI07_GRA_PRODUCT_v1.zip`, `EMSR851_AOI08_GRA_PRODUCT_v1.zip`, `EMSR851_AOI09_GRA_PRODUCT_v1.zip`, `EMSR851_AOI10_GRA_PRODUCT_v1.zip`, `EMSR851_AOI11_GRA_PRODUCT_v1.zip`, `EMSR851_AOI13_GRA_PRODUCT_v1.zip`, `EMSR851_AOI15_GRA_PRODUCT_v1.zip`, `EMSR851_AOI17_GRA_PRODUCT_v1.zip`, `EMSR851_AOI18_GRA_PRODUCT_v1.zip`, `EMSR851_AOI19_GRA_PRODUCT_v1.zip`, `EMSR851_AOI20_GRA_PRODUCT_v1.zip`, `EMSR851_AOI21_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `notAnalysedA` 514; `imageFootprintA` 54; `areaOfInterestA` 23
- `product_type`: `GRA` 443; `DEL` 148
- `obj_type`: `Not Analysed` 514; `Image Footprint` 51; `<null>` 23; `Not Analysed - No data` 3
- `or_src_name`: `Pleiades Neo` 218; `PlanetScope` 85; `Pleiades-1A-1B` 76; `Legion` 40; `WorldView-3` 37; `GeoEye` 37; `Sentinel-2` 30; `GeoEye-1` 27; `<null>` 23; `ESRI World Imagery` 9; `WorldView-2` 7; `Not Applicable` 2

`source_layer` = `notAnalysedA` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/flood/2025/emsr851/emsr851-analysis-extent/emsr851-analysis-extent.parquet')
WHERE "source_layer" = 'notAnalysedA'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR851](../README.md).
- All activations' `areaOfInterestA` rows: [combined/areas-of-interest](../../../../combined/areas-of-interest/README.md); `activation` = 'EMSR851' selects this activation's. Not in it: `notAnalysedA`, `imageFootprintA`.
