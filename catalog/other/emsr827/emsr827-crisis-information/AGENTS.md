# emsr827-crisis-information: agent guide

EMSR827, Public Event in Bavaria, Germany (Germany), activated 2025-08-08. AOIs: 01 Sinbronn.

Layers `ancillaryCrisisInfoA`, `ancillaryCrisisInfoP` (filter on `source_layer`); [shared caveats](../../../AGENTS.md).

Products: `EMSR827_AOI01_GRA_MONIT01_v1.zip`, `EMSR827_AOI01_GRA_MONIT02_v1.zip`, `EMSR827_AOI01_GRA_MONIT03_v1.zip`, `EMSR827_AOI01_GRA_MONIT04_v1.zip`, `EMSR827_AOI01_GRA_MONIT05_v1.zip`, `EMSR827_AOI01_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `ancillaryCrisisInfoA` 3,246; `ancillaryCrisisInfoP` 3,245
- `product_type`: `GRA` 6,491
- `obj_desc`: `Shelter` 4,626; `Temporary camp` 1,835; `Physical closure` 30
- `notation`: `Not Applicable` 6,491
- `det_method`: `Photo-interpretation` 6,491
- `obj_type`: `Logistic Cluster` 4,626; `Camp` 1,835; `Physical Barrier` 30
- `dmg_src_name`: `Pleiades Neo` 2,745; `WorldView-3` 1,264; `WorldView-2` 1,263; `Legion` 1,219
- `or_src_name`: `Pleiades Neo` 2,745; `WorldView-3` 1,264; `WorldView-2` 1,263; `Legion` 1,219

`obj_desc` = `Shelter` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/other/emsr827/emsr827-crisis-information/emsr827-crisis-information.parquet')
WHERE "obj_desc" = 'Shelter'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR827](../README.md).
- AOI outlines: `aoi_number` joins [emsr827-analysis-extent](../emsr827-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
