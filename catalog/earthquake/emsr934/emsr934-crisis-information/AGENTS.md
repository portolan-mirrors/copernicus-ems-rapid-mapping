# emsr934-crisis-information: agent guide

EMSR934, Earthquake in Los Santos, Panama (Panama), activated 2026-10-09. AOIs: 03 Santiago de Veraguas.

Layers `ancillaryCrisisInfoP` (filter on `source_layer`); [shared caveats](../../../AGENTS.md).

Products: `EMSR934_AOI03_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `ancillaryCrisisInfoP` 1
- `product_type`: `GRA` 1
- `obj_desc`: `Food Security` 1
- `notation`: `Not Applicable` 1
- `det_method`: `Photo-interpretation` 1
- `obj_type`: `Logistic Cluster` 1
- `dmg_src_name`: `GeoEye-1` 1
- `or_src_name`: `GeoEye-1` 1

`obj_desc` = `Food Security` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/earthquake/emsr934/emsr934-crisis-information/emsr934-crisis-information.parquet')
WHERE "obj_desc" = 'Food Security'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR934](../README.md).
- AOI outlines: `aoi_number` joins [emsr934-analysis-extent](../emsr934-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
