# emsr773-crisis-information: agent guide

EMSR773, Flood in Valencia Region, Spain (Spain), activated 2024-10-29. AOIs: 27 Requena.

Layers `ancillaryCrisisInfoP` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR773_AOI27_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `ancillaryCrisisInfoP` 4
- `product_type`: `GRA` 4
- `obj_desc`: `Blocked road / interruption` 4
- `notation`: `Not Applicable` 4
- `det_method`: `Photo-interpretation` 4
- `obj_type`: `Physical Barrier` 4
- `dmg_src_name`: `Plane Imagery` 4
- `or_src_name`: `Plane Imagery` 4

`obj_desc` = `Blocked road / interruption` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/flood/2024/emsr773/emsr773-crisis-information/emsr773-crisis-information.parquet')
WHERE "obj_desc" = 'Blocked road / interruption'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR773](../README.md).
- AOI outlines: `aoi_number` joins [emsr773-analysis-extent](../emsr773-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
