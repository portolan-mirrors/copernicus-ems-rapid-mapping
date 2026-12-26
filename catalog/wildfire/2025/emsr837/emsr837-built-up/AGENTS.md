# emsr837-built-up: agent guide

EMSR837, Wildfires in West Spain (Spain), activated 2025-08-15. AOIs: 01 Ourense Province, 02 Odollo, 03 Portilla de la Reina, 04 Villablino, 05 Jimenez de Jamuz, 06 Ferreruela, 07 Plasencia, 10 San Bartolome de Pinares, 11 El Herradon, 12 A Gudina, 13 Verin, 14 Monforte De Lemos, 16 Canalejas, 17 San Cristobal de los Mochuelos.

Layers `builtUpP` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR837_AOI01_GRA_PRODUCT_v1.zip`, `EMSR837_AOI02_GRA_MONIT01_v2.zip`, `EMSR837_AOI02_GRA_PRODUCT_v1.zip`, `EMSR837_AOI03_GRA_PRODUCT_v1.zip`, `EMSR837_AOI04_GRA_MONIT01_v1.zip`, `EMSR837_AOI04_GRA_PRODUCT_v1.zip`, `EMSR837_AOI05_GRA_PRODUCT_v3.zip`, `EMSR837_AOI06_GRA_PRODUCT_v3.zip`, `EMSR837_AOI07_GRA_PRODUCT_v1.zip`, `EMSR837_AOI10_GRA_PRODUCT_v1.zip`, `EMSR837_AOI11_GRA_PRODUCT_v1.zip`, `EMSR837_AOI12_GRA_PRODUCT_v1.zip`, `EMSR837_AOI13_GRA_MONIT01_v1.zip`, `EMSR837_AOI13_GRA_PRODUCT_v2.zip`, `EMSR837_AOI14_GRA_PRODUCT_v1.zip`, `EMSR837_AOI16_GRA_PRODUCT_v2.zip`, `EMSR837_AOI17_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `builtUpP` 1,791
- `product_type`: `GRA` 1,791
- `notation`: `Building point` 1,791
- `det_method`: `Photo-interpretation` 1,228; `Not Applicable` 563
- `damage_gra`: `Possibly damaged` 1,785; `Damaged` 6
- `obj_type`: `11-Residential Buildings` 769; `995-Unclassified` 525; `12-Non-residential Buildings` 497
- `info`: `997-Not Applicable` 1,305; `127-Other non-residential buildings` 240; `1271-Non-residential farm buildings` 208; `1272-Buildings used as places of worship and for religious activities` 19; `1251-Industrial buildings` 12; `1274-Other buildings not elsewhere classified` 3; `122-Office buildings` 2; `1263-School, university and research buildings` 1; `1211-Hotel buildings` 1
- `dmg_src_name`: `SPOT-6-7` 779; `GeoEye-1` 550; `WorldView-3` 238; `Legion` 134; `WorldView-2` 85; `GeoSat-2` 5
- `or_src_name`: `Sentinel-2` 519; `Open Street Map` 501; `ESRI World Imagery` 411; `SPOT-6-7` 335; `WorldView-2` 25

`damage_gra` = `Possibly damaged` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2025/emsr837/emsr837-built-up/emsr837-built-up.parquet')
WHERE "damage_gra" = 'Possibly damaged'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR837](../README.md).
- AOI outlines: `aoi_number` joins [emsr837-analysis-extent](../emsr837-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
- All activations: [combined/built-up-damage](../../../../combined/built-up-damage/README.md); `activation` = 'EMSR837' selects these rows.
