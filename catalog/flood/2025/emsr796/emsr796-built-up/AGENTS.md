# emsr796-built-up: agent guide

EMSR796, Flood In Ecuador (Ecuador), activated 2025-03-18. AOIs: 01 Celica, 02 Portovelo, 03 San Roque, 04 Chaguarpamba, 05 Balsas, 07 Olmedo.

Layers `builtUpP` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR796_AOI01_GRA_MONIT01_v1.zip`, `EMSR796_AOI01_GRA_MONIT02_v1.zip`, `EMSR796_AOI01_GRA_PRODUCT_v2.zip`, `EMSR796_AOI02_GRA_MONIT01_v1.zip`, `EMSR796_AOI02_GRA_MONIT02_v1.zip`, `EMSR796_AOI03_GRA_MONIT01_v2.zip`, `EMSR796_AOI03_GRA_MONIT02_v1.zip`, `EMSR796_AOI03_GRA_PRODUCT_v1.zip`, `EMSR796_AOI04_GRA_PRODUCT_v1.zip`, `EMSR796_AOI05_GRA_PRODUCT_v1.zip`, `EMSR796_AOI07_GRA_MONIT01_v1.zip`, `EMSR796_AOI07_GRA_PRODUCT_v2.zip`.

Rows by value:

- `source_layer`: `builtUpP` 658
- `product_type`: `GRA` 658
- `notation`: `Building point` 658
- `det_method`: `Photo-interpretation` 557; `Not Applicable` 101
- `damage_gra`: `Possibly damaged` 609; `Damaged` 32; `Destroyed` 17
- `obj_type`: `11-Residential Buildings` 445; `12-Non-residential Buildings` 213
- `info`: `997-Not Applicable` 446; `1251-Industrial buildings` 121; `127-Other non-residential buildings` 76; `1274-Other buildings not elsewhere classified` 10; `1265-Sports halls` 2; `1261-Public entertainment buildings` 1; `123-Wholesale and retail trade buildings` 1; `1223-Fire station` 1
- `dmg_src_name`: `Pleiades Neo` 636; `WorldView-3` 12; `Pleiades-1A-1B` 10
- `or_src_name`: `Pleiades Neo` 418; `Pleiades-1A-1B` 132; `Open Street Map` 107; `GeoEye-1` 1

`damage_gra` = `Possibly damaged` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/flood/2025/emsr796/emsr796-built-up/emsr796-built-up.parquet')
WHERE "damage_gra" = 'Possibly damaged'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR796](../README.md).
- AOI outlines: `aoi_number` joins [emsr796-analysis-extent](../emsr796-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
- All activations: [combined/built-up-damage](../../../../combined/built-up-damage/README.md); `activation` = 'EMSR796' selects these rows.
