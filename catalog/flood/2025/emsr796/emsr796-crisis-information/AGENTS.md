# emsr796-crisis-information: agent guide

EMSR796, Flood In Ecuador (Ecuador), activated 2025-03-18. AOIs: 01 Celica, 03 San Roque, 04 Chaguarpamba, 05 Balsas, 07 Olmedo.

Layers `ancillaryCrisisInfoP` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR796_AOI01_GRA_MONIT01_v1.zip`, `EMSR796_AOI01_GRA_MONIT02_v1.zip`, `EMSR796_AOI03_GRA_MONIT01_v2.zip`, `EMSR796_AOI03_GRA_MONIT02_v1.zip`, `EMSR796_AOI04_GRA_PRODUCT_v1.zip`, `EMSR796_AOI05_DEL_PRODUCT_v1.zip`, `EMSR796_AOI05_GRA_PRODUCT_v1.zip`, `EMSR796_AOI07_GRA_MONIT01_v1.zip`.

Rows by value:

- `source_layer`: `ancillaryCrisisInfoP` 75
- `product_type`: `GRA` 68; `DEL` 7
- `obj_desc`: `Blocked road / interruption` 75
- `notation`: `Not Applicable` 75
- `det_method`: `Photo-interpretation` 75
- `obj_type`: `Physical Barrier` 75
- `dmg_src_name`: `Pleiades Neo` 69; `WorldView-3` 6
- `or_src_name`: `Pleiades Neo` 69; `WorldView-3` 6

`obj_desc` = `Blocked road / interruption` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/flood/2025/emsr796/emsr796-crisis-information/emsr796-crisis-information.parquet')
WHERE "obj_desc" = 'Blocked road / interruption'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR796](../README.md).
- AOI outlines: `aoi_number` joins [emsr796-analysis-extent](../emsr796-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
