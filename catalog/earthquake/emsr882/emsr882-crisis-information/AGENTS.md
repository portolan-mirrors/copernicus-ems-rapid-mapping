# emsr882-crisis-information: agent guide

EMSR882, Earthquake in the southern Philippines (Philippines), activated 2026-06-11. AOIs: 03 Calumpang.

Layers `ancillaryCrisisInfoP` (filter on `source_layer`); [shared caveats](../../../AGENTS.md).

Products: `EMSR882_AOI03_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `ancillaryCrisisInfoP` 1
- `product_type`: `GRA` 1
- `obj_desc`: `Temporary camp` 1
- `notation`: `Not Applicable` 1
- `det_method`: `Photo-interpretation` 1
- `obj_type`: `Camp` 1
- `dmg_src_name`: `Legion` 1
- `or_src_name`: `Legion` 1

`obj_desc` = `Temporary camp` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/earthquake/emsr882/emsr882-crisis-information/emsr882-crisis-information.parquet')
WHERE "obj_desc" = 'Temporary camp'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR882](../README.md).
- AOI outlines: `aoi_number` joins [emsr882-analysis-extent](../emsr882-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
