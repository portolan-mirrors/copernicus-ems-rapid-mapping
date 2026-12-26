# emsr906-transportation: agent guide

EMSR906, Wildfires in Province of Leon, Spain (Spain), activated 2026-07-27. AOIs: 01 Castropodame, 02 Murias-de-Ponjos.

Layers `transportationL` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR906_AOI01_GRA_PRODUCT_v1.zip`, `EMSR906_AOI02_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `transportationL` 760
- `product_type`: `GRA` 760
- `notation`: `Not Applicable` 760
- `det_method`: `Photo-interpretation` 760
- `damage_gra`: `No visible damage` 760
- `obj_type`: `211-Highways, Streets and Roads` 759; `212-Railways` 1
- `info`: `21124-Cart Track` 378; `21122-Local Road` 337; `21121-Secondary Road` 44; `2121-Long-distance railways` 1
- `dmg_src_name`: `SPOT-6-7` 388; `Legion` 372
- `or_src_name`: `Open Street Map` 760

`damage_gra` = `No visible damage` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2026/emsr906/emsr906-transportation/emsr906-transportation.parquet')
WHERE "damage_gra" = 'No visible damage'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR906](../README.md).
- AOI outlines: `aoi_number` joins [emsr906-analysis-extent](../emsr906-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
