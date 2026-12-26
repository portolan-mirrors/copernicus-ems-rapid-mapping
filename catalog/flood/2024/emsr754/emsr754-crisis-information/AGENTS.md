# emsr754-crisis-information: agent guide

EMSR754, Flood in Viet Nam (Viet Nam), activated 2024-09-11. AOIs: 01 Co Tiet.

Layers `ancillaryCrisisInfoP` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR754_AOI01_DEL_PRODUCT_v2.zip`.

Rows by value:

- `source_layer`: `ancillaryCrisisInfoP` 1
- `product_type`: `DEL` 1
- `obj_desc`: `Blocked road / interruption` 1
- `notation`: `Not Applicable` 1
- `det_method`: `Photo-interpretation` 1
- `obj_type`: `Physical Barrier` 1
- `dmg_src_name`: `GeoEye-1` 1
- `or_src_name`: `GeoEye-1` 1

`obj_desc` = `Blocked road / interruption` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/flood/2024/emsr754/emsr754-crisis-information/emsr754-crisis-information.parquet')
WHERE "obj_desc" = 'Blocked road / interruption'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR754](../README.md).
- AOI outlines: `aoi_number` joins [emsr754-analysis-extent](../emsr754-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
