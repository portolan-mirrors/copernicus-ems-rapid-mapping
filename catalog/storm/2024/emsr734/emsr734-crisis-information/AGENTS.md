# emsr734-crisis-information: agent guide

EMSR734, Tropical Cyclone BERYL-24, Caribbean and Central America. (Mexico, Saint Vincent and the Grenadines, Grenada, Barbados, Jamaica), activated 2024-07-01. AOIs: 07 Canouan.

Layers `ancillaryCrisisInfoP` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR734_AOI07_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `ancillaryCrisisInfoP` 5
- `product_type`: `GRA` 5
- `obj_desc`: `Blocked road / interruption` 5
- `notation`: `Not Applicable` 5
- `det_method`: `Photo-interpretation` 5
- `obj_type`: `Physical Barrier` 5
- `dmg_src_name`: `Pleiades-1A-1B` 5
- `or_src_name`: `Pleiades-1A-1B` 5

`obj_desc` = `Blocked road / interruption` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/storm/2024/emsr734/emsr734-crisis-information/emsr734-crisis-information.parquet')
WHERE "obj_desc" = 'Blocked road / interruption'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR734](../README.md).
- AOI outlines: `aoi_number` joins [emsr734-analysis-extent](../emsr734-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
