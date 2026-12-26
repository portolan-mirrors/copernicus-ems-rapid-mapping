# emsr782-crisis-information: agent guide

EMSR782, Earthquake in Vanuatu (Vanuatu), activated 2024-12-17. AOIs: 01 Port Vila.

Layers `ancillaryCrisisInfoP` (filter on `source_layer`); [shared caveats](../../../AGENTS.md).

Products: `EMSR782_AOI01_GRA_PRODUCT_v2.zip`.

Rows by value:

- `source_layer`: `ancillaryCrisisInfoP` 2
- `product_type`: `GRA` 2
- `obj_desc`: `Blocked road / interruption` 2
- `notation`: `Not Applicable` 2
- `det_method`: `Photo-interpretation` 2
- `obj_type`: `Physical Barrier` 2
- `dmg_src_name`: `Pleiades Neo` 2
- `or_src_name`: `Pleiades Neo` 2

`obj_desc` = `Blocked road / interruption` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/earthquake/emsr782/emsr782-crisis-information/emsr782-crisis-information.parquet')
WHERE "obj_desc" = 'Blocked road / interruption'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR782](../README.md).
- AOI outlines: `aoi_number` joins [emsr782-analysis-extent](../emsr782-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
