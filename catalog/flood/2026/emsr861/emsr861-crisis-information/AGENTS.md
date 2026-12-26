# emsr861-crisis-information: agent guide

EMSR861, Storm Kristin and Flooding in Central Portugal, Galicia and Andalusia, Spain (Spain, Portugal), activated 2026-01-28. AOIs: 25 Alcala del Valle.

Layers `ancillaryCrisisInfoP` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR861_AOI25_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `ancillaryCrisisInfoP` 9
- `product_type`: `GRA` 9
- `obj_desc`: `Blocked road / interruption` 9
- `notation`: `Not Applicable` 9
- `det_method`: `Photo-interpretation` 9
- `obj_type`: `Physical Barrier` 9
- `dmg_src_name`: `Legion` 9
- `or_src_name`: `Legion` 9

`obj_desc` = `Blocked road / interruption` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/flood/2026/emsr861/emsr861-crisis-information/emsr861-crisis-information.parquet')
WHERE "obj_desc" = 'Blocked road / interruption'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR861](../README.md).
- AOI outlines: `aoi_number` joins [emsr861-analysis-extent](../emsr861-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
