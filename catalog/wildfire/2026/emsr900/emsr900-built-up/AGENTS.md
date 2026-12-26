# emsr900-built-up: agent guide

EMSR900, Wildfire in Central Spain (Spain), activated 2026-07-23. AOIs: 01 Brieva, 02 Villa del Prado, 04 Piedralaves, 05 San Martin de Valdeiglesias, 06 Navas del Rey, 07 La Rinconada.

Layers `builtUpP` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR900_AOI01_GRA_PRODUCT_v1.zip`, `EMSR900_AOI02_GRA_PRODUCT_v1.zip`, `EMSR900_AOI04_GRA_MONIT01_v1.zip`, `EMSR900_AOI04_GRA_PRODUCT_v1.zip`, `EMSR900_AOI05_GRA_MONIT01_v1.zip`, `EMSR900_AOI05_GRA_PRODUCT_v1.zip`, `EMSR900_AOI06_GRA_PRODUCT_v1.zip`, `EMSR900_AOI07_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `builtUpP` 4,784
- `product_type`: `GRA` 4,784
- `notation`: `Building point` 4,784
- `det_method`: `Photo-interpretation` 4,165; `Not Applicable` 619
- `damage_gra`: `Possibly damaged` 3,763; `Damaged` 661; `Destroyed` 360
- `obj_type`: `11-Residential Buildings` 2,851; `995-Unclassified` 1,723; `12-Non-residential Buildings` 210
- `info`: `997-Not Applicable` 4,574; `1274-Other buildings not elsewhere classified` 92; `127-Other non-residential buildings` 89; `1271-Non-residential farm buildings` 15; `1241-Communication buildings, stations, terminals and associated buildings` 6; `121-Hotels and similar buildings` 5; `1251-Industrial buildings` 2; `125-Industrial buildings and warehouses` 1
- `dmg_src_name`: `Legion` 4,180; `Pleiades-1A-1B` 604
- `or_src_name`: `Overture` 3,632; `Legion` 666; `SPOT-6-7` 389; `Pleiades-1A-1B` 76; `Open Street Map` 11; `ESRI World Imagery` 10

`damage_gra` = `Possibly damaged` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2026/emsr900/emsr900-built-up/emsr900-built-up.parquet')
WHERE "damage_gra" = 'Possibly damaged'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR900](../README.md).
- AOI outlines: `aoi_number` joins [emsr900-analysis-extent](../emsr900-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
- All activations: [combined/built-up-damage](../../../../combined/built-up-damage/README.md); `activation` = 'EMSR900' selects these rows.
