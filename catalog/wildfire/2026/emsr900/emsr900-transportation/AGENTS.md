# emsr900-transportation: agent guide

EMSR900, Wildfire in Central Spain (Spain), activated 2026-07-23. AOIs: 01 Brieva, 02 Villa del Prado, 04 Piedralaves, 05 San Martin de Valdeiglesias, 06 Navas del Rey, 07 La Rinconada.

Layers `transportationL` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR900_AOI01_GRA_PRODUCT_v1.zip`, `EMSR900_AOI02_GRA_PRODUCT_v1.zip`, `EMSR900_AOI04_GRA_MONIT01_v1.zip`, `EMSR900_AOI04_GRA_PRODUCT_v1.zip`, `EMSR900_AOI05_GRA_MONIT01_v1.zip`, `EMSR900_AOI05_GRA_PRODUCT_v1.zip`, `EMSR900_AOI06_GRA_PRODUCT_v1.zip`, `EMSR900_AOI07_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `transportationL` 13,306
- `product_type`: `GRA` 13,306
- `notation`: `Not Applicable` 13,306
- `det_method`: `Photo-interpretation` 13,306
- `damage_gra`: `No visible damage` 13,306
- `obj_type`: `211-Highways, Streets and Roads` 13,290; `212-Railways` 11; `213-Airfield` 4; `215-Harbours, waterways, dams and other waterworks ` (ends with U+00A0) 1
- `info`: `21124-Cart Track` 5,800; `21122-Local Road` 5,736; `21121-Secondary Road` 795; `21120-Primary Road` 632; `2111-Highways` 327; `2121-Long-distance railways` 11; `2130-Airfield runways` 4; `21514-Navigable canals` 1
- `dmg_src_name`: `Legion` 11,304; `Pleiades-1A-1B` 2,002
- `or_src_name`: `Open Street Map` 13,306

`damage_gra` = `No visible damage` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2026/emsr900/emsr900-transportation/emsr900-transportation.parquet')
WHERE "damage_gra" = 'No visible damage'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR900](../README.md).
- AOI outlines: `aoi_number` joins [emsr900-analysis-extent](../emsr900-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
