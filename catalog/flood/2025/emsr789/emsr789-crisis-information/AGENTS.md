# emsr789-crisis-information: agent guide

EMSR789, Flood in Ecuador (Ecuador), activated 2025-02-26. AOIs: 06 Pinas.

Layers `ancillaryCrisisInfoP` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR789_AOI06_GRA_PRODUCT_v2.zip`.

Rows by value:

- `source_layer`: `ancillaryCrisisInfoP` 11
- `product_type`: `GRA` 11
- `obj_desc`: `Blocked road / interruption` 11
- `notation`: `Not Applicable` 11
- `det_method`: `Photo-interpretation` 11
- `obj_type`: `Physical Barrier` 11
- `dmg_src_name`: `Pleiades-1A-1B` 11
- `or_src_name`: `Pleiades-1A-1B` 11

`obj_desc` = `Blocked road / interruption` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/flood/2025/emsr789/emsr789-crisis-information/emsr789-crisis-information.parquet')
WHERE "obj_desc" = 'Blocked road / interruption'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR789](../README.md).
- AOI outlines: `aoi_number` joins [emsr789-analysis-extent](../emsr789-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
