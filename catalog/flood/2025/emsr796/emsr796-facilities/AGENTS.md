# emsr796-facilities: agent guide

EMSR796, Flood In Ecuador (Ecuador), activated 2025-03-18. AOIs: 01 Celica, 02 Portovelo, 04 Chaguarpamba, 05 Balsas, 07 Olmedo.

Layers `facilitiesA`, `facilitiesL` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR796_AOI01_GRA_MONIT01_v1.zip`, `EMSR796_AOI01_GRA_MONIT02_v1.zip`, `EMSR796_AOI01_GRA_PRODUCT_v2.zip`, `EMSR796_AOI02_GRA_MONIT01_v1.zip`, `EMSR796_AOI02_GRA_MONIT02_v1.zip`, `EMSR796_AOI02_GRA_PRODUCT_v1.zip`, `EMSR796_AOI04_GRA_PRODUCT_v1.zip`, `EMSR796_AOI05_GRA_PRODUCT_v1.zip`, `EMSR796_AOI07_GRA_MONIT01_v1.zip`, `EMSR796_AOI07_GRA_PRODUCT_v2.zip`.

Rows by value:

- `source_layer`: `facilitiesA` 22; `facilitiesL` 12
- `product_type`: `GRA` 34
- `notation`: `Not Applicable` 34
- `det_method`: `Photo-interpretation` 34
- `damage_gra`: `Possibly damaged` 30; `Damaged` 4
- `obj_type`: `23-Complex Constructions on Industrial Sites` 15; `22-Pipelines, Communication and Electricity Lines` 12; `24-Other Civil Engineering Works` 7
- `info`: `2301-Constructions for mining or extraction` 15; `2214-Long-distance electricity lines` 12; `2411-Sports grounds` 5; `241-Sport and recreation constructions` 1; `2412-Other sport and recreation constructions` 1
- `dmg_src_name`: `Pleiades Neo` 22; `WorldView-3` 9; `Pleiades-1A-1B` 3
- `or_src_name`: `Open Street Map` 31; `Pleiades Neo` 3

`damage_gra` = `Possibly damaged` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/flood/2025/emsr796/emsr796-facilities/emsr796-facilities.parquet')
WHERE "damage_gra" = 'Possibly damaged'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR796](../README.md).
- AOI outlines: `aoi_number` joins [emsr796-analysis-extent](../emsr796-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
