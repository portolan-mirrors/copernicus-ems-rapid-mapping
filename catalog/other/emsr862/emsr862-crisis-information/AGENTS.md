# emsr862-crisis-information: agent guide

EMSR862, Olympic Winter Games in Italy (Italy), activated 2026-01-29. AOIs: 01 Bormio, 04 Santa Giulia.

Layers `ancillaryCrisisInfoP` (filter on `source_layer`); [shared caveats](../../../AGENTS.md).

Products: `EMSR862_AOI01_REF_PRODUCT_v1.zip`, `EMSR862_AOI04_REF_PRODUCT_v2.zip`.

Rows by value:

- `source_layer`: `ancillaryCrisisInfoP` 77
- `product_type`: `REF` 77
- `obj_desc`: `Shelter` 77
- `notation`: `Not Applicable` 77
- `det_method`: `Photo-interpretation` 77
- `obj_type`: `Logistic Cluster` 77
- `dmg_src_name`: `Not Applicable` 77
- `or_src_name`: `WorldView-3` 58; `Legion` 19

`obj_desc` = `Shelter` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/other/emsr862/emsr862-crisis-information/emsr862-crisis-information.parquet')
WHERE "obj_desc" = 'Shelter'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR862](../README.md).
- AOI outlines: `aoi_number` joins [emsr862-analysis-extent](../emsr862-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
