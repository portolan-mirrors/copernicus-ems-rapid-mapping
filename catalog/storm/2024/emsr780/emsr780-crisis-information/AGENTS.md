# emsr780-crisis-information: agent guide

EMSR780, Tropical Cyclone CHIDO in Mayotte, France (France), activated 2024-12-13. AOIs: 02 Koungou, 03 Kaweni, 04 Mamoudzou.

Layers `ancillaryCrisisInfoP` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR780_AOI02_GRA_PRODUCT_v1.zip`, `EMSR780_AOI03_GRA_PRODUCT_v1.zip`, `EMSR780_AOI04_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `ancillaryCrisisInfoP` 28
- `product_type`: `GRA` 28
- `obj_desc`: `Blocked road / interruption` 28
- `notation`: `Not Applicable` 28
- `det_method`: `Photo-interpretation` 28
- `obj_type`: `Physical Barrier` 28
- `dmg_src_name`: `Pleiades-1A-1B` 28
- `or_src_name`: `Pleiades-1A-1B` 28

`obj_desc` = `Blocked road / interruption` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/storm/2024/emsr780/emsr780-crisis-information/emsr780-crisis-information.parquet')
WHERE "obj_desc" = 'Blocked road / interruption'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR780](../README.md).
- AOI outlines: `aoi_number` joins [emsr780-analysis-extent](../emsr780-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
