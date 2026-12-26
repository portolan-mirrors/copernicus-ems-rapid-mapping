# emsr916-crisis-information: agent guide

EMSR916, Earthquake in Colombia (Colombia), activated 2026-08-10. AOIs: 02 Pereira, 04 Quibdo Centre.

Layers `ancillaryCrisisInfoP` (filter on `source_layer`); [shared caveats](../../../AGENTS.md).

Products: `EMSR916_AOI02_GRA_PRODUCT_v1.zip`, `EMSR916_AOI04_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `ancillaryCrisisInfoP` 13
- `product_type`: `GRA` 13
- `obj_desc`: `Blocked road / interruption` 13
- `notation`: `Not Applicable` 13
- `det_method`: `Photo-interpretation` 13
- `obj_type`: `Physical Barrier` 13
- `dmg_src_name`: `Pleiades-1A-1B` 11; `Pleiades Neo` 2
- `or_src_name`: `Pleiades-1A-1B` 11; `Pleiades Neo` 2

`obj_desc` = `Blocked road / interruption` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/earthquake/emsr916/emsr916-crisis-information/emsr916-crisis-information.parquet')
WHERE "obj_desc" = 'Blocked road / interruption'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR916](../README.md).
- AOI outlines: `aoi_number` joins [emsr916-analysis-extent](../emsr916-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
