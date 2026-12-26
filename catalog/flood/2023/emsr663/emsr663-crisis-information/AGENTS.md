# emsr663-crisis-information: agent guide

EMSR663, Flood in Mozambique (Mozambique), activated 2023-05-15. AOIs: 01 Burnett.

Layers `ancillaryCrisisInfoP` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR663_AOI01_GRA_PRODUCT_v4.zip`.

Rows by value:

- `source_layer`: `ancillaryCrisisInfoP` 1
- `product_type`: `GRA` 1
- `obj_desc`: `IDP/Refugee camp` 1
- `notation`: `Not Applicable` 1
- `det_method`: `Photo-interpretation` 1
- `obj_type`: `Camp` 1
- `dmg_src_name`: `Pleiades-1A-1B` 1
- `or_src_name`: `Pleiades-1A-1B` 1

`obj_desc` = `IDP/Refugee camp` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/flood/2023/emsr663/emsr663-crisis-information/emsr663-crisis-information.parquet')
WHERE "obj_desc" = 'IDP/Refugee camp'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR663](../README.md).
- AOI outlines: `aoi_number` joins [emsr663-analysis-extent](../emsr663-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
