# emsr932-transportation: agent guide

EMSR932, Wildfire in Huelva Province, Spain (Spain), activated 2026-09-15. AOIs: 01 Santa Barbara de Casa.

Layers `transportationL` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR932_AOI01_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `transportationL` 257
- `product_type`: `GRA` 257
- `notation`: `Not Applicable` 257
- `det_method`: `Photo-interpretation` 257
- `damage_gra`: `No visible damage` 257
- `obj_type`: `211-Highways, Streets and Roads` 257
- `info`: `21122-Local Road` 110; `21124-Cart Track` 109; `21120-Primary Road` 38
- `dmg_src_name`: `Legion` 257
- `or_src_name`: `Open Street Map` 257

`damage_gra` = `No visible damage` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2026/emsr932/emsr932-transportation/emsr932-transportation.parquet')
WHERE "damage_gra" = 'No visible damage'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR932](../README.md).
- AOI outlines: `aoi_number` joins [emsr932-analysis-extent](../emsr932-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
