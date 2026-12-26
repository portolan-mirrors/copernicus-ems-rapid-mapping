# emsr808-crisis-information: agent guide

EMSR808, Storm in Gironde Coast, France (France), activated 2025-06-27. AOIs: 01 Lacanau, 03 Carcans, 04 Sainte Helene, 05 Le Porge, 07 Gujan Mestras.

Layers `ancillaryCrisisInfoP`, `ancillaryCrisisInfoA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR808_AOI01_DEL_PRODUCT_v1.zip`, `EMSR808_AOI03_GRA_PRODUCT_v1.zip`, `EMSR808_AOI04_GRA_PRODUCT_v1.zip`, `EMSR808_AOI05_GRA_PRODUCT_v1.zip`, `EMSR808_AOI07_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `ancillaryCrisisInfoP` 260; `ancillaryCrisisInfoA` 4
- `product_type`: `GRA` 257; `DEL` 7
- `obj_desc`: `Blocked road / interruption` 264
- `notation`: `Not Applicable` 264
- `det_method`: `Photo-interpretation` 264
- `obj_type`: `Physical Barrier` 264
- `dmg_src_name`: `Pleiades Neo` 188; `Legion` 45; `GeoEye-1` 24; `SPOT-6-7` 7
- `or_src_name`: `Pleiades Neo` 188; `Legion` 45; `GeoEye-1` 24; `SPOT-6-7` 7

`obj_desc` = `Blocked road / interruption` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/storm/2025/emsr808/emsr808-crisis-information/emsr808-crisis-information.parquet')
WHERE "obj_desc" = 'Blocked road / interruption'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR808](../README.md).
- AOI outlines: `aoi_number` joins [emsr808-analysis-extent](../emsr808-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
