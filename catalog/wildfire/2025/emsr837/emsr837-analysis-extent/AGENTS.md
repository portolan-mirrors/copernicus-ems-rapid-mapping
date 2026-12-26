# emsr837-analysis-extent: agent guide

EMSR837, Wildfires in West Spain (Spain), activated 2025-08-15. AOIs: 01 Ourense Province, 02 Odollo, 03 Portilla de la Reina, 04 Villablino, 05 Jimenez de Jamuz, 06 Ferreruela, 07 Plasencia, 08 Llerena, 09 Paradina, 10 San Bartolome de Pinares, 11 El Herradon, 12 A Gudina, 13 Verin, 14 Monforte De Lemos, 15 Garano, 16 Canalejas, 17 San Cristobal de los Mochuelos.

Layers `notAnalysedA`, `imageFootprintA`, `areaOfInterestA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR837_AOI01_DEL_MONIT01_v1.zip`, `EMSR837_AOI01_DEL_MONIT02_v2.zip`, `EMSR837_AOI01_DEL_MONIT03_v2.zip`, `EMSR837_AOI01_DEL_MONIT04_v2.zip`, `EMSR837_AOI01_DEL_MONIT05_v2.zip`, `EMSR837_AOI01_DEL_MONIT06_v2.zip`, `EMSR837_AOI01_DEL_MONIT07_v1.zip`, `EMSR837_AOI01_DEL_MONIT08_v2.zip`, `EMSR837_AOI01_DEL_MONIT09_v2.zip`, `EMSR837_AOI01_DEL_PRODUCT_v1.zip`, `EMSR837_AOI01_FEP_PRODUCT_v1.zip`, `EMSR837_AOI01_GRA_PRODUCT_v1.zip`, `EMSR837_AOI02_DEL_MONIT01_v1.zip`, `EMSR837_AOI02_DEL_MONIT02_v1.zip`, `EMSR837_AOI02_DEL_MONIT03_v2.zip`, `EMSR837_AOI02_DEL_MONIT04_v2.zip`, `EMSR837_AOI02_DEL_MONIT05_v2.zip`, `EMSR837_AOI02_DEL_MONIT07_v1.zip`, `EMSR837_AOI02_DEL_PRODUCT_v3.zip`, `EMSR837_AOI02_GRA_MONIT01_v2.zip`, `EMSR837_AOI02_GRA_PRODUCT_v1.zip`, `EMSR837_AOI03_DEL_MONIT01_v1.zip`, `EMSR837_AOI03_DEL_MONIT02_v1.zip`, `EMSR837_AOI03_DEL_MONIT03_v1.zip`, `EMSR837_AOI03_DEL_MONIT04_v1.zip`, `EMSR837_AOI03_DEL_MONIT05_v1.zip`, `EMSR837_AOI03_DEL_MONIT06_v2.zip`, `EMSR837_AOI03_DEL_MONIT07_v1.zip`, `EMSR837_AOI03_DEL_MONIT08_v1.zip`, `EMSR837_AOI03_DEL_MONIT09_v2.zip`, `EMSR837_AOI03_DEL_MONIT10_v1.zip`, `EMSR837_AOI03_DEL_PRODUCT_v2.zip`, `EMSR837_AOI03_GRA_PRODUCT_v1.zip`, `EMSR837_AOI04_DEL_MONIT01_v1.zip`, `EMSR837_AOI04_DEL_MONIT02_v1.zip`, `EMSR837_AOI04_DEL_MONIT03_v2.zip`, `EMSR837_AOI04_DEL_MONIT04_v3.zip`, `EMSR837_AOI04_DEL_MONIT05_v1.zip`, `EMSR837_AOI04_DEL_MONIT06_v2.zip`, `EMSR837_AOI04_DEL_MONIT07_v1.zip`, `EMSR837_AOI04_DEL_MONIT08_v2.zip`, `EMSR837_AOI04_DEL_PRODUCT_v1.zip`, `EMSR837_AOI04_GRA_MONIT01_v1.zip`, `EMSR837_AOI04_GRA_PRODUCT_v1.zip`, `EMSR837_AOI05_DEL_PRODUCT_v1.zip`, `EMSR837_AOI05_GRA_PRODUCT_v3.zip`, `EMSR837_AOI06_DEL_PRODUCT_v2.zip`, `EMSR837_AOI06_GRA_PRODUCT_v3.zip`, `EMSR837_AOI07_DEL_MONIT01_v1.zip`, `EMSR837_AOI07_DEL_MONIT02_v1.zip`, `EMSR837_AOI07_DEL_PRODUCT_v1.zip`, `EMSR837_AOI07_GRA_PRODUCT_v1.zip`, `EMSR837_AOI08_DEL_PRODUCT_v1.zip`, `EMSR837_AOI08_GRA_PRODUCT_v1.zip`, `EMSR837_AOI09_GRA_PRODUCT_v1.zip`, `EMSR837_AOI10_GRA_PRODUCT_v1.zip`, `EMSR837_AOI11_GRA_PRODUCT_v1.zip`, `EMSR837_AOI12_GRA_PRODUCT_v1.zip`, `EMSR837_AOI13_GRA_MONIT01_v1.zip`, `EMSR837_AOI13_GRA_PRODUCT_v2.zip`, `EMSR837_AOI14_DEL_PRODUCT_v1.zip`, `EMSR837_AOI14_GRA_PRODUCT_v1.zip`, `EMSR837_AOI15_DEL_PRODUCT_v1.zip`, `EMSR837_AOI15_GRA_PRODUCT_v1.zip`, `EMSR837_AOI16_DEL_PRODUCT_v1.zip`, `EMSR837_AOI16_GRA_PRODUCT_v2.zip`, `EMSR837_AOI17_DEL_PRODUCT_v1.zip`, `EMSR837_AOI17_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `notAnalysedA` 33,520; `imageFootprintA` 162; `areaOfInterestA` 68
- `product_type`: `DEL` 31,438; `GRA` 2,310; `FEP` 2
- `obj_type`: `Not Analysed` 33,520; `Image Footprint` 148; `<null>` 68; `Not Analysed - No data` 14
- `or_src_name`: `Legion` 15,734; `SPOT-6-7` 10,417; `Sentinel-2` 2,805; `WorldView-2` 2,547; `WorldView-3` 1,335; `Not Applicable` 604; `Pleiades-1A-1B` 210; `<null>` 68; `GeoEye-1` 10; `ESRI World Imagery` 10; `PlanetScope` 6; `GeoSat-2` 4

`source_layer` = `notAnalysedA` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2025/emsr837/emsr837-analysis-extent/emsr837-analysis-extent.parquet')
WHERE "source_layer" = 'notAnalysedA'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR837](../README.md).
- All activations' `areaOfInterestA` rows: [combined/areas-of-interest](../../../../combined/areas-of-interest/README.md); `activation` = 'EMSR837' selects this activation's. Not in it: `notAnalysedA`, `imageFootprintA`.
