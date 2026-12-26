# emsr837-transportation: agent guide

EMSR837, Wildfires in West Spain (Spain), activated 2025-08-15. AOIs: 01 Ourense Province, 02 Odollo, 03 Portilla de la Reina, 04 Villablino, 05 Jimenez de Jamuz, 06 Ferreruela, 07 Plasencia, 08 Llerena, 09 Paradina, 10 San Bartolome de Pinares, 11 El Herradon, 12 A Gudina, 13 Verin, 14 Monforte De Lemos, 15 Garano, 16 Canalejas, 17 San Cristobal de los Mochuelos.

Layers `transportationL` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR837_AOI01_GRA_PRODUCT_v1.zip`, `EMSR837_AOI02_GRA_MONIT01_v2.zip`, `EMSR837_AOI02_GRA_PRODUCT_v1.zip`, `EMSR837_AOI03_GRA_PRODUCT_v1.zip`, `EMSR837_AOI04_GRA_MONIT01_v1.zip`, `EMSR837_AOI04_GRA_PRODUCT_v1.zip`, `EMSR837_AOI05_GRA_PRODUCT_v3.zip`, `EMSR837_AOI06_GRA_PRODUCT_v3.zip`, `EMSR837_AOI07_GRA_PRODUCT_v1.zip`, `EMSR837_AOI08_GRA_PRODUCT_v1.zip`, `EMSR837_AOI09_GRA_PRODUCT_v1.zip`, `EMSR837_AOI10_GRA_PRODUCT_v1.zip`, `EMSR837_AOI11_GRA_PRODUCT_v1.zip`, `EMSR837_AOI12_GRA_PRODUCT_v1.zip`, `EMSR837_AOI13_GRA_MONIT01_v1.zip`, `EMSR837_AOI13_GRA_PRODUCT_v2.zip`, `EMSR837_AOI14_GRA_PRODUCT_v1.zip`, `EMSR837_AOI15_GRA_PRODUCT_v1.zip`, `EMSR837_AOI16_GRA_PRODUCT_v2.zip`, `EMSR837_AOI17_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `transportationL` 72,213
- `product_type`: `GRA` 72,213
- `notation`: `Not Applicable` 72,213
- `det_method`: `Photo-interpretation` 63,576; `Not Applicable` 8,637
- `damage_gra`: `No visible damage` 60,256; `Not Analysed` 11,751; `Possibly damaged` 206
- `obj_type`: `211-Highways, Streets and Roads` 71,898; `212-Railways` 315
- `info`: `21124-Cart Track` 34,754; `21122-Local Road` 31,627; `2111-Highways` 2,128; `21120-Primary Road` 1,845; `21121-Secondary Road` 1,450; `2121-Long-distance railways` 405; `21210-Railway Yard` 2; `21110-Toll` 2
- `dmg_src_name`: `SPOT-6-7` 26,577; `GeoEye-1` 17,366; `Legion` 13,512; `WorldView-2` 6,632; `Not Applicable` 4,667; `WorldView-3` 3,328; `GeoSat-2` 131
- `or_src_name`: `Open Street Map` 72,195; `Sentinel-2` 10; `SPOT-6-7` 8

`damage_gra` = `No visible damage` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2025/emsr837/emsr837-transportation/emsr837-transportation.parquet')
WHERE "damage_gra" = 'No visible damage'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR837](../README.md).
- AOI outlines: `aoi_number` joins [emsr837-analysis-extent](../emsr837-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
