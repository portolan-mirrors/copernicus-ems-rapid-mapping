# emsr872-crisis-information: agent guide

EMSR872, Tropical Cyclone Sinlaku in Micronesia (Micronesia), activated 2026-04-21. AOIs: 08 Tonowas.

Layers `ancillaryCrisisInfoP` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR872_AOI08_GRA_PRODUCT_v3.zip`.

Rows by value:

- `source_layer`: `ancillaryCrisisInfoP` 1
- `product_type`: `GRA` 1
- `obj_desc`: `Blocked road / interruption` 1
- `notation`: `Not Applicable` 1
- `det_method`: `Photo-interpretation` 1
- `obj_type`: `Physical Barrier` 1
- `dmg_src_name`: `WorldView-3` 1
- `or_src_name`: `WorldView-3` 1

`obj_desc` = `Blocked road / interruption` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/storm/2026/emsr872/emsr872-crisis-information/emsr872-crisis-information.parquet')
WHERE "obj_desc" = 'Blocked road / interruption'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR872](../README.md).
- AOI outlines: `aoi_number` joins [emsr872-analysis-extent](../emsr872-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
