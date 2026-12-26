# emsr796-transportation: agent guide

EMSR796, Flood In Ecuador (Ecuador), activated 2025-03-18. AOIs: 01 Celica, 02 Portovelo, 03 San Roque, 04 Chaguarpamba, 05 Balsas, 07 Olmedo.

Layers `transportationL`, `transportationP` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR796_AOI01_GRA_MONIT01_v1.zip`, `EMSR796_AOI01_GRA_MONIT02_v1.zip`, `EMSR796_AOI01_GRA_PRODUCT_v2.zip`, `EMSR796_AOI02_GRA_MONIT01_v1.zip`, `EMSR796_AOI02_GRA_MONIT02_v1.zip`, `EMSR796_AOI02_GRA_PRODUCT_v1.zip`, `EMSR796_AOI03_GRA_MONIT01_v2.zip`, `EMSR796_AOI03_GRA_MONIT02_v1.zip`, `EMSR796_AOI03_GRA_PRODUCT_v1.zip`, `EMSR796_AOI04_GRA_PRODUCT_v1.zip`, `EMSR796_AOI05_GRA_PRODUCT_v1.zip`, `EMSR796_AOI07_GRA_MONIT01_v1.zip`, `EMSR796_AOI07_GRA_PRODUCT_v2.zip`.

Rows by value:

- `source_layer`: `transportationL` 3,796; `transportationP` 7
- `product_type`: `GRA` 3,803
- `notation`: `Not Applicable` 3,803
- `det_method`: `Photo-interpretation` 3,711; `Not Applicable` 92
- `damage_gra`: `No visible damage` 2,628; `Not Analysed` 515; `Possibly damaged` 419; `Damaged` 179; `Destroyed` 62
- `obj_type`: `211-Highways, Streets and Roads` 3,796; `214-Bridges, Elevated Highways, Tunnels and Subways` 7
- `info`: `21122-Local Road` 1,968; `21124-Cart Track` 840; `21121-Secondary Road` 345; `21120-Primary Road` 280; `997-Not Applicable` 205; `2111-Highways` 158; `2141-Bridges and elevated highways` 7
- `dmg_src_name`: `Pleiades Neo` 2,960; `WorldView-3` 511; `Pleiades-1A-1B` 175; `Not Applicable` 157
- `or_src_name`: `Open Street Map` 2,576; `Pleiades-1A-1B` 1,197; `Pleiades Neo` 30

`damage_gra` = `No visible damage` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/flood/2025/emsr796/emsr796-transportation/emsr796-transportation.parquet')
WHERE "damage_gra" = 'No visible damage'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR796](../README.md).
- AOI outlines: `aoi_number` joins [emsr796-analysis-extent](../emsr796-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
