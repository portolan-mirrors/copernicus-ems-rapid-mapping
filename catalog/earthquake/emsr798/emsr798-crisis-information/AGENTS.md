# emsr798-crisis-information: agent guide

EMSR798, Earthquakes in Myanmar (Myanmar), activated 2025-03-28. AOIs: 04 Lamaing, 13 Thazi, 15 Pyinmana, 43 Thaeinn.

Layers `ancillaryCrisisInfoP` (filter on `source_layer`); [shared caveats](../../../AGENTS.md).

Products: `EMSR798_AOI04_GRA_PRODUCT_v2.zip`, `EMSR798_AOI13_GRA_PRODUCT_v1.zip`, `EMSR798_AOI15_GRA_PRODUCT_v1.zip`, `EMSR798_AOI43_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `ancillaryCrisisInfoP` 19
- `product_type`: `GRA` 19
- `obj_desc`: `Blocked road / interruption` 19
- `notation`: `Not Applicable` 19
- `det_method`: `Photo-interpretation` 19
- `obj_type`: `Physical Barrier` 19
- `dmg_src_name`: `Pleiades-1A-1B` 13; `WorldView-2` 4; `Pleiades Neo` 2
- `or_src_name`: `Pleiades-1A-1B` 13; `WorldView-2` 4; `Pleiades Neo` 2

`obj_desc` = `Blocked road / interruption` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/earthquake/emsr798/emsr798-crisis-information/emsr798-crisis-information.parquet')
WHERE "obj_desc" = 'Blocked road / interruption'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR798](../README.md).
- AOI outlines: `aoi_number` joins [emsr798-analysis-extent](../emsr798-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
