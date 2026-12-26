# emsr877-crisis-information: agent guide

EMSR877, Public Event in Burgenland, Austria (Austria), activated 2026-05-26. AOIs: 01 Pannonia Fields II.

Layers `ancillaryCrisisInfoP`, `ancillaryCrisisInfoA` (filter on `source_layer`); [shared caveats](../../../AGENTS.md).

Products: `EMSR877_AOI01_GRA_MONIT01_v2.zip`, `EMSR877_AOI01_GRA_MONIT02_v2.zip`, `EMSR877_AOI01_GRA_MONIT03_v1.zip`, `EMSR877_AOI01_GRA_MONIT04_v1.zip`, `EMSR877_AOI01_GRA_MONIT05_v2.zip`, `EMSR877_AOI01_GRA_PRODUCT_v2.zip`.

Rows by value:

- `source_layer`: `ancillaryCrisisInfoP` 1,231; `ancillaryCrisisInfoA` 1,143
- `product_type`: `GRA` 2,374
- `obj_desc`: `Shelter` 2,103; `Temporary camp` 230; `Physical closure` 41
- `notation`: `Not Applicable` 2,374
- `det_method`: `Photo-interpretation` 2,374
- `obj_type`: `Logistic Cluster` 2,103; `Camp` 230; `Physical Barrier` 41
- `dmg_src_name`: `Pleiades Neo` 2,374
- `or_src_name`: `Pleiades Neo` 2,374

`obj_desc` = `Shelter` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/other/emsr877/emsr877-crisis-information/emsr877-crisis-information.parquet')
WHERE "obj_desc" = 'Shelter'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR877](../README.md).
- AOI outlines: `aoi_number` joins [emsr877-analysis-extent](../emsr877-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
