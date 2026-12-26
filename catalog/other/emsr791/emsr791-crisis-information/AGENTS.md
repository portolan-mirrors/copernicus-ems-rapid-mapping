# emsr791-crisis-information: agent guide

EMSR791, Snowfall impact in Guria, Georgia (Georgia), activated 2025-02-27. AOIs: 04 Ozurgeti.

Layers `ancillaryCrisisInfoP` (filter on `source_layer`); [shared caveats](../../../AGENTS.md).

Products: `EMSR791_AOI04_GRA_PRODUCT_v2.zip`.

Rows by value:

- `source_layer`: `ancillaryCrisisInfoP` 291
- `product_type`: `GRA` 291
- `obj_desc`: `Blocked road / interruption` 291
- `notation`: `Not Applicable` 291
- `det_method`: `Photo-interpretation` 291
- `obj_type`: `Physical Barrier` 291
- `dmg_src_name`: `GeoEye-1` 291
- `or_src_name`: `GeoEye-1` 291

`obj_desc` = `Blocked road / interruption` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/other/emsr791/emsr791-crisis-information/emsr791-crisis-information.parquet')
WHERE "obj_desc" = 'Blocked road / interruption'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR791](../README.md).
- AOI outlines: `aoi_number` joins [emsr791-analysis-extent](../emsr791-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
