# emsr803-crisis-information: agent guide

EMSR803, Public event in Austria (Austria), activated 2025-06-06. AOIs: 01 Pannonia Fields II.

Layers `ancillaryCrisisInfoA`, `ancillaryCrisisInfoP` (filter on `source_layer`); [shared caveats](../../../AGENTS.md).

Products: `EMSR803_AOI01_DEL_MONIT01_v1.zip`, `EMSR803_AOI01_DEL_MONIT02_v1.zip`, `EMSR803_AOI01_DEL_MONIT03_v1.zip`, `EMSR803_AOI01_DEL_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `ancillaryCrisisInfoA` 869; `ancillaryCrisisInfoP` 250
- `product_type`: `DEL` 1,119
- `obj_desc`: `Shelter` 827; `Temporary camp` 276; `Physical closure` 16
- `notation`: `Not Applicable` 1,119
- `det_method`: `Photo-interpretation` 1,119
- `obj_type`: `Logistic Cluster` 827; `Camp` 276; `Physical Barrier` 16
- `dmg_src_name`: `Pleiades-1A-1B` 617; `WorldView-3` 288; `Pleiades Neo` 214
- `or_src_name`: `Pleiades-1A-1B` 617; `WorldView-3` 288; `Pleiades Neo` 214

`obj_desc` = `Shelter` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/other/emsr803/emsr803-crisis-information/emsr803-crisis-information.parquet')
WHERE "obj_desc" = 'Shelter'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR803](../README.md).
- AOI outlines: `aoi_number` joins [emsr803-analysis-extent](../emsr803-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
