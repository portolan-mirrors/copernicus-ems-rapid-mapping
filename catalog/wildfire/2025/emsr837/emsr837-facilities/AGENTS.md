# emsr837-facilities: agent guide

EMSR837, Wildfires in West Spain (Spain), activated 2025-08-15. AOIs: 01 Ourense Province, 02 Odollo, 04 Villablino, 05 Jimenez de Jamuz, 06 Ferreruela, 07 Plasencia, 08 Llerena, 10 San Bartolome de Pinares, 11 El Herradon, 12 A Gudina, 13 Verin, 14 Monforte De Lemos, 16 Canalejas, 17 San Cristobal de los Mochuelos.

Layers `facilitiesL`, `facilitiesP`, `facilitiesA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR837_AOI01_GRA_PRODUCT_v1.zip`, `EMSR837_AOI02_GRA_MONIT01_v2.zip`, `EMSR837_AOI02_GRA_PRODUCT_v1.zip`, `EMSR837_AOI04_GRA_MONIT01_v1.zip`, `EMSR837_AOI04_GRA_PRODUCT_v1.zip`, `EMSR837_AOI05_GRA_PRODUCT_v3.zip`, `EMSR837_AOI06_GRA_PRODUCT_v3.zip`, `EMSR837_AOI07_GRA_PRODUCT_v1.zip`, `EMSR837_AOI08_GRA_PRODUCT_v1.zip`, `EMSR837_AOI10_GRA_PRODUCT_v1.zip`, `EMSR837_AOI11_GRA_PRODUCT_v1.zip`, `EMSR837_AOI12_GRA_PRODUCT_v1.zip`, `EMSR837_AOI13_GRA_MONIT01_v1.zip`, `EMSR837_AOI13_GRA_PRODUCT_v2.zip`, `EMSR837_AOI14_GRA_PRODUCT_v1.zip`, `EMSR837_AOI16_GRA_PRODUCT_v2.zip`, `EMSR837_AOI17_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `facilitiesL` 155; `facilitiesP` 81; `facilitiesA` 67
- `product_type`: `GRA` 303
- `notation`: `Not Applicable` 303
- `det_method`: `Photo-interpretation` 263; `Not Applicable` 22; `Semi-automatic extraction` 18
- `damage_gra`: `Possibly damaged` 300; `Damaged` 3
- `obj_type`: `22-Pipelines, Communication and Electricity Lines` 148; `23-Complex Constructions on Industrial Sites` 118; `215-Harbours, waterways, dams and other waterworks` 20; `24-Other Civil Engineering Works` 17
- `info`: `2224-Local electricity and telecommunication cables` 78; `2302-Power plant constructions` 66; `2214-Long-distance electricity lines` 58; `2301-Constructions for mining or extraction` 36; `2152-Dams` 19; `23024-Power plant constructionsÂ Wind` 14; `221-Long-distance pipelines, communication and electricity lines` 12; `2411-Sports grounds` 7; `241-Sport and recreation constructions` 3; `2412-Other sport and recreation constructions` 3; `242-Other civil engineering works not elsewhere classified` 3; `23022-Power plant constructionsÂ Solar` 2; `2420-Dump site` 1; `21512-Settling Basin` 1
- `dmg_src_name`: `WorldView-2` 105; `GeoEye-1` 96; `SPOT-6-7` 42; `Legion` 29; `WorldView-3` 23; `GeoSat-2` 8
- `or_src_name`: `Open Street Map` 220; `WorldView-2` 64; `ESRI World Imagery` 15; `SPOT-6-7` 4

`damage_gra` = `Possibly damaged` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2025/emsr837/emsr837-facilities/emsr837-facilities.parquet')
WHERE "damage_gra" = 'Possibly damaged'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR837](../README.md).
- AOI outlines: `aoi_number` joins [emsr837-analysis-extent](../emsr837-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
